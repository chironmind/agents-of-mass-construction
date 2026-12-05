"""Meaningful contracts at the native boundary; no live accounts used by unittest."""
import copy
import hashlib
import json
import os
from pathlib import Path
import queue
import subprocess
import sys
import tempfile
import unittest
import uuid
from unittest.mock import patch

PACKAGE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PACKAGE/'scripts'))
from amc_core import check
import amc_manage as manage
import amc_review as review
import amc_rpc as rpc
import amc_run as run
import amc_state as state
import amc_usage as usage

FIXTURE_BASE = 'docs/deliverables/d0001-fixture'

SPEC='---\ntype: spec\nsummary: Synthetic two-phase qualification.\nstatus: approved\nphases: [first, second]\nchecks: ["python3 -m unittest"]\nmerge: local\n---\n'
BRIEF='---\ntype: brief\nsummary: Synthetic brief.\nphase: 1\nwave: 1\nmodel: gpt-6.1-sol\neffort: high\ndepends_on: []\nfiles: [hello.py]\ntest: "python3 -m unittest"\nstatus: approved\n---\n'

class Repo(unittest.TestCase):
    # Existing transport/controller units supply a synthetic qualified boundary.
    # Budget-specific tests disable this and exercise real receipt/admission logic.
    synthetic_budget_qualification = True
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        self.git('init','-q','-b','main');self.git('config','user.name','Synthetic Test');self.git('config','user.email','test@example.invalid');self.git('config','commit.gpgsign','false')
        self.write('README.md','Synthetic fixture\n');self.commit()
        if self.synthetic_budget_qualification:
            import amc_review_budget as review_budget
            for mocker in (patch.object(review_budget,'cli_version',return_value='synthetic-test-cli'),
                           patch.object(review_budget,'qualified',return_value={'receipt':'synthetic-test-only','receipt_sha256':'synthetic-test-only'})):
                mocker.start();self.addCleanup(mocker.stop)
    def git(self,*args):return state.git(self.root,*args)
    def write(self,path,text):
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)
    def commit(self):self.git('add','.');self.git('commit','-qm','synthetic fixture')
    def start_fixture(self):
        check.start_deliverable(self.root, 'Fixture', 'fixture', 'Synthetic deliverable')

    def spec(self):
        self.start_fixture()
        self.write(f'{FIXTURE_BASE}/supporting/intake.md','---\ntype: intake\nsummary: Synthetic interview.\nstatus: done\n---\n');self.write(f'{FIXTURE_BASE}/spec.md',SPEC);self.commit()
    def grant(self,phases=None):
        with patch.dict(os.environ, dict(os.environ)):
            os.environ.pop("CODEX_THREAD_ID",None);os.environ.pop("CODEX_SESSION_ID",None)
            with patch.object(manage,"ask",return_value="approve-one-shot"):
                manage.authorize(self.root,phases)

class Authorization(Repo):
    def test_grant_expiry_and_shared_stops_unchanged(self):
        self.spec();manage.initialize(self.root);before=(self.root/'amc.json').read_bytes();self.grant()
        self.assertTrue(state.grant_valid(self.root,state.settings(self.root),1))
        self.assertEqual(check.load_settings(self.root)['stops'],[])
        self.write(f'{FIXTURE_BASE}/spec.md',SPEC+'Changed requirement.\n')
        self.assertFalse(state.grant_valid(self.root,state.settings(self.root),1))
        self.assertEqual(check.load_settings(self.root)['stops'],['plan','merge'])
        self.assertEqual((self.root/'amc.json').read_bytes(),before)
    def test_mode_host_receipt_and_edited_decision_revoke(self):
        self.spec();self.grant();config=state.settings(self.root)
        for key,value in [('mode','guided'),('active_host','claude')]:
            altered=copy.deepcopy(config);altered[key]=value;self.assertFalse(state.grant_valid(self.root,altered,1))
        receipt=state.common_dir(self.root)/'amc-authorizations.json';saved=receipt.read_text();receipt.unlink()
        self.assertFalse(state.grant_valid(self.root,config,1));receipt.write_text(saved)
        self.write(config['grant']['approval_record'],'edited')
        self.assertFalse(state.grant_valid(self.root,config,1))
    def test_subset_and_completion(self):
        self.spec();self.grant([1]);config=state.settings(self.root)
        self.assertTrue(state.grant_valid(self.root,config,1));self.assertFalse(state.grant_valid(self.root,config,2))
        self.write(f'{FIXTURE_BASE}/phase-1/closeout.md','---\ntype: closeout\nsummary: done\nphase: 1\n---\n');self.commit()
        self.assertFalse(state.grant_valid(self.root,config))
    def test_reject_unapproved_or_remote_spec(self):
        self.spec()
        for change in [SPEC.replace('approved','draft'),SPEC.replace('local','pr')]:
            self.write(f'{FIXTURE_BASE}/spec.md',change);self.commit()
            with self.assertRaises(ValueError):self.grant()
    def test_commit_does_not_sweep_other_staged_files(self):
        self.write('unrelated','user edit');self.git('add','unrelated');self.write('decision','approved')
        manage.save_commit(self.root,['decision'],'record decision')
        self.assertEqual(self.git('diff','--cached','--name-only'),'unrelated')

