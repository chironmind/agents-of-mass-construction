"""Regression cases from interrupted demo run 5."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
import unittest
import uuid
from unittest.mock import patch

from test_runtime import Repo, PACKAGE
import amc_evidence as evidence
import amc_manage as manage
import amc_preflight as preflight
import amc_review as review
import amc_rpc as rpc
import amc_run as run
import amc_state as state
import amc_usage as usage
from amc_core import check

FAKE = '''#!/usr/bin/env python3
import json,os,sys,time
prompt=sys.stdin.read()
mode=os.environ.get('AMC_TEST_MODE','success')
if prompt.strip()=='/effort status':
 if mode=='effort-fail': print('ENOTFOUND effort',flush=True);sys.exit(2)
 print(json.dumps({'is_error':False,'result':'Current effort level: xhigh'}));sys.exit(0)
print(json.dumps({'type':'system','subtype':'init','tools':['StructuredOutput'],'mcp_servers':[],
 'claude_code_version':'synthetic-test-cli','model':'other' if mode.startswith('wrong-model') else 'claude-opus-5-5','session_id':'test-review'}),flush=True)
if mode=='wrong-model-dns-content': print(json.dumps({'type':'assistant','message':{'content':'Code mentions ENOTFOUND'}}),flush=True)
if mode=='timeout': print('partial-output',flush=True);time.sleep(30)
if mode=='malformed': print('not json',flush=True);sys.exit(0)
if mode=='truncated-dns': print('{',flush=True);print('ENOTFOUND',file=sys.stderr,flush=True);sys.exit(1)
if mode.startswith('prompt-too-long'):
 print(json.dumps({'type':'result','session_id':'test-review','subtype':'success','is_error':True,
  'result':'Prompt is too long · the request is ~1061402 tokens (limit 1000000)' if mode.endswith('zero') else 'prompt_too_long',
  'usage':{'input_tokens':0,'output_tokens':0},'modelUsage':{}}),flush=True);sys.exit(0 if mode.endswith('zero') else 1)
if mode=='stdout-error':
 print(json.dumps({'type':'result','session_id':'test-review','is_error':True,'result':'ENOTFOUND api.anthropic.com PRIVATE_SENTINEL',
  'usage':{'input_tokens':3,'output_tokens':0},'modelUsage':{}}),flush=True);sys.exit(1)
print(json.dumps({'type':'result','subtype':'success','is_error':False,'permission_denials':[],
 'modelUsage':{'claude-opus-5-5':{'contextWindow':1000000,'maxOutputTokens':128000}},'session_id':'test-review','usage':{'input_tokens':4,'output_tokens':2},
 'structured_output':{'verdict':'ready','resolved':[],'findings':[]}}),flush=True)
'''


class EvidenceRepo(Repo):
    def setUp(self):
        super().setUp()
        manage.initialize(self.root)
        self.scratch=evidence.Execution(self.root,'scratch','fixture',public=False).path
        self.fake=self.scratch/'fake-claude'
        self.fake.write_text(FAKE);self.fake.chmod(0o700)

    def fake_cwd(self, run):
        cwd=run.path/'fake-cwd';cwd.mkdir(mode=0o700)
        return cwd,os.environ.copy()

    def request(self, mode='success', root=None, timeout=2, executable=None, base=None, prompt='Review the synthetic fixture'):
        with patch.dict(os.environ,{'AMC_TEST_MODE':mode}),patch.object(review,'reviewer_cwd',self.fake_cwd):
            return review.review(root or self.root,prompt,[],
                'claude-opus-5-5','xhigh',timeout=timeout,executable=str(executable or self.fake),
                stage='spec',base=base,diff_paths=['README.md'] if base else None)

    def attempts(self):
        return sorted((self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json'))


class DurableReview(EvidenceRepo):
    def test_truncated_json_preserves_nonzero_transport_diagnostic(self):
        with self.assertRaises(review.ReviewFailure) as caught:self.request('truncated-dns')
        self.assertEqual(caught.exception.diagnostic,'DNS lookup failed (ENOTFOUND)')
        self.assertIn('{', (Path(caught.exception.attempt_dir)/'review.stdout.jsonl').read_text())

    def test_native_worded_overflow_with_zero_exit_is_retained(self):
        with self.assertRaises(review.ReviewFailure) as caught:self.request('prompt-too-long-zero')
        self.assertEqual(caught.exception.diagnostic,'Provider rejected prompt_too_long')
        data=json.loads((Path(caught.exception.attempt_dir)/'manifest.json').read_text())
        self.assertTrue(data['overflow_packet'])
        with self.assertRaisesRegex(review.ReviewFailure,'Unchanged overflow'):self.request()

    def test_provider_prompt_overflow_is_retained_and_unchanged_retry_never_dispatches(self):
        with self.assertRaises(review.ReviewFailure) as first:self.request('prompt-too-long')
        self.assertEqual(first.exception.diagnostic,'Provider rejected prompt_too_long')
        with self.assertRaisesRegex(review.ReviewFailure,'Unchanged overflow') as retry:self.request()
        attempts=self.attempts();self.assertEqual(len(attempts),2)
        self.assertFalse((Path(retry.exception.attempt_dir)/'review.stdout.jsonl').exists())
        self.assertEqual(self.request(prompt='Changed complete preparation')[0]['verdict'],'ready')

    def test_stdout_failure_preserves_inputs_streams_identity_and_unknown_model(self):
        with self.assertRaisesRegex(ValueError,'ENOTFOUND'): self.request('stdout-error')
        path=self.attempts()[0];data=json.loads(path.read_text())
        self.assertEqual(data['state'],'failed')
        self.assertEqual(data['session_id'],'test-review')
        self.assertIn('PRIVATE_SENTINEL',(path.parent/'review.stdout.jsonl').read_text())
        self.assertEqual((path.parent/'review.stderr.log').read_bytes(),b'')
        self.assertIn('Review the synthetic fixture',(path.parent/'prompt.txt').read_text())
        for record in (self.root/'docs/supporting/executions').glob('*.md'):
            self.assertNotIn('PRIVATE_SENTINEL',record.read_text())
        item=usage.report(self.root)['sessions']['test-review']
        self.assertFalse(item['accepted_review']);self.assertEqual(item['model'],'unverified')
        self.assertEqual(item['tokens']['inputTokens'],3)
        self.assertFalse((path.parent/'reply.json').exists())

    def test_preflight_parse_model_and_launch_failures_are_distinct_retained_attempts(self):
        for mode in ('effort-fail','malformed','wrong-model'):
            with self.assertRaises(ValueError): self.request(mode)
        with self.assertRaises(ValueError): self.request(executable=self.scratch/'absent')
        self.assertEqual(len(self.attempts()),4)
        self.assertTrue(all(json.loads(p.read_text())['state']=='failed' for p in self.attempts()))
        steps=[json.loads(p.read_text())['steps'] for p in self.attempts()]
        self.assertTrue(any(s[0]['state']=='launch-failed' for s in steps))
        self.assertTrue(any(len(s)==1 and s[0].get('exit_code')==2 for s in steps))

    def test_timeout_keeps_partial_output_and_stops_child(self):
        with self.assertRaisesRegex(ValueError,'timed out'): self.request('timeout',timeout=.15)
        path=self.attempts()[0];data=json.loads(path.read_text())
        self.assertIn('partial-output',(path.parent/'review.stdout.jsonl').read_text())
        self.assertEqual(data['steps'][-1]['state'],'timed-out')
        with self.assertRaises(ProcessLookupError):os.kill(data['steps'][-1]['pid'],0)

    def test_success_and_retry_keep_distinct_attempts_with_restrictive_modes(self):
        with self.assertRaises(ValueError):self.request('stdout-error')
        reply,meta,_=self.request()
        self.assertEqual(reply['verdict'],'ready');self.assertEqual(len(self.attempts()),2)
        self.assertTrue(Path(meta['execution_record']).is_file())
        directory=Path(meta['attempt_dir'])
        manifest=json.loads((directory/'manifest.json').read_text())
        self.assertEqual(manifest['reviewed_branch'],'main')
        self.assertEqual(manifest['reviewed_head'],self.git('rev-parse','HEAD'))
        self.assertEqual(directory.stat().st_mode & 0o777,0o700)
        for p in directory.iterdir():
            if p.is_file():self.assertEqual(p.stat().st_mode & 0o777,0o600,p)

    def test_review_content_cannot_misclassify_validation_failure_as_dns(self):
        with self.assertRaises(review.ReviewFailure) as caught:self.request('wrong-model-dns-content')
        self.assertIn('validation',caught.exception.diagnostic)
        self.assertNotIn('DNS',caught.exception.diagnostic)

    def test_preflight_retains_exact_failed_reviewer_diagnostic_and_attempt(self):
        with self.assertRaises(review.ReviewFailure) as caught:self.request('stdout-error')
        with patch.object(preflight,'refresh_limits',return_value={'state':'unverified'}), \
             patch.object(preflight,'review',side_effect=caught.exception):
            result=preflight.preflight(self.root,'test','synthetic')
        failure=result['checks']['reviewer']
        self.assertEqual(failure['diagnostic'],'DNS lookup failed (ENOTFOUND)')
        self.assertEqual(failure['evidence'],caught.exception.attempt_dir)
        self.assertEqual(failure['record'],caught.exception.execution_record)

    def test_committing_attempt_records_allows_next_clean_tree_review(self):
        with self.assertRaises(review.ReviewFailure):self.request('stdout-error')
        self.request()
        records=[str(p.relative_to(self.root)) for p in (self.root/'docs/supporting/executions').glob('*.md')]
        manage.save_commit(self.root,records,'spec: preserve failed retry and successful review')
        self.assertEqual(state.git(self.root,'status','--porcelain'),'')
        self.request(base='main')

    def test_worktree_removal_preserves_main_checkout_evidence(self):
        linked=self.scratch/'brief-worktree'
        self.git('worktree','add','-qb','brief',str(linked),'HEAD')
        reply,meta,_=self.request(root=linked,base='main')
        directory=Path(meta['attempt_dir']);self.assertTrue(directory.is_relative_to(self.root/'docs/supporting/temp/amc'))
        self.assertNotIn('docs/supporting/executions',self.git('-C',str(linked),'status','--porcelain'))
        self.git('worktree','remove',str(linked))
        self.assertTrue(directory.is_dir());self.assertTrue(Path(meta['execution_record']).is_file())

    def test_clone_restore_keeps_private_evidence_ignored(self):
        _,meta,_=self.request();self.commit()
        clone=self.scratch/'clone'
        subprocess.run(['git','clone','-q',str(self.root),str(clone)],check=True)
        target=clone/Path(meta['attempt_dir']).relative_to(self.root)
        import shutil
        shutil.copytree(meta['attempt_dir'],target)
        self.assertEqual(state.git(clone,'status','--porcelain'),'')
        self.assertTrue(state.git(clone,'check-ignore',str(target/'prompt.txt')))
        self.assertTrue((clone/Path(meta['execution_record']).relative_to(self.root)).is_file())

    def test_traversal_and_symlink_escape_are_rejected(self):
        with self.assertRaises(ValueError):evidence.inside(self.root,'../outside')
        (self.scratch/'link').symlink_to(self.root,target_is_directory=True)
        with self.assertRaises(ValueError):evidence.inside(self.root,self.scratch.relative_to(self.root)/'link/file')
        with patch.object(Path,'home',return_value=self.root):
            with self.assertRaisesRegex(ValueError,'outside every Git'):review.reviewer_cwd(evidence.Execution(self.root,'review','isolation'))

    def test_killed_helper_leaves_started_manifest_and_partial_stream(self):
        script=self.scratch/'kill-fixture.py'
        script.write_text('import os,sys\nsys.path.insert(0,'+repr(str(PACKAGE/'scripts'))+')\n'
            'from amc_evidence import Execution\nfrom amc_review import invoke\n'
            'r=Execution(sys.argv[1],"review","killed")\n'
            'invoke([sys.executable,"-u","-c","import time; print(123,flush=True); time.sleep(30)"],"",sys.argv[1],os.environ.copy(),60,r,"review")\n')
        child=subprocess.Popen([sys.executable,str(script),str(self.root)],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        self.addCleanup(lambda: child.poll() is None and child.kill())
        deadline=time.monotonic()+5;manifest=None
        while time.monotonic()<deadline:
            paths=list((self.root/'docs/supporting/temp/amc').glob('review-killed-*/manifest.json'))
            if paths:
                manifest=paths[0]
                stream=manifest.parent/'review.stdout.jsonl'
                if stream.exists() and '123' in stream.read_text():break
            time.sleep(.02)
        else:self.fail('helper failed to reach partial-output checkpoint')
        child.kill();child.communicate(timeout=5)
        data=json.loads(manifest.read_text());self.assertEqual(data['state'],'started')
        self.assertIn('123',(manifest.parent/'review.stdout.jsonl').read_text())
        os.killpg(data['steps'][0]['pid'],signal.SIGKILL)
        # A fresh process can reconstruct state without the killed helper's memory.
        recovered=subprocess.check_output([sys.executable,'-c','import json,sys;print(json.load(open(sys.argv[1]))["state"])',str(manifest)],text=True)
        self.assertEqual(recovered.strip(),'started')


class NativeUsage(EvidenceRepo):
    def setUp(self):
        super().setUp();self.home=self.scratch/'codex-home';self.sessions=self.home/'sessions';self.sessions.mkdir(parents=True)
        self.parent=str(uuid.UUID(int=1));self.alias='/root/amc_writer_intake_record'
        self.session(self.parent,90)

    def session(self, sid, stamp, parent=None, alias=None, tokens=10):
        source={'subagent':{'thread_spawn':{'parent_thread_id':parent,'agent_path':alias}}} if parent else 'vscode'
        rows=[{'type':'session_meta','payload':{'id':sid,'timestamp':datetime.datetime.fromtimestamp(stamp,datetime.timezone.utc).isoformat(),'cwd':str(self.root),'source':source}},
              {'type':'turn_context','payload':{'model':'gpt-6.1-sol','effort':'medium'}},
              {'type':'event_msg','payload':{'type':'token_count','info':{'total_token_usage':{'input_tokens':tokens,'cached_input_tokens':4,'output_tokens':1}}}}]
        (self.sessions/('rollout-fixture-'+sid+'.jsonl')).write_text('\n'.join(json.dumps(r) for r in rows)+'\n')

    def test_foreign_lap_usage_joins_exact_id_and_project_once(self):
        self.start_fixture()
        base = state.context(self.root).paths['reviews']
        observed, removed, elsewhere, absent, draft = [str(uuid.uuid4()) for _ in range(5)]
        def lap(subject, sid):
            reply = {'verdict':'ready', 'resolved':[], 'findings':[]}
            meta = {'provider':'codex', 'session_id':sid, 'model':'fixture', 'effort':'high'}
            self.write(f'{base}/{subject}/lap-1.md', check.render_lap(reply, 'Review', 'Usage fixture', 1,
                                                                     None, [], meta))
        for subject, sid in [('spec',observed),('duplicate',observed),('change',removed),
                             ('other',elsewhere),('absent',absent)]:
            lap(subject, sid)
        self.commit()
        lap('draft', draft)
        for sid, cwd in [(observed,self.root), (removed,state.common_dir(self.root)/'amc-worktrees/d0001/phase-1-change'),
                         (elsewhere,self.root.parent/'unrelated')]:
            self.session(sid, 110, tokens=17)
            path = self.sessions/f'rollout-fixture-{sid}.jsonl'
            rows = path.read_text().splitlines()
            header = json.loads(rows[0])
            header['payload']['cwd'] = str(cwd)
            path.write_text('\n'.join([json.dumps(header), *rows[1:]]) + '\n')
        own = str(uuid.uuid4())
        usage.register(self.root, own, 'codex', 'reviewer', 'own-stage', 'fixture', 'high')
        usage.codex_tokens(self.root, own, {'inputTokens':23})
        lap('overlap', own)
        self.write(f'{base}/own/lap-1.md', (self.root/f'{base}/overlap/lap-1.md').read_text()
                   .replace('reviewer: codex','bundle_hash: fixture\nreviewer: codex'))
        self.git('add', f'{base}/overlap', f'{base}/own')
        self.git('commit', '-qm', 'record overlap')
        before = usage.read_ledger(self.root)
        for read_only in (True, False, True):
            report = usage.report(self.root, read_only=read_only, sessions=self.home)
            self.assertEqual(set(report['sessions']), {observed, removed, elsewhere, absent, own})
            self.assertEqual(sum(row.get('tokens', {}).get('inputTokens', 0)
                                 for row in report['sessions'].values()), 57)
            self.assertEqual(report['sessions'][own], before['sessions'][own])
            self.assertEqual(set(report['coverage']['unmeasured_sessions']), {elsewhere, absent})
            self.assertEqual(usage.read_ledger(self.root), before)

    def test_actual_alias_shape_resolves_and_sequential_reuse_keeps_counters(self):
        self.start_fixture()
        a,b=str(uuid.UUID(int=2)),str(uuid.UUID(int=3))
        self.session(a,110,self.parent,self.alias)
        first=usage.register(self.root,self.alias,'codex','writer','intake','gpt-6.1-sol','medium',self.parent,100)
        second=usage.register(self.root,self.alias,'codex','writer','intake','gpt-6.1-sol','medium',self.parent,200)
        with usage.ledger(self.root) as data:
            self.assertNotIn('deliverable', data['registrations'][first])
            data['registrations'][first]['deliverable'] = 'd0001'  # Old registration awaiting resolution.
        self.session(b,210,self.parent,self.alias,20)
        self.session(str(uuid.UUID(int=4)),115,str(uuid.UUID(int=99)),self.alias,900)
        for _ in range(2):usage.refresh_sessions(self.root,self.home)
        with usage.ledger(self.root) as data:
            self.assertEqual(data['registrations'][first]['session_id'],a)
            self.assertEqual(data['registrations'][second]['session_id'],b)
            self.assertEqual(data['registrations'][first]['deliverable'], 'd0001')
            self.assertNotIn('deliverable', data['registrations'][second])
            for sid in (a, b):
                self.assertNotIn('deliverable', data['sessions'][sid])
            self.assertEqual(sum(i['tokens']['inputTokens'] for i in data['sessions'].values()),30)

    def test_ambiguous_missing_and_legacy_identities_are_explicitly_unresolved(self):
        for n in (2,3):self.session(str(uuid.UUID(int=n)),110+n,self.parent,self.alias)
        usage.register(self.root,self.alias,'codex','writer','intake','m','medium',self.parent,100)
        usage.register(self.root,'/root/amc_no_parent','codex','writer','intake','m')
        with usage.ledger(self.root) as data:
            data['sessions']['/root/legacy'] = {'provider': 'codex', 'role': 'writer', 'stage': 'intake',
                                                'model': 'm', 'deliverable': 'd0001'}
        report = usage.report(self.root, sessions=self.home)
        self.assertEqual(len(report['coverage']['unresolved']), 3)
        self.assertFalse(report['coverage']['orchestrator_measured'])
        self.assertEqual(report['sessions'], {})
        key = 'legacy:/root/legacy'
        self.assertNotIn('deliverable', report['registrations'][key])
        self.assertEqual(usage.read_ledger(self.root)['registrations'][key]['deliverable'], 'd0001')

    def test_host_identity_requires_matching_metadata(self):
        self.session(self.parent,100)
        with patch.dict(os.environ,{'CODEX_THREAD_ID':self.parent,'CODEX_SESSION_ID':self.parent}):
            self.assertEqual(usage.confirmed_thread(self.root,sessions=self.home)['session_id'],self.parent)
        with patch.dict(os.environ,{'CODEX_THREAD_ID':'missing','CODEX_SESSION_ID':'other'}):
            self.assertIsNone(usage.confirmed_thread(self.root,sessions=self.home)['session_id'])

    def test_failed_account_refresh_exposes_stderr_and_preserves_unknown_policy(self):
        class Failed:
            stderr_path='docs/supporting/temp/amc/account/stderr.log'
            def __init__(self,*a,**kw):pass
            def __enter__(self):return self
            def __exit__(self,*a):pass
            def initialize(self):raise rpc.ProtocolError('connection failed')
        with patch.object(rpc,'AppServer',Failed):result=usage.refresh_limits(self.root)
        self.assertEqual(result['state'],'unverified');self.assertIn('stderr.log',result['evidence'])
        self.assertTrue(usage.budget(self.root,'codex',1,check.load_settings(self.root)['usage']).startswith('unknown'))

    def test_controller_usage_tool_exposes_account_refresh_failure(self):
        class Failed:
            stderr_path='docs/supporting/temp/amc/account/stderr.log'
            def call(self,*a,**kw):raise rpc.ProtocolError('account failed')
        controller=run.Controller(self.root);controller.server=Failed()
        usage.windows(self.root, 'codex', [(300, 14, 5000)], now=1000)
        usage.windows(self.root, 'claude', [(300, 22, 5000)], now=1000)
        response=controller.request('item/tool/call',{'tool':'amc_usage','arguments':{'provider':'codex','count':1}})
        result=json.loads(response['contentItems'][0]['text'])
        self.assertEqual(result['refresh']['state'],'unverified')
        self.assertEqual(result['refresh']['evidence'],Failed.stderr_path)
        self.assertTrue(result['decision'].startswith('unknown'))
        self.assertEqual(result['windows'], {'codex_300': {'used': 14, 'resets': 5000, 'measured_at': 1000}})


class ScopeAndProcedure(EvidenceRepo):
    def test_failed_send_does_not_prevent_final_app_server_evidence(self):
        server=rpc.AppServer(self.root,command=[sys.executable,'-c','import sys;sys.stderr.write("dead server\\n");sys.exit(7)'])
        server.process.wait(timeout=5)
        with self.assertRaises(BrokenPipeError):server.send({'method':'synthetic/send'})
        server.close()
        self.assertTrue(server.stderr_handle.closed)
        self.assertTrue(server.process.stdout.closed)
        self.assertEqual(server.execution.data['state'],'closed')
        self.assertEqual(server.execution.data['exit_code'],7)
        self.assertIn('dead server',server.stderr_path.read_text())

    def test_app_server_keeps_stderr_on_protocol_failure(self):
        server=rpc.AppServer(self.root,command=[sys.executable,'-c','import sys;sys.stderr.write("account unavailable\\n");sys.exit(7)'])
        try:
            with self.assertRaises((rpc.ProtocolError,BrokenPipeError)):server.initialize()
        finally:server.close()
        self.assertIn('account unavailable',server.stderr_path.read_text())
        self.assertEqual(server.stderr_path.stat().st_mode & 0o777,0o600)

    def test_explicit_archive_exclusion_keeps_new_active_files_visible(self):
        self.write('archive/old.md','previous solution');self.write('deleted.py','tracked root');self.commit()
        config=state.settings(self.root);config['exclude_archives']=True;state.atomic_json(self.root/'amc-codex.json',config);self.commit()
        self.write('archive/new.md','old output');self.write('surprise.py','active unexpected change');(self.root/'deleted.py').unlink()
        archive=self.root/'archive';archive.chmod(0)
        try:
            result=check._dirty(self.root)
            self.assertIn('surprise.py',result);self.assertIn('deleted.py',result)
            self.assertFalse(any(p.startswith('archive/') for p in result))
        finally:archive.chmod(0o700)

    def test_preflight_reports_missing_capabilities_without_changing_settings(self):
        self.git('config','commit.gpgsign','yes')
        before=(self.root/'amc-codex.json').read_bytes()
        with patch.object(preflight,'confirmed_thread',return_value={'session_id':None,'reason':'unavailable'}), \
             patch.object(preflight,'refresh_limits',return_value={'state':'unverified','evidence':'retained-stderr'}), \
             patch.object(preflight,'invoke',side_effect=OSError('No signing agent')), \
             patch.object(preflight,'review',side_effect=ValueError('synthetic transport failure')):
            result=preflight.preflight(self.root,'test','synthetic')
        self.assertEqual(result['state'],'failed');self.assertEqual(result['checks']['identity']['state'],'unverified')
        self.assertEqual(result['checks']['signing']['state'],'unverified')
        self.assertEqual((self.root/'amc-codex.json').read_bytes(),before)



if __name__=='__main__':unittest.main()
