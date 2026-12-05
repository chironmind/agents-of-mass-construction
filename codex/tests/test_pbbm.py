"""A continuous chat invocation, bounded authority, and recoverable transport."""
import contextlib
import io
import json
import os
import pty
import select
import subprocess
import sys
import time
import uuid
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, BRIEF, PACKAGE, check, manage, run, state
from amc_evidence import Execution
from amc_pbbm import Relay, prepare
import amc_pbbm as pbbm


class Chain(Repo):
    def setUp(self):
        super().setUp()
        self.spec()
        manage.initialize(self.root)
        self.calls, self.questions, self.threads = [], [], []

    def server(self, pause=None, after=None):
        owner = self
        class Fake:
            def __init__(self, root, event_handler, request_handler):
                self.events, self.requests = event_handler, request_handler
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def initialize(self): pass
            def call(self, method, params, **kwargs):
                if method == 'thread/start':
                    ident = str(uuid.uuid4()); owner.threads.append(ident)
                    return {'thread':{'id':ident}, 'model':params['model'],
                            'reasoningEffort':params['config']['model_reasoning_effort']}
                if method == 'turn/start': return {'turn':{'id':'fixture'}}
                return {}
            def wait_turn(self, ident, timeout=None):
                status = check.project_status(owner.root)
                stage, phase = status['stage'], status['active_phase']
                owner.calls.append((stage, phase))
                if stage in check.load_settings(owner.root)['stops']:
                    result = self.requests('item/tool/call', {'tool':'amc_ask_user',
                        'arguments':{'question':f'Approve synthetic {stage}?', 'options':['approve','stop']}})
                    answer = json.loads(result['contentItems'][0]['text'])['answer']
                    if answer == 'stop':
                        owner.commit()
                        self.finish('paused')
                        return {'status':'completed'}
                owner.advance(stage, phase)
                if after: after()
                self.finish('paused' if stage == pause else 'done')
                return {'status':'completed'}
            def finish(self, status):
                self.events({'method':'item/completed','params':{'item':{'type':'agentMessage',
                    'text':json.dumps({'status':status,'summary':'Synthetic checkpoint'})}}})
        return Fake

    def advance(self, stage, phase):
        directory = f'{FIXTURE_BASE}/phase-{phase}'
        if stage == 'plan':
            self.git('switch','-qc',f'amc/d0001/phase-{phase}')
            self.write(directory+'/plan.md',f'---\ntype: plan\nsummary: fixture\nphase: {phase}\nstatus: approved\nui: no\n---\n')
        elif stage == 'briefs':
            self.write(directory+'/wave-1/brief.md',BRIEF.replace('phase: 1',f'phase: {phase}'))
        elif stage == 'build':
            path = directory+'/wave-1/brief.md'
            self.write(path,(self.root/path).read_text().replace('status: approved','status: merged'))
        elif stage == 'merge':
            self.write(directory+'/closeout.md',f'---\ntype: closeout\nsummary: complete\nphase: {phase}\n---\n')
        else: self.fail('Unexpected stage '+stage)
        self.commit()
        if stage == 'merge':
            self.git('switch','-q','main')
            self.assertEqual(self.git('status','--porcelain'),'')
            self.git('merge','--ff-only',f'amc/d0001/phase-{phase}')
            self.assertEqual(self.git('status','--porcelain'),'')

    def answer(self, q, options):
        self.questions.append((q, options))
        return 'keep guided' if 'Keep guided' in options else 'approve'

    def controller(self, **kwargs):
        return run.Controller(self.root, server_factory=self.server(**kwargs),
                              input_fn=self.answer, output=lambda *a,**k:None)

    def test_guided_one_invocation_four_fresh_stages_with_inline_approvals(self):
        execution = Execution(self.root,'pbbm','fixture',public=False)
        with (execution.path/'events.jsonl').open('w') as log:
            log.write('private live log\n'); log.flush()
            self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(self.calls,[(s,1) for s in ('plan','briefs','build','merge')])
        self.assertEqual(len(set(self.threads)),4)
        self.assertEqual(len(self.questions),3)  # setup, plan, merge
        records = '\n'.join(p.read_text() for p in (self.root/'docs/supporting/project-decisions').glob('*.md'))
        self.assertIn('**Answer:** keep guided', records)
        self.assertEqual(sum('Keep guided' in options for _, options in self.questions), 1)
        self.assertEqual(self.git('status','--porcelain'),'')
        self.assertEqual(check.project_status(self.root)['active_phase'],2)

    def test_chat_entry_point_drives_the_whole_chain_with_framed_startup(self):
        output = io.StringIO()
        class FixtureInput(io.StringIO):
            def readline(self, limit=-1):
                question = json.loads(output.getvalue().splitlines()[-1])
                assert question['type']=='question'
                answer = 'keep-guided' if question['kind']=='setup' else 'approve'
                return json.dumps({'id':question['id'],'answer':answer})+'\n'
        factory = lambda root, **kwargs: run.Controller(root,server_factory=self.server(),**kwargs)
        def noisy_prepare(root):
            print('Synthetic startup diagnostic',file=sys.stderr)
            prepare(root)
        with patch.object(pbbm,'Controller',side_effect=factory), patch.object(pbbm,'prepare',side_effect=noisy_prepare), \
                patch.object(sys,'argv',['amc_pbbm.py','--root',str(self.root),'--chat']), \
                patch.object(sys,'stdin',FixtureInput()), contextlib.redirect_stdout(output):
            self.assertEqual(pbbm.main(),0)
        events = [json.loads(x) for x in output.getvalue().splitlines()]
        self.assertEqual(events[0]['type'],'started')
        self.assertEqual(events[-1]['status'],'done')
        self.assertEqual([e['kind'] for e in events if e['type']=='question'],['setup','stage','stage'])
        self.assertIn({'type':'progress','text':'Synthetic startup diagnostic'},events)
        self.assertEqual(len(self.calls),4)
        self.assertEqual(self.git('status','--porcelain'),'')

    def test_valid_grant_runs_both_phases_without_reauthorization(self):
        self.grant()
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(len(set(self.threads)),8)
        self.assertEqual(self.questions,[])
        self.assertEqual(check.project_status(self.root)['stage'],'done')

    def test_subset_ends_without_extending_authority(self):
        self.grant([1])
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(len(self.calls),4)
        self.assertEqual(self.questions,[])

    def saved_chain(self, mode='guided', grant_record=None):
        controller = self.controller()
        controller.state = {'state':'saved','chain':{'mode':mode,'phase':1,
            'spec_hash':state.spec_hash(self.root),'grant_record':grant_record}}
        controller.save()

    def test_old_guided_chain_does_not_consume_next_invocation(self):
        self.saved_chain()
        for stage in ('plan','briefs','build','merge'):self.advance(stage,1)
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(self.calls,[(s,2) for s in ('plan','briefs','build','merge')])
        self.assertIn('Keep guided',self.questions[0][1])

    def test_saved_guided_chain_reuses_new_valid_grant(self):
        self.saved_chain();self.grant()
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(len(self.calls),8)
        self.assertEqual(self.questions,[])

    def test_old_completed_subset_offers_setup_in_same_invocation(self):
        self.grant([1]);self.saved_chain('one-shot',state.settings(self.root)['grant']['approval_record'])
        for stage in ('plan','briefs','build','merge'):self.advance(stage,1)
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(self.calls[0],('plan',2))
        self.assertIn('Keep guided',self.questions[0][1])

    def test_newer_narrow_grant_replaces_old_one_shot_chain_without_setup(self):
        self.grant(); self.saved_chain('one-shot',state.settings(self.root)['grant']['approval_record'])
        self.grant([1])
        newer_record = state.settings(self.root)['grant']['approval_record']
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(self.calls,[(s,1) for s in ('plan','briefs','build','merge')])
        self.assertEqual(self.questions,[])
        self.assertEqual(state.settings(self.root)['grant']['approval_record'],newer_record)

    def test_resume_approved_plan_starts_briefs_and_keeps_review(self):
        self.advance('plan',1)
        self.write(f'{FIXTURE_BASE}/supporting/reviews/keep.md','Existing completed review'); self.commit()
        original = self.git('log','-1','--format=%H','--',f'{FIXTURE_BASE}/phase-1/plan.md')
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(self.calls[0],('briefs',1))
        self.assertEqual(self.git('log','-1','--format=%H','--',f'{FIXTURE_BASE}/phase-1/plan.md'),original)
        self.assertEqual((self.root/f'{FIXTURE_BASE}/supporting/reviews/keep.md').read_text(),'Existing completed review')

    def test_explicit_stage_stop_does_not_continue(self):
        controller = self.controller()
        controller.input_fn = lambda q,o: 'keep guided' if 'Keep guided' in o else 'stop'
        self.assertEqual(controller.run(pbbm=True),'paused')
        self.assertEqual(self.calls,[('plan',1)])
        self.assertEqual(check.project_status(self.root)['stage'],'plan')

    def test_saved_pause_outcome_does_not_continue(self):
        self.assertEqual(self.controller(pause='plan').run(pbbm=True),'paused')
        self.assertEqual(len(self.calls),1)

    def test_paused_stage_preserves_held_lock(self):
        lock = state.common_dir(self.root) / 'amc-run.lock'
        controller = self.controller(pause='plan', after=lambda:lock.write_text('unfinished stage'))
        with self.assertRaisesRegex(ValueError, 'clean checkpoint and release its run lock'):
            controller.run(pbbm=True)
        self.assertEqual(lock.read_text(), 'unfinished stage')
        self.assertEqual(self.git('status', '--porcelain'), '')
        self.assertEqual(self.calls, [('plan', 1)])

    def test_paused_stage_preserves_dirty_work(self):
        controller = self.controller(pause='plan', after=lambda:self.write('draft.txt', 'unfinished work'))
        with self.assertRaisesRegex(ValueError, 'clean checkpoint and release its run lock'):
            controller.run(pbbm=True)
        self.assertEqual((self.root/'draft.txt').read_text(), 'unfinished work')
        self.assertEqual(self.git('status', '--porcelain'), '?? draft.txt')
        self.assertEqual(self.calls, [('plan', 1)])

    def test_revoked_grant_gets_in_chat_choice(self):
        self.grant(); state.revoke(self.root)
        self.assertEqual(self.controller().run(pbbm=True),'done')
        self.assertEqual(self.questions[0][1],['Approve one shot','Keep guided','Stop'])
        self.assertEqual(len(self.calls),4)

    def test_dirty_recovery_defers_mode_until_clean_stage(self):
        self.write('saved-work.md','Preserve this interrupted work')
        controller = self.controller()
        def reply(q, options):
            self.questions.append((q,options))
            return 'keep and resume' if 'keep and resume' in options else ('keep guided' if 'Keep guided' in options else 'approve')
        controller.input_fn = reply
        self.assertEqual(controller.run(pbbm=True),'done')
        self.assertIn('Saved working-tree changes',self.questions[0][0])
        self.assertIn('Approve synthetic plan',self.questions[1][0])
        self.assertIn('Keep guided',self.questions[2][1])
        self.assertEqual((self.root/'saved-work.md').read_text(),'Preserve this interrupted work')

    def test_draft_spec_never_dispatches_stage(self):
        path = self.root/f'{FIXTURE_BASE}/spec.md'; path.write_text(path.read_text().replace('approved','draft')); self.commit()
        self.assertEqual(self.controller().run(pbbm=True),'paused')
        self.assertEqual(self.calls,[])

    def test_dirty_recovery_cannot_bypass_committed_spec_approval(self):
        path = self.root/f'{FIXTURE_BASE}/spec.md'
        approved = path.read_text()
        path.write_text(approved.replace('approved','draft')); self.commit()
        path.write_text(approved)  # Draft on main, uncommitted approval in the worktree.
        controller = self.controller()
        controller.input_fn = lambda q,o:'keep and resume'
        with self.assertRaisesRegex(ValueError,'Spec must be committed'):controller.run(pbbm=True)
        self.assertEqual(self.calls,[])
        self.assertEqual(path.read_text(),approved)

    def test_ambiguous_setup_is_recorded_verbatim_and_pauses_for_resolution(self):
        calls=[]
        def answer(q,o):calls.append(q);return {'answer':'perhaps, I have a question'}
        with self.assertRaisesRegex(ValueError,'resolve the recorded change request'):
            manage.execution_choice(self.root,answer)
        self.assertEqual(len(calls),1)
        records = '\n'.join(p.read_text() for p in (self.root/'docs/supporting/project-decisions').glob('*.md'))
        self.assertIn('**Answer:** perhaps, I have a question',records)
        self.assertFalse(state.grant_valid(self.root,state.settings(self.root),1))
        self.assertEqual(self.git('status','--porcelain'),'')

    def test_pr_setup_cannot_grant_local_merges(self):
        path = self.root/f'{FIXTURE_BASE}/spec.md';path.write_text(path.read_text().replace('merge: local','merge: pr'));self.commit()
        questions = []
        def reply(q,o): questions.append(o);return {'answer':'stop'}
        manage.execution_choice(self.root,reply)
        self.assertEqual([[c['id'] for c in offered] for offered in questions], [['keep-guided','stop']])

    def test_old_setup_and_permission_answers_are_not_replayed(self):
        for kind in ('setup','permission','recovery'):
            with self.subTest(kind=kind):
                controller = self.controller()
                controller.state = {'state':'pending','pending':{'kind':kind,'question':'old','options':['accept'],'durable':False}}
                controller.recover()
                self.assertIsNone(controller.state.get('pending'))
                self.assertEqual(self.questions,[])

    def test_one_shot_never_approves_a_host_permission(self):
        self.grant(); controller = self.controller(); controller.input_fn = lambda q,o:'approve-one-shot'
        self.assertEqual(controller.request('item/commandExecution/requestApproval',{'command':'precise request'}),{'decision':'cancel'})

    def test_recovery_eof_keeps_original_stage_question(self):
        controller = self.controller()
        text = 'Original stage question'
        pending = run.questions.pending(text, ['approve', 'stop'], run.questions.scope(self.root, 'stage', text),
                                        durable=True, legacy_options=True)
        controller.state = {'state': 'pending', 'thread': 'old-thread', 'pending': pending}
        controller.save()
        controller.input_fn = None
        with patch('sys.stdin.isatty',return_value=False), self.assertRaises(run.Pending): controller.recover()
        resumed = self.controller()
        def reply(q,o):
            self.questions.append((q,o))
            return 'workers stopped; resume' if 'workers stopped; resume' in o else 'stop'
        resumed.input_fn = reply
        resumed.recover()
        self.assertEqual(self.questions[-1][0],'Original stage question')
        self.assertFalse(resumed.state['recovery_required'])
        self.assertNotIn('stage_pending',resumed.state)

    def test_phase_only_ignore_layout_blocks_before_logging(self):
        # Reproduce an upgrade whose private ignore file exists only on the phase branch.
        self.git('switch','-qc','amc/d0001/phase-1')
        phase_head = self.git('rev-parse','HEAD')
        self.git('branch','-f','main','HEAD~1')
        with self.assertRaisesRegex(ValueError,'on main'): prepare(self.root)
        self.assertEqual(self.git('rev-parse','HEAD'),phase_head)
        self.assertFalse((self.root/'docs/supporting/temp/amc').exists())


