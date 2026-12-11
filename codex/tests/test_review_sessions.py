"""Continuity guards, full evidence deltas and interrupted native completion recovery."""
import copy
import fcntl
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
import uuid
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, check, manage, review, state, usage
import amc_codex_review_policy as routing
from amc_review_budget import binding_record
import amc_review_session as sessions


READY = {'verdict': 'ready', 'findings': [], 'resolved': []}
FINDING = {'verdict': 'ready with edits', 'resolved': [], 'findings': [
    {'severity': 'MINOR', 'file': 'value.txt', 'line': 1, 'problem': 'Value A', 'fix': 'Use B'}]}


def native_turn(prompt, reply, binding, cwd, session, parent=None, requests=1):
    rows = []; ids = [str(uuid.uuid4()) for _ in range(4 + requests)]
    user, result_id = ids[:2]; last = user; assistants = []
    rows.append({'type': 'user', 'uuid': user, 'parentUuid': parent, 'sessionId': session,
                 'message': {'role': 'user', 'content': prompt}})
    total = {'input_tokens': 0, 'cache_read_input_tokens': 0, 'cache_creation_input_tokens': 0, 'output_tokens': 0}
    for n in range(requests):
        assistant = ids[2 + n]; request = str(uuid.uuid4())
        counter = {'input_tokens': 10 + n, 'cache_read_input_tokens': 80, 'cache_creation_input_tokens': 0, 'output_tokens': 20}
        total = {k: total[k] + counter[k] for k in total}
        content = ([{'type': 'tool_use', 'name': 'StructuredOutput', 'id': 'tool-final', 'input': reply}]
                   if n == requests - 1 else [{'type': 'text', 'text': 'Continuing structured response'}])
        rows.append({'type': 'api-request', 'id': request})
        row = {'type': 'assistant', 'uuid': assistant, 'parentUuid': last, 'sessionId': session,
               'requestRef': request, 'perTurnEffort': binding['binding']['effort'],
               'version': binding['cli_version'].split()[0], 'message': {
                   'id': 'message-' + assistant, 'model': binding['binding']['model'], 'content': content, 'usage': counter}}
        rows.append(row); assistants.append(row); last = assistant
    leaf = str(uuid.uuid4())
    rows.append({'type': 'user', 'uuid': leaf, 'parentUuid': last, 'message': {'content': [
        {'type': 'tool_result', 'tool_use_id': 'tool-final', 'content': 'Structured output provided successfully'}]}})
    rows.append({'type': 'last-prompt', 'leafUuid': leaf})
    init = {'type': 'system', 'subtype': 'init', 'session_id': session, 'cwd': str(cwd),
            'tools': ['StructuredOutput'], 'mcp_servers': [], 'model': binding['binding']['model'],
            'claude_code_version': binding['cli_version'].split()[0]}
    result = {'type': 'result', 'uuid': result_id, 'session_id': session, 'is_error': False,
              'subtype': 'success', 'permission_denials': [], 'structured_output': reply, 'usage': total,
              'modelUsage': {binding['binding']['model']: {'contextWindow': 1000000}}}
    encode = lambda values: ''.join(json.dumps(v) + '\n' for v in values)
    return encode(rows).encode(), encode([init, *assistants, result]), leaf


class NativeHistory(unittest.TestCase):
    def setUp(self):
        self.binding = {'binding': {'model': 'claude-opus-5-5', 'effort': 'xhigh'}, 'cli_version': '2.1.325',
                        'profile': {'context_window': 1000000, 'output_reserve': 128000, 'host_reserve': 100000, 'safety_margin': 100000}}
        self.cwd = Path('/tmp/synthetic-empty-cwd'); self.sid = str(uuid.uuid4())

    def test_native_chain_and_multi_request_terminal_usage(self):
        raw, stream, leaf = native_turn('baseline', FINDING, self.binding, self.cwd, self.sid, requests=2)
        first = sessions.claude_turn(raw, b'', stream, 'baseline', FINDING, self.binding, self.cwd)
        self.assertEqual(first['request_count'], 2)
        self.assertEqual(first['upper_bound'], 131)  # peak input 91 + both final request outputs 40
        delta, follow, _ = native_turn('fix', READY, self.binding, self.cwd, self.sid, leaf)
        second = sessions.claude_turn(raw + delta, raw, follow, 'fix', READY, self.binding, self.cwd, leaf)
        self.assertNotEqual(first['native_result_id'], second['native_result_id'])
        self.assertEqual(first['session_id'], second['session_id'])
        self.assertEqual(second['history_sha256'], sessions.sha(raw + delta))

    def test_rejects_foreign_turn_compaction_tool_effort_and_changed_prefix(self):
        raw, stream, leaf = native_turn('baseline', FINDING, self.binding, self.cwd, self.sid)
        for before, change, message in [
            (b'changed', raw, 'rewritten'),
            (b'', raw.replace(b'"baseline"', b'"foreign prompt"'), 'Unregistered'),
            (b'', raw.replace(b'"xhigh"', b'"low"'), 'effort'),
            (b'', raw.replace(b'"name": "StructuredOutput"', b'"name": "Bash"'), 'tool'),
            (b'', raw + b'{"type":"system","subtype":"compact_boundary"}\n', 'Unsupported'),
        ]:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                sessions.claude_turn(change, before, stream, 'baseline', FINDING, self.binding, self.cwd)

    def test_stream_uuid_is_not_assumed_to_be_a_persisted_turn_id(self):
        raw, stream, _ = native_turn('baseline', READY, self.binding, self.cwd, self.sid)
        changed = [json.loads(s) for s in stream.splitlines()]
        changed[1]['uuid'] = str(uuid.uuid4())
        with self.assertRaisesRegex(ValueError, 'persisted terminal'):
            sessions.claude_turn(raw, b'', '\n'.join(map(json.dumps, changed)), 'baseline', READY, self.binding, self.cwd)

    def test_only_the_qualified_native_structured_retry_is_a_control_turn(self):
        raw, stream, _ = native_turn('baseline', READY, self.binding, self.cwd, self.sid, requests=2)
        rows = [json.loads(s) for s in raw.splitlines()]
        position = next(i for i,r in enumerate(rows) if r.get('type') == 'assistant')
        first = rows[position]; control = str(uuid.uuid4())
        rows.insert(position + 1, {'type':'user', 'uuid':control, 'parentUuid':first['uuid'],
            'version':self.binding['cli_version'], 'isMeta':True, 'message':{'content':sessions.STRUCTURED_RETRY}})
        final = [r for r in rows if r.get('type') == 'assistant'][-1]; final['parentUuid'] = control
        encode = lambda: ('\n'.join(map(json.dumps, rows)) + '\n').encode()
        observation = sessions.claude_turn(encode(), b'', stream, 'baseline', READY, self.binding, self.cwd)
        self.assertEqual(observation['control_ids'], [control]); self.assertEqual(observation['request_count'], 2)
        rows[position + 1]['isMeta'] = False
        with self.assertRaisesRegex(ValueError, 'Unregistered'):
            sessions.claude_turn(encode(), b'', stream, 'baseline', READY, self.binding, self.cwd)

    def test_tiny_delta_does_not_admit_exhausted_or_stale_context(self):
        observation = {'history_sha256': 'history', 'binding': sessions.hashed(self.binding),
                       'upper_bound': 700000, 'native_result_id': str(uuid.uuid4())}
        with self.assertRaisesRegex(ValueError, 'exhausted'):
            sessions.context_admission(observation, 'history', self.binding, 1)
        observation['upper_bound'] = 100
        self.assertEqual(sessions.context_admission(observation, 'history', self.binding, 1)['new_visible_bytes'], 1)
        with self.assertRaisesRegex(ValueError, 'stale'):
            sessions.context_admission(observation, 'different-native-head', self.binding, 1)


