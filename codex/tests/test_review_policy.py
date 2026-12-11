"""Provider selection, complete native transport and one cross-provider review ledger."""
import copy
import errno
import hashlib
import inspect
import io
from contextlib import ExitStack, redirect_stderr
import json
import os
import shutil
import time
import tempfile
from pathlib import Path
from types import SimpleNamespace
import unittest
import uuid
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, check, manage, review, state, usage
import amc_codex_review_policy as policy
import amc_review_records as records
from amc_evidence import Execution
import amc_review_codex as native
from amc_review_budget import cli_version as native_cli_version


READY = {'verdict':'ready','resolved':[],'findings':[]}


def historical_bundle_lap(meta, prompt, summary):
    """A ready Claude lap from before common dropped the host's bundle field."""
    return (
        f'---\ntype: review\nsummary: {summary}\nlap: 1\nverdict: ready\n'
        f'reviewer: claude\nclaude_session: {meta["session_id"]}\nreviewer_model: {meta["model"]}\n'
        f'reviewer_effort: {meta["effort"]}\nbundle_hash: {meta["bundle_hash"]}\n---\n'
        f'\n# Claude lap 1\n\n## Prompt\n\n{prompt}\n\n## Reply\n\n### Findings\n\nNone.\n'
        '\n**Verdict:** ready\n\n## Open findings\n\nNone.\n'
    )


class Policy(unittest.TestCase):
    def test_both_directions_preserve_preference_and_usage_only_fallback(self):
        for preferred,alternate in [('claude','codex'),('codex','claude')]:
            for value in ('ok','unknown native_window'):
                self.assertEqual(policy.select(preferred,'usage-only',value,'ok')['provider'],preferred)
            self.assertEqual(policy.select(preferred,'usage-only','stop: quota','ok')['provider'],alternate)
            self.assertEqual(policy.select(preferred,'usage-only','stop: quota','unknown window')['provider'],alternate)
            self.assertIsNone(policy.select(preferred,'never','stop: quota','ok')['provider'])
            self.assertIsNone(policy.select(preferred,'usage-only','stop: quota','stop: quota')['provider'])
            self.assertEqual(policy.select(preferred,'usage-only','ok','ok',True)['provider'],alternate)
        with self.assertRaises(ValueError): policy.select('claude','always','ok','ok')
        with self.assertRaises(ValueError): policy.select('claude','usage-only','maybe','ok')

    def test_receipt_rejects_changed_provider_and_reason(self):
        receipt=policy.receipt('claude','usage-only','stop: quota','ok')
        policy.validate_receipt(receipt,'codex')
        with self.assertRaises(ValueError): policy.validate_receipt(receipt,'claude')
        receipt['reason']='ready verdict'
        with self.assertRaises(ValueError): policy.validate_receipt(receipt,'codex')

    def test_packet_round_trip_and_native_capacity_refusal(self):
        prompt=('漢字🙂\\"\n'*20000)+'last required evidence'; offset=0; chunks=[]
        while offset<len(prompt):
            text,body,schema,proof=native.next_chunk(prompt,offset,len(chunks)+1,0)
            self.assertLessEqual(len(native.encoded(text,schema)),160000)
            chunks.append(body);offset+=len(body)
        self.assertEqual(''.join(chunks),prompt)
        for count in (None,True,-1,219000):
            with self.assertRaises(ValueError):native.admission(count,1)
        with self.assertRaises(ValueError): native.native_context({'last':{},'modelContextWindow':475000})


