"""Upgrade projects whose old shared settings contain Codex's reviewer policy."""
import json
import copy
import unittest
from contextlib import contextmanager
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, PACKAGE, Repo, check, read_only_lock_stream, state
import amc_manage
from amc_codex_review_policy import SETTING
from amc_paths import COMMON_ROOT


SHARED = 'amc.json'
SIDECAR = state.SIDECAR


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True)


def cli(root, script, *args):
    return subprocess.run([sys.executable, '-B', str(script), *map(str, args)],
                          cwd=root, capture_output=True, text=True, timeout=30)


def manage(root, operation):
    return cli(root, PACKAGE / 'scripts/amc_manage.py', '--root', root, operation)


def read(root, name):
    return json.loads((root / name).read_text())


def snapshot(root):
    return (git(root, 'rev-parse', 'HEAD'), git(root, 'status', '--porcelain'),
            git(root, 'ls-files', '--stage', '--', SHARED, SIDECAR),
            *[(root / name).read_bytes() if (root / name).exists() else None
              for name in (SHARED, SIDECAR)])


class ReviewerSettingMigration(Repo):
    synthetic_budget_qualification = False

    @contextmanager
    def project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            git(root, 'clone', '-q', str(self.root), '.')
            git(root, 'config', 'commit.gpgsign', 'false')
            git(root, 'config', 'user.email', 'migration@example.invalid')
            git(root, 'config', 'user.name', 'Migration fixture')
            yield root

    def good(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def refused(self, root, operation, *messages):
        before = snapshot(root)
        result = manage(root, operation)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        for message in messages:
            self.assertIn(message, result.stdout + result.stderr)
        self.assertEqual(snapshot(root), before)
        return result.stdout + result.stderr

    def legacy(self, root, policy='never', sidecar=None):
        shared = check.load_settings(root, raw=True)
        shared.update({SETTING: policy, 'review_laps': 7})
        state.atomic_json(root / SHARED, shared)
        if sidecar is not None:
            state.atomic_json(root / SIDECAR, sidecar)
        git(root, 'add', '.')
        git(root, 'commit', '-qm', 'saved project settings')
        return shared

    def test_old_initialized_files_keep_policy_on_upgrade(self):
        for policy in ('usage-only', 'never'):
            with self.subTest(policy=policy), self.project() as root:
                self.good(manage(root, 'init'))
                # These releases saved merged shared defaults. Their sidecar either
                # predates the host key, or already records the matching preference.
                shared = read(root, SHARED)
                shared.update({SETTING: policy, 'review_laps': 7})
                sidecar = read(root, SIDECAR)
                sidecar.pop(SETTING, None)
                if policy == 'usage-only':
                    sidecar[SETTING] = policy
                state.atomic_json(root / SHARED, shared)
                state.atomic_json(root / SIDECAR, sidecar)
                git(root, 'add', '.')
                git(root, 'commit', '-qm', 'legacy settings with policy in shared defaults')
                self.assertEqual(state.settings(root)[SETTING], policy)
                before = git(root, 'rev-parse', 'HEAD').strip()
                self.good(manage(root, 'init'))
                # Check exactly which settings the migration committed.
                first = git(root, 'rev-list', '--reverse', before + '..HEAD').splitlines()[0]
                paths = set(git(root, 'diff', '--name-only', before, first).splitlines())
                self.assertEqual(paths, {SHARED} if SETTING in sidecar else {SHARED, SIDECAR})
                del shared[SETTING]
                self.assertEqual(json.loads(git(root, 'show', first + ':' + SHARED)), shared)
                self.assertEqual(json.loads(git(root, 'show', first + ':' + SIDECAR)),
                                 {**sidecar, SETTING: policy})
                self.assertNotIn(SETTING, read(root, SHARED))
                self.assertEqual(check.load_settings(root)['review_laps'], 7)
                self.assertEqual(read(root, SIDECAR)[SETTING], policy)
                self.assertEqual(git(root, 'status', '--porcelain'), '')
                self.good(manage(root, 'init'))
                self.assertEqual(read(root, SIDECAR)[SETTING], policy)
                self.assertNotIn(SETTING, read(root, SHARED))

    def test_shared_only_origin_and_default_archive_scope(self):
        self.legacy(self.root)
        (self.root / 'archive').mkdir()
        archive_file = self.root / 'archive/private'
        archive_file.write_text('owner data')
        self.refused(self.root, 'init', 'clean')
        archive_file.unlink()
        self.good(manage(self.root, 'init'))
        self.assertEqual(read(self.root, SIDECAR)['active_host'], 'claude')
        self.assertEqual(read(self.root, SIDECAR)[SETTING], 'never')
        with self.project() as root:
            self.legacy(root, sidecar={'active_host': 'codex', 'exclude_archives': True})
            (root / 'archive').mkdir(exist_ok=True)
            excluded = root / 'archive/private'
            excluded.write_text('excluded owner data')
            self.good(manage(root, 'init'))
            self.assertEqual(excluded.read_text(), 'excluded owner data')
            self.assertEqual(git(root, 'ls-files', '--', 'archive'), '')

    def test_missing_and_invalid_or_conflicting_saved_policies(self):
        for policy, sidecar in [('never', {SETTING: 'usage-only'}), ('sometimes', {}),
                                ('usage-only', {SETTING: 'invalid'})]:
            with self.subTest(policy=policy, sidecar=sidecar), self.project() as root:
                self.legacy(root, policy, sidecar)
                self.refused(root, 'init', SETTING)

    def test_init_refuses_dirty_untracked_and_malformed_settings(self):
        for name in (SHARED, SIDECAR):
            for condition in ('staged', 'unstaged', 'untracked', 'malformed'):
                with self.subTest(name=name, condition=condition), self.project() as root:
                    self.legacy(root, sidecar={'active_host': 'claude'})
                    path = root / name
                    if condition == 'malformed':
                        path.write_text('{broken\n')
                        git(root, 'commit', '-qam', 'invalid settings')
                    elif condition == 'untracked':
                        git(root, 'rm', '--cached', name)
                        git(root, 'commit', '-qm', 'settings file belongs to owner')
                    else:
                        path.write_text(path.read_text() + '\n')
                        if condition == 'staged':
                            git(root, 'add', name)
                    refusal = self.refused(root, 'init')
                    self.assertNotIn('commit both together', refusal)

    def test_interrupted_migration_refuses_with_manual_completion_steps(self):
        for shared_key_removed in (False, True):
            with self.subTest(removed=shared_key_removed), self.project() as root:
                shared = self.legacy(root, sidecar={'active_host': 'claude'})
                state.atomic_json(root / SIDECAR, {'active_host': 'claude', SETTING: 'never'})
                if shared_key_removed:
                    del shared[SETTING]
                    state.atomic_json(root / SHARED, shared)
                self.refused(root, 'init', SHARED, SIDECAR, 'stage', 'commit')

    def test_crlf_checkout_migrates_and_recognizes_interrupted_writes(self):
        def checkout_settings(root):
            for name in (SHARED, SIDECAR):
                (root / name).unlink()
            git(root, 'checkout-index', '--index', '--', SHARED, SIDECAR)
            for name in (SHARED, SIDECAR):
                self.assertIn(b'\r\n', (root / name).read_bytes())

        for checkpoint in ('clean', 'sidecar', 'both'):
            with self.subTest(checkpoint=checkpoint), self.project() as root:
                git(root, 'config', 'core.safecrlf', 'false')
                (root / '.gitattributes').write_text(
                    f'{SHARED} text eol=crlf\n{SIDECAR} text eol=crlf\n')
                shared = self.legacy(root, sidecar={'active_host': 'claude'})
                checkout_settings(root)
                self.assertEqual(git(root, 'status', '--porcelain'), '')
                if checkpoint == 'clean':
                    self.good(manage(root, 'init'))
                    self.assertEqual(read(root, SIDECAR)[SETTING], 'never')
                    self.assertNotIn(SETTING, read(root, SHARED))
                    self.assertEqual(git(root, 'status', '--porcelain'), '')
                else:
                    state.atomic_json(root / SIDECAR, {'active_host': 'claude', SETTING: 'never'})
                    if checkpoint == 'both':
                        del shared[SETTING]
                        state.atomic_json(root / SHARED, shared)
                        # Staging and checking out the migration gives CRLF working
                        # files and normalized blobs in the index.
                        git(root, 'add', '--', SHARED, SIDECAR)
                        checkout_settings(root)
                    self.refused(root, 'init', SHARED, SIDECAR, 'stage', 'commit')

    def test_index_hints_cannot_hide_owner_edits_during_migration(self):
        for name in (SHARED, SIDECAR):
            with self.subTest(name=name), self.project() as root:
                self.legacy(root, sidecar={'active_host': 'claude'})
                git(root, 'update-index', '--assume-unchanged', name)
                updated = read(root, name)
                if name == SHARED:
                    updated['review_laps'] = 8
                else:
                    updated['exclude_archives'] = True
                state.atomic_json(root / name, updated)
                self.assertEqual(git(root, 'status', '--porcelain'), '')
                self.refused(root, 'init', name)
                self.assertTrue(git(root, 'ls-files', '-v', '--', name).startswith('h '))

    def test_migration_releases_its_shared_lock_on_error(self):
        self.legacy(self.root)
        lock = state.common_dir(self.root) / check.RUN_LOCK
        with patch.object(check.os, 'fdopen', read_only_lock_stream):
            with self.assertRaisesRegex(OSError, 'not writable'):
                amc_manage.initialize(self.root)
        self.assertFalse(lock.exists())

        def fail_migration(root):
            record = json.loads(lock.read_text())
            self.assertEqual(set(record), {'time', 'what'})
            self.assertEqual(record['what'], 'Codex reviewer settings migration')
            raise OSError('synthetic migration failure')

        with patch.object(amc_manage, '_migrate_review_setting', side_effect=fail_migration):
            with self.assertRaisesRegex(OSError, 'synthetic migration failure'):
                amc_manage.initialize(self.root)
        self.assertFalse(lock.exists())

    def test_guarded_and_ordinary_management_preserve_work_and_history(self):
        with self.project() as root:
            self.legacy(root)
            with state.common_dir(root).joinpath('amc-run.lock').open('x') as lock:
                lock.write('active stage')
                lock.flush()
                self.refused(root, 'init', 'stage holds the run lock')
                self.assertEqual((state.common_dir(root) / check.RUN_LOCK).read_text(), 'active stage')
        with self.subTest(legacy=False), self.project() as root:
            self.good(manage(root, 'init'))
            (root / 'README.md').write_text('unrelated dirty work')
            refusal = self.refused(root, 'init', 'clean')
            self.assertNotIn('commit both together', refusal)
            git(root, 'commit', '-qam', 'owner work')
            self.good(manage(root, 'init'))

    def test_init_identifies_a_brief_worktree_blocking_migration(self):
        self.start_fixture()
        self.legacy(self.root)
        worktree = self.root.resolve() / '.git/amc-worktrees/d0001/phase-1-review'
        self.git('worktree', 'add', '-qb', 'amc/d0001/brief/phase-1/review', str(worktree), 'HEAD')
        self.refused(self.root, 'init', str(worktree), 'finish or recover', 'main checkout')

    def test_unfinished_brief_marker_blocks_settings_migration(self):
        self.start_fixture()
        self.legacy(self.root)
        marker = state.common_dir(self.root) / state.context(self.root).run_root / 'phase-1/review.json'
        state.atomic_json(marker, {'deliverable': 'd0001', 'state': 'building'})
        self.refused(self.root, 'init', str(marker), 'finish or recover')
        self.assertEqual(read(marker.parent, marker.name)['state'], 'building')

    def test_init_identifies_a_pending_controller_question_blocking_migration(self):
        self.legacy(self.root)
        checkpoint = state.common_dir(self.root) / 'amc-controller.json'
        state.atomic_json(checkpoint, {'state': 'pending', 'pending': {'question': 'Resume the build?'}})
        original = checkpoint.read_bytes()
        self.refused(self.root, 'init', checkpoint.name, 'previous AMC installation',
                     'answer', 'recover', 'init')
        self.assertEqual(checkpoint.read_bytes(), original)

    def test_reduced_checker_distinguishes_raw_and_codex_migration_diagnostics(self):
        self.legacy(self.root)
        if SETTING in read(COMMON_ROOT, 'defaults.json'):
            self.assertEqual(check.load_settings(self.root, raw=True)[SETTING], 'never')
            return
        before = snapshot(self.root)
        with self.assertRaisesRegex(check.CheckError, 'unknown key'):
            check.load_settings(self.root, raw=True)
        calls = [
            (COMMON_ROOT / 'scripts/amc_check.py', ['--host', PACKAGE, 'status']),
            (PACKAGE / 'scripts/amc_review.py', ['--prompt', 'README.md', '--subject', 'spec']),
            (PACKAGE / 'scripts/amc_preflight.py', ['--review-budget']),
            (PACKAGE / 'scripts/amc_run.py', []),
        ]
        expected = shlex.join(['python3', str(PACKAGE / 'scripts/amc_manage.py'),
                               '--root', str(self.root.resolve()), 'init'])
        for script, args in calls:
            with self.subTest(script=script):
                result = cli(self.root, script, *args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(expected, result.stdout + result.stderr)
                self.assertIn(SIDECAR, result.stdout + result.stderr)
                self.assertEqual(snapshot(self.root), before)
                if script.name == 'amc_run.py':
                    self.assertIn('AMC stopped:', result.stderr)
                    self.assertFalse((self.root / '.git/amc-controller.lock').exists())
        self.assertFalse((self.root / 'docs/supporting/temp/amc').exists())

        # The printed command must also run when both installation and project
        # directories need shell quoting.
        from amc_package import build
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory).resolve()
            plugin = base / 'installed plugin'
            project = base / 'project with spaces'
            build(plugin)
            git(self.root, 'clone', '-q', str(self.root), str(project))
            git(project, 'config', 'commit.gpgsign', 'false')
            git(project, 'config', 'user.name', 'Migration fixture')
            git(project, 'config', 'user.email', 'migration@example.invalid')
            status = cli(project, plugin / 'common/scripts/amc_check.py', '--host', plugin, 'status')
            self.assertEqual(status.returncode, 1)
            diagnostic = (status.stdout + status.stderr).strip()
            command = shlex.split(diagnostic[diagnostic.index('python3 '):])
            self.assertEqual(command, ['python3', str(plugin / 'scripts/amc_manage.py'), '--root',
                                       str(project), 'init'])
            self.good(subprocess.run(command, cwd=project, capture_output=True, text=True, timeout=30))
            self.assertEqual(read(project, SIDECAR)[SETTING], 'never')


class PendingReviewMigration(Repo):
    def test_validated_review_survives_upgrade_and_records_once(self):
        from test_review_policy import routed_fixture
        root = self.root.resolve()
        self.assertEqual(manage(root, 'init').returncode, 0)
        self.start_fixture()
        reduced = SETTING not in read(COMMON_ROOT, 'defaults.json')

        def save_legacy_settings():
            shared = read(root, SHARED)
            sidecar = read(root, SIDECAR)
            shared[SETTING] = sidecar.pop(SETTING)
            state.atomic_json(root / SHARED, shared)
            state.atomic_json(root / SIDECAR, sidecar)
            self.commit()

        # On the old contract dispatch actually reads the legacy preference. The
        # reduced contract creates the same validated fixture first, then restores
        # the old saved setting without touching the native reply or its receipt.
        if not reduced:
            save_legacy_settings()
        _, original, _ = routed_fixture(root)
        self.commit()  # Preserve the public execution record while its lap is pending.
        if reduced:
            save_legacy_settings()
        self.assertEqual(self.git('status', '--porcelain'), '')
        attempt = Path(original['attempt_dir'])
        out = root / f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md'
        record = ['review', attempt / 'reply.json', '--meta', attempt / 'reply.meta.json',
                  '--prompt', attempt / 'instructions.md', '--summary', 'Pending review',
                  '--lap', '1', '--out', out]
        verify = ['verify-lap', out]
        checker = COMMON_ROOT / 'scripts/amc_check.py'

        def evidence():
            return {p.relative_to(root): p.read_bytes() for directory in
                    (attempt.parent, root / 'docs/supporting/executions') for p in directory.rglob('*')
                    if p.is_file()}

        retained = evidence()
        self.assertFalse(out.exists())
        if reduced:
            # The completed dispatch released this lock. Its absence distinguishes
            # a preflight refusal from a record attempt that opened it for writing.
            (root / '.git/amc-review-dispatch.lock').unlink()
            before = snapshot(root)
            locks = {p.name: p.read_bytes() for p in (root / '.git').glob('amc-*.lock')}
            expected = shlex.join(['python3', str(PACKAGE / 'scripts/amc_manage.py'),
                                   '--root', str(root), 'init'])
            for args in (record, verify):
                with self.subTest(command=args[0]):
                    result = cli(root, checker, '--host', PACKAGE, *args)
                    self.assertEqual(result.returncode, 1)
                    self.assertIn(expected, result.stdout + result.stderr)
                    self.assertIn(SIDECAR, result.stdout + result.stderr)
                    self.assertEqual(snapshot(root), before)
                    self.assertEqual(evidence(), retained)
                    self.assertEqual({p.name: p.read_bytes() for p in (root / '.git').glob('amc-*.lock')}, locks)
                    self.assertFalse(out.exists())
                    self.assertFalse(out.with_suffix('.meta.json').exists())

        result = manage(root, 'init')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn(SETTING, read(root, SHARED))
        self.assertEqual(read(root, SIDECAR)[SETTING], original['policy_config'][SETTING])
        for args in (record, verify):
            result = cli(root, checker, '--host', PACKAGE, *args)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        saved = json.loads(out.with_suffix('.meta.json').read_text())
        for key in ('selection', 'policy_config', 'policy_config_hash', 'submission'):
            self.assertEqual(saved[key], original[key])
        self.assertEqual(evidence(), retained)


class LegacyReviewerReceipts(unittest.TestCase):
    """Complete retained old-shape native fixtures, never stripped new metadata."""
    def fixture(self):
        from test_review_sessions import ProductionSession
        fixture=ProductionSession()
        self.addCleanup(fixture.doCleanups)
        fixture.setUp()
        # Literal receipt from the pre-choice contract, including its original hash.
        fixture.route={'provider':'claude','route':'preferred','reason':'ok',
            'basis':{'preferred':'claude','policy':'usage-only','preferred_usage':'ok',
                     'fallback_usage':'ok','quota_refusal':False},
            'policy_hash':'b298ac65e70147cc0f8e9429e98ca04ce5afa38e48bfc7255fea071d360f78f5'}
        fixture.policy={'review_fallback':'usage-only','review_laps':5,
            'reviewer':{'model':'claude-opus-5-5','effort':'xhigh'},
            'reviewer_fallback':{'model':'gpt-6.1-sol','effort':'xhigh'},'usage':{}}
        return fixture

    def test_committed_old_receipt_verifies_byte_consistently_after_choice_change(self):
        from test_runtime import review
        fixture=self.fixture()
        _, meta, _=fixture.dispatch()
        out=fixture.record(meta);fixture.commit()
        before=(out.read_bytes(),out.with_suffix('.meta.json').read_bytes())
        config=state.settings(fixture.root);config['codex_reviewer']='always'
        state.atomic_json(fixture.root/SIDECAR,config);fixture.commit()
        review.verify_lap(out,check)
        self.assertEqual((out.read_bytes(),out.with_suffix('.meta.json').read_bytes()),before)
        self.assertEqual(meta['selection'],fixture.route)

    def test_completed_old_native_attempt_survives_settings_migration_then_records(self):
        from test_runtime import review
        fixture=self.fixture()
        _, meta, full=fixture.dispatch()
        directory=Path(meta['attempt_dir'])
        original=(directory/'reply.meta.json').read_bytes()
        shared=check.load_settings(fixture.root);shared['review_fallback']='usage-only'
        state.atomic_json(fixture.root/SHARED,shared)
        sidecar=state.settings(fixture.root);sidecar.pop('codex_reviewer');sidecar.pop('review_fallback')
        state.atomic_json(fixture.root/SIDECAR,sidecar);fixture.commit()
        amc_manage.initialize(fixture.root)
        with patch.object(review,'select_reviewer',side_effect=AssertionError('Do not resend legacy pending result')):
            reply,recovered,packet=review.review_selected(fixture.root,'unused',[],subject=fixture.scope['subject'])
        self.assertEqual(recovered,meta);self.assertEqual(packet,full);self.assertEqual(fixture.calls,1)
        self.assertEqual((directory/'reply.meta.json').read_bytes(),original)
        out=fixture.record(recovered);fixture.commit();review.verify_lap(out,check)
        self.assertNotIn('codex_reviewer',recovered['policy_config'])
        self.assertEqual(state.settings(fixture.root)['codex_reviewer'],'fallback')

    def test_old_new_choice_omissions_and_contradictions_are_refused(self):
        import amc_review_records as records
        import amc_codex_review_policy as routing
        fixture=self.fixture();_,meta,_=fixture.dispatch()
        bad=copy.deepcopy(meta);bad['policy_config']['codex_reviewer']='fallback'
        bad['policy_config_hash']=routing.policy_hash(bad['policy_config'])
        with self.assertRaises(check.CheckError):records.validate_metadata(bad)
        modern=routing.receipt('claude','usage-only','ok','ok',codex_reviewer='fallback',cannot_run=None)
        bad=copy.deepcopy(meta);bad['selection']=modern
        with self.assertRaises(check.CheckError):records.validate_metadata(bad)
        bad['policy_config']['codex_reviewer']='always'
        bad['policy_config_hash']=routing.policy_hash(bad['policy_config'])
        with self.assertRaises(check.CheckError):records.validate_metadata(bad)