class Review(unittest.TestCase):
    def stream(self,reply=None):
        model='claude-opus-5-5'
        return [{'type':'system','subtype':'init','tools':['StructuredOutput'],'mcp_servers':[],'model':model},
                {'type':'result','subtype':'success','is_error':False,'permission_denials':[], 'modelUsage':{model:{}},'session_id':'synthetic',
                 'structured_output':reply or {'verdict':'ready','resolved':[],'findings':[]}}]
    def extract(self,events):return review.extract('\n'.join(json.dumps(x) for x in events),'claude-opus-5-5')
    def test_valid_and_failed_transports(self):
        self.assertEqual(self.extract(self.stream())[0]['verdict'],'ready')
        for mutate in [lambda x:x[0].update(model='other'),lambda x:x[0].update(tools=['Bash']),
                       lambda x:x[1].update(is_error=True),lambda x:x[1].update(permission_denials=['denied']),
                       lambda x:x[1].pop('structured_output'),lambda x:x[1].update(modelUsage={'other':{}}),
                       lambda x:x[1].update(structured_output={'verdict':'ready','findings':{},'resolved':[]})]:
            events=self.stream();mutate(events)
            with self.assertRaises((ValueError,check.CheckError)):self.extract(events)
    def test_two_laps_carry_unresolved_even_when_reply_says_ready(self):
        first={'verdict':'not ready','resolved':[],'findings':[{'severity':'BLOCKING','file':'x','line':1,'problem':'bad','fix':'fix'}]}
        carried=check.open_after_lap(first,1,[])
        second={'verdict':'ready','resolved':[],'findings':[]}
        self.assertEqual(check.open_after_lap(second,2,carried),carried)
        second['resolved']=[{'finding':1,'status':'RESOLVED','evidence':'fixed'}]
        self.assertEqual(check.open_after_lap(second,2,carried),[])
    def test_provider_is_markdown_only(self):
        reply={'verdict':'ready','resolved':[],'findings':[]}
        text=check.render_lap(reply,'prompt','summary',1,None,[],meta={'provider':'claude','session_id':'test','model':'claude-opus-5-5','effort':'xhigh'})
        self.assertIn('claude_session: test',text);self.assertNotIn('codex_session:',text)
        with self.assertRaises(check.CheckError):check.validate_reply(dict(reply,reviewer='claude'))