class Transport(Repo):
    def setUp(self):
        super().setUp();manage.initialize(self.root)

    def test_exact_reply_and_question_identity(self):
        text = ' Please explain first.\nDo not approve yet. '
        execution = Execution(self.root,'pbbm','fixture',public=False)
        out = io.StringIO()
        relay = Relay(execution,stdin=io.StringIO(json.dumps({'id':'q','answer':text})+'\n'),stdout=out)
        try: self.assertEqual(relay.question({'id':'q','kind':'stage','question':'approve?','options':[]}),text)
        finally: relay.close()
        events = [json.loads(x) for x in out.getvalue().splitlines()]
        self.assertEqual(events[-1]['answer'],text)
        self.assertEqual(json.loads((execution.path/'pending.json').read_text()),None)

    def test_eof_malformed_or_stale_answer_preserves_pending(self):
        for value in ('','accept\n','{"id":"wrong","answer":"accept"}\n','{"id":"q","answer":""}\n'):
            with self.subTest(value=value):
                execution = Execution(self.root,'pbbm','fixture',public=False)
                relay = Relay(execution,stdin=io.StringIO(value),stdout=io.StringIO())
                try:
                    with self.assertRaises(run.Pending):relay.question({'id':'q','kind':'permission','question':'host request','options':[]})
                finally:relay.close()
                self.assertEqual(json.loads((execution.path/'pending.json').read_text())['id'],'q')

    def test_bad_wrappers_reask_without_ending_the_stage(self):
        values = ['\n','not json\n','{"id":"wrong","answer":"accept"}\n',
                  '{"id":"q","answer":""}\n','{"id":"q","answer":"actual reply"}\n']
        execution = Execution(self.root,'pbbm','retry',public=False)
        output = io.StringIO()
        relay = Relay(execution,stdin=io.StringIO(''.join(values)),stdout=output)
        try:self.assertEqual(relay.question({'id':'q','kind':'stage','question':'continue?','options':[]}), 'actual reply')
        finally:relay.close()
        events = [json.loads(x) for x in output.getvalue().splitlines()]
        self.assertEqual(len([e for e in events if e['type']=='rejected']),4)
        self.assertEqual([e['id'] for e in events if e['type']=='question'],['q']*5)
        self.assertEqual(len([e for e in events if e['type']=='answer']),1)

    def test_real_pty_no_echo_all_output_framed_and_long_reply_preserved(self):
        program = '''import contextlib,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from amc_pbbm import Relay,Progress
from amc_evidence import Execution
r=Relay(Execution(Path(sys.argv[2]),'pbbm','pty',public=False))
with contextlib.redirect_stdout(Progress(r)),contextlib.redirect_stderr(Progress(r)):
 print('stderr before question',file=sys.stderr)
 answer=r.question({'id':'q','kind':'stage','question':'synthetic?','options':[]})
r.emit('completed',status='done',length=len(answer),answer=answer)
r.close()
'''
        master, slave = pty.openpty()
        proc = subprocess.Popen([sys.executable,'-B','-c',program,str(PACKAGE/'scripts'),str(self.root)],stdin=slave,stdout=slave,stderr=slave)
        os.close(slave)
        self.addCleanup(os.close,master)
        events, buffer, sent = [], b'', False
        answer = 'long real PTY reply ' + 'x'*6000
        try:
            deadline = time.monotonic()+20
            while time.monotonic()<deadline:
                readable,_,_ = select.select([master],[],[],.1)
                if not readable: continue
                try: data = os.read(master,65536)
                except OSError: break
                if not data: break
                buffer += data
                while b'\n' in buffer:
                    line, buffer = buffer.split(b'\n',1)
                    event = json.loads(line); events.append(event)
                    if event['type']=='question':
                        self.assertFalse(sent); sent=True
                        payload=(json.dumps({'id':'q','answer':answer})+'\n').encode()
                        while payload:
                            n=os.write(master,payload);payload=payload[n:]
                if any(e['type']=='completed' for e in events): break
            proc.wait(timeout=5)
        finally:
            if proc.poll() is None:proc.kill();proc.wait()
        self.assertEqual(proc.returncode,0)
        self.assertEqual(events[-1]['answer'],answer)
        self.assertEqual(events[0],{'type':'progress','text':'stderr before question'})
        self.assertEqual(self.git('status','--porcelain'),'')
