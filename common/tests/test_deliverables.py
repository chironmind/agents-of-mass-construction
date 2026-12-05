"""Two delivery cycles and the one-commit deliverable start."""
import contextlib
import fcntl
import io
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from test_amc_check import amc, FIXTURE, SPEC, run
import amc_context
from amc_context import ContextError, parse_index, render_index


class ScopedProcedures(unittest.TestCase):
    def test_spec_change_gate_and_review_use_the_deliverable_proposal(self):
        reference = Path(__file__).resolve().parents[1]/'reference'
        expected = '<deliverable-root>/supporting/phase-<N>-spec-change.md'
        for name, minimum in [('stages/plan.md', 2), ('stage-documents.md', 1)]:
            text = (reference/name).read_text()
            proposals = re.findall(r'`([^`\n]*phase-<N>-spec-change\.md)`', text)
            self.assertGreaterEqual(len(proposals), minimum, name)
            self.assertEqual(set(proposals), {expected}, name)


class Deliverables(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.git('config', 'commit.gpgsign', 'false')
        self.write('README.md', 'Fixture\n'); self.commit()
        amc.set_host(FIXTURE)

    def git(self, *args):
        result = subprocess.run(['git', '-C', str(self.root), *args], capture_output=True, text=True)
        if result.returncode: raise AssertionError(result.stderr)
        return result.stdout.strip()

    def write(self, name, text):
        path = self.root / name; path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text); return path

    def commit(self):
        self.git('add', '.'); self.git('commit', '-qm', 'Fixture')

    def finish(self, context):
        self.write(context.paths['intake'], '---\ntype: intake\nsummary: Interview\nstatus: done\n---\n')
        self.write(context.paths['spec'], SPEC.replace('status: draft', 'status: approved'))
        for n in (1, 2):
            self.write(context.phase(n) + '/closeout.md', f'---\ntype: closeout\nsummary: Done\nphase: {n}\n---\n')
        self.commit()

    def test_start_succeeds_while_another_file_holds_the_controller_lock(self):
        with (self.root/'.git/amc-controller.lock').open('a') as held:
            fcntl.flock(held, fcntl.LOCK_EX)
            journal = amc.start_deliverable(self.root, 'First', 'first', 'idea')
        self.assertEqual(journal['id'], 'd0001')

    def test_start_refuses_when_the_run_lock_exists_and_keeps_it(self):
        lock = self.root/'.git/amc-run.lock'
        lock.write_text('{}')
        with self.assertRaises(ContextError) as caught:
            amc.start_deliverable(self.root, 'First', 'first', 'idea')
        self.assertIn('Project run lock is held', str(caught.exception))
        self.assertTrue(lock.exists())

    def test_a_start_holds_a_lock_of_time_and_what(self):
        lock, held, real = self.root/'.git/amc-run.lock', [], amc._git_run

        def spy(repo, argv, text=True):
            if lock.exists() and not held:
                held.append(json.loads(lock.read_text()))
            return real(repo, argv, text)
        with patch.object(amc, '_git_run', spy):
            amc.start_deliverable(self.root, 'First', 'first', 'idea')
        self.assertEqual(len(held), 1)
        self.assertEqual(set(held[0]), {'time', 'what'})
        self.assertEqual(held[0]['what'], 'deliverable start')
        self.assertFalse(lock.exists())

    def test_two_nested_deliverables_do_not_reuse_phase_records(self):
        first = amc.start_deliverable(self.root, 'First', 'first', 'Initial idea\nsecond line')
        a = amc.deliverable_context(self.root)
        self.assertEqual(first['id'], 'd0001')
        self.assertEqual(a.branch(1), 'amc/d0001/phase-1')
        self.assertIn('Initial idea\nsecond line', (self.root/a.paths['intake']).read_text())
        self.finish(a)
        self.assertEqual(amc.project_status(self.root)['stage'], 'done')
        before = {p:self.git('show', 'HEAD:' + p) for p in self.git('ls-files', '--', a.base).splitlines()}
        amc.start_deliverable(self.root, 'Second', 'second', 'New scope')
        b = amc.deliverable_context(self.root)
        status = amc.project_status(self.root)
        self.assertEqual((b.id, status['stage']), ('d0002', 'intake'))
        self.assertIsNone(status['spec'])
        self.assertNotEqual(a.paths['reviews'], b.paths['reviews'])
        self.assertNotEqual(a.run_root, b.run_root)
        self.assertEqual(amc.deliverable_context(self.root, deliverable=a.id).paths, a.paths)
        for path, text in before.items(): self.assertEqual(self.git('show', 'HEAD:' + path), text)
        self.assertEqual(self.git('status', '--porcelain'), '')

    def test_nested_spec_approval_commits_project_companions_unchanged(self):
        amc.start_deliverable(self.root, 'First', 'first', 'idea')
        context = amc.deliverable_context(self.root)
        self.write(context.paths['spec'], SPEC)
        companions = {}
        for name, kind in [('GLOSSARY', 'glossary'), ('PROPOSALS', 'proposals'),
                           ('KNOWN-ISSUES', 'known-issues')]:
            path = self.write('docs/' + name + '.md', '')
            raw = f'---\r\ntype: {kind}\r\nsummary: Fixture\r\n---\r\n\r\nKeep spaces.  \r\n'.encode()
            path.write_bytes(raw)
            companions[str(path.relative_to(self.root))] = raw
        code, out = run('approve', context.paths['spec'], *companions,
                        '--message', 'approve spec', '--root', self.root)
        self.assertEqual(code, 0, out)
        self.assertEqual((self.root/context.paths['spec']).read_text(),
                         SPEC.replace('status: draft', 'status: approved', 1))
        for name, raw in companions.items():
            self.assertEqual((self.root/name).read_bytes(), raw)
        self.assertEqual(set(self.git('show', '--name-only', '--format=', 'HEAD').splitlines()),
                         {context.paths['spec'], *companions})
        self.assertEqual(self.git('status', '--porcelain'), '')

    def test_nested_approval_rejects_foreign_and_status_bearing_companions(self):
        amc.start_deliverable(self.root, 'First', 'first', 'idea')
        first = amc.deliverable_context(self.root)
        self.finish(first)
        amc.start_deliverable(self.root, 'Second', 'second', 'idea')
        current = amc.deliverable_context(self.root)
        self.write(current.paths['spec'], SPEC)
        self.write('docs/GLOSSARY.md', SPEC)
        self.write('docs/supporting/unrelated.md', '---\ntype: log\nsummary: Other\n---\n')
        self.commit()
        head = self.git('rev-parse', 'HEAD')
        for bad in (first.paths['spec'], 'docs/GLOSSARY.md', 'docs/supporting/unrelated.md'):
            with self.subTest(path=bad):
                code, out = run('approve', current.paths['spec'], bad,
                                '--message', 'must refuse', '--root', self.root)
                self.assertEqual(code, 1, out)
                self.assertIn('active deliverable', out)
                self.assertEqual((self.root/current.paths['spec']).read_text(), SPEC)
                self.assertEqual(self.git('rev-parse', 'HEAD'), head)
                self.assertEqual(self.git('status', '--porcelain'), '')

    def test_review_status_and_compact_handoff_follow_selected_deliverable(self):
        amc.start_deliverable(self.root, 'First','first','idea');a=amc.deliverable_context(self.root)
        self.write(a.paths['reviews']+'/spec/lap-1.md','---\ntype: review\nsummary: First review\nverdict: ready\nlap: 1\n---\n')
        self.commit();self.finish(a)
        amc.start_deliverable(self.root, 'Second','second','idea');b=amc.deliverable_context(self.root)
        self.write(b.paths['reviews']+'/spec/lap-1.md','---\ntype: review\nsummary: Second review\nverdict: not ready\nlap: 1\n---\n')
        self.commit()
        current=amc.project_status(self.root)
        self.assertEqual(current['reviews']['spec'],{'laps':1,'verdict':'not ready'})
        old=amc.Source(self.root,'HEAD',a.id)
        self.assertEqual(amc._reviews(old,a.paths['reviews'])['spec']['verdict'],'ready')
        compact=amc.compact_status(current,self.root)
        self.assertEqual(compact['handoff'],b.paths['handoff'])
        self.assertEqual(compact['deliverable'],{'id':'d0002','title':'Second'})
        self.assertEqual(compact['deliverables'],[{'id':'d0001','title':'First','complete':True},
                                                  {'id':'d0002','title':'Second','complete':False}])
        self.assertEqual(current['deliverable']['paths']['handoff'],b.paths['handoff'])

    def test_review_into_an_inactive_deliverable_is_admitted_against_its_own_ledger(self):
        amc.start_deliverable(self.root, 'First', 'first', 'idea'); a = amc.deliverable_context(self.root)
        lap = a.paths['reviews'] + '/spec/lap-1.md'
        self.write(lap, '---\ntype: review\nsummary: First review\nverdict: ready\nlap: 1\n---\n')
        self.commit(); self.finish(a)
        amc.start_deliverable(self.root, 'Second', 'second', 'idea')
        self.assertNotEqual(amc.deliverable_context(self.root).id, a.id)
        before = (self.root/lap).read_bytes()
        self.write('reply.json', '{"verdict": "not ready", "findings": [], "resolved": []}')
        self.write('prompt.md', 'Review it.\n')
        self.write('meta.json', '{"session_id": "s", "model": "m", "effort": "high"}')
        code, out = run('review', self.root/'reply.json', '--prompt', self.root/'prompt.md',
                        '--meta', self.root/'meta.json', '--out', self.root/lap,
                        '--summary', 'Spec lap 1.', '--lap', 1)
        self.assertEqual(code, 1, out); self.assertIn('Lap 1 is not the next lap of spec', out)
        self.assertEqual((self.root/lap).read_bytes(), before)

    def test_start_calls_no_host_boundary_hook(self):
        def hook(name):
            if name != 'deliverable_boundary':
                return None
            def forbidden(*args, **kwargs):
                raise AssertionError(name)
            return forbidden
        with patch.object(amc, '_hook', side_effect=hook):
            self.assertEqual(amc.start_deliverable(self.root, 'First', 'first', 'idea')['id'], 'd0001')

    def test_the_takeover_commands_and_the_lifecycle_class_are_gone(self):
        for argv in (('context', '--root', self.root, '--boundary'),
                     ('deliverable-resolve', '--root', self.root, '--decision', 'x.md')):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as caught:
                run(*argv)
            self.assertEqual(caught.exception.code, 2, argv)
        self.assertFalse(hasattr(amc_context, 'Lifecycle'))

    def test_a_successful_start_leaves_no_run_lock(self):
        amc.start_deliverable(self.root, 'First', 'first', 'idea')
        self.assertFalse((self.root/'.git/amc-run.lock').exists())

    def test_start_is_one_commit_of_four_files(self):
        before = int(self.git('rev-list', '--count', 'HEAD'))
        amc.start_deliverable(self.root, 'First', 'first', 'idea')
        self.assertEqual(int(self.git('rev-list', '--count', 'HEAD')), before + 1)
        self.assertEqual(self.git('log', '-1', '--format=%s'), 'intake: start deliverable d0001')
        self.assertEqual(set(self.git('show', '--name-only', '--format=', 'HEAD').splitlines()), {
            'docs/deliverables.md', 'docs/supporting/handoff.md',
            'docs/deliverables/d0001-first/supporting/intake.md',
            'docs/deliverables/d0001-first/supporting/handoff.md'})
        self.assertEqual(self.git('status', '--porcelain'), '')
        self.assertFalse((self.root/'.git/amc-deliverable-starts').exists())

    def test_start_leaves_a_committed_agents_file_untouched(self):
        original = 'Owner\n<!-- AMC:START -->\nx\n<!-- AMC:END -->\n'
        self.write('AGENTS.md', original); self.commit()
        amc.start_deliverable(self.root, 'First', 'first', 'idea')
        self.assertEqual((self.root/'AGENTS.md').read_bytes(), original.encode())
        self.assertNotIn('AGENTS.md', self.git('show', '--name-only', '--format=', 'HEAD').splitlines())

    def test_a_project_without_an_index_has_no_deliverable_yet(self):
        porcelain = self.git('status', '--porcelain')
        code, out = run('context', '--root', self.root)
        self.assertEqual((code, json.loads(out)), (0, None))
        status = amc.project_status(self.root)
        self.assertEqual((status['deliverable'], status['deliverables'], status['stage']), (None, [], 'intake'))
        self.assertEqual(self.git('status', '--porcelain'), porcelain)
        self.assertFalse((self.root/'docs/deliverables.md').exists())
        self.write('body.txt', 'Question: q\nOptions: a, b\nAnswer: a\n')
        code, out = run('decision', '--body-file', self.root/'body.txt', '--label', 'x', '--root', self.root)
        self.assertEqual(code, 0, out)
        self.assertRegex(out.strip(), r'^docs/supporting/project-decisions/\d{8}T\d{6}Z-x\.md$')
        for argv in (('mark', 1, 'a', 'building'), ('review-admit', '--subject', 'spec', '--lap', 1)):
            with self.subTest(argv=argv):
                code, out = run(*argv, '--root', self.root)
                self.assertEqual(code, 1, out)
                self.assertIn('No deliverable yet', out)

    def test_a_start_writes_an_entry_of_id_title_and_slug(self):
        amc.start_deliverable(self.root, 'First', 'first', 'idea')
        self.assertEqual(set(amc.deliverable_context(self.root).as_dict()),
                         {'id', 'title', 'slug', 'base', 'paths', 'run_root'})
        entries = parse_index((self.root/'docs/deliverables.md').read_text())['entries']
        self.assertEqual(entries, [{'id': 'd0001', 'title': 'First', 'slug': 'first'}])

    def test_a_finished_project_without_an_index_starts_d0001_in_its_own_folder(self):
        spec = SPEC.replace('status: draft', 'status: approved')
        self.write('docs/spec.md', spec)
        self.write('docs/phase-1/closeout.md', '---\ntype: closeout\nsummary: Done\nphase: 1\n---\n')
        self.commit()
        self.assertIsNone(amc.project_status(self.root)['deliverable'])
        started = amc.start_deliverable(self.root, 'Next', 'next', 'idea')
        self.assertEqual((started['id'], started['base']), ('d0001', 'docs/deliverables/d0001-next'))
        self.assertEqual((self.root/'docs/spec.md').read_text(), spec)

    def test_recover_is_not_a_command_and_status_has_no_start_blockers(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as caught:
            run('deliverable-recover', '--root', self.root, '--transaction', 'a'*32)
        self.assertEqual(caught.exception.code, 2)
        self.assertNotIn('start_blockers', amc.project_status(self.root))

    def test_an_unfinished_deliverable_refuses_the_next_start(self):
        amc.start_deliverable(self.root, 'First', 'first', 'idea')
        head = self.git('rev-parse', 'HEAD')
        with self.assertRaisesRegex(ContextError, 'unfinished'):
            amc.start_deliverable(self.root, 'Second', 'second', 'idea')
        self.assertEqual(self.git('rev-parse', 'HEAD'), head)

    def test_a_bad_slug_refuses_without_writes(self):
        for slug in ('../escape', '/absolute', 'x'*65):
            with self.subTest(slug=slug), self.assertRaises(ContextError):
                amc.start_deliverable(self.root, 'First', slug, 'idea')
            self.assertEqual(self.git('status', '--porcelain'), '')

    def test_symlink_escape_and_malformed_index_refuse(self):
        outside = self.root.parent / (self.root.name + '-outside')
        outside.mkdir(); self.addCleanup(outside.rmdir)
        (self.root/'docs').symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(amc.CheckError, 'escapes'):
            amc.deliverable_context(self.root)
        (self.root/'docs').unlink()
        self.write('docs/deliverables.md', 'broken')
        with self.assertRaises(amc.CheckError): amc.deliverable_context(self.root)

    def test_the_removed_guards_are_gone(self):
        self.assertFalse(hasattr(amc, 'validate_deliverable_history'))
        self.assertFalse(hasattr(amc, 'require_current_context'))
        self.assertFalse(hasattr(amc_context, '_unique'))

    def test_parse_index_returns_the_loaded_value(self):
        v = {'version': 1, 'active': 'd0001', 'entries': [
            {'id': 'd0001', 'title': 'First', 'slug': 'first', 'extra': True}]}
        self.assertEqual(parse_index(render_index(v)), v)


if __name__ == '__main__': unittest.main()