class ProductionSession(Repo):
    def setUp(self):
        super().setUp(); manage.initialize(self.root)
        self.start_fixture()
        self.write('value.txt', 'A\n'); self.write('boundary.txt', 'boundary A\n'); self.commit()
        self.binding = binding_record(self.root, 'claude', state.settings(self.root)['reviewer'])
        self.scope = {'subject': 'continuity-test', 'lap': 1, 'limit': 5, 'deliverable': 'd0001'}
        self.cwd = self.root.parent / (self.root.name + '-reviewer'); self.cwd.mkdir()
        self.addCleanup(self.cwd.rmdir)
        self.history = self.root / 'docs/supporting/temp/amc/native.jsonl'
        self.sid = str(uuid.uuid4()); self.leaf = None; self.calls = 0; self.reply = FINDING
        self.session = sessions.Session(self.root, self.scope, self.binding, None, [])
        self.route = routing.receipt('claude', 'usage-only', 'ok', 'ok', codex_reviewer='fallback', cannot_run=None)
        self.policy = {routing.SETTING: 'usage-only', routing.CHOICE:'fallback', 'review_laps': 5, 'reviewer': self.binding['binding'],
                       'reviewer_fallback': {'model': 'gpt-6.1-sol', 'effort': 'xhigh'}, 'usage': {}}
        for mocker in (patch.object(sessions, 'claude_history', return_value=self.history),
                       # Unit fixtures may have /tmp/.git as an ancestor. Native qualification
                       # separately exercises the real outside-Git cwd proof and process restart.
                       patch.object(sessions.Session, '_directory', return_value=None),
                       patch.object(review, 'reviewer_cwd', side_effect=self.directory),
                       patch.object(review, 'invoke', side_effect=self.invoke)):
            mocker.start(); self.addCleanup(mocker.stop)

    def directory(self, execution):
        runtime = execution.path / 'runtime'; runtime.mkdir()
        return self.cwd, dict(os.environ, TMPDIR=str(runtime))

    def invoke(self, command, prompt, cwd, env, timeout, execution, phase):
        self.calls += 1
        raw, stream, self.leaf = native_turn(prompt, self.reply, self.binding, self.cwd, self.sid, self.leaf)
        self.history.parent.mkdir(parents=True, exist_ok=True)
        with self.history.open('ab') as handle: handle.write(raw)
        (execution.path / 'review.stdout.jsonl').write_text(stream)
        return stream, ''

    def dispatch(self, session=None, paths=None):
        self.prompt = 'Review the complete subject and resolve carried findings.'
        return review.review(self.root, self.prompt,
            paths or ['value.txt', 'boundary.txt'], **self.binding['binding'], route_record=self.route,
            review_scope=(session or self.session).scope, forbidden_sessions=[], policy_config=self.policy,
            usage_snapshot={'checked_at': 1}, _session=session or self.session)

    def record(self, meta, lap=1):
        directory = Path(meta['attempt_dir'])
        subject = meta['review_scope']['subject']
        out = self.root / f'{FIXTURE_BASE}/supporting/reviews/{subject}/lap-{lap}.md'
        caller = self.root / 'docs/supporting/temp/amc/caller-prompt.md'; caller.write_text(self.prompt)
        args = SimpleNamespace(out=str(out), meta=str(directory / 'reply.meta.json'), reply=str(directory / 'reply.json'),
            prompt=str(caller), previous=(str(out.with_name(f'lap-{lap-1}.md')) if lap > 1 else None),
            reviewed=meta['revisions']['head'], lap=lap, summary='Synthetic continuation', phase=None,
            reviewer=None, reviewer_session=None, codex_session=None)
        self.assertEqual(review.record_lap(args, check), [])
        return out

    def test_continuity_probe_uses_its_fixture_admission_before_first_request(self):
        def inspect(fixture, *args, **kwargs):
            self.assertNotEqual(fixture, self.root)
            self.assertEqual(check.Source(fixture, 'HEAD').read('.amc-continuity-fixture'), 'synthetic-only\n')
            self.assertEqual(kwargs['review_scope'], check.review_admission(fixture, 'continuity-probe', 1))
            raise ValueError('synthetic stop before native request')
        with patch.object(review, 'review', side_effect=inspect) as dispatch, patch.object(usage, 'budget', return_value='ok'):
            result = sessions.qualify(self.root, self.binding['binding'])
        self.assertEqual(dispatch.call_count, 1)
        self.assertEqual(result['reason'], 'synthetic stop before native request')
        self.assertEqual(result['state'], 'unqualified')

    def test_default_continuity_records_measured_gate_before_dispatch(self):
        for fallback in ('usage-only', 'never'):
            with self.subTest(fallback=fallback):
                config = state.settings(self.root)
                config['review_fallback'] = fallback
                state.atomic_json(self.root / 'amc-codex.json', config)
                with patch.object(usage, 'budget', return_value='stop: measured quota'):
                    result = sessions.qualify(self.root, self.binding['binding'])
                self.assertEqual(result['state'], 'unqualified')
                self.assertEqual(result['reason'], 'Native continuity usage gate: stop: measured quota')
                self.assertEqual(self.calls, 0)

    def test_default_continuity_stops_before_second_synthetic_dispatch(self):
        def gate(root, provider, *args):
            return 'stop: later quota' if provider == 'claude' and self.calls else 'ok'
        with patch.object(usage, 'budget', side_effect=gate):
            result = sessions.qualify(self.root, self.binding['binding'])
        self.assertEqual(result['state'], 'unqualified')
        self.assertEqual(result['reason'], 'Native continuity usage gate: stop: later quota')
        self.assertEqual(self.calls, 1)

    def test_choice_switch_recovers_completed_result_without_selection_or_call(self):
        _, meta, full = self.dispatch()
        original = (Path(meta['attempt_dir'])/'reply.meta.json').read_bytes()
        for choice in ('always','fallback'):
            config=state.settings(self.root);config['codex_reviewer']=choice
            state.atomic_json(self.root/'amc-codex.json',config)
            with patch.object(review,'select_reviewer',side_effect=AssertionError('Recovery precedes selection')):
                reply, recovered, packet=review.review_selected(self.root,'unused',[],subject=self.scope['subject'])
            self.assertEqual(recovered,meta);self.assertEqual(packet,full)
            self.assertEqual(self.calls,1)
            self.assertEqual((Path(meta['attempt_dir'])/'reply.meta.json').read_bytes(),original)
        out=self.record(meta);self.commit()
        self.assertEqual(review.subject_scope(self.root,self.scope['subject'])['lap'],2)
        review.verify_lap(out,check)

    def test_always_stops_for_live_or_indeterminate_prior_claude_attempt(self):
        _, meta, _=self.dispatch();directory=Path(meta['attempt_dir'])
        config=state.settings(self.root);config['codex_reviewer']='always'
        state.atomic_json(self.root/'amc-codex.json',config)
        for name in ('reply.json','reply.meta.json','review.stdout.jsonl'):
            (directory/name).unlink()
        manifest=json.loads((directory/'manifest.json').read_text())
        manifest.update(state='started',native_process_pid=os.getpid(),
                        steps=[{'phase':'review','pid':os.getpid(),'state':'started'}])
        state.atomic_json(directory/'manifest.json',manifest)
        with patch.object(review,'select_reviewer',side_effect=AssertionError('No new selection')), \
                patch.object(sessions.time,'monotonic',side_effect=[0,1000]):
            with self.assertRaisesRegex(ValueError,'still running'):
                review.review_selected(self.root,'unused',[],subject=self.scope['subject'])
        manifest.update(state='failed',native_process_pid=None,pid=None,steps=[])
        state.atomic_json(directory/'manifest.json',manifest)
        with patch.object(review,'select_reviewer',side_effect=AssertionError('No new selection')):
            with self.assertRaisesRegex(ValueError,'ambiguous'):
                review.review_selected(self.root,'unused',[],subject=self.scope['subject'])
        self.assertEqual(self.calls,1)

    def test_recording_lock_refuses_then_retries_without_native_resend(self):
        _, meta, _ = self.dispatch()
        self.write('docs/supporting/temp/amc/caller-prompt.md', self.prompt)
        def snapshot():
            return {str(p.relative_to(self.root)): p.read_bytes()
                    for p in (self.root / 'docs').rglob('*') if p.is_file()}
        before = snapshot()
        with (state.common_dir(self.root) / 'amc-review-dispatch.lock').open('a') as held:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaisesRegex(check.CheckError, 'Another review dispatch or recording'):
                self.record(meta)
        self.assertEqual(snapshot(), before)
        out = self.record(meta)
        review.verify_lap(out, check)
        self.assertEqual(self.calls, 1)
        checkpoint, = sessions.status(self.root)
        self.assertEqual(checkpoint['state'], 'lap-recorded')
        self.assertEqual(set(checkpoint), {'subject', 'deliverable', 'segment_id', 'session_id', 'state', 'lap', 'head'})

    def test_continuity_probe_retains_admission_refusal_before_dispatch(self):
        reason = 'Synthetic fixture admission refused'
        with patch.object(check, 'review_admission', side_effect=check.CheckError(reason)), \
             patch.object(usage, 'budget', return_value='ok'), patch.object(review, 'review') as dispatch:
            result = sessions.qualify(self.root, self.binding['binding'])
        dispatch.assert_not_called()
        self.assertEqual(result['state'], 'unqualified')
        self.assertEqual(result['reason'], reason)

    def test_saved_session_key_resumes_recorded_lap(self):
        key = sessions.hashed([sessions.sha(str(state.common_dir(self.root))), 'continuity-test', None, 'd0001'])
        self.assertEqual(self.session.key, key)
        _, meta, _ = self.dispatch()
        self.record(meta)
        self.commit()
        saved = json.loads((self.session.base / (key + '.json')).read_text())
        resumed = sessions.Session(self.root, dict(self.scope, lap=2), self.binding, None, [])
        self.assertTrue(resumed.continued)
        self.assertEqual(resumed.previous, saved)
        self.assertEqual(saved['session_id'], meta['session_id'])

    def test_explicit_claude_plugin_input_is_labelled_and_recorded(self):
        with tempfile.TemporaryDirectory() as directory:
            plugin = Path(directory)
            (plugin / '.claude-plugin').mkdir()
            (plugin / '.claude-plugin/plugin.json').write_text('{"name":"amc"}')
            source = plugin / 'CHARTER.md'
            source.write_text('Synthetic Claude plugin charter.\n')
            _, meta, packet = self.dispatch(paths=['claude-plugin:' + str(source)])
            self.assertIn('FILE claude-plugin:CHARTER.md', packet)
            out = self.record(meta)
            review.verify_lap(out, check)
            entry, = json.loads(out.with_suffix('.meta.json').read_text())['inputs']
            self.assertEqual((entry['source'], entry['path'], entry['hash']),
                             ('claude-plugin', 'CHARTER.md', sessions.sha(source.read_bytes())))

    def test_restart_complete_delta_omitted_boundary_and_canonical_chain(self):
        _, meta, baseline = self.dispatch(); first = self.record(meta)
        with first.open('a') as f: f.write('\n## Outcome\nFixed Value A; checks pass.\n')
        self.commit()
        self.write('value.txt', 'B'); self.write('boundary.txt', 'boundary B'); self.commit()
        scope = dict(self.scope, lap=2); second = sessions.Session(self.root, scope, self.binding, None, [])
        self.assertTrue(second.continued)
        self.reply = {'verdict': 'ready', 'findings': [], 'resolved': [{'finding': 1, 'status': 'RESOLVED', 'evidence': 'Use B done'}]}
        _, updated, delta = self.dispatch(second, ['value.txt'])
        self.assertIn('boundary B', delta); self.assertIn('boundary A', delta)
        self.assertIn('"new_body": "boundary B"', delta)
        self.assertIn('PREVIOUS LAP AND ALL CARRIED FINDINGS', delta)
        paragraph = ('You are continuing this review in the same session. Use the previous canonical lap '
                     'and its open findings below, the retained evidence, and the complete changes supplied '
                     'for this lap. Follow the stated review scope. Report any missing necessary context.')
        self.assertNotIn(paragraph, baseline)
        self.assertLess(delta.index(paragraph), delta.index('BEGIN EVIDENCE'))
        directory = Path(updated['attempt_dir'])
        instructions = (directory / 'instructions.md').read_bytes()
        packet = (directory / 'prompt.txt').read_bytes()
        self.assertEqual(instructions, self.prompt.encode())
        self.assertEqual(packet, delta.encode())
        self.assertEqual(updated['submission']['instructions_sha256'], sessions.sha(instructions))
        self.assertEqual(updated['submission']['packet_sha256'], sessions.sha(packet))
        self.assertEqual(updated['session_id'], meta['session_id'])
        self.assertNotEqual(updated['review_session']['native_turns'], meta['review_session']['native_turns'])
        review.verify_lap(self.record(updated, 2), check)
        self.assertEqual(sessions.status(self.root)[0]['state'], 'closed')
        self.assertNotIn(str(self.cwd), json.dumps(updated['review_session']))
        self.assertEqual(self.calls, 2)

    def test_ready_followup_and_scope_change_use_canonical_admission(self):
        self.reply = READY
        _, meta, _ = self.dispatch(); self.record(meta); self.commit()
        self.assertEqual(review.subject_scope(self.root, self.scope['subject'], 2)['lap'], 2)
        session = sessions.Session(self.root, dict(self.scope, lap=2), self.binding, None, [])
        self.assertTrue(session.continued)
        _, meta, _ = self.dispatch(session); self.record(meta, 2); self.commit()
        session = sessions.Session(self.root, dict(self.scope, lap=3), self.binding, None, [])
        (bundle, _, _), original = session.packet(['value.txt'], review.evidence(self.root, ['value.txt']),
                                                  'Original caller prompt', ['value.txt'])
        self.assertFalse(session.continued); self.assertEqual(original, 'Original caller prompt')
        self.assertIn('FILE project:value.txt', bundle); self.assertIn('REPLACEMENT BOUNDARY', bundle)

    def test_recovery_imports_native_completion_after_process_dies_before_reply_files(self):
        _, meta, full = self.dispatch(); directory = Path(meta['attempt_dir'])
        (directory / 'reply.json').unlink(); (directory / 'reply.meta.json').unlink()
        manifest = json.loads((directory / 'manifest.json').read_text()); manifest['state'] = 'started'
        state.atomic_json(directory / 'manifest.json', manifest)
        recovered = sessions.recover_pending(self.root, self.scope['subject'])
        self.assertEqual(recovered[0], FINDING); self.assertEqual(recovered[2], full)
        self.assertEqual(recovered[1]['review_session'], meta['review_session'])
        again = sessions.recover_pending(self.root, self.scope['subject'])
        self.assertEqual(again, recovered); self.assertEqual(self.calls, 1)
        self.record(recovered[1]); self.assertEqual(sessions.status(self.root)[0]['state'], 'lap-recorded')

    def test_unknown_completion_never_reissues_a_model_call(self):
        _, meta, _ = self.dispatch(); directory = Path(meta['attempt_dir'])
        for name in ('reply.json', 'reply.meta.json', 'review.stdout.jsonl'): (directory / name).unlink()
        manifest = json.loads((directory / 'manifest.json').read_text()); manifest['state'] = 'failed'
        state.atomic_json(directory / 'manifest.json', manifest)
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            sessions.recover_pending(self.root, self.scope['subject'])
        self.assertEqual(self.calls, 1)

    def test_completed_canonical_record_survives_private_checkpoint_write_failure(self):
        _, meta, _ = self.dispatch()
        with patch.object(sessions, 'recorded', side_effect=OSError('synthetic disk failure')):
            with self.assertRaisesRegex(check.CheckError, 'synthetic disk failure'): self.record(meta)
        out = self.root/f'{FIXTURE_BASE}/supporting/reviews/continuity-test/lap-1.md'
        self.assertTrue(out.exists()); self.assertTrue(out.with_suffix('.meta.json').exists())
        sidecar = out.with_suffix('.meta.json')
        original = sidecar.read_bytes()
        index = self.session.index.read_bytes()
        state.atomic_json(sidecar, dict(json.loads(original), record_sha256='0'*64))
        with self.assertRaises(check.CheckError):
            sessions.recover_pending(self.root, self.scope['subject'])
        self.assertEqual(self.session.index.read_bytes(), index)
        sidecar.write_bytes(original)
        sessions.recover_pending(self.root, self.scope['subject'])
        self.assertEqual(sessions.status(self.root)[0]['state'], 'lap-recorded'); self.assertEqual(self.calls, 1)

    def test_known_terminal_failure_replaces_segment_without_consuming_a_lap(self):
        def failure(command, prompt, cwd, env, timeout, execution, phase):
            raw, stream, _ = native_turn(prompt, READY, self.binding, self.cwd, self.sid)
            events = [json.loads(s) for s in stream.splitlines()]
            result = dict(events[-1], is_error=True, subtype='error', error={'type':'quota_exceeded'})
            result.pop('structured_output')
            (execution.path/'review.stdout.jsonl').write_text(json.dumps(events[0])+'\n'+json.dumps(result)+'\n')
            self.history.parent.mkdir(parents=True, exist_ok=True)
            self.history.write_bytes(raw.splitlines(keepends=True)[0])
            raise ValueError('Synthetic terminal quota error')
        with patch.object(review, 'invoke', side_effect=failure):
            with self.assertRaises(review.ReviewFailure): self.dispatch()
        attempts = list((self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json'))
        self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
        self.assertFalse(self.session.index.exists())
        self.assertTrue(all(p.exists() for p in attempts))
        self.assertFalse((self.root/f'{FIXTURE_BASE}/supporting/reviews/continuity-test/lap-1.md').exists())

    def test_stopped_timeout_replaces_same_pending_lap_with_full_baseline(self):
        _, meta, _ = self.dispatch(); self.record(meta); self.commit()
        session = sessions.Session(self.root, dict(self.scope, lap=2), self.binding, None, [])
        def timeout(command, prompt, cwd, env, timeout, execution, phase):
            raw, stream, _ = native_turn(prompt, READY, self.binding, self.cwd, self.sid, self.leaf)
            with self.history.open('ab') as f: f.write(raw.splitlines(keepends=True)[0])
            (execution.path/'review.stdout.jsonl').write_text(stream.splitlines()[0]+'\n')
            execution.data['steps'].append({'phase':'review','pid':99999999,'state':'timed-out'})
            execution.update('started'); raise ValueError('Synthetic timeout')
        with patch.object(review, 'invoke', side_effect=timeout):
            with self.assertRaises(review.ReviewFailure): self.dispatch(session)
        with patch.object(sessions.os, 'kill', return_value=None):
            with self.assertRaisesRegex(ValueError, 'still running'):
                sessions.recover_pending(self.root, self.scope['subject'], timeout=0)
        with patch.object(sessions.os, 'kill', side_effect=ProcessLookupError):
            self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
        replacement = sessions.Session(self.root, dict(self.scope, lap=2), self.binding, None, [])
        self.assertFalse(replacement.continued)
        self.assertEqual(replacement.scope['lap'], 2)
        self.commit()
        (packet, _, _), _ = replacement.packet(['value.txt'], review.evidence(self.root, ['value.txt']), 'Review.', None)
        self.assertIn('FILE project:value.txt', packet); self.assertIn('boundary A', packet)
        self.assertEqual(self.calls, 1)

    def test_interruption_before_send_is_proven_not_started(self):
        save = self.session.save
        def interrupt(state, **values):
            if state == 'turn-running': raise KeyboardInterrupt()
            return save(state, **values)
        with patch.object(self.session, 'save', side_effect=interrupt):
            with self.assertRaises(KeyboardInterrupt): self.dispatch()
        self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
        self.assertFalse(self.session.index.exists()); self.assertEqual(self.calls, 0)

    def test_invalid_completed_turns_replace_without_recording_a_lap(self):
        for defect in ('model', 'schema', 'history'):
            with self.subTest(defect=defect):
                self.session = sessions.Session(self.root, self.scope, self.binding, None, [])
                def invalid(command, prompt, cwd, env, timeout, execution, phase):
                    stream, _ = self.invoke(command, prompt, cwd, env, timeout, execution, phase)
                    events = [json.loads(s) for s in stream.splitlines()]
                    if defect == 'model': events[0]['model'] = 'wrong-model'
                    if defect == 'schema': events[-1]['structured_output'] = {'verdict':'invalid'}
                    if defect == 'history': self.history.write_bytes(self.history.read_bytes().replace(b'"xhigh"', b'"low"'))
                    stream = '\n'.join(map(json.dumps, events))+'\n'
                    (execution.path/'review.stdout.jsonl').write_text(stream); return stream, ''
                with patch.object(review, 'invoke', side_effect=invalid):
                    with self.assertRaises(review.ReviewFailure): self.dispatch()
                self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
                self.assertFalse(self.session.index.exists())
                self.assertFalse((self.root/f'{FIXTURE_BASE}/supporting/reviews/continuity-test/lap-1.md').exists())
                self.history.unlink(); self.leaf = None; self.sid = str(uuid.uuid4()); self.commit()
        self.assertEqual(self.calls, 3)

    def test_initial_timeout_before_history_and_completed_missing_history_differ(self):
        def timeout(command, prompt, cwd, env, timeout, execution, phase):
            stream, _ = self.invoke(command, prompt, cwd, env, timeout, execution, phase)
            self.history.unlink()
            (execution.path/'review.stdout.jsonl').write_text(stream.splitlines()[0]+'\n')
            raise ValueError('Stopped before history creation')
        with patch.object(review, 'invoke', side_effect=timeout):
            with self.assertRaises(review.ReviewFailure): self.dispatch()
        self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
        self.commit(); self.session = sessions.Session(self.root, self.scope, self.binding, None, [])
        self.leaf = None; _, meta, _ = self.dispatch()
        directory = Path(meta['attempt_dir']); manifest = json.loads((directory/'manifest.json').read_text())
        manifest['state'] = 'failed'; state.atomic_json(directory/'manifest.json', manifest); self.history.unlink()
        with self.assertRaises(OSError): sessions.recover_pending(self.root, self.scope['subject'])
        self.assertTrue(self.session.index.exists())

    def test_changed_runtime_history_or_author_identity_replaces_complete_baseline(self):
        _, meta, _ = self.dispatch(); self.record(meta); self.commit()
        for changed, forbidden in [(dict(self.binding, package_hash='different'), []), (self.binding, [self.sid])]:
            session = sessions.Session(self.root, dict(self.scope, lap=2), changed, None, forbidden)
            self.assertFalse(session.continued)
        self.history.write_bytes(self.history.read_bytes() + b'{"type":"foreign-turn"}\n')
        session = sessions.Session(self.root, dict(self.scope, lap=2), self.binding, None, [])
        self.assertFalse(session.continued)
        prepared = review.evidence(self.root, ['value.txt', 'boundary.txt'])
        result, _ = session.packet(['value.txt', 'boundary.txt'], prepared, 'Review.', None)
        self.assertIn('FILE project:value.txt', result[0])

    def test_deleted_boundary_remains_explicit_and_missing_before_image_stops(self):
        _, meta, _ = self.dispatch(); self.record(meta); self.commit()
        (self.root / 'boundary.txt').unlink(); self.commit()
        session = sessions.Session(self.root, dict(self.scope, lap=2), self.binding, None, [])
        prepared = review.evidence(self.root, ['value.txt'])
        (bundle, _, _), _ = session.packet(['value.txt'], prepared, 'Review.', None)
        self.assertIn('boundary.txt', bundle); self.assertIn('"after": null', bundle)
        entry = next(iter(session.data['manifest'].values())); entry['body'] = 'tampered'
        with self.assertRaisesRegex(ValueError, 'before-image'):
            session.packet(['value.txt'], prepared, 'Review.', None)

    def test_usage_is_per_result_once_including_failed_and_accepted_import(self):
        _, meta, _ = self.dispatch()
        entry = usage.read_ledger(self.root)['sessions'][self.sid]
        before = entry['tokens']; self.assertEqual(before['outputTokens'], 20)
        usage.claude_review(self.root, meta, 'review')
        self.assertEqual(usage.read_ledger(self.root)['sessions'][self.sid]['tokens'], before)
        _, stream, _ = native_turn('another', READY, self.binding, self.cwd, self.sid)
        result = json.loads(stream.splitlines()[-1])
        usage.claude_attempt(self.root, self.sid, result, 'review', 'failed-attempt', False)
        usage.claude_attempt(self.root, self.sid, result, 'review', 'failed-attempt', False)
        self.assertEqual(usage.read_ledger(self.root)['sessions'][self.sid]['tokens']['outputTokens'], 40)
        result['usage']['output_tokens'] += 1
        with self.assertRaisesRegex(ValueError, 'reused'):
            usage.claude_attempt(self.root, self.sid, result, 'review', 'bad-duplicate', False)

    def test_usage_fallback_and_return_keep_latest_findings_and_all_boundaries(self):
        from test_review_policy import FakeServer
        import amc_review_codex as native
        _, first, _ = self.dispatch(); self.record(first); self.commit()
        self.write('value.txt', 'B\n'); self.write('boundary.txt', 'boundary B\n'); self.commit()
        profile = {'native_cli':'amc/0.167.2', 'state':'qualified', 'source_binding':native.source_binding(),
                   'binding':{'model':'gpt-6.1-sol','effort':'xhigh'}, 'context_window':475000, 'ceiling':600000}
        fallback_reply = {'verdict':'ready with edits', 'resolved':[{'finding':1,'status':'RESOLVED','evidence':'B fixed'}],
                          'findings':[dict(FINDING['findings'][0], problem='Latest Codex finding')]}
        def gate(root, provider, *args): return 'stop: claude quota' if provider == 'claude' else 'ok'
        with patch.object(usage, 'budget', side_effect=gate), patch.object(native, 'budget', return_value='ok'), \
             patch.object(native, 'AppServer', FakeServer), patch.object(native, 'profile_for', return_value=profile), \
             patch.object(FakeServer, 'final', fallback_reply):
            _, fallback, packet = review.review_selected(self.root, 'Review the current subject.', ['value.txt'],
                                                         subject=self.scope['subject'], lap=2)
        self.prompt = 'Review the current subject.'
        self.assertIn('boundary B', packet); self.assertIn('A', packet)
        self.record(fallback, 2); self.commit()
        self.assertEqual(sessions.status(self.root)[0]['state'], 'standalone-recorded')
        self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
        returned = sessions.Session(self.root, dict(self.scope, lap=3), self.binding, None, [])
        self.assertFalse(returned.continued)
        prepared = review.evidence(self.root, ['value.txt'])
        (packet, _, inputs), _ = returned.packet(['value.txt'], prepared, 'Review fix.', None)
        self.assertIn('Latest Codex finding', packet); self.assertIn('boundary B', packet)
        self.assertEqual({i['path'] for i in inputs}, {'value.txt', 'boundary.txt'})

    def foreign_lap(self, lap=1):
        """The Claude edition's persisted wire format, not a Codex-host sidecar."""
        meta = {'provider':'codex', 'model':'gpt-6-astra', 'effort':'xhigh',
                'cli_version':'synthetic-test-cli', 'session_id':str(uuid.uuid4())}
        path = self.root / f"{FIXTURE_BASE}/supporting/reviews/{self.scope['subject']}/lap-{lap}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(check.render_lap(FINDING, 'Foreign host review', 'Foreign host fixture', lap, None,
                                        check.open_after_lap(FINDING, lap, []), meta))
        self.commit()
        return path

    def test_foreign_lap_breaks_existing_chain_without_resetting_laps(self):
        _, meta, _ = self.dispatch(); self.record(meta); self.commit()
        self.foreign_lap(2)
        session = sessions.Session(self.root, review.subject_scope(self.root, self.scope['subject'], 3),
                                   self.binding, None, [])
        (packet, _, _), _ = session.packet(['value.txt'], review.evidence(self.root, ['value.txt']), 'Review', None)
        self.assertFalse(session.continued)
        self.assertEqual(session.scope['lap'], 3)
        self.assertIn('L2-1', packet)
        self.assertIn('boundary A', packet)

    def test_metadata_free_record_refuses_before_dispatch_without_mutation(self):
        path = self.root / f"{FIXTURE_BASE}/supporting/reviews/{self.scope['subject']}/lap-1.md"
        self.write(str(path.relative_to(self.root)), '---\ntype: review\nsummary: Old review\nlap: 1\n'
                   'verdict: ready with edits\n---\n\n## Open findings\n\nNone.\n')
        self.commit()
        before = path.read_bytes()
        with self.assertRaisesRegex(check.CheckError, 'lacks the Claude edition reviewer identity'):
            review.review_selected(self.root, 'Review', ['value.txt'], subject=self.scope['subject'], lap=2)
        self.assertEqual(path.read_bytes(), before)
        self.assertFalse(path.with_suffix('.meta.json').exists())
        self.assertFalse(self.session.index.exists())
        self.assertEqual(self.calls, 0)

    def test_foreign_lap_overtakes_pending_completion_without_resend(self):
        _, first, _ = self.dispatch()
        self.record(first)
        self.commit()
        second = sessions.Session(self.root, dict(self.scope, lap=2), self.binding, None, [])
        _, pending, _ = self.dispatch(session=second)
        attempt = Path(pending['attempt_dir'])
        manifest = json.loads((attempt/'manifest.json').read_text())
        manifest['steps'].append({'phase':'review', 'pid':99999999})
        state.atomic_json(attempt/'manifest.json', manifest)
        foreign = self.foreign_lap(2)
        original = foreign.read_bytes()
        index = second.index.read_bytes()
        files = {f:f.read_bytes() for f in attempt.rglob('*') if f.is_file()}
        with patch.object(sessions.os, 'kill', return_value=None), self.assertRaisesRegex(ValueError, 'still running'):
            sessions.recover_pending(self.root, self.scope['subject'])
        self.assertEqual(second.index.read_bytes(), index)
        for changed in (original + b'\nChanged\n', original.replace(b'reviewer: codex', b'reviewer: unknown')):
            foreign.write_bytes(changed)
            with self.assertRaises(check.CheckError):
                sessions.recover_pending(self.root, self.scope['subject'])
            self.assertEqual(second.index.read_bytes(), index)
        foreign.write_bytes(original)
        with patch.object(sessions.os, 'kill', side_effect=ProcessLookupError):
            self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
            self.assertIsNone(sessions.recover_pending(self.root, self.scope['subject']))
        self.assertEqual(foreign.read_bytes(), original)
        self.assertFalse(foreign.with_suffix('.meta.json').exists())
        self.assertEqual(files, {f:f.read_bytes() for f in attempt.rglob('*') if f.is_file()})
        recovered = json.loads(second.index.read_text())
        self.assertEqual(recovered['session_id'], check.parse_frontmatter(foreign)['codex_session'])
        self.assertEqual(recovered['record_sha256'], sessions.sha(original))
        self.assertNotIn('packet_sha256', recovered)
        self.assertNotIn('reply_sha256', recovered)
        self.assertEqual(self.calls, 2)
        third = sessions.Session(self.root, review.subject_scope(self.root, self.scope['subject'], 3),
                                 self.binding, None, [])
        self.sid = str(uuid.uuid4())
        self.leaf = None
        self.history = self.history.with_name('replacement.jsonl')
        with patch.object(sessions, 'claude_history', return_value=self.history):
            _, meta, packet = self.dispatch(session=third, paths=['value.txt'])
        self.assertIn('boundary A', packet)
        self.assertIn('L2-1', packet)
        checkpoint = meta['review_session']
        self.assertEqual(checkpoint['mode'], 'baseline')
        for key in ('previous_record_sha256','previous_packet_sha256','previous_reply_sha256'):
            self.assertIsNone(checkpoint[key])
        self.record(meta, 3)
        self.assertEqual(self.calls, 3)

    def test_standalone_deleted_input_needs_committed_matching_blob(self):
        from test_review_policy import routed_fixture
        # README is the standalone fallback's only input. Include value.txt in the
        # later baseline so the new lap has a complete current input as well.
        self.reply, meta, self.prompt = routed_fixture(self.root, self.scope['subject'],
                                                      {'head':self.git('rev-parse','HEAD')})
        self.record(meta)
        self.commit()
        scope = review.subject_scope(self.root, self.scope['subject'], 2)
        session = sessions.Session(self.root, scope, self.binding, None, [])
        self.assertFalse(session.index.exists())
        def packet():
            return session.packet(['value.txt'], review.evidence(self.root, ['value.txt']), 'Review', None)[0][0]
        with self.assertRaisesRegex(ValueError, 'every previously delivered'):
            packet()
        (self.root/'README.md').unlink()
        self.commit()
        text = packet()
        self.assertIn('REPLACEMENT BOUNDARY project:README.md', text)
        self.assertIn(meta['inputs'][0]['hash'], text)
        self.assertIn(meta['inputs'][0]['revision'], text)
        for invalid in ({'revision':'main'}, {'revision':self.git('rev-parse','HEAD:value.txt')},
                        {'hash':'0'*64}, {'source':'plugin'}):
            altered = dict(meta['inputs'][0], **invalid)
            with patch.object(review, 'prior_lap', return_value=(meta,[altered])), self.assertRaises(ValueError):
                packet()

    def quota_after_foreign_lap(self, extra_dirty=None):
        from amc_evidence import Execution
        from test_review_policy import FakeServer
        import amc_review_codex as native
        self.foreign_lap()
        preferred=[]
        def refuse(*args, **kwargs):
            attempt=Execution(self.root,'review','native-quota-fixture')
            attempt.update('failed',review_scope=kwargs['review_scope'])
            (attempt.path/'review.stdout.jsonl').write_text(json.dumps(
                {'type':'result','is_error':True,'error':{'type':'quota_exceeded'}})+'\n')
            preferred.append(attempt)
            if extra_dirty:self.write(extra_dirty,'Unrelated dirty record\n')
            raise review.ReviewFailure('Scripted native quota refusal',attempt)
        profile={'native_cli':'amc/0.167.2','state':'qualified','source_binding':native.source_binding(),
                 'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},'context_window':475000,'ceiling':600000}
        self.prompt='Original unsorted caller prompt'
        with patch.object(usage,'budget',return_value='ok'), \
             patch.object(sessions,'qualification',return_value=None), \
             patch.object(review,'review',side_effect=refuse), \
             patch.object(native,'budget',return_value='ok'), \
             patch.object(native,'AppServer',FakeServer), \
             patch.object(native,'profile_for',return_value=profile), \
             patch.object(native,'run',wraps=native.run) as alternate:
            if extra_dirty:
                with self.assertRaisesRegex(ValueError,'committed evidence'):
                    review.review_selected(self.root,self.prompt,['value.txt','boundary.txt'],
                                           subject=self.scope['subject'],lap=2)
                self.assertEqual(alternate.call_count,0)
                return
            _,meta,packet=review.review_selected(self.root,self.prompt,['value.txt','boundary.txt'],
                                                subject=self.scope['subject'],lap=2)
            self.assertEqual(alternate.call_count,1)
        self.assertEqual(len(preferred),1)
        self.assertEqual(packet.count('PREVIOUS LAP AND ALL CARRIED FINDINGS'),1)
        self.assertEqual(packet.count(self.prompt),1)
        for row in meta['inputs']:
            self.assertEqual(row['hash'],sessions.sha((self.root/row['path']).read_bytes()))
        self.assertEqual({r['path'] for r in meta['inputs']},{'value.txt','boundary.txt'})
        self.assertEqual(json.loads((Path(meta['attempt_dir'])/'manifest.json').read_text())['preferred_attempt'],
                         str(preferred[0].path))
        out=self.record(meta,2)
        review.verify_lap(out,check)

    def test_native_quota_fallback_after_foreign_keeps_original_unsorted_packet(self):
        self.quota_after_foreign_lap()

    def test_native_quota_fallback_does_not_allow_other_dirty_project_input(self):
        self.quota_after_foreign_lap('unrelated.txt')

    def test_native_quota_fallback_does_not_allow_another_execution_record(self):
        self.quota_after_foreign_lap('docs/supporting/executions/unrelated.md')

    def test_native_missing_sidecar_refuses(self):
        _, meta, _ = self.dispatch()
        out = self.record(meta)
        self.commit()
        out.with_suffix('.meta.json').unlink()
        self.commit()
        for preferred in ('ok', 'stop: claude quota'):
            with self.subTest(preferred=preferred), \
                 patch.object(usage, 'budget', side_effect=lambda root, provider, *args:
                              preferred if provider == 'claude' else 'ok'), \
                 patch.object(review, 'invoke') as invoke, patch('amc_review_codex.AppServer') as server:
                with self.assertRaisesRegex(check.CheckError, 'missing its metadata sidecar'):
                    review.review_selected(self.root, 'Review', ['value.txt'], subject=self.scope['subject'], lap=2)
                invoke.assert_not_called()
                server.assert_not_called()


if __name__ == '__main__': unittest.main()
