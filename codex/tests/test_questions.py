"""C2 decisions: real meanings, faithful words, bounded scope and interruption."""
import copy
import hashlib
import io
import json
import os
import pty
import select
import subprocess
import sys
import time
import tracemalloc
import unittest
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, PACKAGE, manage, run, state
import amc_questions as questions
from amc_pbbm import Relay
from amc_evidence import Execution


class Normalization(unittest.TestCase):
    def setUp(self):
        self.pending = questions.pending('Choose mode', questions.execution_choices(), {}, 'setup', ident='q')

    def test_human_label_unicode_whitespace_and_declared_aliases(self):
        for text in ('keep guided', '  KEEP\u2003guided\n', 'guided', 'configured approvals', 'keep-guided'):
            with self.subTest(text=text):
                result = questions.answer(self.pending, text)
                self.assertEqual(result['answer'], text)
                self.assertEqual(result['selected_option_id'], 'keep-guided')
        self.assertEqual(questions.answer(self.pending, 'one shot')['selected_option_id'], 'approve-one-shot')

    def test_conditions_punctuation_unknown_yes_and_conflicting_id_do_not_authorize(self):
        for text in ('yes', 'keep_guided', 'Keep guided!', 'Approve one shot after changing X', 'approve-one-shot, but only phase 1'):
            result = questions.answer(self.pending, dict(version=2, id='q', answer=text,
                selected_option_id='approve-one-shot', selection_source='native-id'))
            self.assertIsNone(result['selected_option_id'])
            self.assertEqual(result['selection_source'], 'free-text')
            self.assertEqual(result['answer'], text)
        conflict = dict(version=2, id='q', answer='Keep guided',
                        selected_option_id='approve-one-shot', selection_source='native-id')
        self.assertIsNone(questions.answer(self.pending, conflict)['selected_option_id'])

    def test_numbers_require_the_displayed_numbered_menu(self):
        self.assertIsNone(questions.answer(self.pending, '2')['selected_option_id'])
        self.pending['numbered'] = True
        result = questions.answer(self.pending, '2')
        self.assertEqual((result['selected_option_id'], result['selection_source']), ('keep-guided', 'number-match'))
        self.assertIsNone(questions.answer(self.pending, '02')['selected_option_id'])

    def test_invalid_mappings_fail_before_a_question_is_offered(self):
        cases = [
            ['Approve', ' approve '],
            [dict(id='a', label='First', description='', aliases=['same']),
             dict(id='b', label='Second', description='', aliases=[' SAME '])],
            [dict(id='a', label='First', description='', aliases=['x', ' X '])],
            ['2', 'different'],
            [dict(id='a', label='Missing fields')],
        ]
        for options in cases:
            with self.subTest(options=options), self.assertRaises(ValueError):
                questions.pending('Choose', options, {})

    def test_no_default_blank_or_array_answer(self):
        for value in ('', ' \n', None, [], ['Keep guided'], ['Keep guided', 'Stop']):
            with self.subTest(value=value), self.assertRaises(ValueError):
                questions.answer(self.pending, value)

    def test_stale_id_and_false_provenance_are_rejected(self):
        with self.assertRaises(ValueError): questions.answer(self.pending, {'id':'old', 'answer':'Keep guided'})
        value = dict(version=2, id='q', answer='Keep guided', selected_option_id='keep-guided', selection_source='number-match')
        with self.assertRaises(ValueError): questions.answer(self.pending, value)

    def test_legacy_joined_labels_never_gain_generated_ids_or_short_aliases(self):
        pending = {'id':'old', 'question':'Colour?', 'options':['Blue — Sky blue', 'Green — Grass green']}
        for text in ('Blue', 'option-1', '1', 'Blue — Sky blue after changing it'):
            self.assertIsNone(questions.answer(pending, {'id':'old','answer':text})['selected_option_id'])
        answer = questions.answer(pending, {'id':'old','answer':'Blue — Sky blue'})
        self.assertEqual(questions.selected_label(pending, answer), 'Blue — Sky blue')

    def test_walkthrough_is_distinct_from_approval(self):
        pending = questions.pending('Review this spec', [
            dict(id='approve', label='Approve', description='Accept the stated scope.', aliases=[]),
            dict(id='walkthrough', label='Walk me through it', description='Read-only explanation.', aliases=[])], {})
        self.assertEqual(questions.answer(pending, 'Walk me through it')['selected_option_id'], 'walkthrough')
        self.assertIsNone(questions.answer(pending, 'Walk me through it then approve')['selected_option_id'])


