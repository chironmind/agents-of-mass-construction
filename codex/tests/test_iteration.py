"""Run-6 regressions: archive recovery, read-only auditing, wave checkpoints and native assets."""
import copy
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time
import unittest
import types
import uuid
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, BRIEF, PACKAGE, check, manage, read_only_lock_stream, run, state, usage
import amc_assets as assets
import amc_audit as audit
import amc_git as guarded


class Archive(Repo):
    def setUp(self):
        super().setUp()
        self.write('archive/old','history\n');self.write('archive/assumed','old\n')
        self.write('active','base\n');self.commit()
        manage.initialize(self.root)
        config=state.settings(self.root);config['exclude_archives']=True
        self.write('amc-codex.json',json.dumps(config));self.commit()
        guarded.checked(self.root,'update-index','--assume-unchanged','archive/assumed')
        self.original=guarded.archive_entries(self.root)

    def branch(self):
        self.git('switch','-qc','phase')
        self.write('active','phase\n');self.commit()
        self.git('switch','main')

    def test_fixed_finding_can_read_unmerged_local_fix_under_archive_exclusion(self):
        self.branch()
        fix = self.git('rev-parse', 'phase')
        self.assertFalse(check._git_ok(self.root, 'merge-base', '--is-ancestor', fix, 'HEAD'))
        refs = check._git(self.root, 'for-each-ref', '--contains', fix, '--format=%(refname)', 'refs/heads')
        self.assertEqual(refs, ['refs/heads/phase'])
        self.assertEqual(guarded.archive_entries(self.root), self.original)

    def test_denied_merge_and_switch_restore_exact_flags(self):
        self.branch();archive=self.root/'archive';archive.chmod(0)
        try:
            result=state.git_process(self.root,['merge','--no-ff','phase','-m','merge'],text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertNotIn('Permission denied',result.stderr)
            self.assertEqual((self.root/'active').read_text(),'phase\n')
            self.assertEqual(guarded.archive_entries(self.root),self.original)
            self.git('switch','phase')
            self.assertEqual(guarded.archive_entries(self.root),self.original)
        finally:archive.chmod(0o755)

    def test_conflict_and_abort_preserve_evidence_and_flags(self):
        self.branch();self.write('active','main\n');self.commit()
        result=state.git_process(self.root,['merge','--no-ff','phase','-m','conflict'])
        self.assertNotEqual(result.returncode,0)
        self.assertEqual(guarded.archive_entries(self.root),self.original)
        self.assertTrue((self.root/'.git/MERGE_HEAD').exists())
        guarded.protected(self.root,['recover'])
        self.assertTrue((self.root/'.git/MERGE_HEAD').exists())
        self.git('merge','--abort')
        history=list((self.root/'.git/amc-archive-history').glob('*.json'))
        self.assertTrue(any(json.loads(p.read_text()).get('returncode') for p in history))
        self.assertEqual(guarded.archive_entries(self.root),self.original)

    def test_archive_changing_target_and_staged_archive_refused(self):
        self.branch()
        guarded.checked(self.root,'switch','phase')
        self.write('archive/old','different\n');guarded.checked(self.root,'add','archive/old')
        guarded.checked(self.root,'commit','-qm','archive change');guarded.checked(self.root,'switch','main')
        with self.assertRaisesRegex(ValueError,'Target changes'):
            self.git('merge','--no-ff','phase','-m','bad')
        self.write('archive/old','staged\n');self.git('add','archive/old')
        with self.assertRaisesRegex(ValueError,'staged changes'):self.git('commit','-m','bad')

    def test_ordinary_commit_does_not_toggle_flags(self):
        before=set((self.root/'.git/amc-archive-history').glob('*.json'))
        self.write('active','new\n');self.git('add','active')
        (self.root/'archive').chmod(0)
        try:self.git('commit','--only','-m','active','--','active')
        finally:(self.root/'archive').chmod(0o755)
        self.assertEqual(before,set((self.root/'.git/amc-archive-history').glob('*.json')))
        self.assertEqual(guarded.archive_entries(self.root),self.original)

    def test_manual_flags_block_controller_checkpoint(self):
        baseline=guarded.checkpoint(self.root)
        guarded.checked(self.root,'update-index','--skip-worktree','archive/old')
        with self.assertRaisesRegex(ValueError,'flags differ'):guarded.checkpoint(self.root,baseline)

    def test_real_parent_kill_preserves_lock_until_child_then_recovers(self):
        self.write('active','changed\n')
        hook=self.root/'.git/hooks/pre-commit'
        hook.write_text('#!/usr/bin/env python3\nfrom pathlib import Path\nimport time\nPath(".git/hook-started").write_text("started")\ntime.sleep(1.5)\n')
        hook.chmod(0o755)
        command=[sys.executable,'-c','import amc_state; amc_state.git(".","commit","-am","crash fixture")']
        child=subprocess.Popen(command,cwd=self.root,env={**os.environ,'PYTHONPATH':str(PACKAGE/'scripts')},
                               stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
        self.addCleanup(lambda: os.killpg(child.pid,signal.SIGKILL) if child.poll() is None else None)
        deadline=time.monotonic()+10
        while not (self.root/'.git/hook-started').exists() and time.monotonic()<deadline:time.sleep(.02)
        self.assertTrue((self.root/'.git/hook-started').exists())
        child.kill();child.wait()
        with self.assertRaisesRegex(ValueError,'live'):guarded.protected(self.root,['recover'])
        deadline=time.monotonic()+10
        while time.monotonic()<deadline:
            try:guarded.protected(self.root,['recover']);break
            except ValueError as error:
                if 'live' not in str(error):raise
                time.sleep(.03)
        self.assertEqual(guarded.archive_entries(self.root),self.original)
        self.assertTrue(list((self.root/'.git/amc-archive-history').glob('*.json')))

    def test_closed_worktree_journals_survive_removal(self):
        target=self.root/'.git/amc-worktrees/example'
        self.git('worktree','add','-b','brief',str(target),'HEAD')
        (target/'active').write_text('builder\n')
        state.git(target,'commit','-am','builder')
        directory=Path(guarded.checked(target,'rev-parse','--absolute-git-dir').decode().strip())
        record=json.loads((directory/'amc-archive-index.json').read_text())
        history=self.root/'.git/amc-archive-history'/ (record['id']+'.json')
        evidence=history.read_bytes()
        self.git('worktree','remove',str(target))
        self.assertFalse(directory.exists())
        self.assertEqual(history.read_bytes(),evidence)

    def test_auto_gc_is_synchronous_and_releases_inherited_lock(self):
        self.git('config','gc.auto','1');self.git('config','gc.autoDetach','true')
        self.git('config','maintenance.auto','true')
        # The default geometric strategy on Git 2.54+ skips the gc task that uses gc.auto.
        self.git('config', 'maintenance.strategy', 'gc')
        hook=self.root/'.git/hooks/pre-auto-gc'
        hook.write_text('#!/bin/sh\nprintf ran > .git/auto-gc-observed\n');hook.chmod(0o755)
        # Git's auto-GC samples loose objects in 17/. Make its threshold deterministic.
        found=0
        for n in range(10000):
            data=f'auto gc fixture {n}'.encode()
            if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest().startswith('17'):
                guarded.checked(self.root,'hash-object','-w','--stdin',input=data)
                found+=1
                if found==3:break
        self.write('active','automatic maintenance\n')
        self.git('commit','-am','auto gc fixture')
        self.assertTrue((self.root/'.git/auto-gc-observed').exists())
        guarded.protected(self.root,['recover'])
        self.assertEqual(guarded.archive_entries(self.root),self.original)

    def test_missing_worktree_has_admin_diagnostic_and_no_prune(self):
        target=self.root/'.git/amc-worktrees/missing'
        self.git('worktree','add','-b','missing',str(target),'HEAD')
        directory=Path(guarded.checked(target,'rev-parse','--absolute-git-dir').decode().strip())
        target.rename(target.with_name('preserved'))
        with self.assertRaisesRegex(ValueError,'admin=.*journal=.*Restore'):
            guarded.checkpoint(self.root)
        self.assertTrue(directory.is_dir())

    def test_history_is_durable_before_restored_marker(self):
        self.branch();real=guarded.atomic_json
        def crash(path,data):
            if Path(path).name=='amc-archive-index.json' and data.get('state')=='restored':
                raise OSError('fixture crash before restored marker')
            return real(path,data)
        with patch.object(guarded,'atomic_json',side_effect=crash):
            with self.assertRaises(OSError):self.git('merge','--no-ff','phase','-m','merge')
        journal=self.root/'.git/amc-archive-index.json';saved=json.loads(journal.read_text())
        history=self.root/'.git/amc-archive-history'/(saved['id']+'.json');before=history.read_bytes()
        guarded.protected(self.root,['recover'])
        self.assertEqual(history.read_bytes(),before)
        self.assertEqual(guarded.archive_entries(self.root),self.original)


class Audit(Repo):
    def test_generated_reference_and_agents_types_remain_strict(self):
        settings=check.load_settings(self.root)
        for kind in ('agents','reference'):
            self.assertEqual(check.check_fields('fixture',{'type':kind,'summary':'valid'},settings),[])
            self.assertTrue(check.check_fields('fixture',{'type':kind,'summary':''},settings))
            self.assertTrue(check.check_fields('fixture',{'type':kind,'summary':'valid','wave':'no'},settings))
        self.assertTrue(check.check_fields('fixture',{'type':'invented','summary':'valid'},settings))
    def test_readonly_refresh_reports_versions_unknown_counts_and_no_writes(self):
        sid=str(uuid.uuid4());missing=str(uuid.uuid4())
        usage.register(self.root,sid,'codex','orchestrator','build phase 1','gpt-6.1-sol','high')
        usage.register(self.root,missing,'codex','checker','build phase 1','gpt-6.1-sol','medium')
        home=self.root/'native';directory=home/'sessions';directory.mkdir(parents=True)
        events=[{'type':'session_meta','payload':{'id':sid,'cwd':str(self.root),'timestamp':'2026-11-06T01:00:00Z','cli_version':'fixture-version'}},
                {'type':'turn_context','payload':{'model':'gpt-6.1-sol','effort':'high'}},
                {'type':'event_msg','payload':{'type':'token_count','info':{'total_token_usage':{'input_tokens':100,'cached_input_tokens':80,'output_tokens':20},'last_token_usage':{'input_tokens':40}}}},
                {'type':'compacted','payload':{}}]
        (directory/f'rollout-fixture-{sid}.jsonl').write_text('\n'.join(json.dumps(e) for e in events+[events[2]])+'\n')
        ledger=self.root/'.git/amc-codex-usage.json';before=ledger.read_bytes()
        result=audit.audit(self.root,home)
        self.assertEqual(ledger.read_bytes(),before)
        group=result['registered']['totals']['codex/build phase 1/orchestrator']
        self.assertEqual(group['tokens']['inputTokens'],100)
        self.assertIn(missing,result['coverage']['unmeasured_sessions'])
        self.assertEqual(result['registered']['versions']['fixture-version'],1)
        measured=next(v for v in result['registered']['sessions'] if v['session']==sid)
        self.assertEqual(measured['native']['counter_updates'],1)
        self.assertEqual(measured['native']['peak_request_input'],40)
        self.assertEqual(measured['native']['compaction_records'],1)

    def test_status_and_audit_do_not_create_usage_files(self):
        self.spec();before=set((self.root/'.git').rglob('*'))
        check.project_status(self.root);audit.audit(self.root,self.root/'missing')
        self.assertEqual(set((self.root/'.git').rglob('*')),before)
        usage.register(self.root,str(uuid.uuid4()),'codex','checker','build','fixture','high')
        paths=[self.root/'.git/index',self.root/'.git/amc-codex-usage.json']
        snapshots={p:(p.read_bytes(),p.stat().st_mtime_ns) for p in paths}
        check.project_status(self.root);audit.audit(self.root,self.root/'missing')
        self.assertEqual({p:(p.read_bytes(),p.stat().st_mtime_ns) for p in paths},snapshots)

    def test_unregistered_guardian_is_separate_and_exact_cwd_window(self):
        home=self.root/'native';(home/'sessions').mkdir(parents=True)
        for cwd,source in ((str(self.root),{'subagent':{'other':'guardian'}}),(str(self.root)+'-other','cli')):
            sid=str(uuid.uuid4());p=home/'sessions'/f'rollout-fixture-{sid}.jsonl'
            p.write_text(json.dumps({'type':'session_meta','payload':{'id':sid,'cwd':cwd,'timestamp':'2026-11-06T01:00:00Z','source':source}})+'\n')
        result=audit.audit(self.root,home,'2026-11-06T00:00:00Z','2026-11-06T02:00:00Z')
        self.assertEqual(result['registered']['totals'],{})
        self.assertEqual(len(result['unregistered']['sessions']),1)
        self.assertEqual(result['unregistered']['sessions'][0]['role'],'host guardian')
        self.assertEqual(result['unregistered']['totals']['codex/unattributed/host guardian']['without_counters'],1)

    def test_bad_event_timestamp_is_disclosed_without_dropping_session(self):
        home=self.root/'native';(home/'sessions').mkdir(parents=True)
        sid=str(uuid.uuid4());p=home/'sessions'/f'rollout-fixture-{sid}.jsonl'
        events=[{'type':'session_meta','payload':{'id':sid,'cwd':str(self.root),'timestamp':'2026-11-06T01:00:00Z','source':{'subagent':{'thread_spawn':{'agent_path':'/root/guardian-test'}}}}},
                {'type':'event_msg','timestamp':'not-a-time','payload':{}},
                {'type':'event_msg','timestamp':'2026-11-06T01:01:00Z','payload':{'type':'token_count','info':{'total_token_usage':{'input_tokens':17}}}}]
        p.write_text('\n'.join(json.dumps(e) for e in events)+'\n')
        result=audit.audit(self.root,home,'2026-11-06T00:00:00Z','2026-11-06T02:00:00Z')['unregistered']
        self.assertEqual(len(result['sessions']),1)
        self.assertEqual(result['sessions'][0]['role'],'unregistered')
        self.assertEqual(result['sessions'][0]['tokens']['inputTokens'],17)
        self.assertEqual(result['skipped_records'][0]['reason'],'invalid event timestamp')

    def test_new_known_issue_requires_committed_matching_decision(self):
        self.write('docs/KNOWN-ISSUES.md','---\ntype: known-issues\nsummary: fixture\n---\n- 2026-11-06 — Contributors placeholder — UI — later — launch\n')
        self.assertTrue(check.issue_provenance(self.root))
        record=manage.decision(self.root,'Defer Contributors placeholder at UI?',['defer','fix'],'defer')
        manage.save_commit(self.root,[record],'fixture decision')
        p=self.root/'docs/KNOWN-ISSUES.md';p.write_text(p.read_text().rstrip()+f' — decision: {record}\n')
        self.assertEqual(check.issue_provenance(self.root),[])
        p.write_text(p.read_text().replace('Contributors placeholder','Different issue'))
        self.assertTrue(check.issue_provenance(self.root))

    def test_known_issue_prose_and_alternate_lists_cannot_bypass_check(self):
        template=(PACKAGE.parent/'common/templates/known-issues.md').read_text().replace('<Project>','Fixture').replace('<project>','Fixture')
        for extra in ('A limitation accepted without asking.', '* 2026-11-06 — unapproved issue', '1. Unapproved limitation'):
            self.write('docs/KNOWN-ISSUES.md',template+'\n'+extra+'\n')
            self.assertTrue(check.issue_provenance(self.root),extra)
        self.write('docs/KNOWN-ISSUES.md',template)
        self.assertEqual(check.issue_provenance(self.root),[])

    def test_short_issue_location_requires_word_boundary_in_decision(self):
        record=manage.decision(self.root,'Defer Contributors placeholder in build?',['defer','fix'],'defer')
        manage.save_commit(self.root,[record],'fixture unrelated location')
        self.write('docs/KNOWN-ISSUES.md',f'- 2026-11-06 — Contributors placeholder — UI — later — launch — decision: {record}\n')
        self.assertTrue(check.issue_provenance(self.root))


class Wave(Repo):
    def setUp(self):
        super().setUp();self.spec();manage.initialize(self.root)
        self.git('switch','-qc','amc/d0001/phase-1')
        self.write(f'{FIXTURE_BASE}/phase-1/plan.md','---\ntype: plan\nsummary: plan\nphase: 1\nstatus: approved\nui: no\n---\n')
        for n in (1,2):self.write(f'{FIXTURE_BASE}/phase-1/wave-{n}/brief.md',BRIEF.replace('wave: 1',f'wave: {n}'))
        self.commit();self.before=check.project_status(self.root);self.head=self.git('rev-parse','HEAD')

    def advance(self):
        path=f'{FIXTURE_BASE}/phase-1/wave-1/brief.md'
        self.write(path,(self.root/path).read_text().replace('status: approved','status: merged'))
        self.write(f'{FIXTURE_BASE}/supporting/handoff.md','---\ntype: log\nsummary: wave one committed, wave two remains\n---\n')
        self.commit()

    def test_one_complete_wave_renews_partial_or_other_stage_does_not(self):
        with self.assertRaises(ValueError):run.validate_renewal(self.root,self.before,self.before,self.head,state.spec_hash(self.root))
        self.advance();after=check.project_status(self.root)
        run.validate_renewal(self.root,self.before,after,self.head,state.spec_hash(self.root))
        bad=copy.deepcopy(self.before);bad['stage']='plan'
        with self.assertRaises(ValueError):run.validate_renewal(self.root,bad,after,self.head,state.spec_hash(self.root))
        with self.assertRaises(ValueError):run.validate_renewal(self.root,self.before,after,self.head,'old spec hash')
        self.git('worktree', 'add', '-qb', 'amc/d0001/brief/phase-1/unfinished', str(self.root/'.git/brief'))
        with self.assertRaisesRegex(ValueError, 'active brief worktree'):
            run.validate_renewal(self.root, self.before, after, self.head, state.spec_hash(self.root))

    def test_wave_writers_preserve_held_lock_and_release_their_own_on_error(self):
        messages = []
        controller = run.Controller(self.root, output=messages.append)
        name = f'{FIXTURE_BASE}/supporting/decisions/wave.md'
        self.write(name, 'saved wave answer')
        response = {'record': name, 'sha256': hashlib.sha256((self.root / name).read_bytes()).hexdigest()}
        gate = {'phase': 1, 'wave': 1, 'response': response, 'expected_head': self.head, 'blocked': 'changed',
                'spec_hash': state.spec_hash(self.root), 'config': state.settings(self.root), 'records': []}
        lock = state.common_dir(self.root) / check.RUN_LOCK
        lock.write_text('other stage')
        with self.assertRaisesRegex(ValueError, 'stage lock appeared'):
            controller.save_wave_answer(gate, response)
        self.assertFalse(controller.refresh_wave_gate(gate))
        self.assertEqual(messages, ['Wave continuation remains unresolved while a stage lock exists.'])
        self.assertEqual(lock.read_text(), 'other stage')
        lock.unlink()
        with patch.object(check.os, 'fdopen', read_only_lock_stream):
            with self.assertRaisesRegex(OSError, 'not writable'):
                controller.save_wave_answer(gate, response)
            self.assertFalse(lock.exists())
            with self.assertRaisesRegex(OSError, 'not writable'):
                controller.refresh_wave_gate(gate)
            self.assertFalse(lock.exists())

        def fail_commit(*args):
            record = json.loads(lock.read_text())
            self.assertEqual(set(record), {'time', 'what'})
            purposes.append(record['what'])
            raise OSError('synthetic commit failure')

        purposes = []
        with patch.object(run, 'save_commit', side_effect=fail_commit):
            with self.assertRaisesRegex(OSError, 'synthetic commit failure'):
                controller.save_wave_answer(gate, response)
            self.assertFalse(lock.exists())
            with self.assertRaisesRegex(OSError, 'synthetic commit failure'):
                controller.refresh_wave_gate(gate)
            self.assertFalse(lock.exists())
        self.assertEqual(purposes, ['controller wave decision', 'refresh invalid wave decision'])

    def test_wave_gate_commits_actual_stop_and_is_not_reasked(self):
        controller=run.Controller(self.root,input_fn=lambda q,o:'stop',output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        self.assertEqual(controller.wave_gate(),'stop')
        record=controller.state['wave_gate']['response']['record']
        self.assertIn('**Answer:** stop',self.git('show','HEAD:'+record))
        self.assertEqual(controller.wave_gate(),'continue')  # A later explicit invocation resumes.
        self.assertIn(record,controller.state['answers'])

    def test_wave_number_selection_preserves_raw_answer_and_continues(self):
        controller=run.Controller(self.root,output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        with patch('sys.stdin.isatty',return_value=True), patch.object(run,'ask',return_value='1'):
            self.assertEqual(controller.wave_gate(),'continue')
        text=(self.root/controller.state['wave_gate']['response']['record']).read_text()
        self.assertIn('**Answer:** 1',text)
        self.assertIn('"selection_source": "number-match"',text)

    def test_unrelated_record_commit_during_wave_question_preserves_scope(self):
        def answer(*args):
            self.write(f'{FIXTURE_BASE}/supporting/decisions/unrelated.md','Unrelated note\n');self.commit()
            return 'continue'
        controller=run.Controller(self.root,input_fn=answer,output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        self.assertEqual(controller.wave_gate(),'continue')
        self.assertEqual(self.git('status','--porcelain'),'')

    def test_wave_eof_keeps_question_and_resume_commits_real_answer(self):
        class NoAnswer:
            def __call__(self,*args):raise EOFError('fixture disconnect')
        controller=run.Controller(self.root,input_fn=NoAnswer(),output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        with self.assertRaises(EOFError):controller.wave_gate()
        resumed=run.Controller(self.root,input_fn=lambda q,o:'continue',output=lambda *a,**k:None)
        self.assertEqual(resumed.state['pending']['kind'],'wave')
        ident = resumed.state['pending']['id']
        resumed.recover()
        self.assertEqual(resumed.state['pending']['id'], ident)
        self.assertEqual(resumed.wave_gate(),'continue')
        self.assertEqual(self.git('status','--porcelain'),'')

    def test_drift_during_wave_question_saves_answer_and_pauses(self):
        def answer(*args):
            self.write('new-work','External committed change');self.commit()
            return 'continue'
        controller=run.Controller(self.root,input_fn=answer,output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        self.assertEqual(controller.wave_gate(),'stop')
        gate=controller.state['wave_gate']
        self.assertIn('changed',gate['blocked'])
        self.assertIn('**Answer:** continue',(self.root/gate['response']['record']).read_text())
        self.assertNotEqual(state.git_process(self.root,['cat-file','-e','HEAD:'+gate['response']['record']]).returncode,0)
        self.assertEqual((self.root/'new-work').read_text(),'External committed change')

    def test_branch_switch_while_waiting_does_not_commit_on_main(self):
        main=self.git('rev-parse','main')
        def answer(*args):self.git('switch','main');return 'continue'
        controller=run.Controller(self.root,input_fn=answer,output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        self.assertEqual(controller.wave_gate(),'stop')
        self.assertEqual(self.git('rev-parse','main'),main)
        self.assertTrue((self.root/controller.state['wave_gate']['response']['record']).is_file())
        controller.input_fn = lambda *a:self.fail('wrong branch must not ask or continue')
        self.assertEqual(controller.wave_gate(),'stop')
        self.assertFalse(controller.state['wave_gate']['complete'])

    def test_invalidated_wave_requires_fresh_answer_on_later_invocation(self):
        for change in ('new-work', f'{FIXTURE_BASE}/spec.md'):
            with self.subTest(change=change):
                controller=run.Controller(self.root,output=lambda *a,**k:None)
                def answer(*args):
                    current = (self.root/change).read_text() if (self.root/change).exists() else ''
                    self.write(change, current+'Changed boundary\n');self.commit()
                    return 'continue'
                controller.input_fn=answer
                controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
                self.assertEqual(controller.wave_gate(),'stop')
                gate=controller.state['wave_gate']; old=gate['response']['record']
                self.assertFalse(gate['complete'])
                calls=[]
                resumed=run.Controller(self.root,input_fn=lambda q,o:calls.append(q) or 'stop',output=lambda *a,**k:None)
                resumed.recover()
                self.assertEqual(resumed.wave_gate(),'stop')
                self.assertEqual(len(calls),1)
                gate=resumed.state['wave_gate']
                self.assertNotEqual(old, gate['response']['record'])
                self.assertEqual(gate['invalidated_responses'][0]['response']['record'],old)
                self.assertIn('**Answer:** continue',self.git('show','HEAD:'+old))
                self.assertEqual(gate['response']['choice'],'stop')

    def test_wave_received_checkpoint_survives_recovery_before_consumer(self):
        controller=run.Controller(self.root,input_fn=lambda *a:'continue',output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        original_save=controller.save
        def crash_after_received():
            original_save()
            if (controller.state.get('pending') or {}).get('received'):
                raise OSError('received checkpoint')
        with patch.object(controller,'save',side_effect=crash_after_received),self.assertRaises(OSError):
            controller.wave_gate()
        pending=copy.deepcopy(controller.state['pending'])
        self.assertNotIn('received',controller.state['wave_gate'])
        resumed=run.Controller(self.root,input_fn=lambda *a:self.fail('reuse saved answer'),output=lambda *a,**k:None)
        resumed.recover()
        self.assertEqual(resumed.state['pending'],pending)
        self.assertEqual(resumed.wave_gate(),'continue')
        self.assertEqual(resumed.state['wave_gate']['response']['record'],pending['record'])

    def test_crash_after_answer_file_does_not_repeat_question(self):
        controller=run.Controller(self.root,input_fn=lambda *a:'continue',output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        original=run.decision
        def crash(*args,**kwargs):original(*args,**kwargs);raise OSError('after record publication')
        with patch.object(run,'decision',side_effect=crash):
            with self.assertRaises(OSError):controller.wave_gate()
        resumed=run.Controller(self.root,input_fn=lambda *a:self.fail('must reuse real answer'),output=lambda *a,**k:None)
        resumed.recover();self.assertEqual(resumed.wave_gate(),'continue')

    def test_crash_after_decision_commit_is_recognized(self):
        controller=run.Controller(self.root,input_fn=lambda *a:'continue',output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        original=run.save_commit
        def crash(*args,**kwargs):original(*args,**kwargs);raise OSError('after commit')
        with patch.object(run,'save_commit',side_effect=crash):
            with self.assertRaises(OSError):controller.wave_gate()
        head=self.git('rev-parse','HEAD')
        resumed=run.Controller(self.root,input_fn=lambda *a:self.fail('must reuse committed answer'),output=lambda *a,**k:None)
        resumed.recover();self.assertEqual(resumed.wave_gate(),'continue')
        self.assertEqual(self.git('rev-parse','HEAD'),head)

    def test_missing_uncommitted_record_is_preserved_in_state_and_reasked(self):
        controller=run.Controller(self.root,input_fn=lambda *a:'continue',output=lambda *a,**k:None)
        controller.state['wave_gate']={'phase':1,'wave':1,'next_wave':2,'complete':False}
        with patch.object(run,'save_commit',side_effect=OSError('before commit')):
            with self.assertRaises(OSError):controller.wave_gate()
        (self.root/controller.state['wave_gate']['response']['record']).unlink()
        questions=[]
        def answer(q,o):questions.append(q);return 'continue'
        resumed=run.Controller(self.root,input_fn=answer,output=lambda *a,**k:None)
        self.assertEqual(resumed.wave_gate(),'continue')
        self.assertEqual(len(questions),1)
        self.assertEqual(resumed.state['wave_gate']['lost_responses'][0]['response']['answer'],'continue')

    def wave_server(self):
        owner=self
        class Fake:
            def __init__(self,root,event_handler,request_handler):self.events=event_handler
            def __enter__(self):return self
            def __exit__(self,*a):pass
            def initialize(self):pass
            def call(self,method,params,**kwargs):
                if method=='thread/start':return {'thread':{'id':str(uuid.uuid4())},'model':params['model'],'reasoningEffort':params['config']['model_reasoning_effort']}
                if method=='turn/start':return {'turn':{'id':'fixture'}}
                return {}
            def wait_turn(self,*a,**kw):
                wave=run.current_wave(check.project_status(owner.root))
                p=owner.root/f'{FIXTURE_BASE}/phase-1/wave-{wave}/brief.md';p.write_text(p.read_text().replace('status: approved','status: merged'))
                owner.write(f'{FIXTURE_BASE}/supporting/handoff.md',f'---\ntype: log\nsummary: wave {wave} done\n---\n');owner.commit()
                self.events({'method':'item/completed','params':{'item':{'type':'agentMessage','text':json.dumps({'status':'renew' if wave==1 else 'done','summary':'fixture'})}}})
                return {'status':'completed'}
        return Fake

    def test_no_wave_stop_has_basis_without_invented_answer(self):
        controller=run.Controller(self.root,server_factory=self.wave_server(),input_fn=lambda *a:self.fail('no configured wave stop'),output=lambda *a,**k:None)
        self.assertEqual(controller.run(),'paused')
        self.assertEqual(controller.dispatched,2)
        self.assertEqual(controller.state['wave_basis']['effective_stops'],['plan','merge'])
        self.assertNotIn('answer',controller.state['wave_basis'])

    def test_direct_final_wave_uses_stage_stop_without_redundant_question(self):
        config=json.loads((self.root/'amc.json').read_text());config['stops']=['wave'];self.write('amc.json',json.dumps(config));self.commit()
        questions=[]
        def answer(q,o):questions.append(q);return 'continue'
        controller=run.Controller(self.root,server_factory=self.wave_server(),input_fn=answer,output=lambda *a,**k:None)
        self.assertEqual(controller.run(),'paused')
        self.assertEqual(len(questions),1)
        self.assertIn('Continue to wave 2',questions[0])
        self.assertEqual(check.project_status(self.root)['stage'],'merge')


class Assets(Repo):
    def setUp(self):
        super().setUp();manage.initialize(self.root)
        self.start_fixture()
        self.write('request.md','Create a neutral fixture.');self.write('prompt.md','A plain blue square. No text.')
        self.write('inspection.md','Synthetic test inspection only; no native visual claim.')
        (self.root/'fixture.png').write_bytes(b'\x89PNG\r\n\x1a\nfixture bytes')

    def begin(self):
        return assets.begin(self.root,'fixture',self.root/'request.md',self.root/'prompt.md','fixture-tool','unittest','fixture')

    def test_candidate_copies_bytes_preserves_prompt_and_never_overwrites(self):
        attempt=self.begin()
        result=assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md')
        self.assertEqual((self.root/result['asset']).read_bytes(),(self.root/'fixture.png').read_bytes())
        self.assertEqual((attempt/'prompt.md').read_text(),'A plain blue square. No text.')
        self.assertIn('status: candidate',(self.root/result['record']).read_text())
        public=(self.root/result['record']).read_text()
        self.assertIn('A plain blue square. No text.',public)
        self.assertIn('Create a neutral fixture.',public)
        self.assertIn('Synthetic test inspection only;',public)
        self.assertIn('fixture-tool',public)
        with self.assertRaisesRegex(ValueError,'finished'):assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md')

    def test_failure_retains_exact_error_and_other_attempt_can_succeed(self):
        attempt=self.begin();self.write('error','native diagnostic: unavailable\n')
        assets.fail(self.root,attempt,self.root/'error')
        self.assertEqual((attempt/'error.log').read_text(),'native diagnostic: unavailable\n')
        self.assertEqual(json.loads((attempt/'manifest.json').read_text())['state'],'failed')
        self.assertNotEqual(self.begin(),attempt)

    def test_in_attempt_response_inspection_and_error_are_preserved(self):
        attempt=self.begin();error=attempt/'error.log';error.write_text('exact native failure\n')
        self.assertEqual(assets.fail(self.root,attempt,error)['state'],'failed')
        self.assertEqual(error.read_text(),'exact native failure\n')
        attempt=self.begin();response=attempt/'response.json';response.write_text('{"request_id":"native-1"}')
        inspection=attempt/'inspection.md';inspection.write_text('Synthetic test inspection.')
        result=assets.finish(self.root,attempt,self.root/'fixture.png',inspection,response)
        self.assertIn('native-1',(self.root/result['record']).read_text())

    def test_unparsed_native_response_survives_with_complete_visual_record(self):
        attempt=self.begin();response=attempt/'response.json';response.write_bytes(b'non-JSON native response\xff')
        result=assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md',response)
        self.assertEqual(response.read_bytes(),b'non-JSON native response\xff')
        self.assertTrue((self.root/result['asset']).exists())
        self.assertIn('exact raw bytes are retained',(self.root/result['record']).read_text())

    def test_retry_removes_only_own_stale_publication_files(self):
        attempt=self.begin();asset=self.root/f'{FIXTURE_BASE}/design/assets/{attempt.name}.png'
        record=self.root/f'{FIXTURE_BASE}/supporting/visuals/{attempt.name}.md'
        for target in (asset,record):
            target.parent.mkdir(parents=True,exist_ok=True)
            (target.parent/('.amc-'+target.name+'.interrupted')).write_text('partial')
        foreign=asset.parent/'.amc-other-attempt.png.interrupted';foreign.write_text('preserve')
        result=assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md')
        self.assertTrue((self.root/result['record']).exists())
        for target in (asset,record):self.assertFalse((target.parent/('.amc-'+target.name+'.interrupted')).exists())
        self.assertEqual(foreign.read_text(),'preserve')

    def test_foreign_attempt_and_missing_inspection_refused(self):
        with self.assertRaises(ValueError):assets.reopen(self.root,self.root/'elsewhere')
        self.write('inspection.md','')
        with self.assertRaisesRegex(ValueError,'actual native visual inspection'):
            assets.finish(self.root,self.begin(),self.root/'fixture.png',self.root/'inspection.md')

    def test_builder_assets_and_public_records_stay_in_own_worktree(self):
        self.commit();target=self.root/'.git/amc-worktrees/visual'
        self.git('worktree','add','-b','visual',str(target),'HEAD')
        before=self.git('status','--porcelain')
        attempt=assets.begin(target,'worker',target/'request.md',target/'prompt.md','fixture-tool','fixture','builder')
        result=assets.finish(target,attempt,target/'fixture.png',target/'inspection.md')
        self.assertTrue((target/result['asset']).is_file())
        self.assertFalse((self.root/result['asset']).exists())
        self.assertEqual(self.git('status','--porcelain'),before)
        self.assertTrue(attempt.is_relative_to(self.root/'docs/supporting/temp/amc'))
        brief=self.root/'visual-brief.md'
        brief.write_text(BRIEF.replace('files: [hello.py]',f'files: [{FIXTURE_BASE}/design/assets/, {FIXTURE_BASE}/supporting/visuals/, docs/supporting/executions/]'))
        state.git(target,'add',f'{FIXTURE_BASE}/design/assets',f'{FIXTURE_BASE}/supporting/visuals','docs/supporting/executions')
        state.git(target,'commit','-qm','fixture visual import')
        self.assertEqual(check.cmd_diff(types.SimpleNamespace(brief=brief,repo=target,base='main',head='HEAD')),[])

    def test_nested_visual_brief_declared_prefixes_cover_real_finish_outputs(self):
        self.commit()
        ctx=state.context(self.root)
        self.assertEqual(ctx.base,FIXTURE_BASE)
        target=self.root/'.git/amc-worktrees/visual'
        self.git('worktree','add','-b','visual',str(target),'HEAD')
        attempt=assets.begin(target,'worker',target/'request.md',target/'prompt.md','fixture-tool','fixture','builder')
        result=assets.finish(target,attempt,target/'fixture.png',target/'inspection.md')
        self.assertTrue(result['record'].startswith(ctx.base+'/supporting/visuals/'))
        procedure=(PACKAGE/'reference/visuals.md').read_text().split('## Builder file scope',1)[1].split('\n## ',1)[0]
        declared=[path.replace('<deliverable-root>',ctx.base) for path in re.findall(r'`([^`]+/)`',procedure)]
        self.assertEqual(len(declared),3)
        brief=self.root/'nested-visual-brief.md'
        brief.write_text(BRIEF.replace('files: [hello.py]','files: ['+', '.join(declared)+']'))
        state.git(target,'add',result['asset'],result['record'],'docs/supporting/executions')
        state.git(target,'commit','-qm','fixture nested visual import')
        self.assertEqual(check.cmd_diff(types.SimpleNamespace(brief=brief,repo=target,base='main',head='HEAD')),[])

    def test_interrupted_publish_has_no_partial_target_and_can_retry(self):
        attempt=self.begin()
        with patch.object(assets.os,'link',side_effect=OSError('fixture interruption before publish')):
            with self.assertRaises(OSError):assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md')
        manifest=json.loads((attempt/'manifest.json').read_text())
        self.assertFalse((self.root/manifest['asset']).exists())
        result=assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md')
        self.assertTrue((self.root/result['record']).is_file())

    def test_reject_without_import_and_fail_cannot_orphan_published_asset(self):
        attempt=self.begin();self.write('error','Rejected visual: wrong composition; no binary copied.')
        assets.fail(self.root,attempt,self.root/'error')
        self.assertFalse((self.root/f'{FIXTURE_BASE}/design/assets').exists())
        attempt=self.begin();publish=assets.publish
        def interrupted(target,data):
            if target.suffix=='.md':raise OSError('fixture record interruption')
            return publish(target,data)
        with patch.object(assets,'publish',side_effect=interrupted):
            with self.assertRaises(OSError):assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md')
        with self.assertRaisesRegex(ValueError,'already published'):assets.fail(self.root,attempt,self.root/'error')
        result=assets.finish(self.root,attempt,self.root/'fixture.png',self.root/'inspection.md')
        self.assertTrue((self.root/result['record']).is_file())


class ReviewIntegration(Repo):
    def cli(self,host,*args,code=0):
        result=subprocess.run([sys.executable,str(PACKAGE.parent/'common/scripts/amc_check.py'),
            '--host',str(PACKAGE.parent/host),*map(str,args)],capture_output=True,text=True)
        self.assertEqual(result.returncode,code,result.stdout+result.stderr)
        return json.loads(result.stdout) if code==0 else result.stdout+result.stderr

    def test_both_hosts_read_historical_lap_and_admit_next_lap(self):
        from test_review_policy import historical_bundle_lap
        self.start_fixture()
        self.write(f'{FIXTURE_BASE}/spec.md','---\ntype: spec\nsummary: legacy\nstatus: approved\nphases: [one]\nchecks: ["python3 -m unittest"]\nmerge: local\n---\n')
        meta={'provider':'claude','model':'claude-opus-5-5','effort':'xhigh','session_id':'legacy-review',
              'bundle_hash':'legacy','inputs':[{'source':'project','path':'README.md','hash':'legacy'}]}
        path=f'{FIXTURE_BASE}/supporting/reviews/spec/legacy/lap-1.md'
        self.write(path,historical_bundle_lap(meta, 'Legacy', 'Legacy'))
        self.write(path.replace('.md','.meta.json'),json.dumps(meta));self.commit()
        before=subprocess.check_output(['git','-C',str(self.root),'status','--porcelain'])
        for host in ('claude','codex'):
            self.assertEqual(self.cli(host,'status','--root',self.root)['reviews']['spec/legacy'],{'laps':1,'verdict':'ready'})
        self.assertEqual(subprocess.check_output(['git','-C',str(self.root),'status','--porcelain']),before)
        from amc_review import subject_scope
        expected = {'subject': 'spec/legacy', 'lap': 2, 'limit': 5, 'deliverable': 'd0001'}
        self.assertEqual(subject_scope(self.root, 'spec/legacy'), expected)
        for host in ('claude', 'codex'):
            self.assertEqual(self.cli(host, 'review-admit', '--root', self.root,
                             '--subject', 'spec/legacy', '--lap', 2), expected)