class Usage(Repo):
    def test_cumulative_duplicates_and_provider_roles(self):
        sid=str(uuid.UUID(int=1))
        usage.register(self.root,sid,'codex','builder','build','gpt-6.1-sol')
        for total in (10,10,7,15):usage.codex_tokens(self.root,sid,{'inputTokens':total,'cachedInputTokens':4})
        usage.claude_review(self.root,{'session_id':'b','model':'claude-opus-5-5','effort':'xhigh','usage':{'input_tokens':3,'output_tokens':4}},'build')
        report=usage.report(self.root);self.assertEqual(report['sessions'][sid]['tokens']['inputTokens'],15)
        self.assertEqual(report['sessions']['b']['provider'],'claude');self.assertEqual(report['sessions']['b']['role'],'reviewer')
    def test_limits_unknown_stale_and_actual_batch(self):
        limits=check.load_settings(self.root)['usage'];now=1000
        self.assertTrue(usage.budget(self.root,'codex',1,limits,now).startswith('unknown'))
        usage.codex_limits(self.root,{'rateLimits':{'primary':{'windowDurationMins':10080,'usedPercent':85,'resetsAt':9999}}},now)
        self.assertEqual(usage.budget(self.root,'codex',1,limits,now),'ok')
        self.assertTrue(usage.budget(self.root,'codex',5,limits,now).startswith('stop:'))
        self.assertTrue(usage.budget(self.root,'codex',1,limits,now+301).startswith('unknown'))
    def test_claude_unified_windows_shape(self):
        usage.claude_review(self.root,{'session_id':'b','model':'claude-opus-5-5','effort':'xhigh','usage':{},'rate_limits':[{'unifiedWindows':{'five_hour':{'utilization':.5,'resetsAt':9999999999}}}]},'plan')
        self.assertEqual(usage.report(self.root)['windows']['claude_300']['used'],50)

class Protocol(unittest.TestCase):
    def test_completion_can_arrive_before_start_response(self):
        server=rpc.AppServer.__new__(rpc.AppServer);server.queue=queue.Queue();server.responses={};server.completed={};server.sequence=0;server.event_handler=lambda e:None;server.send=lambda e:None;server.request_handler=None
        server.queue.put({'method':'turn/completed','params':{'turn':{'id':'t','status':'completed'}}})
        server.queue.put({'id':1,'result':{'turn':{'id':'t'}}})
        self.assertEqual(server.call('turn/start',{})['turn']['id'],'t')
        self.assertEqual(server.wait_turn('t')['status'],'completed')