class FakeServer:
    reused=False
    bad_context=False
    tool=False
    usage_error=False
    final=READY
    instances=[]
    def __init__(self,cwd,event_handler,**kwargs):
        self.event=event_handler;self.texts=[];self.turns={};self.sid='author-session' if self.reused else str(uuid.uuid4())
        self.instances.append(self)
    def __enter__(self):return self
    def __exit__(self,*args):pass
    def initialize(self):return {'userAgent':'amc/0.167.2 synthetic'}
    def call(self,name,args):
        if name=='config/read':
            config={'mcp_servers':{}}
            for key,value in native.CONFIG.items():
                cursor=config;parts=key.split('.')
                for part in parts[:-1]:cursor=cursor.setdefault(part,{})
                cursor[parts[-1]]=value
            return {'config':config}
        if name=='model/list':return {'data':[{'model':'gpt-6.1-sol','supportedReasoningEfforts':[{'reasoningEffort':'xhigh'}]}]}
        if name=='thread/start':return {'model':'gpt-6.1-sol','reasoningEffort':'xhigh','modelProvider':'openai',
            'approvalPolicy':'never','sandbox':{'type':'readOnly','networkAccess':False},'thread':{'id':self.sid,'turns':[]}}
        if name=='mcpServerStatus/list':return {'data':[]}
        if name=='account/rateLimits/read':
            if self.usage_error: raise native.ProtocolError('Synthetic account read unavailable')
            return {'rateLimits':{}}
        if name=='turn/start':
            ident=str(len(self.turns)+1);self.turns[ident]=args;self.texts.append(args['input'][0]['text'])
            return {'turn':{'id':ident}}
        raise AssertionError(name)
    def wait_turn(self,ident,timeout):
        args=self.turns[ident];schema=args['outputSchema']
        reply={'received':schema['properties']['received']['enum'][0]} if 'received' in schema['properties'] else self.final
        self.event({'method':'item/completed','params':{'item':{'type':'commandExecution' if self.tool else 'agentMessage','text':json.dumps(reply)}}})
        count=10000+sum(len(t.encode())//4 for t in self.texts)
        last={'inputTokens':count,'outputTokens':20,'cachedInputTokens':0,'totalTokens':count+20}
        self.event({'method':'thread/tokenUsage/updated','params':{'threadId':self.sid,'turnId':ident,
            'tokenUsage':{'modelContextWindow':1 if self.bad_context else 475000,'last':last,'total':last}}})
        return {'status':'completed','id':ident}


class NativeBoundary(Repo):
    def setUp(self):
        super().setUp();manage.initialize(self.root)
        self.profile={'native_cli':'amc/0.167.2'}
        self.schema=json.loads((Path(__file__).parents[2]/'common/schemas/review.schema.json').read_text())
    def run_native(self,prompt,forbidden=(),gate='ok'):
        execution=Execution(self.root,'review','synthetic')
        directory=self.root.parent/'synthetic-native-cwd';directory.mkdir(exist_ok=True)
        # Fake transport does not inspect files; keep the real directory guard separately covered.
        with patch.object(native,'AppServer',FakeServer),patch.object(native,'budget',return_value=gate),\
             patch.object(review,'reviewer_cwd',return_value=(directory,{'TMPDIR':str(directory)})):
            return native.run(self.root,prompt,self.schema,execution,'gpt-6.1-sol','xhigh',forbidden,10,profile=self.profile)
    def test_large_complete_evidence_uses_one_fresh_session_and_one_verdict(self):
        prompt='required evidence before\n'+('synthetic code value += 1\n'*15000)+'required evidence after'
        reply,meta=self.run_native(prompt)
        self.assertEqual(reply,READY);self.assertTrue(meta['fresh_thread'])
        server=FakeServer.instances[-1]
        evidence=[t.split('\n',1)[1] for t in server.texts[:-1]]
        self.assertEqual(''.join(evidence),prompt)
        self.assertGreater(len(evidence),1)
        self.assertTrue(server.texts[-1].startswith('FINAL REVIEW'))
    def test_known_author_session_unexpected_tool_and_changed_context_refused(self):
        with patch.object(FakeServer,'reused',True):
            with self.assertRaisesRegex(ValueError,'independence'):self.run_native('evidence',['author-session'])
        with patch.object(FakeServer,'tool',True):
            with self.assertRaisesRegex(ValueError,'tool'):self.run_native('evidence')
        with patch.object(FakeServer,'bad_context',True):
            with self.assertRaisesRegex(ValueError,'context changed'):self.run_native('evidence')
    def test_profile_source_change_requires_requalification(self):
        profile={'state':'qualified','source_binding':native.source_binding(),'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},
                 'context_window':475000,'ceiling':600000,'native_cli':'amc/0.167.2'}
        state.atomic_json(native.profile_path(self.root,'gpt-6.1-sol','xhigh'),profile)
        self.assertEqual(native.profile_for(self.root,'gpt-6.1-sol','xhigh'),profile)
        with patch.object(native,'source_binding',return_value={'changed':'source'}):
            self.assertIsNone(native.profile_for(self.root,'gpt-6.1-sol','xhigh'))

    def test_account_read_failure_obeys_unknown_policy_and_preserves_known_stop(self):
        with patch.object(FakeServer,'usage_error',True):
            reply,_=self.run_native('evidence',gate='unknown codex_10080')
            self.assertEqual(reply,READY)
            with self.assertRaisesRegex(ValueError,'usage gate'):
                self.run_native('evidence',gate='stop: recorded quota')
        manifests=[json.loads(p.read_text()) for p in (self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json')]
        self.assertTrue(all(m['usage_reads'][0]['verified'] is False for m in manifests))


def routed_fixture(root,subject='spec',revisions=None):
    def gate(root,provider,*args):return 'stop: claude_weekly quota' if provider=='claude' else 'ok'
    directory=root.parent/'synthetic-native-cwd';directory.mkdir(exist_ok=True)
    profile={'native_cli':'amc/0.167.2','state':'qualified','source_binding':native.source_binding(),
             'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},'context_window':475000,'ceiling':600000}
    bundle,_,inputs=review.evidence(root,['README.md'])
    with patch.object(review,'evidence',return_value=(bundle,revisions,inputs)),patch.object(usage,'budget',side_effect=gate),patch.object(native,'budget',return_value='ok'),\
         patch.object(native,'AppServer',FakeServer),patch.object(native,'profile_for',return_value=profile),\
         patch.object(review,'reviewer_cwd',return_value=(directory,{'TMPDIR':str(directory)})):
        reply,meta,_=review.review_selected(root,'Review source',['README.md'],subject=subject)
        return reply,meta,'Review source'


class RoutedReview(Repo):
    def setUp(self):
        super().setUp();manage.initialize(self.root)
        self.start_fixture()
    def fallback(self,subject='spec'):
        return routed_fixture(self.root,subject)
    def save_lap(self,reply,meta,prompt,lap):
        scratch=Execution(self.root,'scratch','lap',public=False).path
        state.atomic_json(scratch/'reply.json',reply);state.atomic_json(scratch/'meta.json',meta)
        (scratch/'prompt.md').write_text(prompt)
        out=self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-{lap}.md'
        args=SimpleNamespace(reply=str(scratch/'reply.json'),meta=str(scratch/'meta.json'),prompt=str(scratch/'prompt.md'),
            out=str(out),summary='Synthetic review',lap=lap,phase=None,previous=str(out.with_name(f'lap-{lap-1}.md')) if lap>1 else None,
            reviewer=None,reviewer_session=None,codex_session=None,reviewed=None)
        self.assertEqual(review.record_lap(args,check),[])
        return out
    def test_fallback_and_mixed_vendor_ledger_cannot_reset_or_repeat_unrecorded_lap(self):
        old={'provider':'claude','model':'claude-opus-5-5','effort':'xhigh','session_id':'old-claude',
             'bundle_hash':'legacy','inputs':[{'path':'README.md','source':'project','hash':'legacy'}]}
        prior=self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md'
        prior.parent.mkdir(parents=True)
        prior.write_text(historical_bundle_lap(old,'Prior canonical Claude review','Legacy import'))
        state.atomic_json(prior.with_suffix('.meta.json'),old)
        self.commit()  # Existing canonical Claude pair, not a newly manufactured native result.
        reply,meta,prompt=self.fallback()
        self.assertEqual(meta['provider'],'codex');self.assertEqual(meta['review_scope']['lap'],2)
        with self.assertRaisesRegex(ValueError,'awaits recording'):review.subject_scope(self.root,'spec')
        out=self.save_lap(reply,meta,prompt,2)
        with self.assertRaisesRegex(check.CheckError, 'highest committed lap is 1'):
            review.subject_scope(self.root, 'spec')
        self.commit()
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],3)
        with self.assertRaisesRegex(check.CheckError,'not the next lap'):review.subject_scope(self.root,'spec',1)
        original=out.read_text()
        out.write_text(original+'\n## Outcome\n\nFollow-up complete.\n')
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],3)
        out.write_text(original.replace('Synthetic review','Changed review'))
        with self.assertRaises(check.CheckError):review.subject_scope(self.root,'spec')
    def test_forged_provider_model_or_known_author_metadata_refused(self):
        _,meta,_=self.fallback()
        for key,value in [('provider','claude'),('model','unrequested'),('forbidden_sessions',[meta['session_id']])]:
            forged=copy.deepcopy(meta);forged[key]=value
            with self.assertRaises(check.CheckError):review.validate_bundle_meta(forged,check)

    def test_record_rejects_changed_prompt_or_reply_for_both_routes(self):
        from test_evidence import FAKE
        fake=self.root/'fake-claude';fake.write_text(FAKE);fake.chmod(0o700)
        def fake_cwd(run):
            directory=run.path/'empty';directory.mkdir();return directory,os.environ.copy()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',fake_cwd):
            reply,meta,_=review.review_selected(self.root,'Review',['README.md'],executable=str(fake),subject='spec')
            preferred=(reply,meta,'Review')
        fallback=self.fallback(subject='alternative')
        for reply,meta,prompt in (preferred,fallback):
            forged = dict(meta, provider='claude' if meta['provider'] == 'codex' else 'codex')
            with self.assertRaisesRegex(check.CheckError, 'selection receipt'):
                review.validate_bundle_meta(forged, check)
            with self.assertRaisesRegex(check.CheckError,'Submitted prompt/reply'):
                self.save_lap(reply,meta,prompt+'Unreviewed instructions',1)
            changed={**reply,'verdict':'not ready'}
            with self.assertRaisesRegex(check.CheckError,'Submitted prompt/reply'):
                self.save_lap(changed,meta,prompt,1)
            for keys in [('selection',),tuple(k for k in meta if k not in
                         ('provider','model','effort','session_id','bundle_hash','inputs','revisions'))]:
                forged=copy.deepcopy(meta)
                for key in keys:forged.pop(key,None)
                with self.assertRaises(check.CheckError):self.save_lap(changed,forged,prompt,1)

    def test_scope_accepts_a_symlinked_project_root_and_refuses_another_subject(self):
        scope = {'review_scope': {'subject': 'spec', 'lap': 1, 'limit': 5, 'deliverable': 'd0001'}}
        with tempfile.TemporaryDirectory() as directory:
            checkout = Path(directory) / 'checkout'
            checkout.symlink_to(self.root, target_is_directory=True)
            ledger = checkout / f'{FIXTURE_BASE}/supporting/reviews'
            lap = ledger / 'spec/lap-1.md'
            root, context = check.review_location(lap)
            self.assertEqual(root, self.root.resolve())
            records.validate_review_scope(scope, lap, 1)
            # A location provider can preserve a checkout alias in the returned root.
            with patch.object(check, 'review_location', return_value=(checkout, context)):
                records.validate_review_scope(scope, lap, 1)
                with self.assertRaisesRegex(check.CheckError, 'subject ledger'):
                    records.validate_review_scope(scope, ledger / 'other/lap-1.md', 1)

    def test_copied_lap_and_injected_findings_cannot_advance_ledger(self):
        reply,meta,prompt=self.fallback()
        shared_command = check.cmd_review
        def record_identity(args):
            self.assertEqual(set(json.loads(Path(args.meta).read_text())),
                             {'provider', 'session_id', 'model', 'effort'})
            return shared_command(args)
        with patch.object(check, 'cmd_review', side_effect=record_identity) as common_review:
            out = self.save_lap(reply, meta, prompt, 1)
        self.assertEqual(common_review.call_count, 1)
        fields = check.parse_frontmatter(out)
        self.assertEqual(fields['review_subject'], 'spec')
        self.assertEqual(fields['review_lap_limit'], '5')
        self.assertEqual(fields['preferred_reviewer'], 'claude')
        self.assertEqual(fields['review_route'], 'fallback')
        other=out.parent.parent/'plan'/out.name;other.parent.mkdir()
        other.write_bytes(out.read_bytes());other.with_suffix('.meta.json').write_bytes(out.with_suffix('.meta.json').read_bytes())
        with self.assertRaises(check.CheckError):review.subject_scope(self.root,'plan')
        copylap=out.with_name('lap-2.md');copylap.write_bytes(out.read_bytes())
        copylap.with_suffix('.meta.json').write_bytes(out.with_suffix('.meta.json').read_bytes())
        with self.assertRaisesRegex(check.CheckError,'filename'):review.verify_lap(copylap,check)
        original=out.read_text()
        out.write_text(original+'\n## Outcome\n\nChanged.\n\n## Open findings\n\nNone.\n')
        with self.assertRaisesRegex(check.CheckError,'redefines'):records.read_open_findings(out)
        with self.assertRaises(check.CheckError):review.verify_lap(out,check)

    def test_failed_pair_verification_cleans_up_and_the_validated_attempt_can_retry(self):
        reply, meta, prompt = self.fallback()
        out = self.root / f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md'
        with patch.object(review, 'verify_lap', side_effect=check.CheckError('Incomplete lap')):
            with self.assertRaisesRegex(check.CheckError, 'Incomplete lap'):
                self.save_lap(reply, meta, prompt, 1)
        self.assertFalse(out.exists())
        self.assertFalse(out.with_suffix('.meta.json').exists())
        self.assertEqual(self.save_lap(reply, meta, prompt, 1), out)

    def test_new_review_cannot_downgrade_to_legacy_or_drop_its_subject(self):
        reply,meta,prompt=self.fallback()
        for keys in [('selection',),('review_scope',),('selection','review_scope','submission',
                     'policy_config','policy_config_hash','requested_binding','native','context_profile')]:
            changed=copy.deepcopy(meta)
            # A Claude-looking legacy object must not bypass new-record native provenance.
            changed['provider']='claude'
            for key in keys:changed.pop(key,None)
            with self.assertRaises(check.CheckError):self.save_lap({**reply,'verdict':'not ready'},changed,prompt,1)
        with self.assertRaisesRegex(ValueError,'explicit canonical subject'):
            review.review_selected(self.root,'Review',['README.md'])
        out=self.save_lap(reply,meta,prompt,1)
        saved=json.loads(out.with_suffix('.meta.json').read_text());saved.pop('review_scope')
        state.atomic_json(out.with_suffix('.meta.json'),saved)
        with self.assertRaises(check.CheckError):review.verify_lap(out,check)

    def test_owner_extra_lap_is_subject_bound_and_cannot_reset_count(self):
        config=json.loads((self.root/'amc.json').read_text());config['review_laps']=1
        state.atomic_json(self.root/'amc.json',config)
        reply,meta,prompt=self.fallback();out=self.save_lap(reply,meta,prompt,1)
        self.commit()
        with self.assertRaisesRegex(check.CheckError, 'past the limit'):
            review.subject_scope(self.root, 'spec')
        with out.open('a') as record:
            record.write('\n## User decision\n\nQuestion: One more lap?\nAnswer: Yes, one more.\n')
        with self.assertRaisesRegex(check.CheckError, 'past the limit'):
            review.subject_scope(self.root, 'spec')
        self.commit()
        reply, meta, prompt = self.fallback()
        self.assertEqual(meta['review_scope'], {'subject':'spec', 'lap':2, 'limit':1, 'deliverable':'d0001'})
        second = self.save_lap(reply, meta, prompt, 2)
        self.commit()
        self.assertFalse(list(out.parent.glob('extra-lap-*.json')))
        with self.assertRaisesRegex(check.CheckError, 'past the limit'):
            review.subject_scope(self.root, 'spec')
        sidecar = second.with_suffix('.meta.json')
        saved = json.loads(sidecar.read_text())
        before = (second.read_bytes(), sidecar.read_bytes())
        review.verify_lap(second, check)
        self.assertEqual(review.prior_lap(second, check)[0], saved)
        self.assertEqual(before, (second.read_bytes(), sidecar.read_bytes()))

    def test_interrupted_first_qualification_is_scoped_and_blocks_live_child_retry(self):
        parent=Execution(self.root,'review','spec')
        parent.update('prepared',review_scope=review.subject_scope(self.root, 'spec'))
        seen=[]
        def crash(root,prompt,schema,child,*args,**kwargs):
            saved=json.loads((parent.path/'manifest.json').read_text())
            self.assertEqual(saved['qualification_attempt'],child.id)
            self.assertEqual(child.data['parent_attempt'],parent.id)
            self.assertEqual(child.data['review_scope'],saved['review_scope'])
            seen.append(child);raise RuntimeError('Synthetic helper interruption')
        with patch.object(native,'run',side_effect=crash):
            with self.assertRaises(RuntimeError):native.qualify(self.root,'gpt-6.1-sol','xhigh',[],parent=parent)
        parent.update('failed')
        seen[0].update('started',pid=None,native_process_pid=os.getpid())
        with self.assertRaisesRegex(ValueError,'still be running'):review.subject_scope(self.root,'spec')
        seen[0].update('failed',native_process_pid=None)
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],1)

    def test_design_writer_is_a_known_author_exclusion(self):
        session=str(uuid.uuid4())
        usage.register(self.root,session,'codex','design_writer','spec','gpt-6.1-sol','xhigh')
        self.assertIn(session,review.forbidden_review_sessions(self.root))
    def test_negative_preferred_verdict_never_tries_fallback(self):
        reply={'verdict':'not ready','resolved':[],'findings':[]}
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'review',return_value=(reply,{},'')) as preferred,\
             patch.object(native,'run',side_effect=AssertionError('Must not shop verdicts')):
            self.assertEqual(review.review_selected(self.root,'Review',[],subject='spec')[0],reply)
        self.assertEqual(preferred.call_count,1)
    def test_usage_stop_preserves_an_attempt_without_model_call(self):
        with patch.object(usage,'budget',return_value='stop: quota'),patch.object(native,'run',side_effect=AssertionError('Must stop')):
            with self.assertRaises(review.ReviewFailure):review.review_selected(self.root,'Review',[],subject='spec')
        records=list((self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json'))
        self.assertEqual(json.loads(records[0].read_text())['state'],'stopped')
    def test_only_explicit_native_quota_error_is_a_fallback_trigger(self):
        folder=Execution(self.root,'scratch','native-error',public=False).path
        error=SimpleNamespace(attempt_dir=str(folder));path=folder/'review.stdout.jsonl'
        path.write_text(json.dumps({'type':'result','is_error':False,'structured_output':{'problem':'rate_limit_error'}}))
        self.assertFalse(review.native_quota_refusal(error))
        path.write_text(json.dumps({'type':'result','is_error':True,'error':{'type':'rate_limit_error'}}))
        self.assertTrue(review.native_quota_refusal(error))
        path.write_text(json.dumps({'type':'result','is_error':True,'error':{'type':'authentication_error'}}))
        self.assertFalse(review.native_quota_refusal(error))

    def test_failed_attempt_keeps_native_usage_window_without_a_verdict(self):
        import time
        execution=Execution(self.root,'review','preflight')
        events=[{'type':'rate_limit_event','rate_limit_info':{'unifiedWindows':{
            'seven_day':{'utilization':.99,'resetsAt':time.time()+3600}}}},
            {'type':'result','is_error':True,'session_id':'synthetic-quota','modelUsage':{}}]
        (execution.path/'review.stdout.jsonl').write_text('\n'.join(json.dumps(x) for x in events))
        review.observed_attempt(self.root,execution,'preflight',False)
        self.assertTrue(usage.budget(self.root,'claude',1,check.load_settings(self.root)['usage']).startswith('stop:'))
        self.assertFalse(usage.read_ledger(self.root)['sessions']['synthetic-quota']['accepted_review'])


class CodexReviewerChoice(Repo):
    """Approved direct choice, bounded absence evidence and retained policy contracts."""
    save_lap = RoutedReview.save_lap

    def setUp(self):
        super().setUp()
        manage.initialize(self.root)
        self.start_fixture()

    def configure(self, **changes):
        config = state.settings(self.root)
        config.update(changes)
        state.atomic_json(self.root / 'amc-codex.json', config)
        return config

    def test_default_setting_sidecar_validation_and_shared_rejection(self):
        defaults = json.loads((Path(__file__).parents[1] / 'codex-defaults.json').read_text())
        self.assertEqual(defaults.get('codex_reviewer'), 'fallback')
        self.assertEqual(state.settings(self.root).get('codex_reviewer'), 'fallback')
        self.configure(codex_reviewer='always')
        self.assertEqual(state.settings(self.root)['codex_reviewer'], 'always')
        self.configure(codex_reviewer='invalid')
        with self.assertRaises(ValueError): state.settings(self.root)

    def test_shared_setting_and_fallback_policy_remain_separate(self):
        config = check.load_settings(self.root)
        config['codex_reviewer'] = 'always'
        state.atomic_json(self.root / 'amc.json', config)
        with self.assertRaisesRegex(check.CheckError, r'^amc\.json: unknown key `codex_reviewer`'):
            check.load_settings(self.root)
        with self.assertRaises(ValueError): policy.select('claude', 'always', 'ok', 'ok')

    def test_exact_receipts_and_legacy_hash_preservation(self):
        for fallback in ('usage-only', 'never'):
            selected = policy.receipt('codex', fallback, None, 'ok', codex_reviewer='always', cannot_run=None)
            self.assertEqual({k:selected[k] for k in ('provider','route','reason')},
                             {'provider':'codex','route':'configured','reason':'setting: always'})
            self.assertEqual(selected['basis'], {'preferred':'codex','policy':fallback,'preferred_usage':None,
                'fallback_usage':'ok','quota_refusal':False,'codex_reviewer':'always','cannot_run':None})
            policy.validate_receipt(selected, 'codex')
            stopped = policy.receipt('codex', fallback, None, 'stop: codex quota', codex_reviewer='always', cannot_run=None)
            self.assertEqual(stopped['reason'], 'setting: always; stop: codex quota')
            self.assertIsNone(stopped['provider'])
        with self.assertRaises(ValueError):
            policy.receipt('codex', 'usage-only', 'ok', 'ok', codex_reviewer='fallback', cannot_run=None)
        for fallback, admission, reason in (
                ('usage-only','stop: codex quota','Claude cannot run: configured executable absent; stop: codex quota'),
                ('never','ok','fallback disabled; Claude cannot run: configured executable absent'),
                ('never','stop: codex quota','fallback disabled; Claude cannot run: configured executable absent')):
            basis = {'preferred':'claude','policy':fallback,'preferred_usage':'ok',
                     'fallback_usage':admission,'quota_refusal':False,
                     'codex_reviewer':'fallback','cannot_run':'configured-executable-absent'}
            expected = {'provider':None,'route':'stopped','reason':reason,'basis':basis,
                        'policy_hash':hashlib.sha256(json.dumps(basis,sort_keys=True,separators=(',',':')).encode()).hexdigest()}
            selected = policy.receipt(**basis)
            self.assertEqual(selected,expected)
            policy.validate_receipt(selected,None)
        legacy = {'preferred':'claude','policy':'usage-only','preferred_usage':'ok','fallback_usage':'ok','quota_refusal':False}
        old = {'provider':'claude','route':'preferred','reason':'ok','basis':legacy,'policy_hash':policy.policy_hash(legacy)}
        policy.validate_receipt(old, 'claude')
        self.assertEqual(policy.receipt(**legacy), old)
        new = policy.receipt(**legacy, codex_reviewer='fallback', cannot_run=None)
        for field in ('provider','route','reason','policy_hash'):
            bad=copy.deepcopy(new);bad[field]='tampered'
            with self.assertRaises(ValueError): policy.validate_receipt(bad, 'claude')
        invalid = [dict(codex_reviewer='always'), dict(cannot_run=None),
                   dict(codex_reviewer='other',cannot_run=None),
                   dict(codex_reviewer='fallback',cannot_run='error text')]
        for extra in invalid:
            with self.subTest(extra=extra), self.assertRaises(ValueError): policy.receipt(**legacy, **extra)
        for choice, usage, refusal, absent in (
                ('fallback', None, False, None),
                ('always', None, True, None),
                ('always', 'ok', False, None),
                ('always', None, False, 'configured-executable-absent'),
                ('fallback', 'stop: quota', False, 'configured-executable-absent'),
                ('fallback', 'ok', True, 'configured-executable-absent')):
            provider = 'codex' if choice == 'always' else 'claude'
            with self.subTest(choice=choice, usage=usage, refusal=refusal, absent=absent), self.assertRaises(ValueError):
                policy.receipt(provider, 'usage-only', usage, 'ok', refusal, codex_reviewer=choice, cannot_run=absent)

    def codex_lap(self, fallback='usage-only', gate='ok', reply=READY, subject='spec'):
        self.configure(codex_reviewer='always', review_fallback=fallback)
        def budget(root, provider, *args):
            if provider == 'claude': raise AssertionError('Claude admission read under always')
            return gate
        directory=self.root / 'docs/supporting/temp/native-cwd';directory.mkdir(exist_ok=True)
        profile={'native_cli':'amc/0.167.2','state':'qualified','source_binding':native.source_binding(),
                 'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},'context_window':475000,'ceiling':600000}
        import amc_review_session as sessions
        with ExitStack() as stack:
            for mocker in (patch.object(usage,'budget',side_effect=budget),
                    patch.object(review,'executable_availability',side_effect=AssertionError('Claude executable probe')),
                    patch.object(sessions,'qualification',side_effect=AssertionError('Claude continuity probe')),
                    patch.object(review,'review',side_effect=AssertionError('Claude transport')),
                    patch.object(native,'budget',return_value=gate),patch.object(native,'AppServer',FakeServer),
                    patch.object(FakeServer,'final',reply),patch.object(native,'profile_for',return_value=profile),
                    patch.object(review,'reviewer_cwd',return_value=(directory,dict(os.environ,TMPDIR=str(directory))))):
                stack.enter_context(mocker)
            if gate.startswith('stop:'):
                stack.enter_context(patch.object(native,'run',side_effect=AssertionError('Stopped model call')))
            return review.review_selected(self.root,'Review',['README.md'],model='explicit-claude-only',effort='low',subject=subject)

    def test_always_actual_binding_receipt_and_canonical_lap_both_policies(self):
        for fallback in ('usage-only','never'):
            with self.subTest(fallback=fallback):
                with redirect_stderr(io.StringIO()) as messages:
                    reply,meta,_=self.codex_lap(fallback,subject=fallback)
                self.assertIn('AMC review: independent Codex reviewer; setting: always', messages.getvalue().splitlines())
                self.assertEqual(meta['provider'],'codex')
                self.assertEqual(meta['selection']['route'],'configured')
                self.assertEqual(meta['selection']['reason'],'setting: always')
                self.assertEqual(meta['policy_config']['codex_reviewer'],'always')
                self.assertEqual(meta['requested_binding'], {'model':'gpt-6.1-sol', 'effort':'xhigh'})
                self.assertEqual(meta['selection']['basis']['preferred'], 'codex')
                policy.validate_receipt(meta['selection'],'codex')
                records.validate_metadata(meta)
                for remove_from in ('selection','policy_config'):
                    bad=copy.deepcopy(meta)
                    target=bad['selection']['basis'] if remove_from=='selection' else bad['policy_config']
                    target.pop('codex_reviewer')
                    if remove_from=='selection':
                        target.pop('cannot_run');bad['selection']['policy_hash']=policy.policy_hash(target)
                    else: bad['policy_config_hash']=policy.policy_hash(target)
                    with self.assertRaises(check.CheckError): records.validate_metadata(bad)
        # Record one actual result through the canonical command and verify it.
        reply,meta,_=self.codex_lap(subject='spec')
        out=self.save_lap(reply,meta,'Review',1)
        self.commit()
        review.verify_lap(out,check)
        self.assertEqual(check.parse_frontmatter(out)['preferred_reviewer'], 'codex')

    def test_configured_lap_rejects_claude_preference(self):
        reply, meta, _ = self.codex_lap()
        out = self.save_lap(reply, meta, 'Review', 1)
        sidecar = out.with_suffix('.meta.json')
        saved = json.loads(sidecar.read_text())
        selection = saved['selection']
        selection['basis']['preferred'] = 'claude'
        basis = json.dumps(selection['basis'], sort_keys=True, separators=(',', ':')).encode()
        selection['policy_hash'] = hashlib.sha256(basis).hexdigest()

        # Keep the Markdown and its digest consistent with the wrong preference.
        data = out.read_bytes().replace(b'preferred_reviewer: codex\n', b'preferred_reviewer: claude\n')
        out.write_bytes(data)
        self.assertEqual(check.parse_frontmatter(out)['preferred_reviewer'], 'claude')
        saved['record_bytes'] = len(data)
        saved['record_sha256'] = hashlib.sha256(data).hexdigest()
        state.atomic_json(sidecar, saved)
        with self.assertRaisesRegex(check.CheckError, 'invalid review selection receipt'):
            review.verify_lap(out, check)

    def test_stopped_always_receipt_rejects_claude_preference(self):
        for fallback in ('usage-only', 'never'):
            with self.subTest(fallback=fallback), self.assertRaisesRegex(ValueError, 'Codex preference'):
                policy.receipt('claude', fallback, None, 'stop: codex quota',
                               codex_reviewer='always', cannot_run=None)

    def test_measured_claude_stop_and_available_codex_under_both_policies(self):
        with redirect_stderr(io.StringIO()) as messages:
            _, meta, _ = routed_fixture(self.root)
        self.assertEqual((meta['provider'], meta['selection']['route']), ('codex', 'fallback'))
        self.assertIn('AMC review: independent Codex fallback; stop: claude_weekly quota',
                      messages.getvalue().splitlines())
        self.configure(review_fallback='never')
        with self.assertRaisesRegex(review.ReviewFailure, 'fallback disabled; stop: claude_weekly quota'):
            routed_fixture(self.root, subject='another')

    def test_executable_probe_has_no_lookup_context_overrides(self):
        params = inspect.signature(review.executable_availability).parameters
        self.assertTrue({'path', 'cwd'}.isdisjoint(params))

    def test_always_codex_stop_retains_attempt_without_call_even_with_never(self):
        for fallback in ('usage-only','never'):
            with self.subTest(fallback=fallback), self.assertRaises(review.ReviewFailure):
                self.codex_lap(fallback,gate='stop: codex quota',subject=fallback)
        manifests=[json.loads(p.read_text()) for p in (self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json')]
        self.assertEqual(len(manifests),2)
        self.assertTrue(all(m['state']=='stopped' and m['selection']['reason']=='setting: always; stop: codex quota' for m in manifests))

    def test_unrecorded_always_codex_result_blocks_both_choices_before_selection(self):
        _, meta, _ = self.codex_lap(subject='pending-codex')
        attempt = Path(meta['attempt_dir'])
        retained = {name: (attempt/name).read_bytes() for name in ('manifest.json','reply.json','reply.meta.json')}
        self.assertEqual(json.loads(retained['manifest.json'])['state'], 'validated')
        self.assertEqual(meta['review_scope']['lap'], 1)
        for choice in ('always','fallback'):
            self.configure(codex_reviewer=choice)
            with self.subTest(choice=choice), \
                    patch.object(review,'select_reviewer',side_effect=AssertionError('Pending admission precedes selection')), \
                    patch.object(native,'run',side_effect=AssertionError('No replacement Codex call')), \
                    patch.object(review,'review',side_effect=AssertionError('No replacement Claude call')):
                with self.assertRaisesRegex(ValueError,'completed review awaits recording'):
                    review.review_selected(self.root,'Retry',['README.md'],subject='pending-codex',lap=1)
            self.assertEqual({name:(attempt/name).read_bytes() for name in retained},retained)

    def test_always_snapshots_only_measured_codex_windows_and_default_keeps_shared_snapshot(self):
        now = time.time()
        usage.windows(self.root,'claude',[(300,91,now+1800),(10080,92,now+86400)],now=now)
        usage.windows(self.root,'codex',[(300,12,now+1800),(10080,23,now+86400)],now=now)
        snapshot = usage.read_ledger(self.root)
        windows = snapshot['windows']
        class CodexWindowsOnly(dict):
            def __getitem__(self,key):
                if key.startswith('claude_'): raise AssertionError('Claude window value read under always')
                return super().__getitem__(key)
        with patch.object(usage,'read_ledger',return_value={**snapshot,'windows':CodexWindowsOnly(windows)}):
            _, meta, _ = self.codex_lap()
        expected = {key:windows[key] for key in ('codex_300','codex_10080')}
        self.assertEqual(meta['usage_snapshot']['windows'],expected)
        raw = json.loads((Path(meta['attempt_dir'])/'manifest.json').read_text())
        self.assertEqual(raw['usage_snapshot']['windows'],expected)
        out = self.save_lap(READY,meta,'Review',1)
        public_meta = json.loads(out.with_suffix('.meta.json').read_text())
        self.assertEqual(public_meta['usage_snapshot']['windows'],expected)
        self.assertNotIn('claude_',json.dumps(public_meta['usage_snapshot']))
        self.configure(codex_reviewer='fallback')
        _, default_meta, _ = routed_fixture(self.root,subject='default-windows')
        self.assertEqual(default_meta['usage_snapshot']['windows'],windows)

    def test_always_two_fresh_sessions_continued_laps_and_carried_findings(self):
        finding={'verdict':'not ready','resolved':[],'findings':[{'severity':'BLOCKING','file':'README.md','line':1,'problem':'retain me','fix':'correct'}]}
        first,meta,_=self.codex_lap(reply=finding)
        out=self.save_lap(first,meta,'Review',1);self.commit()
        second,later,_=self.codex_lap()
        self.assertNotEqual(meta['session_id'],later['session_id'])
        self.assertEqual(later['review_scope']['lap'],2)
        out=self.save_lap(second,later,'Review',2);self.commit()
        self.assertIn('retain me',out.read_text())
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],3)

    @staticmethod
    def missing_version(*args, **kwargs):
        try: raise FileNotFoundError(errno.ENOENT,'synthetic missing executable')
        except OSError as cause: raise ValueError('version unavailable') from cause

    def test_executable_absence_requires_version_enoent_and_strict_filesystem_proof(self):
        import amc_review_budget as budgets
        path=self.root/'bin';path.mkdir()
        missing=path/'claude'
        with patch.object(budgets,'cli_version',side_effect=self.missing_version), patch.dict(os.environ, PATH=str(path)):
            self.assertEqual(review.executable_availability(str(missing)),'absent')
            self.assertEqual(review.executable_availability('claude'),'absent')
            missing.write_text('not executable')
            self.assertEqual(review.executable_availability(str(missing)),'indeterminate')
            missing.unlink();missing.symlink_to(path/'missing-target')
            self.assertEqual(review.executable_availability(str(missing)),'indeterminate')
            missing.unlink()
            with patch.dict(os.environ, PATH=':relative'):
                self.assertEqual(review.executable_availability('claude'), 'indeterminate')
        with patch.object(budgets,'cli_version',return_value='synthetic'):
            self.assertEqual(review.executable_availability(str(missing)),'present')
        with patch.object(budgets,'cli_version',side_effect=ValueError('ordinary failure')):
            self.assertEqual(review.executable_availability(str(missing)),'indeterminate')

    def test_missing_absolute_and_unresolved_path_entries_retain_claude(self):
        import amc_review_budget as budgets
        missing = self.root / 'missing-bin'
        common = review.load_settings(self.root)
        for fallback in ('usage-only', 'never'):
            config = self.configure(review_fallback=fallback)
            for unresolved in ('relative', ''):
                lookup = os.pathsep.join((str(missing), unresolved))
                details = {}
                with self.subTest(fallback=fallback, unresolved=unresolved), \
                        patch.dict(os.environ, PATH=lookup), \
                        patch.object(usage, 'budget', return_value='ok'), \
                        patch.object(budgets, 'cli_version', side_effect=self.missing_version) as version:
                    selected = review.select_reviewer(self.root, config, common, evidence=details)
                    self.assertEqual(details['availability'], 'indeterminate')
                    self.assertEqual((selected['route'], selected['provider']), ('preferred', 'claude'))
                    self.assertIsNone(selected['basis']['cannot_run'])
                    version.assert_not_called()

    def test_usable_later_path_entry_wins_over_ambiguous_candidates(self):
        first=self.root/'first';first.mkdir()
        good=self.root/'good';good.mkdir();cli=good/'claude';cli.write_text('#!/bin/sh\n');cli.chmod(0o700)
        candidate=first/'claude';candidate.write_text('non executable')
        for prefix in (str(first),str(self.root/'missing'),'', 'relative'):
            with self.subTest(prefix=prefix), patch.dict(os.environ, PATH=prefix+os.pathsep+str(good)):
                self.assertEqual(review.executable_availability('claude'), 'present')
        candidate.unlink();candidate.symlink_to(first/'gone')
        with patch.dict(os.environ, PATH=str(first)+os.pathsep+str(good)):
            self.assertEqual(review.executable_availability('claude'), 'present')

    def test_absence_routes_before_claude_profile_and_never_stops(self):
        import amc_review_budget as budgets
        directory=self.root/'empty-dispatch-path';directory.mkdir()
        (directory/'git').symlink_to(shutil.which('git'))
        for executable in ('claude',str(directory/'claude')):
            for fallback in ('usage-only','never'):
                self.configure(review_fallback=fallback)
                with self.subTest(executable=executable,fallback=fallback), \
                        patch.dict(os.environ,{'PATH':str(directory)}), \
                        patch.object(usage,'budget',return_value='ok'), \
                        patch.object(budgets,'cli_version',side_effect=native_cli_version) as version, \
                        patch.object(review,'review',side_effect=AssertionError('No Claude profile/transport')), \
                        patch.object(native,'run',side_effect=AssertionError('No real native launch')):
                    with self.assertRaises(review.ReviewFailure) as caught:
                        review.review_selected(self.root,'Review',[],subject='absence-'+fallback,executable=executable)
                manifest=json.loads((Path(caught.exception.attempt_dir)/'manifest.json').read_text())
                selected=manifest['selection']
                basis={'preferred':'claude','policy':fallback,'preferred_usage':'ok','fallback_usage':'ok',
                       'quota_refusal':False,'codex_reviewer':'fallback','cannot_run':'configured-executable-absent'}
                self.assertEqual(selected,{'provider':None if fallback=='never' else 'codex',
                    'route':'stopped' if fallback=='never' else 'fallback',
                    'reason':('fallback disabled; ' if fallback=='never' else '')+'Claude cannot run: configured executable absent',
                    'basis':basis,'policy_hash':hashlib.sha256(json.dumps(basis,sort_keys=True,separators=(',',':')).encode()).hexdigest()})
                version.assert_any_call('claude',executable)
                self.assertEqual(manifest['selection_evidence']['availability'],'absent')
                self.assertEqual(manifest['selection_evidence']['errno'],errno.ENOENT)
                self.assertFalse((directory/'claude').exists())

    def test_measured_stop_wins_and_skips_executable_probe(self):
        with patch.object(usage,'budget',return_value='stop: measured quota'), \
                patch.object(review,'executable_availability',side_effect=AssertionError('must skip probe')), \
                patch.object(native,'run',side_effect=AssertionError('must stop')):
            with self.assertRaises(review.ReviewFailure) as caught: review.review_selected(self.root,'Review',[],subject='spec')
        selected=json.loads((Path(caught.exception.attempt_dir)/'manifest.json').read_text())['selection']
        self.assertEqual(selected['basis']['cannot_run'],None)
        self.assertEqual(selected['reason'],'stop: measured quota; stop: measured quota')

    def test_indeterminate_and_present_preserve_negative_verdict_and_failures(self):
        for availability in ('present','indeterminate'):
            for failure in ('authentication error','host approval denied','nonzero exit','timeout','malformed reply','bad metadata','packet overflow','unqualified profile'):
                attempt=Execution(self.root,'review','failure-case')
                attempt.update('failed',diagnostic='Synthetic blocked transport')
                error=review.ReviewFailure(failure,attempt)
                with self.subTest(availability=availability,failure=failure), \
                        patch.object(usage,'budget',return_value='ok'), \
                        patch.object(review,'executable_availability',return_value=availability), \
                        patch.object(review,'review',side_effect=error), \
                        patch.object(native,'run',side_effect=AssertionError('must not transfer')):
                    with self.assertRaisesRegex(ValueError,failure): review.review_selected(self.root,'Review',[],subject='spec')
            negative={'verdict':'not ready','resolved':[],'findings':[{'severity':'BLOCKING','file':'x','line':1,'problem':'Claude cannot run: quota_exceeded','fix':'correct'}]}
            with patch.object(usage,'budget',return_value='ok'),patch.object(review,'executable_availability',return_value=availability), \
                    patch.object(review,'review',return_value=(negative,{},'')),patch.object(native,'run',side_effect=AssertionError('no verdict shopping')):
                self.assertEqual(review.review_selected(self.root,'Review',[],subject='spec')[0],negative)

    def test_actual_missing_executable_selection_and_dispatch(self):
        import amc_review_budget as budgets
        directory=self.root/'empty-path';directory.mkdir()
        config=state.settings(self.root);common=check.load_settings(self.root)
        # Absolute and bare executable selection use the same real absence predicate.
        with patch.dict(os.environ,{'PATH':str(directory)}),patch.object(usage,'budget',return_value='ok'), \
                patch.object(budgets,'cli_version',side_effect=self.missing_version):
            for executable in ('claude',str(directory/'claude')):
                selected=review.select_reviewer(self.root,config,common,executable)
                self.assertEqual(selected['provider'],'codex')
                self.assertEqual(selected['basis']['preferred_usage'],'ok')
                self.assertEqual(selected['reason'],'Claude cannot run: configured executable absent')
        # Dispatch with an absolute missing CLI must transfer before Claude preparation.
        with patch.object(usage,'budget',return_value='ok'),patch.object(budgets,'cli_version',side_effect=self.missing_version), \
                patch.object(review,'review',side_effect=AssertionError('No Claude packet/profile admission')), \
                patch.object(native,'run',side_effect=AssertionError('Codex profile is deliberately unqualified')):
            with self.assertRaises(review.ReviewFailure) as caught:
                review.review_selected(self.root,'Review',[],subject='absent',executable=str(directory/'claude'))
        manifest=json.loads((Path(caught.exception.attempt_dir)/'manifest.json').read_text())
        self.assertEqual(manifest['selection']['provider'],'codex')
        self.assertEqual(manifest['selection_evidence']['availability'],'absent')
        self.assertEqual(manifest['selection_evidence']['errno'],errno.ENOENT)

    def test_real_absence_budget_preflight_commits_only_fixed_public_record(self):
        import amc_preflight as preflight
        import amc_review_budget as budgets
        directory=self.root/'private-path-sentinel';directory.mkdir()
        # Git alone permits the real public-record commit; the reviewer executable is absent.
        (directory/'git').symlink_to(shutil.which('git'))
        for fallback in ('usage-only','never'):
            self.configure(review_fallback=fallback)
            with self.subTest(fallback=fallback),patch.dict(os.environ,{'PATH':str(directory)}), \
                    patch.object(usage,'budget',return_value='ok'), \
                    patch.object(budgets,'cli_version',side_effect=native_cli_version) as version, \
                    patch.object(budgets,'qualify',return_value={'receipt':'safe-fixture','receipt_sha256':'safe-fixture-hash'}) as qualify, \
                    patch.object(native,'run',side_effect=AssertionError('No review launch')):
                result=preflight.review_budget_preflight(self.root)
            self.assertEqual(result['state'],'stopped' if fallback=='never' else 'qualified')
            selected=result['selection']
            basis={'preferred':'claude','policy':fallback,'preferred_usage':'ok','fallback_usage':'ok',
                   'quota_refusal':False,'codex_reviewer':'fallback','cannot_run':'configured-executable-absent'}
            self.assertEqual(selected,{'provider':None if fallback=='never' else 'codex',
                'route':'stopped' if fallback=='never' else 'fallback',
                'reason':('fallback disabled; ' if fallback=='never' else '')+'Claude cannot run: configured executable absent',
                'basis':basis,'policy_hash':hashlib.sha256(json.dumps(basis,sort_keys=True,separators=(',',':')).encode()).hexdigest()})
            version.assert_called_once_with('claude','claude')
            if fallback=='never': qualify.assert_not_called()
            else: qualify.assert_called_once_with(self.root,'codex',{'model':'gpt-6.1-sol','effort':'xhigh'})
            matches=[p for p in (self.root/'docs/supporting/temp/amc').glob('review-probe-*/manifest.json')
                     if json.loads(p.read_text()).get('selection')==selected]
            self.assertEqual(len(matches),1)
            raw=matches[0];manifest=json.loads(raw.read_text())
            probe=manifest['selection_evidence']
            self.assertNotIn('invocation_cwd', probe)
            self.assertEqual(probe['availability'],'absent')
            self.assertEqual(probe['path'],str(directory))
            self.assertEqual(probe['candidates'],[str(directory/'claude')])
            self.assertEqual(probe['errno'],errno.ENOENT)
            self.assertEqual(self.git('check-ignore',str(raw.relative_to(self.root))),str(raw.relative_to(self.root)))
            public=f'docs/supporting/executions/{manifest["id"]}.md'
            content=self.git('show','HEAD:'+public) if fallback=='usage-only' else (self.root/public).read_text()
            for private in (str(directory),str(directory/'claude'),'private-path-sentinel','selection_evidence','PATH='):
                self.assertNotIn(private,content)
            self.assertIn(str(raw.relative_to(self.root)),content)
            self.assertNotIn(str(raw.relative_to(self.root)),self.git('ls-files'))

    def test_absence_details_stay_private_when_lap_metadata_is_published(self):
        import amc_review_budget as budgets
        self.configure(codex_reviewer='fallback')
        directory=self.root/'lap-private-path-sentinel';directory.mkdir()
        (directory/'git').symlink_to(shutil.which('git'))
        cwd=self.root/'docs/supporting/temp/empty-native-cwd';cwd.mkdir()
        profile={'native_cli':'amc/0.167.2','state':'qualified','source_binding':native.source_binding(),
                 'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},'context_window':475000,'ceiling':600000}
        def version(provider,executable=None):
            if provider=='claude': return native_cli_version(provider,executable)
            return 'synthetic-test-cli'
        with patch.dict(os.environ,{'PATH':str(directory)}),patch.object(usage,'budget',return_value='ok'), \
                patch.object(budgets,'cli_version',side_effect=version), \
                patch.object(review,'review',side_effect=AssertionError('No Claude review')), \
                patch.object(native,'budget',return_value='ok'),patch.object(native,'AppServer',FakeServer), \
                patch.object(native,'profile_for',return_value=profile), \
                patch.object(review,'reviewer_cwd',return_value=(cwd,dict(os.environ,TMPDIR=str(cwd)))):
            reply,meta,_=review.review_selected(self.root,'Review',['README.md'],subject='spec')
        raw=json.loads((Path(meta['attempt_dir'])/'manifest.json').read_text())
        self.assertEqual(raw['selection_evidence']['path'],str(directory))
        out=self.save_lap(reply,meta,'Review',1)
        self.commit()
        published=json.loads(self.git('show','HEAD:'+str(out.with_suffix('.meta.json').relative_to(self.root))))
        self.assertEqual(published['selection']['basis']['cannot_run'],'configured-executable-absent')
        self.assertNotIn('selection_evidence',published)
        self.assertNotIn('lap-private-path-sentinel',json.dumps(published))
        review.verify_lap(out,check)

    def test_budget_preflight_always_qualifies_codex_binding_and_honors_stop(self):
        import amc_preflight as preflight
        import amc_review_budget as budgets
        self.configure(codex_reviewer='always')
        def budget(root,provider,*args):
            if provider=='claude':raise AssertionError('Claude admission')
            return 'ok'
        with patch.object(usage,'budget',side_effect=budget), \
                patch.object(review,'executable_availability',side_effect=AssertionError('Claude probe')), \
                patch.object(budgets,'qualify',return_value={'receipt':'synthetic','receipt_sha256':'hash'}) as qualify:
            result=preflight.review_budget_preflight(self.root)
            self.assertEqual(result['state'],'qualified')
            self.assertEqual(result['selection']['provider'],'codex')
            qualify.assert_called_once_with(self.root, 'codex', {'model':'gpt-6.1-sol', 'effort':'xhigh'})
        with patch.object(usage,'budget',return_value='stop: quota'),patch.object(budgets,'qualify',side_effect=AssertionError('Stopped qualification')):
            self.assertEqual(preflight.review_budget_preflight(self.root)['state'],'stopped')

    def test_production_selector_never_resolves_against_controller_cwd(self):
        import amc_review_budget as budgets
        path=self.root/'bin';path.mkdir()
        cli=path/'claude';cli.write_text('project executable');cli.chmod(0o700)
        for executable,lookup in (('./claude',str(path)),('claude',':relative')):
            with self.subTest(executable=executable,lookup=lookup), \
                    patch.dict(os.environ,{'PATH':lookup}),patch.object(usage,'budget',return_value='ok'), \
                    patch.object(budgets,'cli_version',side_effect=AssertionError('Unknown invocation cwd; no version probe')):
                selected=review.select_reviewer(self.root,executable=executable)
                self.assertEqual(selected['provider'],'claude')
                self.assertIsNone(selected['basis']['cannot_run'])
        with patch.dict(os.environ,{'PATH':':'+str(path)}),patch.object(usage,'budget',return_value='ok'), \
                patch.object(budgets,'cli_version',side_effect=AssertionError('Absolute executable already present')):
            self.assertEqual(review.select_reviewer(self.root)['provider'],'claude')

    def test_denied_candidate_or_parent_remains_indeterminate_but_later_executable_wins(self):
        import amc_review_budget as budgets
        path=self.root/'denied';path.mkdir()
        good=self.root/'good';good.mkdir();cli=good/'claude';cli.write_text('executable');cli.chmod(0o700)
        original=Path.stat
        def denied(candidate,*args,**kwargs):
            if candidate==path or candidate==path/'claude':raise PermissionError(errno.EACCES,'denied')
            return original(candidate,*args,**kwargs)
        with patch.dict(os.environ, PATH=str(path)), patch.object(Path,'stat',denied), \
                patch.object(budgets,'cli_version',side_effect=self.missing_version):
            self.assertEqual(review.executable_availability('claude'),'indeterminate')
            with patch.dict(os.environ, PATH=str(path)+os.pathsep+str(good)):
                self.assertEqual(review.executable_availability('claude'), 'present')
        with patch.object(review.os,'access',return_value=False),patch.object(budgets,'cli_version',side_effect=self.missing_version):
            self.assertEqual(review.executable_availability(str(path/'claude')),'indeterminate')

    def test_budget_preflight_delegates_receipt_checks_to_locked_qualification(self):
        import amc_preflight as preflight
        import amc_review_budget as budgets
        self.configure(codex_reviewer='always')
        saved = {'receipt':'saved', 'receipt_sha256':'saved-hash'}
        with patch.object(usage, 'budget', return_value='ok'), \
                patch.object(budgets, 'qualified', side_effect=AssertionError('unlocked receipt lookup')), \
                patch.object(budgets, 'qualify', return_value=saved) as qualify:
            result = preflight.review_budget_preflight(self.root)
        self.assertEqual(result['state'], 'qualified')
        self.assertEqual(result['receipt'], 'saved')
        qualify.assert_called_once_with(self.root, 'codex', {'model':'gpt-6.1-sol','effort':'xhigh'})

    def test_ordinary_preflight_records_actual_selected_binding_and_configured_reviewer(self):
        import amc_preflight as preflight
        self.configure(codex_reviewer='always')
        directory=self.root/'docs/supporting/temp/preflight-cwd';directory.mkdir()
        profile={'native_cli':'amc/0.167.2','state':'qualified','source_binding':native.source_binding(),
                 'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},'context_window':475000,'ceiling':600000}
        def gate(root,provider,*args):
            if provider=='claude':raise AssertionError('Claude budget')
            return 'ok'
        with patch.object(usage,'budget',side_effect=gate),patch.object(native,'budget',return_value='ok'), \
                patch.object(native,'AppServer',FakeServer),patch.object(native,'profile_for',return_value=profile), \
                patch.object(review,'reviewer_cwd',return_value=(directory,dict(os.environ,TMPDIR=str(directory)))), \
                patch.object(preflight,'confirmed_thread',return_value={'session_id':None}), \
                patch.object(preflight,'review',wraps=preflight.review) as probe, \
                patch.object(preflight,'refresh_limits',return_value={'state':'unverified'}), \
                patch.object(review,'executable_availability',side_effect=AssertionError('Claude lookup')):
            result=preflight.preflight(self.root,'synthetic','normal approval')
        self.assertEqual(probe.call_args.args[3:5], ('claude-opus-5-5', 'xhigh'))
        self.assertEqual(result['state'],'passed')
        self.assertEqual(result['reviewer'], {'model':'claude-opus-5-5', 'effort':'xhigh'})
        actual=result['checks']['reviewer']
        self.assertEqual(actual['provider'],'codex')
        self.assertEqual(actual['selection']['route'],'configured')
        self.assertEqual((actual['model'], actual['effort']), ('gpt-6.1-sol', 'xhigh'))
        self.assertEqual(result['checks']['git']['state'],'verified')

    def test_continuity_always_excludes_claude_binding_and_history(self):
        import amc_review_session as sessions
        import amc_review_budget as budgets
        self.configure(codex_reviewer='always')
        with patch.object(budgets,'binding_record',side_effect=AssertionError('Claude binding probe')), \
                patch.object(usage,'budget',side_effect=AssertionError('Claude usage probe')), \
                patch.object(sessions,'claude_history',side_effect=AssertionError('Claude history probe')):
            result=sessions.qualify(self.root,state.settings(self.root)['reviewer'])
        self.assertEqual(result['state'],'unavailable')

    def test_default_continuity_requires_claude_version_under_both_policies(self):
        import amc_review_session as sessions
        import amc_review_budget as budgets
        empty = self.root / 'only-git'
        empty.mkdir()
        (empty / 'git').symlink_to(shutil.which('git'))
        for fallback in ('usage-only', 'never'):
            config = self.configure(review_fallback=fallback)
            with self.subTest(fallback=fallback), patch.dict(os.environ, PATH=str(empty)), \
                    patch.object(budgets, 'cli_version', side_effect=native_cli_version), \
                    patch.object(usage, 'budget', return_value='ok'), \
                    patch.object(review, 'review', side_effect=AssertionError('unexpected dispatch')), \
                    self.assertRaisesRegex(ValueError, 'Native CLI version unavailable'):
                sessions.qualify(self.root, config['reviewer'])


if __name__=='__main__':unittest.main()
