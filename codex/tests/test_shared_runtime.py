"""Real shared-host, cache and continuation regressions for vendor-split stage B."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import uuid
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, SPEC, PACKAGE, check, manage, run, state, review
from amc_paths import COMMON_ROOT
import amc_package as package


class SharedHost(Repo):
    def cli(self, *args, host=PACKAGE, common=COMMON_ROOT):
        return subprocess.run([sys.executable, '-B', str(common/'scripts/amc_check.py'),
                               '--host', str(host), *map(str,args)], cwd=self.root,
                              capture_output=True, text=True)

    def test_single_core_binding_with_valid_grant_through_cli(self):
        self.spec(); manage.initialize(self.root); self.grant()
        import amc_core
        module=check.HOST_MODULE
        self.assertIs(amc_core.check, check)
        self.assertIs(check.set_host(PACKAGE), module)
        self.assertEqual(json.loads(self.cli('settings').stdout)['stops'], [])
        self.assertEqual(json.loads(self.cli('settings','--raw').stdout)['stops'], ['plan','merge'])
        self.write(f'{FIXTURE_BASE}/spec.md',SPEC+'changed\n')
        self.assertEqual(json.loads(self.cli('settings').stdout)['stops'], ['plan','merge'])

    def test_grant_check_is_read_only_inside_live_controller_and_expires(self):
        self.spec(); manage.initialize(self.root); self.grant()
        before=self.git('status','--porcelain')
        command=[sys.executable,'-B',str(PACKAGE/'scripts/amc_manage.py'),'--root',str(self.root),
                 'grant-check','--phase','1']
        with manage.controller_lock(self.root):
            result=subprocess.run(command,capture_output=True,text=True,timeout=10)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertTrue(json.loads(result.stdout)['valid'])
        self.assertEqual(json.loads(result.stdout)['approval_record'],state.settings(self.root)['grant']['approval_record'])
        self.assertEqual(self.git('status','--porcelain'),before)
        self.write(f'{FIXTURE_BASE}/spec.md',SPEC+'Changed scope.\n')
        result=subprocess.run(command,capture_output=True,text=True,timeout=10)
        self.assertEqual(result.returncode,1)
        self.assertFalse(json.loads(result.stdout)['valid'])
        self.assertIsNone(json.loads(result.stdout)['approval_record'])

    def test_archive_reads_snapshot_stray_and_approval_through_common(self):
        self.start_fixture()
        self.write('archive/old','original'); self.commit(); manage.initialize(self.root)
        config=state.settings(self.root); config['exclude_archives']=True
        self.write('amc-codex.json',json.dumps(config)); self.commit()
        self.write('archive/old','excluded'); self.write('archive/untracked','excluded')
        self.assertEqual(json.loads(self.cli('dirty').stdout)['changes'], {})
        snap=self.root/'.git/before.json'; self.assertEqual(self.cli('snapshot','--out',snap).returncode,0)
        self.write('active','visible')
        self.assertNotEqual(self.cli('stray','--since',snap).returncode,0)
        self.assertIn('active',json.loads(self.cli('dirty').stdout)['changes'])
        self.write(f'{FIXTURE_BASE}/spec.md',SPEC.replace('approved','draft'))
        r=self.cli('approve',f'{FIXTURE_BASE}/spec.md','--message','approved synthetic spec')
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertEqual(self.git('show','HEAD:archive/old'),'original')
        self.assertEqual((self.root/'archive/old').read_text(),'excluded')
        with self.assertRaisesRegex(check.CheckError,'Unclassified'):
            check._git_run(self.root,['reset','--hard'])
        with self.assertRaisesRegex(check.CheckError,'active files'):
            check._git_run(self.root,['add','--','archive/old'])

    def lap(self):
        from test_review_policy import routed_fixture
        if not (self.root/'reply.meta.original.json').exists():
            manage.initialize(self.root)
            self.start_fixture()
            reply,meta,prompt=routed_fixture(self.root,revisions={'base':'base-commit','head':'head-commit'})
            self.write('reply.json',json.dumps(reply));self.write('prompt.md',prompt)
            self.write('reply.meta.original.json',json.dumps(meta))
        self.write('reply.meta.json',(self.root/'reply.meta.original.json').read_text())
        return ['review','reply.json','--prompt','prompt.md','--meta','reply.meta.json',
                '--out',f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md','--summary','fixture','--lap','1']

    def test_common_cli_cannot_bypass_strict_metadata_and_pair(self):
        args=self.lap(); meta=json.loads((self.root/'reply.meta.json').read_text())
        del meta['inputs']; self.write('reply.meta.json',json.dumps(meta))
        r=self.cli(*args); self.assertNotEqual(r.returncode,0); self.assertIn('nonempty inputs',r.stdout)
        self.assertFalse((self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md').exists())
        args=self.lap(); r=self.cli(*args); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertEqual(self.cli('verify-lap',f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md').returncode,0)
        saved=(self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md').read_text()
        self.write(f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md',saved.replace('reviewed_head: head-commit','reviewed_head: different'))
        self.assertNotEqual(self.cli('verify-lap',f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md').returncode,0)
        self.write(f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md',saved)
        (self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.meta.json').unlink()
        self.assertNotEqual(self.cli('verify-lap',f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md').returncode,0)

    def test_bad_metadata_uses_common_failure_diagnostic(self):
        args=self.lap()
        for data in ('{broken', None):
            if data is None:(self.root/'reply.meta.json').unlink()
            else:self.write('reply.meta.json',data)
            result=self.cli(*args)
            self.assertEqual(result.returncode,1)
            self.assertIn('FAIL Unable to record Claude lap',result.stdout)
            self.assertNotIn('Traceback',result.stderr)
            self.assertFalse((self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md').exists())
            self.assertFalse((self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.meta.json').exists())

    def test_failed_shared_writer_rolls_back_both_new_outputs(self):
        args=self.lap()
        # The CLI and in-process dispatch both use register's strict wrapper.
        with patch.object(check,'cmd_review',return_value=['synthetic failure']):
            cwd=Path.cwd()
            try:
                os.chdir(self.root); self.assertEqual(check.main(args),1)
            finally:os.chdir(cwd)
        self.assertFalse((self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md').exists())
        self.assertFalse((self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.meta.json').exists())


class Bundle(Repo):
    def test_cached_cli_uses_its_bundled_common_and_host(self):
        cache=self.root/'.git/cache/amc'; package.build(cache)
        code="""import json,sys