class Controller(Repo):
    def test_question_pending_and_real_answer_recorded(self):
        controller=run.Controller(self.root)
        with patch('sys.stdin.isatty',return_value=False),self.assertRaises(run.Pending):controller.question('Approve scope?',['approve','stop'])
        self.assertEqual(json.loads(controller.path.read_text())['pending']['question'],'Approve scope?')
        pending_id = controller.state['pending']['id']
        resumed=run.Controller(self.root,input_fn=lambda q,o:'stop');resumed.recover()
        text=(self.root/resumed.state['answers'][0]).read_text();self.assertIn('**Answer:** stop',text);self.assertIn('Approve scope?',text)
        self.assertIn(pending_id, text)
        self.assertEqual(resumed.state['question_receipts'][pending_id]['choice'], 'stop')
    def test_permission_never_auto_approves(self):
        controller=run.Controller(self.root,input_fn=lambda q,o:'something else')
        self.assertEqual(controller.request('item/commandExecution/requestApproval',{'command':'x'}),{'decision':'cancel'})
        with self.assertRaises(ValueError):controller.request('unknown/approval',{})
    def test_guided_continuations_start_independent_threads(self):
        owner=self;calls=[];counter=[]
        class Fake:
            def __init__(self,root,event_handler,request_handler):self.events=event_handler;self.requests=request_handler
            def __enter__(self):return self
            def __exit__(self,*args):pass
            def initialize(self):pass
            def call(self,method,params,**kwargs):
                calls.append((method,params))
                if method=='thread/start':counter.append(1);return {'thread':{'id':str(uuid.UUID(int=len(counter)))},'model':params['model'],'reasoningEffort':params['config']['model_reasoning_effort']}
                if method=='turn/start':return {'turn':{'id':'turn'}}
                return {}
            def wait_turn(self,ident,timeout=None):
                context = state.context(owner.root)
                if len(counter)==1:
                    path = context.paths['intake']
                    owner.write(path, (owner.root/path).read_text().replace('status: open', 'status: done'))
                else:owner.write(context.paths['spec'],SPEC)
                owner.commit()
                self.events({'method':'item/completed','params':{'item':{'type':'agentMessage','text':json.dumps({'status':'done','summary':'fixture completed'})}}})
                return {'status':'completed'}
        def unexpected_question(question, options):
            self.fail('Unexpected question: ' + question)
        for _ in range(2):
            controller = run.Controller(self.root, server_factory=Fake, input_fn=unexpected_question, output=lambda *a, **k: None)
            self.assertEqual(controller.run(argument='PRIVATE_ROUGH_ARGUMENT_SENTINEL'), 'paused')
        starts = [params for method, params in calls if method == 'thread/start']
        self.assertEqual(len(starts), 2)
        for params in starts:
            self.assertCountEqual([tool['name'] for tool in params['dynamicTools']], ['amc_ask_user', 'amc_usage'])
        self.assertFalse(any('resume' in method or 'fork' in method for method,_ in calls))
        self.assertEqual([len(p['input']) for m,p in calls if m=='turn/start'],[1,1])
        prompts=[p['input'][0]['text'] for m,p in calls if m=='turn/start']
        self.assertIn('PRIVATE_ROUGH_ARGUMENT_SENTINEL',prompts[0]);self.assertNotIn('PRIVATE_ROUGH_ARGUMENT_SENTINEL',prompts[1])
        for prompt in prompts:
            self.assertIn('At every stage end, including a saved stop that returns paused, finish all workers, '
                          'save a committed handoff and release the stage lock. Return only the required outcome JSON.', prompt)
    def test_no_progress_stops_and_preserves_dirty_work(self):
        controller=run.Controller(self.root,input_fn=lambda q,o:'keep and resume')
        self.write('user.txt','do not discard');controller.recover()
        self.assertEqual((self.root/'user.txt').read_text(),'do not discard')
        self.assertTrue(controller.state['kept_dirty'])

    def test_unanswered_retired_question_expires_before_dirty_work_decision(self):
        old = run.questions.pending('Old unanswered question?', ['Yes'], {}, kind='policy', durable=False)
        controller = run.Controller(self.root)
        controller.state = {'state':'pending', 'pending':old}
        controller.save()
        self.write('draft.txt', 'unfinished work')
        with patch('sys.stdin.isatty', return_value=False), self.assertRaises(run.Pending):
            controller.recover()
        resumed = run.Controller(self.root, input_fn=lambda *_:'keep and resume')
        self.assertEqual(resumed.state['expired_questions'], [old])
        self.assertEqual(resumed.state['pending']['options'], ['keep and resume', 'stop'])
        resumed.recover()
        self.assertEqual(resumed.state['expired_questions'], [old])
        self.assertNotIn(old['id'], resumed.state['question_receipts'])
        self.assertTrue(resumed.state['kept_dirty'])
        self.assertEqual((self.root/'draft.txt').read_text(), 'unfinished work')

    def test_stale_lock_recovery_displays_old_and_current_records(self):
        lock = state.common_dir(self.root) / check.RUN_LOCK
        for record in ('Codex reviewer settings migration\n', '{"what":"wave","pid":42}\n',
                       '{"time":"2026-11-28T12:00:00+00:00","what":"wave"}\n'):
            with self.subTest(record=record):
                lock.write_text(record)
                controller = run.Controller(self.root)
                with patch.object(controller, 'question', return_value={'choice': 'stop'}) as ask:
                    with self.assertRaisesRegex(run.Pending, 'Held run lock preserved'):
                        controller.recover()
                    self.assertIn(record, ask.call_args.args[0])
                    self.assertEqual(lock.read_text(), record)
                    ask.return_value = {'choice': 'release verified stale lock'}
                    controller.recover()
                    self.assertFalse(lock.exists())

    def test_retired_answer_kept_through_worker_lock_and_dirty_record_recovery(self):
        name = 'docs/supporting/project-decisions/old.md'
        self.write(name, 'unfinished decision file')
        old = run.questions.pending('Old recovery question?', ['Keep'], {}, kind='policy-recovery',
                                    durable=False, record=name)
        old['received'] = run.questions.answer(old, ' Keep ')
        lock = state.common_dir(self.root) / 'amc-run.lock'
        for location in ('pending', 'policy_pending'):
            with self.subTest(location=location):
                controller = run.Controller(self.root)
                controller.state = {'thread':'prior-thread', 'state':'saved'}
                lock.write_text('prior stage')
                expected = ['release verified stale lock', 'keep and resume']
                if location == 'pending':
                    expected.insert(0, 'workers stopped; resume')
                else:
                    # The old controller parked this question while awaiting lock confirmation.
                    with patch('sys.stdin.isatty', return_value=False), self.assertRaises(run.Pending):
                        controller.recover()
                    lock_question_id = controller.state['pending']['id']
                controller.state[location] = old
                controller.save()
                with patch('sys.stdin.isatty', return_value=False), self.assertRaises(run.Pending):
                    controller.recover()
                self.assertEqual(controller.state['expired_questions'], [old])
                self.assertEqual(controller.state['pending']['options'][0], expected[0])
                if location == 'policy_pending':
                    self.assertEqual(controller.state['pending']['id'], lock_question_id)
                self.assertEqual(lock.read_text(), 'prior stage')

                asked = []
                def confirm(question, options):
                    asked.append(options[0])
                    return options[0]
                resumed = run.Controller(self.root, input_fn=confirm)
                resumed.recover()
                self.assertEqual(asked, expected)
                saved = json.loads(resumed.path.read_text())
                self.assertEqual(saved['expired_questions'], [old])
                self.assertNotIn(old['id'], saved['question_receipts'])
                self.assertIsNone(saved['pending'])
                self.assertNotIn('policy_pending', saved)
                self.assertFalse(lock.exists())
                self.assertEqual((self.root/name).read_text(), 'unfinished decision file')
                self.assertEqual(self.git('ls-files', '--', name), '')

