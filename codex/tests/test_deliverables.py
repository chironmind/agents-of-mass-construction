"""Codex deliverable adoption, including a complete phase chain in deliverable B."""
import json
import uuid
from types import SimpleNamespace
from unittest.mock import patch

from test_runtime import Repo, SPEC, BRIEF, manage, run, state, check, usage
import amc_questions as questions


class DeliverableRuntime(Repo):
    ask_to_proceed = {'tool': 'amc_ask_user', 'arguments': {
        'question': 'Proceed?', 'inputs': [], 'choices': [
            {'id': 'proceed', 'label': 'Proceed', 'description': 'Continue this stage.', 'aliases': []}]}}

    def setUp(self):
        super().setUp(); manage.initialize(self.root)

    def start(self, title):
        check.start_deliverable(self.root, title, title.lower(), title + ' rough idea')
        return state.context(self.root)

    def spec_for(self, ctx):
        self.write(ctx.paths['intake'], '---\ntype: intake\nsummary: Fixture\nstatus: done\n---\n')
        self.write(ctx.paths['spec'], SPEC.replace('[first, second]', '[next]'))
        if self.git('status', '--porcelain'): self.commit()

    def finish(self, ctx):
        self.spec_for(ctx)
        self.write(ctx.phase(1) + '/closeout.md', '---\ntype: closeout\nsummary: Done\nphase: 1\n---\n')
        self.commit()

    def next_delivery_after_saved_chain(self, explicit_complete):
        first=self.start('First');self.spec_for(first)
        self.write(first.paths['spec'],SPEC);self.commit()
        controller=run.Controller(self.root,input_fn=lambda *a:'guided',output=lambda *a:None)
        controller.pin_context()
        self.assertEqual(controller.chain_boundary(check.project_status(self.root)),'run')
        self.write(first.phase(1)+'/closeout.md','---\ntype: closeout\nsummary: Done\nphase: 1\n---\n');self.commit()
        if explicit_complete:
            # A scripted completed stage, without launching a native worker.
            controller.dispatched=1
            self.assertEqual(controller.chain_boundary(check.project_status(self.root)),'done')
        # The remaining guided stage can finish outside this stopped controller.
        self.write(first.phase(2)+'/closeout.md','---\ntype: closeout\nsummary: Done\nphase: 2\n---\n');self.commit()
        old=json.loads(controller.path.read_text())
        self.assertEqual(old['state'],'saved')
        self.assertEqual(old['chain'].get('complete',False),explicit_complete)
        preserved={path:(self.root/path).read_bytes() for path in
                   (first.paths['intake'],first.paths['spec'],first.phase(1)+'/closeout.md',first.phase(2)+'/closeout.md')}
        second=self.start('Second')
        self.assertNotEqual(first.id,second.id)
        self.assertFalse((self.root/second.phase(1)/'closeout.md').exists())
        resumed=run.Controller(self.root,input_fn=lambda *a:self.fail('settled chain needs no answer'),output=lambda *a:None)
        self.assertEqual(resumed.run(pbbm=True),'paused')
        self.assertEqual(resumed.dispatched,0)
        self.assertEqual(resumed.state['deliverable'],second.id)
        self.assertEqual(resumed.state['previous_controller']['deliverable'],first.id)
        self.assertEqual(resumed.state['previous_controller']['chain'],old['chain'])
        self.assertNotIn('chain',resumed.state)
        self.assertEqual({path:(self.root/path).read_bytes() for path in preserved},preserved)

    def test_complete_guided_chain_does_not_block_the_next_delivery(self):
        self.next_delivery_after_saved_chain(True)

    def test_closed_origin_phase_settles_unmarked_chain_after_next_start(self):
        self.next_delivery_after_saved_chain(False)

    def test_grants_questions_reviews_and_markers_do_not_cross_deliverables(self):
        a = self.start('First'); self.spec_for(a); self.grant()
        config = state.settings(self.root)
        self.assertTrue(state.grant_valid(self.root, config, 1))
        self.assertEqual(config['grant']['deliverable'], a.id)
        self.assertEqual(config['grant']['host'], 'codex')
        unscoped = dict(config['grant'])
        del unscoped['deliverable']
        self.assertFalse(state.grant_valid(self.root, dict(config, grant=unscoped), 1))
        pending = questions.scope(self.root, 'stage', 'Approve?')
        scope = __import__('amc_review').subject_scope(self.root, 'spec')
        self.assertEqual(scope['deliverable'], a.id)
        self.finish(a); b = self.start('Second'); self.spec_for(b)
        self.assertFalse(state.grant_valid(self.root, config, 1))
        self.assertNotEqual(pending, questions.scope(self.root, 'stage', 'Approve?'))
        self.assertEqual(__import__('amc_review').subject_scope(self.root, 'spec')['lap'], 1)
        self.assertNotEqual(a.run_root, b.run_root)
        # Historical pending transport evidence must not masquerade as B's lap 1.
        self.write('docs/supporting/temp/amc/review-old/manifest.json',json.dumps({
            'kind':'review','state':'validated','review_scope':{'subject':'spec','lap':1,'deliverable':a.id}}))
        self.assertEqual(__import__('amc_review').subject_scope(self.root, 'spec')['lap'],1)

    def test_completed_revision_is_preserved_without_reopening(self):
        ctx = self.start('First'); self.finish(ctx)
        before = (self.root/ctx.paths['spec']).read_bytes()
        controller = run.Controller(self.root, output=lambda *a:None)
        self.assertEqual(controller.run('Add another phase', pbbm=True), 'paused')
        self.assertNotIn('revision', controller.state)
        self.assertEqual((self.root/ctx.paths['spec']).read_bytes(), before)
        records = list((self.root/'docs/supporting/project-decisions').glob('unapplied-*.md'))
        self.assertEqual(len(records), 1)
        self.assertIn('Add another phase', records[0].read_text())

    def test_pbbm_before_first_intake_preserves_the_requested_change(self):
        controller = run.Controller(self.root, input_fn=lambda *_: self.fail('Unexpected question'))
        self.assertEqual(controller.run('Keep this idea', pbbm=True), 'paused')
        self.assertEqual(controller.dispatched, 0)
        self.assertFalse(controller.state.get('workers'))
        self.assertIsNone(state.deliverable_id(self.root))
        self.assertFalse((self.root / check.amc_context.INDEX).exists())
        record, = (self.root / 'docs/supporting/project-decisions').glob('unapplied-*.md')
        saved = self.git('show', 'HEAD:' + record.relative_to(self.root).as_posix())
        self.assertIn('Start the first deliverable with $amc:intake', saved)
        self.assertIn('Deliverable: none', saved)
        self.assertIn('Keep this idea', saved)

    def test_old_unscoped_stage_question_expires_before_and_after_intake(self):
        for first_intake in (False, True):
            with self.subTest(first_intake=first_intake):
                if first_intake:
                    self.start('First')
                old = {'id': 'old', 'question': 'Approve?', 'options': ['approve'], 'durable': True}
                controller = run.Controller(self.root, input_fn=lambda *_: self.fail('Expired question was asked'))
                controller.state['pending'] = old
                with self.assertRaisesRegex(run.Pending, 'Legacy question'):
                    controller.question('Approve?', ['approve'])
                saved = json.loads(controller.path.read_text())
                self.assertEqual(saved['expired_questions'][-1], old)
                self.assertIsNone(saved['pending'])
                self.assertFalse(saved.get('answers'))

    def test_routing_stop_saves_request_without_recovery_prompt(self):
        self.start('First')
        controller = run.Controller(self.root, input_fn=lambda *_: 'Stop')
        controller.pin_context()
        self.assertEqual(controller.route_input('Second request', False), ('paused', ''))
        self.assertEqual(json.loads(controller.path.read_text())['state'], 'saved')
        paused = run.Controller(self.root, input_fn=lambda *_: self.fail('Unexpected recovery prompt'))
        paused.recover()
        self.assertIn('Second request', self.git('show', 'HEAD'))

    def test_external_first_start_recovers_unpinned_interruption(self):
        controller = run.Controller(self.root)
        controller.pin_context()
        controller.state.update(state='interrupted')
        controller.save()
        prior = controller.state.copy()
        first = self.start('First')
        asked = []
        def answer(text, options):
            asked.append(text)
            return 'workers stopped; resume'
        resumed = run.Controller(self.root, input_fn=answer)
        self.assertEqual(resumed.run(pbbm=True), 'paused')
        self.assertEqual(resumed.state['deliverable'], first.id)
        self.assertEqual(resumed.state['previous_controller'], prior)
        self.assertEqual(len(asked), 1)
        self.assertIn('workers have stopped', asked[0])

    def test_unpinned_first_start_keeps_live_state_and_declined_recovery(self):
        self.start('First')
        controller = run.Controller(self.root)
        for fields in ([{key: {'id':'live'}} for key in ('workers', 'stage_pending', 'resume_pending',
                              'control_pending', 'stage', 'thread', 'revision', 'chain', 'wave_gate')] +
                       [{'recovery_required':True}, {'pending':{'kind':'stage'}}, {'deliverable':'d0002'},
                        {'deliverable':{'id':'old'}}]):
            with self.subTest(fields=fields):
                controller.state = dict({'state':'running', 'deliverable':None}, **fields)
                controller.save()
                before = controller.path.read_bytes()
                with self.assertRaises(ValueError):
                    controller.pin_context()
                self.assertEqual(controller.path.read_bytes(), before)
        prior = {'state':'running', 'deliverable':None}
        controller.state = prior.copy()
        controller.save()
        declined = run.Controller(self.root, input_fn=lambda *_: 'stop')
        with self.assertRaisesRegex(run.Pending, 'Recovery not confirmed'):
            declined.run(pbbm=True)
        saved = json.loads(declined.path.read_text())
        self.assertEqual(saved['previous_controller'], prior)
        self.assertTrue(saved['recovery_required'])
        self.assertEqual(declined.dispatched, 0)
        asked = []
        def disconnect(question, choices):
            asked.append(question)
            raise EOFError('Disconnected')
        disconnected = run.Controller(self.root, input_fn=disconnect)
        with self.assertRaises(EOFError):
            disconnected.run(pbbm=True)
        saved = json.loads(disconnected.path.read_text())
        self.assertEqual(saved['previous_controller'], prior)
        self.assertTrue(saved['recovery_required'])
        self.assertEqual(saved['pending']['question'], asked[0])
        self.assertEqual(disconnected.dispatched, 0)
        retried = run.Controller(self.root, input_fn=lambda text, _: asked.append(text) or 'stop')
        with self.assertRaisesRegex(run.Pending, 'Recovery not confirmed'):
            retried.run(pbbm=True)
        self.assertEqual(asked, [asked[0], asked[0]])
        self.assertEqual(retried.dispatched, 0)
        self.assertEqual(json.loads(retried.path.read_text())['previous_controller'], prior)

    def test_same_id_checkpoint_preserves_the_stage(self):
        first = self.start('First')
        controller = run.Controller(self.root)
        saved = {'revision': {'request': 'change'}, 'wave_gate': {'wave': 1}, 'question_receipts': {'q': 'reply'}}
        controller.state.update(saved, deliverable=first.id)
        controller.pin_context()
        self.assertEqual(controller.state['deliverable'], first.id)
        for key, value in saved.items():
            self.assertEqual(controller.state[key], value)
        self.assertNotIn('previous_controller', controller.state)

    def test_resume_keeps_unfinished_controller_in_its_own_checkout(self):
        first = self.start('First')
        self.finish(first)
        self.start('Second')
        idea = {'pending': {'kind': 'intake-idea', 'id': 'idea'}}
        for active in ({'state': 'running'}, {'state': 'interrupted'}, {'workers': {'worker': 'build'}},
                       {'pending': {'id': 'open'}}, {'recovery_required': True},
                       dict(idea, workers={'worker': 'build'}), dict(idea, recovery_required=True),
                       dict(idea, stage_pending={'id': 'stage'}), dict(idea, resume_pending={'id': 'resume'}),
                       dict(idea, control_pending={'id': 'control'})):
            with self.subTest(active=active):
                controller = run.Controller(self.root)
                saved = dict(active, deliverable=first.id)
                controller.state = saved.copy()
                controller.save()
                with self.assertRaisesRegex(ValueError, first.id):
                    controller.pin_context()
                self.assertEqual(json.loads(controller.path.read_text()), saved)

    def test_object_shaped_binding_shelves_settled_work_and_refuses_unfinished_work(self):
        first = self.start('First')
        controller = run.Controller(self.root)
        saved = {'deliverable': {'id': first.id}, 'state': 'saved', 'answers': ['old']}
        controller.state = saved.copy()
        controller.save()
        controller.pin_context()
        self.assertEqual(controller.state['previous_controller'], saved)
        self.assertEqual(controller.state['deliverable'], first.id)
        self.assertNotIn('answers', controller.state)
        for active in ({'state': 'interrupted'}, {'state': 'pending', 'pending': {'kind': 'intake-idea'}}):
            with self.subTest(active=active):
                controller.state = dict(saved, **active)
                controller.save()
                before = controller.path.read_bytes()
                with self.assertRaises(ValueError) as error:
                    controller.pin_context()
                self.assertIn(f'Finish the controller in {controller.path} with the installation that saved it',
                              str(error.exception))
                self.assertEqual(controller.path.read_bytes(), before)

    def test_controller_start_shelves_previous_answers_and_revision(self):
        first = self.start('First')
        self.finish(first)
        controller = run.Controller(self.root)
        self.assertEqual(controller.run(pbbm=True), 'done')
        baseline = controller.state['archive_baseline']
        controller.state.update(answers=['old'], kept_dirty=True, revision={'complete': True})
        controller.answers.append('old')
        self.assertEqual(controller.route_input('Another idea', False), (None, 'Another idea'))
        self.assertEqual(controller.state['previous_controller']['answers'], ['old'])
        self.assertEqual(controller.state['deliverable'], 'd0002')
        self.assertEqual(set(controller.state), {'previous_controller', 'pid', 'deliverable', 'archive_baseline'})
        self.assertEqual(controller.state['archive_baseline'], baseline)
        self.assertEqual(controller.answers, [])

    def test_plain_run_asks_before_first_intake(self):
        asked = []
        def answer(question, options):
            asked.append(question)
            return 'First idea'
        controller = run.Controller(self.root, input_fn=answer)
        # Stop at the native dispatch boundary after the real start.
        with patch.object(controller, 'server_factory', side_effect=RuntimeError('native dispatch')):
            with self.assertRaisesRegex(RuntimeError, 'native dispatch'):
                controller.run()
        self.assertEqual(asked, ['What would you like this deliverable to achieve?'])
        self.assertEqual(controller.state['deliverable'], 'd0001')
        self.assertIn('First idea', (self.root / state.context(self.root).paths['intake']).read_text())
        self.assertEqual(len(list((self.root / 'docs/supporting/project-decisions').glob('*.md'))), 1)

    def test_resume_after_start_committed_before_controller_rebind(self):
        controller = run.Controller(self.root, input_fn=lambda *_: 'A new idea')
        with patch.object(controller, 'new_delivery', side_effect=OSError('after start commit')):
            with self.assertRaisesRegex(OSError, 'after start commit'):
                controller.run(intake=True)
        head = self.git('rev-parse', 'HEAD')
        self.assertEqual(self.git('log', '-1', '--format=%s'), 'intake: start deliverable d0001')
        resumed = run.Controller(self.root, input_fn=lambda *_: self.fail('Repeated idea question'))
        self.assertEqual(resumed.run(pbbm=True), 'paused')
        self.assertEqual(resumed.state['deliverable'], 'd0001')
        self.assertEqual(self.git('rev-parse', 'HEAD'), head)
        self.assertNotIn('answers', resumed.state)

    def test_refused_start_names_the_saved_idea_and_explicit_retry_reuses_it(self):
        self.git('switch', '-qc', 'topic')
        controller = run.Controller(self.root, input_fn=lambda *_: 'Recorded idea')
        with self.assertRaisesRegex(ValueError, 'clean main.*Idea saved in') as error:
            controller.run(intake=True)
        record = str(error.exception).split('Idea saved in ')[1]
        self.assertIn('Recorded idea', self.git('show', 'HEAD:' + record))
        self.git('switch', '-q', 'main')
        self.git('merge', '--ff-only', 'topic')
        self.assertEqual(controller.run(pbbm=True), 'paused')
        self.assertIsNone(state.deliverable_id(self.root))
        self.assertEqual(controller.route_input('Recorded idea', False), (None, 'Recorded idea'))
        self.assertEqual(list((self.root/'docs/supporting/project-decisions').glob('*.md')), [self.root/record])

    def test_exit_before_start_commit_leaves_idea_for_explicit_retry(self):
        controller = run.Controller(self.root, input_fn=lambda *_: 'Retained idea')
        with patch.object(check, 'start_deliverable', side_effect=SystemExit):
            with self.assertRaises(SystemExit):
                controller.run(intake=True)
        self.assertIsNone(state.deliverable_id(self.root))
        self.assertEqual(self.git('log', '-1', '--format=%s'), 'intake: record next deliverable request')
        resumed = run.Controller(self.root, input_fn=lambda *_: self.fail('Unexpected implicit retry'))
        self.assertEqual(resumed.run(pbbm=True), 'paused')
        self.assertIsNone(state.deliverable_id(self.root))
        self.assertEqual(resumed.route_input('Retained idea', False), (None, 'Retained idea'))
        self.assertEqual(state.deliverable_id(self.root), 'd0001')
        self.assertEqual(len(list((self.root/'docs/supporting/project-decisions').glob('*.md'))), 1)

    def assert_external_start_retires_idea(self, controller, expected_old_id):
        with patch('sys.stdin.isatty', return_value=False), self.assertRaises(run.Pending):
            controller.run(intake=True)
        self.assertEqual(controller.state['pending']['kind'], 'intake-idea')
        self.assertEqual(controller.state['deliverable'], expected_old_id)
        new = self.start('External')
        for label in ('pending', 'running', 'interrupted'):
            with self.subTest(label=label):
                controller.state['state'] = label
                controller.save()
                resumed = run.Controller(self.root, input_fn=lambda *_: self.fail('Obsolete idea question'))
                self.assertEqual(resumed.run(pbbm=True), 'paused')
                self.assertEqual(resumed.state['deliverable'], new.id)
                self.assertEqual(resumed.state['previous_controller'], controller.state)
                self.assertIsNone(resumed.state.get('pending'))
                self.assertFalse(resumed.state.get('answers'))

    def test_external_start_retires_pre_intake_question(self):
        self.assert_external_start_retires_idea(run.Controller(self.root), None)

    def test_external_start_retires_next_idea_question_after_a_finished_stage(self):
        first = self.start('First')
        self.finish(first)
        controller = run.Controller(self.root)
        controller.pin_context()
        controller.state.update(stage='merge', state='complete')
        controller.save()
        self.assert_external_start_retires_idea(controller, first.id)

    def test_future_context_shapes_and_pre_intake_projection(self):
        import amc_sites as sites
        with patch.object(check, 'deliverable_context', return_value=None):
            self.assertIsNone(state.deliverable_id(self.root))
            self.assertIsNone(questions.scope(self.root, 'intake-idea', 'Idea?')['deliverable'])
            projection = sites.projection(self.root)
            self.assertEqual((projection['deliverable'], projection['history'], projection['stage']), (None, [], 'intake'))
            with self.assertRaisesRegex(ValueError, 'No deliverable yet'):
                state.approved_spec(self.root)
        delivery = self.start('First')
        slim = SimpleNamespace(**{key: getattr(delivery, key) for key in
                                  ('id', 'title', 'slug', 'base', 'paths', 'run_root')})
        with patch.object(check, 'deliverable_context', return_value=slim):
            controller = run.Controller(self.root)
            controller.pin_context()
            self.assertEqual(controller.state['deliverable'], delivery.id)
            self.assertIn(delivery.base, controller.prompt({'stage': 'intake', 'active_phase': None}, ''))

    def test_live_stage_requests_cannot_use_another_deliverable(self):
        first = self.start('First')
        self.finish(first)
        controller = run.Controller(self.root, input_fn=lambda *_: self.fail('Unexpected owner question'))
        controller.pin_context()
        controller.state['stage'] = 'plan'
        self.start('Second')
        for method in ('item/commandExecution/requestApproval', 'item/fileChange/requestApproval',
                       'item/permissions/requestApproval', 'item/tool/requestUserInput'):
            with self.subTest(method=method), self.assertRaisesRegex(ValueError, 'different deliverable'):
                controller.request(method, {})
        result = controller.request('item/tool/call', self.ask_to_proceed)
        self.assertFalse(result['success'])
        self.assertIn('different deliverable', result['contentItems'][0]['text'])
        self.assertNotIn('question_receipts', controller.state)

    def test_live_stage_accepts_same_deliverable_on_phase_branch_after_title_edit(self):
        first = self.start('First')
        responses = iter(['accept', 'accept', 'Proceed'])
        controller = run.Controller(self.root, input_fn=lambda *_: next(responses))
        controller.pin_context()
        controller.state['stage'] = 'plan'
        self.git('switch', '-qc', first.branch(1))
        permission = {'command': 'git status', 'cwd': str(self.root)}
        method = 'item/commandExecution/requestApproval'
        self.assertEqual(controller.request(method, permission), {'decision': 'accept'})
        index = self.root / check.amc_context.INDEX
        data = check.amc_context.parse_index(index.read_text())
        data['entries'][0]['title'] = 'Revised title'
        index.write_text(check.amc_context.render_index(data))
        self.commit()
        self.assertEqual(controller.request(method, permission), {'decision': 'accept'})
        result = controller.request('item/tool/call', self.ask_to_proceed)
        self.assertTrue(result['success'], result)
        reply = json.loads(result['contentItems'][0]['text'])
        self.assertEqual(reply['choice'], 'proceed')
        self.assertTrue(reply['scope_valid'])
        self.assertEqual(reply['provenance']['scope']['deliverable'], first.id)

    def test_usage_reports_omit_deliverable_and_preserve_historical_rows(self):
        old, new = str(uuid.uuid4()), str(uuid.uuid4())
        usage.register(self.root, old, 'codex', 'reviewer', 'spec', 'fixture')
        usage.codex_tokens(self.root, old, {'inputTokens': 19})
        alias = usage.register(self.root, '/root/old', 'codex', 'writer', 'spec', 'fixture')
        with usage.ledger(self.root) as ledger:
            ledger['sessions'][old]['deliverable'] = 'historical'
            ledger['registrations'][alias]['deliverable'] = 'historical'
        self.start('First')
        usage.register(self.root, old, 'codex', 'reviewer', 'spec', 'fixture')
        usage.register(self.root, new, 'codex', 'writer', 'spec', 'fixture')
        ledger = usage.read_ledger(self.root)
        self.assertNotIn('deliverable', ledger['sessions'][new])
        self.assertEqual(ledger['sessions'][old]['deliverable'], 'historical')
        for read_only in (True, False):
            report = usage.report(self.root, read_only=read_only, sessions=self.root / 'no-transcripts')
            self.assertNotIn('deliverable', report['sessions'][old])
            self.assertNotIn('deliverable', report['registrations'][alias])
            self.assertEqual(report['sessions'][old]['tokens']['inputTokens'], 19)
            self.assertEqual(report['registrations'][alias]['alias'], '/root/old')
            self.assertEqual(usage.read_ledger(self.root), ledger)

    def test_review_and_recovery_use_the_same_delivery_in_a_linked_checkout(self):
        import amc_review as review
        import amc_review_session as sessions
        first = self.start('First')
        self.finish(first)
        linked = state.common_dir(self.root) / 'linked-review'
        self.git('worktree', 'add', '--detach', str(linked))
        self.assertEqual(review.subject_scope(linked, 'spec')['deliverable'], first.id)
        self.start('Second')
        for action in (review.subject_scope, sessions.recover_pending):
            with self.subTest(action=action), self.assertRaisesRegex(ValueError, 'different deliverables'):
                action(linked, 'spec')

    def test_nested_native_fixture_review_records_in_its_own_ledger(self):
        from types import SimpleNamespace
        from test_review_policy import routed_fixture
        from amc_evidence import Execution
        import amc_review as review
        ctx=self.start('First');self.spec_for(ctx)
        reply,meta,prompt=routed_fixture(self.root)
        self.assertEqual(meta['review_scope']['deliverable'],ctx.id)
        scratch=Execution(self.root,'scratch','nested-lap',public=False).path
        state.atomic_json(scratch/'reply.json',reply);state.atomic_json(scratch/'meta.json',meta)
        (scratch/'prompt.md').write_text(prompt)
        out=self.root/ctx.paths['reviews']/'spec/lap-1.md'
        args=SimpleNamespace(reply=str(scratch/'reply.json'),meta=str(scratch/'meta.json'),prompt=str(scratch/'prompt.md'),
            out=str(out),summary='Nested native fixture',lap=1,phase=None,previous=None,
            reviewer=None,reviewer_session=None,codex_session=None,reviewed=None)
        self.assertEqual(review.record_lap(args,check),[])
        review.verify_lap(out,check)
        self.assertEqual(check.project_status(self.root)['reviews']['spec']['laps'],1)

    def test_deliverable_b_pbbm_uses_fresh_threads_and_one_wave_renewal(self):
        a = self.start('First'); self.finish(a)
        b = self.start('Second'); self.spec_for(b)
        owner = self; calls = []; threads = []; prompts = []; answers = []
        class Fake:
            def __init__(self, root, event_handler, request_handler):
                self.events, self.requests = event_handler, request_handler
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def initialize(self): pass
            def call(self, method, params, **kwargs):
                if method == 'thread/start':
                    ident = str(uuid.uuid4()); threads.append(ident)
                    return {'thread':{'id':ident}, 'model':params['model'],
                            'reasoningEffort':params['config']['model_reasoning_effort']}
                if method == 'turn/start':
                    prompts.append(params['input'][0]['text']); return {'turn':{'id':'fixture'}}
                return {}
            def wait_turn(self, ident, timeout=None):
                status = check.project_status(owner.root)
                stage = status['stage']; calls.append(stage); result = 'done'
                if stage in check.load_settings(owner.root)['stops']:
                    reply = self.requests('item/tool/call', {'tool':'amc_ask_user', 'arguments':{
                        'question':'Approve ' + stage + '?', 'options':['approve','stop']}})
                    owner.assertEqual(json.loads(reply['contentItems'][0]['text'])['answer'], 'approve')
                if stage == 'plan':
                    owner.git('switch', '-qc', b.branch(1))
                    owner.write(b.phase(1) + '/plan.md', '---\ntype: plan\nsummary: Fixture\nphase: 1\nstatus: approved\nui: no\n---\n')
                elif stage == 'briefs':
                    for wave in (1, 2): owner.write(b.phase(1) + f'/wave-{wave}/same.md', BRIEF.replace('wave: 1', f'wave: {wave}'))
                elif stage == 'build':
                    wave = run.current_wave(status)
                    path = b.phase(1) + f'/wave-{wave}/same.md'
                    owner.write(path, (owner.root/path).read_text().replace('status: approved','status: merged'))
                    owner.write(b.paths['handoff'], f'---\ntype: log\nsummary: {b.id} wave {wave} complete\n---\n')
                    result = 'renew' if wave == 1 else 'done'
                elif stage == 'merge':
                    owner.write(b.phase(1) + '/closeout.md', '---\ntype: closeout\nsummary: Done\nphase: 1\n---\n')
                else: owner.fail('Unexpected stage: ' + stage)
                owner.commit()
                if result == 'renew':
                    worktree = str(owner.root / '.git/brief')
                    owner.git('worktree', 'add', '-qb', f'amc/{b.id}/brief/phase-1/same', worktree)
                    with owner.assertRaisesRegex(ValueError, 'active brief worktree'):
                        run.validate_renewal(owner.root, status, check.project_status(owner.root),
                                             'HEAD^', state.spec_hash(owner.root))
                    owner.git('worktree', 'remove', worktree)
                if stage == 'merge':
                    owner.git('switch', '-q', 'main'); owner.git('merge', '--ff-only', b.branch(1))
                self.events({'method':'item/completed','params':{'item':{'type':'agentMessage',
                    'text':json.dumps({'status':result, 'summary':'Saved scoped fixture'})}}})
                return {'status':'completed'}
        def answer(question, options):
            answers.append(question)
            return 'keep guided' if 'Keep guided' in options else 'approve'
        controller = run.Controller(self.root, server_factory=Fake, input_fn=answer, output=lambda *a:None)
        self.assertEqual(controller.run(pbbm=True), 'done')
        self.assertEqual(calls, ['plan', 'briefs', 'build', 'build', 'merge'])
        self.assertEqual(len(set(threads)), 5)
        self.assertEqual(sum('Choose Approve one shot' in q for q in answers), 1)
        self.assertTrue(all(b.base in text and b.id in text for text in prompts))
        self.assertEqual(controller.state['deliverable'], b.id)
        self.assertTrue((self.root/a.phase(1)/'closeout.md').exists())
        self.assertEqual(check.project_status(self.root)['stage'], 'done')