class ControllerDecisions(Repo):
    def setUp(self):
        super().setUp(); self.spec(); manage.initialize(self.root)

    def controller(self, callback=None):
        return run.Controller(self.root, input_fn=callback, output=lambda *a, **k: None)

    def test_native_labels_descriptions_and_original_id_are_kept_separately(self):
        controller = self.controller(lambda q, o: '  BLUE sample  ')
        result = controller.request('item/tool/requestUserInput', {'questions':[
            {'id':'native-q', 'question':'Which colour?', 'options':[
                {'label':'Blue sample','description':'The blue fixture'},
                {'label':'Green sample','description':'The green fixture'}]}]})
        self.assertEqual(result, {'answers':{'native-q':{'answers':['Blue sample']}}})
        text = (self.root/controller.state['answers'][0]).read_text()
        self.assertIn('**Answer:**   BLUE sample  ', text)
        provenance = json.loads(text.split('```amc-provenance\n')[1].split('\n```')[0])
        self.assertEqual(provenance['choices'][0]['description'], 'The blue fixture')
        self.assertEqual(provenance['choices'][0]['label'], 'Blue sample')
        self.assertEqual(provenance['context']['native_question_id'], 'native-q')

    def test_duplicate_native_question_ids_are_rejected_before_asking(self):
        controller = self.controller(lambda *a: self.fail('must not ask'))
        question = {'id':'same','question':'Choose','options':[]}
        with self.assertRaises(ValueError):
            controller.request('item/tool/requestUserInput', {'questions':[question,question]})

    def test_scope_change_keeps_raw_answer_without_selection(self):
        def reply(*args):
            self.write(f'{FIXTURE_BASE}/spec.md', (self.root/f'{FIXTURE_BASE}/spec.md').read_text()+'Changed requirement.\n')
            return 'approve'
        controller = self.controller(reply)
        response = controller.question('Approve scope?', ['approve','stop'])
        self.assertFalse(response['scope_valid'])
        self.assertIsNone(response['selected_option_id'])
        self.assertIsNone(response['choice'])
        self.assertIn('**Answer:** approve', (self.root/response['record']).read_text())

    def test_record_only_commit_does_not_change_document_scope(self):
        def reply(*args):
            self.write(f'{FIXTURE_BASE}/supporting/decisions/unrelated.md', 'Unrelated recorded note.\n'); self.commit()
            return 'approve'
        response = self.controller(reply).question('Approve scope?', ['approve','stop'])
        self.assertTrue(response['scope_valid'])
        self.assertEqual(response['choice'], 'approve')

    def test_declared_subject_and_relevant_inputs_bind_dynamic_question(self):
        for path in ('design/selection.md', 'docs/supporting/review/reply.json'):
            with self.subTest(path=path):
                self.write(path, 'original')
                def reply(*args):
                    self.write(path, 'changed')
                    return 'Keep guided'
                result = self.controller(reply).request('item/tool/call', {'tool':'amc_ask_user',
                    'arguments':{'question':'Approve this subject?', 'choices':questions.execution_choices(),
                                 'inputs':[path]}})
                response = json.loads(result['contentItems'][0]['text'])
                self.assertFalse(response['scope_valid'])
                self.assertIsNone(response['selected_option_id'])
                self.assertIn(path, response['provenance']['scope']['documents'])

    def test_implicit_native_scope_binds_supporting_subject(self):
        path = f'{FIXTURE_BASE}/design/architecture.md'
        self.write(path, 'original')
        def reply(*args):
            self.write(path, 'changed')
            return 'Approve'
        controller = self.controller(reply)
        with self.assertRaisesRegex(run.Pending, 'scope changed'):
            controller.request('item/tool/requestUserInput', {'questions':[
                {'id':'subject', 'question':'Approve design?', 'options':[
                    {'label':'Approve','description':'Accept the design'}]}]})
        self.assertIsNone(next(iter(controller.state['question_receipts'].values()))['choice'])

    def test_native_and_legacy_scope_bind_subjects_outside_docs(self):
        self.write('.gitignore', '/ignored/\n')
        for native in (True,False):
            for path in ('design/selection.md','src/product.py','ignored/subject.md'):
                with self.subTest(native=native,path=path):
                    self.write(path, 'original')
                    def reply(*args):self.write(path, 'changed');return 'Approve'
                    controller=self.controller(reply)
                    if native:
                        with self.assertRaisesRegex(run.Pending,'scope changed'):
                            controller.request('item/tool/requestUserInput',{'questions':[
                                {'id':'subject','question':'Approve subject?', 'options':[
                                    {'label':'Approve','description':'Accept subject'}]}]})
                        result=list(controller.state['question_receipts'].values())[-1]
                    else:
                        result=controller.question('Approve subject?',['Approve','Stop'])
                    self.assertFalse(result['scope_valid'])
                    self.assertIsNone(result['selected_option_id'])
                    self.assertIn(path,result['provenance']['scope']['documents'])

    def test_conditional_setup_surfaces_request_and_does_not_reprompt(self):
        raw='Approve one shot after changing X'
        calls=[]
        def answer(q,o):calls.append(q);return {'answer':raw}
        with self.assertRaises(ValueError) as error:
            manage.execution_choice(self.root,answer)
        self.assertIn(raw,str(error.exception))
        self.assertEqual(len(calls),1)
        record=next((self.root/'docs/supporting/project-decisions').glob('*.md'))
        self.assertIn('**Answer:** '+raw,record.read_text())
        self.assertIn('"selected_option_id": null',record.read_text())
        self.assertIn(str(record.relative_to(self.root)),str(error.exception))
        self.assertFalse(state.grant_valid(self.root,state.settings(self.root),1))
        self.assertEqual(self.git('status','--porcelain'),'')

    def test_implicit_scope_hashes_large_subject_with_bounded_memory(self):
        path=self.root/'large-subject.bin'; block=b'fixture-byte-data'*65536
        expected=hashlib.sha256()
        with path.open('wb') as handle:
            for _ in range(16):handle.write(block);expected.update(block)
        tracemalloc.start()
        try:
            scope=questions.scope(self.root,'stage','Approve subject?')
            _,peak=tracemalloc.get_traced_memory()
        finally:tracemalloc.stop()
        self.assertEqual(scope['documents']['large-subject.bin'],expected.hexdigest())
        self.assertLess(peak,4*1024*1024,'Scope hashing must not allocate the entire large subject')

    def test_input_paths_reject_escape_and_bind_missing_file_creation(self):
        for path in ('../outside', '/tmp/other', 'docs'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                questions.scope(self.root, 'stage', 'Approve?', inputs=[path])
        (self.root/'outside-link').symlink_to(self.root.parent)
        with self.assertRaises(ValueError):
            questions.scope(self.root, 'stage', 'Approve?', inputs=['outside-link/missing'])
        before = questions.scope(self.root, 'stage', 'Approve?', inputs=['new-subject.md'])
        self.write('new-subject.md', 'new subject')
        self.assertNotEqual(before, questions.scope(self.root, 'stage', 'Approve?', inputs=['new-subject.md']))

    def test_structured_dynamic_question_requires_inputs_before_asking(self):
        result = self.controller(lambda *a: self.fail('must not ask')).request('item/tool/call',
            {'tool':'amc_ask_user','arguments':{'question':'Approve?', 'choices':questions.execution_choices()}})
        self.assertFalse(result['success'])
        self.assertIn('explicit subject', result['contentItems'][0]['text'])

    def test_conflicting_native_choice_never_returns_raw_approval_label(self):
        controller = self.controller()
        first_ids = []
        def conflict(*args):
            ident = controller.state['pending']['id']; first_ids.append(ident)
            return dict(version=2, id=ident, answer='Approve',
                        selected_option_id='option-2', selection_source='native-id')
        controller.input_fn = conflict
        request = {'questions':[{'id':'native-choice','question':'Approve?', 'options':[
            {'label':'Approve','description':'Accept scope'}, {'label':'Stop','description':'Pause'}]}]}
        with self.assertRaisesRegex(run.Pending, 'fresh correlated answer'):
            controller.request('item/tool/requestUserInput', request)
        retained = controller.state['unapplied_native_answers'][0]['reply']
        self.assertEqual(retained['answer'], 'Approve')
        self.assertIsNone(retained['selected_option_id'])
        def corrected(*args):
            self.assertNotIn(controller.state['pending']['id'], first_ids)
            return 'Stop'
        controller.input_fn = corrected
        self.assertEqual(controller.request('item/tool/requestUserInput', request),
                         {'answers':{'native-choice':{'answers':['Stop']}}})

    def test_setup_recovery_preserves_received_envelope_and_native_reference(self):
        controller = self.controller()
        def answer(*args):
            controller.state['pending']['question_reference'] = 'native-setup-reference'
            controller.state['pending']['legacy_pending'] = {'id':'legacy-setup-id'}
            return 'Keep guided'
        controller.input_fn = answer
        original_save = controller.save
        def crash_after_received():
            original_save()
            if (controller.state.get('pending') or {}).get('received'):
                raise OSError('received checkpoint')
        with patch.object(controller, 'save', side_effect=crash_after_received), self.assertRaises(OSError):
            manage.execution_choice(self.root, lambda q,o:controller.question(q,o,durable=False,kind='setup'))
        pending = copy.deepcopy(controller.state['pending'])
        resumed = self.controller(lambda *a:self.fail('must consume saved answer'))
        resumed.recover()
        self.assertEqual(resumed.state['pending'], pending)
        self.assertEqual(manage.execution_choice(self.root,
            lambda q,o:resumed.question(q,o,durable=False,kind='setup')), 'guided')
        record = next((self.root/'docs/supporting/project-decisions').glob('*.md')).read_text()
        provenance = json.loads(record.split('```amc-provenance\n')[1].split('\n```')[0])
        self.assertEqual(provenance['question_reference'], 'native-setup-reference')
        self.assertEqual(provenance['legacy_question_id'], 'legacy-setup-id')
        self.assertEqual(provenance['question_id'], pending['id'])

    def test_unreadable_deliverable_invalidates_pending_scope(self):
        def reply(*args):
            self.write('docs/deliverables.md', 'Synthetic new index\n')
            return 'approve'
        result = self.controller(reply).question('Approve scope?', ['approve','stop'])
        self.assertFalse(result['scope_valid'])
        self.assertIsNone(result['selected_option_id'])

    def test_unscoped_question_expires_without_rewriting_old_record(self):
        controller = self.controller(lambda q,o: o[0])
        old = {'id':'legacy-q','kind':'stage','question':'Old colour?',
               'options':['Blue — Sky blue','Green — Grass green'],'durable':True}
        controller.state = {'state':'pending','pending':old}; controller.save()
        self.write(f'{FIXTURE_BASE}/supporting/decisions/old.md', 'Existing literal record\n'); self.commit()
        with self.assertRaisesRegex(run.Pending, 'Legacy question'):
            controller.recover()
        self.assertEqual(controller.state['expired_questions'], [old])
        self.assertEqual((self.root/f'{FIXTURE_BASE}/supporting/decisions/old.md').read_text(), 'Existing literal record\n')

    def test_unscoped_legacy_nonce_cannot_authorize_new_scope(self):
        controller = self.controller(lambda *a: {'id':'legacy-q','answer':'approve'})
        controller.state = {'state':'pending','pending':{'id':'legacy-q','kind':'stage',
            'question':'Approve?','options':['approve','stop'],'durable':True}}
        controller.save()
        with self.assertRaises(run.Pending): controller.recover()
        self.assertIsNone(controller.state['pending'])
        self.assertFalse(controller.state.get('answers'))

    def test_replay_returns_receipt_and_does_not_ask_or_rewrite_record(self):
        controller = self.controller(lambda q,o: 'approve')
        first = controller.question('Approve scope?', ['approve','stop'])
        before = (self.root/first['record']).read_bytes()
        controller.state['pending'] = questions.pending('Approve scope?', ['approve','stop'],
            first['provenance']['scope'], ident=first['id'], durable=True, context=None, legacy_options=True)
        controller.input_fn = lambda *a: self.fail('replay must not ask')
        replay = controller.question('Approve scope?', ['approve','stop'])
        self.assertTrue(replay['replayed'])
        self.assertEqual(replay['record'], first['record'])
        self.assertEqual((self.root/first['record']).read_bytes(), before)
        self.assertEqual(len(list((self.root/f'{FIXTURE_BASE}/supporting/decisions').glob('*.md'))), 1)

    def test_answer_survives_crash_after_record_publication(self):
        controller = self.controller(lambda *a: 'stop')
        original = run.decision
        def crash(*args, **kwargs): original(*args, **kwargs); raise OSError('publication checkpoint')
        with patch.object(run, 'decision', side_effect=crash), self.assertRaises(OSError):
            controller.question('Approve scope?', ['approve','stop'])
        resumed = self.controller(lambda *a: self.fail('must reuse the saved actual answer'))
        resumed.recover()
        self.assertEqual(len(resumed.state['answers']), 1)
        self.assertIn('**Answer:** stop', (self.root/resumed.state['answers'][0]).read_text())

    def test_concurrent_question_cannot_replace_pending_question(self):
        controller = self.controller()
        with patch('sys.stdin.isatty', return_value=False), self.assertRaises(run.Pending):
            controller.question('First?', ['approve','stop'])
        ident = controller.state['pending']['id']
        with self.assertRaises(run.Pending): controller.question('Different?', ['approve','stop'])
        self.assertEqual(controller.state['pending']['id'], ident)

    def test_zero_and_multiple_native_answers_stay_unapplied(self):
        for value in ([], ['approve','stop']):
            controller = self.controller(lambda *a: value)
            with self.assertRaises(run.Pending): controller.question('Approve?', ['approve','stop'])
            self.assertEqual(controller.state['pending']['unapplied_answers'][-1], value)
            self.assertFalse(controller.state.get('answers'))
            controller.path.unlink()

    def test_conditional_host_permission_cancels_exact_request(self):
        controller = self.controller(lambda *a: 'accept after changing the command')
        self.assertEqual(controller.request('item/commandExecution/requestApproval', {'command':'precise request'}), {'decision':'cancel'})
        receipt = next(iter(controller.state['question_receipts'].values()))
        self.assertIsNone(receipt['selected_option_id'])
        self.assertEqual(receipt['provenance']['context']['params']['command'], 'precise request')

    def test_real_terminal_number_selects_label_and_preserves_raw_number(self):
        program = ('import sys,json;sys.path.insert(0,sys.argv[1]);'
                   'from amc_run import Controller;from amc_questions import execution_choices;'
                   'r=Controller(sys.argv[2]).question("Synthetic mode?",execution_choices());'
                   'print("RESULT="+json.dumps({k:r[k] for k in ("answer","choice","selection_source")}),flush=True)')
        master, slave = pty.openpty()
        process = subprocess.Popen([sys.executable,'-c',program,str(PACKAGE/'scripts'),str(self.root)],
                                   stdin=slave,stdout=slave,stderr=slave)
        os.close(slave); captured=b''; sent=False; deadline=time.monotonic()+15
        try:
            while time.monotonic()<deadline:
                if select.select([master],[],[],0.2)[0]:
                    try: block=os.read(master,8192)
                    except OSError: break
                    captured+=block
                    if b'Answer (' in captured and not sent:
                        os.write(master,b'2\n');sent=True
                    if b'RESULT=' in captured:break
            process.wait(timeout=5)
            self.assertEqual(process.returncode,0,captured.decode(errors='replace'))
        finally:
            if process.poll() is None:process.terminate();process.wait(timeout=5)
            os.close(master)
        self.assertIn(b'2. Keep guided',captured)
        self.assertIn(b'"answer": "2"',captured)
        self.assertIn(b'"choice": "keep-guided"',captured)
        self.assertIn(b'"selection_source": "number-match"',captured)


class RelayDecisions(Repo):
    def setUp(self):
        super().setUp(); manage.initialize(self.root)

    def relay(self, lines):
        execution = Execution(self.root, 'pbbm', 'questions', public=False)
        output = io.StringIO()
        relay = Relay(execution, stdin=io.StringIO(''.join(json.dumps(line)+'\n' for line in lines)), stdout=output)
        self.addCleanup(relay.close)
        return relay, output

    def pending(self):
        return questions.pending('Mode?', questions.execution_choices(), {}, 'setup', ident='q')

    def test_numbered_fallback_is_recorded_before_numeric_answer(self):
        relay, output = self.relay([{'id':'q','presentation':'numbered'}, {'id':'q','answer':'2'}])
        saved = []; pending = self.pending()
        relay.set_pending_persist(lambda: saved.append(copy.deepcopy(pending)))
        reply = relay.question(pending)
        self.assertEqual(reply['selection_source'], 'number-match')
        self.assertEqual(reply['selected_option_id'], 'keep-guided')
        self.assertTrue(saved[0]['numbered'])
        self.assertEqual(saved[-1]['received']['answer'], '2')
        self.assertIn('presentation', [json.loads(line)['type'] for line in output.getvalue().splitlines()])

    def test_unmatched_reference_cannot_consume_an_answer(self):
        valid = {'id':'q','answer':'Keep guided'}
        relay, output = self.relay([
            {'question_reference':'unbound','response':valid},
            {'id':'q','presentation':'native','question_reference':'actual-ask-reference'},
            {'question_reference':'different-reference','response':valid},
            {'question_reference':'actual-ask-reference','response':valid}])
        self.assertEqual(relay.question(self.pending())['selected_option_id'], 'keep-guided')
        events = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(len([e for e in events if e['type']=='rejected']), 2)
        self.assertEqual(len([e for e in events if e['type']=='answer']), 1)

    def test_bound_native_reference_cannot_be_dropped(self):
        valid = {'id':'q','answer':'Keep guided'}
        relay, output = self.relay([
            {'id':'q','presentation':'native','question_reference':'bound'}, valid,
            {'question_reference':'bound','response':valid}])
        self.assertEqual(relay.question(self.pending())['selected_option_id'], 'keep-guided')
        events = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(len([e for e in events if e['type']=='rejected']), 1)

    def test_fresh_numbered_fallback_replaces_native_reference(self):
        relay, output = self.relay([
            {'id':'q','presentation':'native','question_reference':'bound'},
            {'id':'q','presentation':'numbered'},
            {'question_reference':'bound','response':{'id':'q','answer':'Keep guided'}},
            {'id':'q','answer':'2'}])
        pending = self.pending()
        self.assertEqual(relay.question(pending)['selection_source'], 'number-match')
        self.assertNotIn('question_reference', pending)
        events = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(len([e for e in events if e['type']=='rejected']), 1)

    def test_duplicate_is_receipt_only_and_permission_cannot_replay(self):
        relay, output = self.relay([{'id':'q','answer':'Keep guided'}]); pending = self.pending()
        first = relay.question(pending)
        self.assertEqual(relay.question(pending), first)
        self.assertTrue(json.loads(output.getvalue().splitlines()[-1])['replayed'])
        pending['kind'] = 'permission'
        with self.assertRaises(run.Pending): relay.question(pending)

    def test_eof_retains_question_and_rejects_another_pending_id(self):
        relay, output = self.relay([]); pending = self.pending()
        with self.assertRaises(run.Pending): relay.question(pending)
        other = copy.deepcopy(pending); other['id'] = 'other'
        with self.assertRaises(run.Pending): relay.question(other)
        self.assertEqual(json.loads((relay.execution.path/'pending.json').read_text())['id'], 'q')
        relay.stdin = io.StringIO(json.dumps({'id':'q','answer':'Stop'})+'\n')
        self.assertEqual(relay.question(pending)['selected_option_id'], 'stop')


if __name__ == '__main__':
    unittest.main()