class ReviewFixes(Repo):
    def test_scoped_diff_and_main_checkout_evidence(self):
        self.write('allowed.py','before\n');self.write('sibling.py','before\n');self.commit();base=self.git('rev-parse','HEAD')
        self.write('allowed.py','approved fix\n');self.write('sibling.py','unrelated sibling change\n');self.commit()
        bundle,revisions,inputs=review.evidence(self.root,['allowed.py'],base,diff_paths=['allowed.py'])
        self.assertIn('approved fix',bundle);self.assertNotIn('unrelated sibling change',bundle)
        self.assertEqual(revisions['base'],base);self.assertEqual(inputs[0]['hash'],hashlib.sha256((self.root/'allowed.py').read_bytes()).hexdigest())
        work=self.root/'.git/worktree';self.git('worktree','add','-qb','fixture-brief',str(work))
        self.write('docs/supporting/gate.md','committed main gate');self.commit()
        bundle,_,_=review.evidence(work,[str(self.root/'docs/supporting/gate.md')])
        self.assertIn('committed main gate',bundle)
        with self.assertRaises(ValueError):review.evidence(work,[],base)
    def test_metadata_is_required_and_recorded_automatically(self):
        from test_review_policy import routed_fixture
        manage.initialize(self.root)
        self.start_fixture()
        result,metadata,instructions=routed_fixture(self.root,revisions={'base':'a','head':'b'})
        reply=self.root/'reply.json';reply.write_text(json.dumps(result))
        prompt=self.root/'prompt.txt';prompt.write_text(instructions)
        meta=self.root/'meta.json';meta.write_text(json.dumps(metadata))
        out=self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md'
        argv=['review',str(reply),'--prompt',str(prompt),'--out',str(out),'--summary','test','--lap','1']
        with self.assertRaises(SystemExit):check.main(argv)
        self.assertEqual(check.main(argv+['--meta',str(meta),'--reviewed','b']),0)
        text=out.read_text()
        for field in ['reviewer_model: gpt-6.1-sol','reviewer_effort: xhigh',
                      'codex_session: '+metadata['session_id'],'reviewed_head: b','bundle_hash: '+metadata['bundle_hash']]:
            self.assertIn(field,text)
        self.assertTrue(out.with_suffix('.meta.json').exists())
    def test_foreign_spec_on_main_invalidates_phase_grant(self):
        self.spec();self.grant();config=state.settings(self.root);self.git('switch','-qc','amc/d0001/phase-1')
        self.git('switch','-q','main');self.write(f'{FIXTURE_BASE}/spec.md',SPEC+'Changed approved scope.\n');self.commit();self.git('switch','-q','amc/d0001/phase-1')
        self.assertFalse(state.grant_valid(self.root,config,1))
    def test_shared_receipt_revocation_reaches_other_branch(self):
        self.spec();self.grant();config=state.settings(self.root);self.git('switch','-qc','amc/d0001/phase-1')
        self.git('switch','-q','main');state.revoke(self.root);self.git('switch','-q','amc/d0001/phase-1')
        self.assertFalse(state.grant_valid(self.root,config,1))
    def test_shared_only_project_keeps_its_active_host(self):
        self.spec();self.write('amc.json','{"stops": ["plan", "merge"]}');self.commit()
        self.assertEqual(state.settings(self.root)['active_host'],'claude')
        with self.assertRaises(ValueError):run.Controller(self.root).run()
    def test_authorize_rejects_agent_session(self):
        self.spec()
        with patch.dict(os.environ,{'CODEX_THREAD_ID':'synthetic-agent'}),self.assertRaisesRegex(ValueError,'own terminal'):
            manage.authorize(self.root)
    def test_telemetry_error_and_invalid_tool_do_not_abort_turn(self):
        controller=run.Controller(self.root,output=lambda *a,**k:None);controller.state={'stage':'plan','phase':2}
        controller.event({'method':'thread/tokenUsage/updated','params':{}})
        self.assertTrue(controller.state['telemetry_warning'])
        answer=controller.request('item/tool/call',{'tool':'amc_usage','arguments':{'provider':'bad','count':0}})
        self.assertFalse(answer['success'])
        sid=str(uuid.UUID(int=1))
        controller.event({'method':'item/started','params':{'item':{'type':'subAgentActivity','kind':'started','agentThreadId':sid,'agentPath':'/root/amc_design_writer_plan','model':'gpt-6.1-sol','reasoningEffort':'high'}}})
        entry=usage.report(self.root)['sessions'][sid];self.assertEqual(entry['role'],'design_writer');self.assertEqual(entry['stage'],'plan phase 2')
    def test_recovery_confirmation_is_not_lost_without_terminal(self):
        c=run.Controller(self.root);c.state={'state':'interrupted','workers':{}};c.save()
        with patch('sys.stdin.isatty',return_value=False),self.assertRaises(run.Pending):c.recover()
        c=run.Controller(self.root)
        self.assertEqual(c.state['pending']['kind'],'recovery');self.assertTrue(c.state['recovery_required'])
        with patch('sys.stdin.isatty',return_value=False),self.assertRaises(run.Pending):c.recover()
    def test_malformed_sidecar_reports_fail(self):
        self.write('amc-codex.json','{bad json')
        self.assertEqual(check.main(['settings','--root',str(self.root)]),1)
    def test_status_reads_only_cached_windows(self):
        self.assertEqual(check.project_status(self.root)['usage'], {'windows': {}})
        self.start_fixture()
        sid = str(uuid.UUID(int=1))
        usage.register(self.root, sid, 'codex', 'builder', 'build phase 1', 'model')
        usage.codex_tokens(self.root, sid, {'inputTokens': 7})
        usage.windows(self.root, 'codex', [(10080, 12, 5000)], now=1000)
        output = self.root / 'status.json'
        command = ['--host', str(PACKAGE), 'status', '--root', str(self.root), '--out', str(output)]
        with (patch.object(check.HOST_MODULE, 'usage_status', wraps=check.HOST_MODULE.usage_status) as hook,
              patch.object(usage, 'refresh_sessions', side_effect=AssertionError('unexpected refresh')),
              patch.object(usage, 'coverage', side_effect=AssertionError('unexpected coverage')),
              patch.object(usage, 'report', side_effect=AssertionError('unexpected report'))):
            self.assertEqual(check.main(command), 0)
            hook.assert_called_once_with(self.root)
            reading = {'used': 12, 'resets': 5000, 'measured_at': 1000}
            self.assertEqual(json.loads(output.read_text())['usage'], {'windows': {'codex_10080': reading}})
            hook.reset_mock()
            self.assertEqual(check.main(command + ['--compact']), 0)
            hook.assert_not_called()
        compact = json.loads(output.read_text())
        self.assertNotIn('usage', compact)
        self.assertEqual(compact['deliverable'], {'id': 'd0001', 'title': 'Fixture'})
        self.assertEqual(compact['deliverables'], [dict(compact['deliverable'], complete=False)])