from pathlib import Path
import amc_core,amc_manage,amc_review
from amc_paths import COMMON_ROOT,PLUGIN_ROOT
root=PLUGIN_ROOT
assert COMMON_ROOT==root/'common'
for n,m in list(sys.modules.items()):
 if n.startswith(('amc_','_amc_')) and getattr(m,'__file__',None):
  assert Path(m.__file__).resolve().is_relative_to(root),(n,m.__file__)
assert amc_core.check.HOST_ROOT==root
assert amc_core.check.HOST_MODULE.core.HOST_ROOT==root
print(json.dumps(amc_core.load_settings('.'),sort_keys=True))
"""
        env={**os.environ,'PYTHONPATH':str(cache/'scripts')}
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=self.root,env=env,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        command = [sys.executable, '-B', str(cache/'scripts/amc_manage.py'), '--root', str(self.root), 'init']
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(state.settings(self.root)['active_host'],'codex')

    def test_common_only_change_changes_identity_and_inputs_are_labelled(self):
        cache=self.root/'.git/cache/amc'; original=package.build(cache)
        (cache/'common/PROPOSALS.md').write_text('changed common input')
        self.assertNotEqual(package.manifest(cache,cache/'common')['hash'],original['hash'])
        _,_,inputs=review.evidence(self.root,[str(COMMON_ROOT/'CHARTER.md'),str(PACKAGE/'CHARTER.md')])
        self.assertEqual([i['source'] for i in inputs],['common','plugin'])
        self.assertTrue(all(i['path']=='CHARTER.md' for i in inputs))

    def test_package_refuses_unmarked_or_source_destination(self):
        for dest in (self.root,PACKAGE,COMMON_ROOT):
            with self.assertRaises(ValueError):package.build(dest)


class Revision(Repo):
    def _assert_revision_stays_pending(self,outcome):
        self.spec(); manage.initialize(self.root)
        controller=run.Controller(self.root,output=lambda *a,**k:None)
        class Stop:
            def __init__(self,root,event_handler,request_handler):self.events=event_handler
            def __enter__(self):return self
            def __exit__(self,*a):pass
            def initialize(self):pass
            def call(self,method,params,**kwargs):
                if method=='thread/start':return {'thread':{'id':str(uuid.uuid4())},'model':params['model'],'reasoningEffort':params['config']['model_reasoning_effort']}
                if method=='turn/start':return {'turn':{'id':'turn'}}
                return {}
            def wait_turn(self,*a,**kw):
                self.events({'method':'item/completed','params':{'item':{'type':'agentMessage','text':json.dumps({'status':outcome,'summary':'synthetic unchanged spec'})}}})
                return {'status':'completed'}
        controller.server_factory=Stop
        with patch.object(controller,'chain_boundary',side_effect=AssertionError('chain must not run')):
            self.assertEqual(controller.run('Revise delivery',pbbm=True),'paused')
        self.assertEqual(controller.dispatched,1)
        self.assertFalse(controller.state['revision']['complete'])

    def test_stopped_spec_keeps_revision_pending_and_never_starts_chain(self):
        self._assert_revision_stays_pending('paused')

    def test_done_without_changed_spec_never_starts_chain(self):
        self._assert_revision_stays_pending('done')

    def test_pbbm_revision_approval_continues_same_invocation_with_fresh_thread(self):
        self.spec(); manage.initialize(self.root)
        controller=run.Controller(self.root,input_fn=lambda q,o:'guided',output=lambda *a,**k:None)
        owner=self; prompts=[]
        class Fake:
            def __init__(self,root,event_handler,request_handler):self.events=event_handler
            def __enter__(self):return self
            def __exit__(self,*a):pass
            def initialize(self):pass
            def call(self,method,params,**kwargs):
                if method=='thread/start':return {'thread':{'id':str(uuid.uuid4())},'model':params['model'],'reasoningEffort':params['config']['model_reasoning_effort']}
                if method=='turn/start':prompts.append(params['input'][0]['text']);return {'turn':{'id':'turn'}}
                return {}
            def wait_turn(self,*a,**kw):
                if len(prompts)==1:
                    owner.write(f'{FIXTURE_BASE}/spec.md',SPEC+'Explicitly approved revision.\n');owner.commit();outcome='done'
                else:outcome='paused'
                self.events({'method':'item/completed','params':{'item':{'type':'agentMessage','text':json.dumps({'status':outcome,'summary':'synthetic stage'})}}})
                return {'status':'completed'}
        controller.server_factory=Fake
        result=controller.run('Add a daily export',pbbm=True)
        self.assertEqual(result,'paused');self.assertEqual(len(prompts),2)
        self.assertIn('stage: spec;',prompts[0]);self.assertIn('Add a daily export',prompts[0])
        self.assertIn('stage: plan;',prompts[1]);self.assertNotIn('Add a daily export',prompts[1])
        revision=controller.state['revision'];self.assertTrue(revision['complete'])
        self.assertIn('Add a daily export',(self.root/revision['record']).read_text())


if __name__=='__main__':unittest.main()