class FinalReviewFixes(Repo):
    def test_dirty_guided_revokes_before_refusing_commit(self):
        self.spec();self.grant();self.write('user-work.txt','preserve')
        result=subprocess.run([sys.executable,str(PACKAGE/'scripts/amc_manage.py'),'--root',str(self.root),'guided'],capture_output=True,text=True)
        self.assertEqual(result.returncode,1);self.assertFalse(state.grant_valid(self.root,state.settings(self.root),1))
        self.assertEqual((self.root/'user-work.txt').read_text(),'preserve')
    def test_subset_starts_at_first_remaining_phase(self):
        self.spec()
        with self.assertRaisesRegex(ValueError,'first unfinished'):self.grant([2])
        self.write(f'{FIXTURE_BASE}/phase-1/closeout.md','---\ntype: closeout\nsummary: done\nphase: 1\n---\n');self.commit();self.grant()
        self.assertEqual(state.settings(self.root)['grant']['phases'],[2])
    def test_changed_spec_pauses_without_starting_a_model(self):
        self.spec();self.grant();self.write(f'{FIXTURE_BASE}/spec.md',SPEC+'Approved changed scope.\n');self.commit();messages=[]
        controller=run.Controller(self.root,server_factory=lambda *a,**k:self.fail('must not launch'),output=lambda text:messages.append(text))
        self.assertEqual(controller.run(),'paused');self.assertIn('spec changed',messages[-1]);self.assertIn('guided',messages[-1])
    def test_raw_bundle_is_private(self):
        self.start_fixture()
        manage.initialize(self.root)
        from amc_evidence import Execution
        attempt=Execution(self.root,'scratch','fixture',public=False)
        self.write('prompt.txt','Review instructions')
        reply={'verdict':'ready','resolved':[],'findings':[]};meta={'provider':'claude','model':'claude-opus-5-5','effort':'xhigh','session_id':'synthetic','usage':{},'rate_limits':[],'inputs':[],'bundle_hash':'test','revisions':None}
        meta['attempt_dir']=str(attempt.path)
        out=attempt.path/'reply.json'
        with patch.object(review,'review',return_value=(reply,meta,'private bundle')):
            self.assertEqual(review.main(['--root',str(self.root),'--prompt',str(self.root/'prompt.txt'),'--out',str(out)]),0)
        self.assertEqual(Path(str(out)+'.prompt.txt').stat().st_mode & 0o777,0o600)
    def test_actual_model_mismatch_stops_before_turn(self):
        self.start_fixture()
        owner=self
        class Fake:
            def __init__(self,*a,**k):pass
            def __enter__(self):return self
            def __exit__(self,*a):pass
            def initialize(self):pass
            def call(self,method,params,**kwargs):
                if method=='thread/start':return {'thread':{'id':'synthetic'},'model':'unexpected','reasoningEffort':'high'}
                if method=='turn/start':owner.fail('must not execute on an unexpected model')
                return {}
        with self.assertRaisesRegex(ValueError,'Native model/effort'):
            run.Controller(self.root,server_factory=Fake,output=lambda *a,**k:None).run()

def read_only_lock_stream(fd, mode):
    """Make the real lock-record write fail while retaining normal descriptor cleanup."""
    return open(fd, 'r')


if __name__=='__main__':unittest.main()
