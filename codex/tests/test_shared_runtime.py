"""Real shared-host, cache and continuation regressions for vendor-split stage B."""
import hashlib
import json
import os
import shutil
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


class CodexMarketplacePackage(unittest.TestCase):
    """Release packaging reads committed blobs and writes only an isolated bare repo."""

    host_files = ('plugin.json', 'defaults.json', 'codex-defaults.json', 'CHARTER.md',
                  'GLOSSARY.md', 'AGENTS.md', 'README.md', 'PROPOSALS.md', 'origin.json')
    host_dirs = ('skills', 'agents', 'reference', 'templates', 'scripts')
    common_files = ('CHARTER.md', 'GLOSSARY.md', 'PROPOSALS.md', 'defaults.json', 'demo/rough-idea.md')
    common_dirs = ('reference', 'templates', 'schemas', 'scripts')
    script = PACKAGE / 'scripts/amc_package_release.py'

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = self.root / 'source'
        self.source.mkdir()
        self.env = {k: v for k, v in os.environ.items()
                    if not k.startswith(('GIT_', 'GIT_CONFIG_', 'GIT_AUTHOR_', 'GIT_COMMITTER_')) and k != 'EMAIL'}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1',
                        PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(self.root))
        self.git(self.source, 'init', '-q', '-b', 'main')
        self.configure(self.source)
        for origin, prefix, files, dirs in ((PACKAGE, 'codex', self.host_files, self.host_dirs),
                                            (COMMON_ROOT, 'common', self.common_files, self.common_dirs)):
            for name in files:
                target = self.source / prefix / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(origin / name, target)
            for name in dirs:
                shutil.copytree(origin / name, self.source / prefix / name,
                                ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        self.write('LICENSE', (PACKAGE.parent / 'LICENSE').read_bytes())
        self.write('codex/assets/amc.png', b'Codex icon fixture')
        self.write('codex/scripts/fixture-executable', b'#!/bin/sh\nexit 0\n')
        (self.source / 'codex/scripts/fixture-executable').chmod(0o755)
        for name in ('codex/tests/omitted', 'common/tests/omitted', 'codex/.package/omitted',
                     'codex/scripts/__pycache__/omitted.pyc', 'unrelated'):
            self.write(name, b'excluded\n')
        self.write('.gitignore', b'codex/.package/\n')
        self.commit()
        self.origin = self.root / 'origin.git'
        self.git(self.root, 'clone', '-q', '--bare', str(self.source), str(self.origin))
        self.git(self.source, 'remote', 'add', 'origin', str(self.origin))
        self.destination = self.root / 'destination.git'
        self.new_bare(self.destination)
        self.refs_before = self.refs(self.source), self.refs(self.origin)

    def git(self, cwd, *args, data=None, check=True, env=None):
        result = subprocess.run(['git', '-C', str(cwd), *args], input=data,
                                env=env or self.env, capture_output=True)
        if check:
            self.assertEqual(result.returncode, 0, result.stderr.decode(errors='replace'))
        return result.stdout.decode().strip() if check else result

    def configure(self, root):
        for key, value in (('user.name', 'Synthetic Test'), ('user.email', 'fixture@users.noreply.github.com'),
                           ('commit.gpgsign', 'false')):
            self.git(root, 'config', key, value)

    def new_bare(self, path, identity=True):
        self.git(self.root, 'init', '-q', '--bare', '-b', 'main', str(path))
        if identity:
            self.configure(path)
        return path

    def write(self, name, data):
        path = self.source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def commit(self):
        self.git(self.source, 'add', '-f', '.')
        self.git(self.source, 'commit', '-qm', 'synthetic package source')
        return self.git(self.source, 'rev-parse', 'HEAD')

    def refs(self, root):
        return self.git(root, 'for-each-ref', '--format=%(refname) %(objectname)')

    def release(self, destination=None, source='HEAD', env=None, cwd=None):
        return subprocess.run([sys.executable, '-B', str(self.script), '--from', source,
                               '--destination', str(destination or self.destination)], cwd=cwd or self.source,
                              env=env or self.env, capture_output=True, text=True)

    def built(self, destination=None, **kwargs):
        result = self.release(destination, **kwargs)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return json.loads(result.stdout.splitlines()[0])

    def assert_source_refs(self):
        self.assertEqual((self.refs(self.source), self.refs(self.origin)), self.refs_before)

    def expected_payload(self):
        expected = {}
        for prefix, files, dirs in (('codex', self.host_files, self.host_dirs),
                                    ('common', self.common_files, self.common_dirs)):
            for path in (self.source / prefix).rglob('*'):
                relative = path.relative_to(self.source / prefix).as_posix()
                if not path.is_file() or '__pycache__' in path.parts or path.suffix == '.pyc':
                    continue
                if relative not in files and relative.split('/')[0] not in dirs:
                    continue
                target = relative if prefix == 'codex' else 'common/' + relative
                expected[target] = (path.read_bytes(), '100755' if path.stat().st_mode & 0o111 else '100644')
        expected['LICENSE'] = ((self.source / 'LICENSE').read_bytes(), '100644')
        expected['assets/amc.png'] = ((self.source / 'codex/assets/amc.png').read_bytes(), '100644')
        return expected

    def test_committed_tree_manifest_modes_and_portable_runtime(self):
        expected = self.expected_payload()
        source_sha = self.git(self.source, 'rev-parse', 'HEAD')
        self.write('codex/README.md', b'dirty source must not be packaged')
        self.write('codex/scripts/untracked.py', b'not committed')
        record = self.built()
        self.assertEqual(record['source'], source_sha)
        tip = self.git(self.destination, 'rev-parse', 'refs/heads/codex-package')
        self.assertEqual(record['commit'], tip)
        self.assertEqual(record['tree'], self.git(self.destination, 'rev-parse', tip + '^{tree}'))
        self.assertEqual(self.git(self.destination, 'rev-list', '--parents', '-n', '1', tip), tip)
        listing = self.git(self.destination, 'ls-tree', '-r', tip)
        actual = {line.split('\t')[1]: line.split()[0] for line in listing.splitlines()}
        self.assertEqual(actual, {**{name: mode for name, (_, mode) in expected.items()}, 'amc-package.json': '100644'})
        self.assertFalse({'120000', '160000'} & set(actual.values()))
        hashes = {name: hashlib.sha256(data).hexdigest() for name, (data, _) in expected.items()}
        marker = {'format': 1, 'files': hashes,
                  'hash': hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()}
        for name, (data, _) in expected.items():
            blob = subprocess.run(['git', '-C', str(self.destination), 'show', tip + ':' + name],
                                  env=self.env, capture_output=True, check=True).stdout
            self.assertEqual(blob, data, name)
        self.assertEqual(json.loads(self.git(self.destination, 'show', tip + ':amc-package.json')), marker)
        installed = self.root / 'installed'
        installed.mkdir()
        for name in actual:
            path = installed / name
            path.parent.mkdir(parents=True, exist_ok=True)
            blob = subprocess.run(['git', '-C', str(self.destination), 'show', tip + ':' + name],
                                  env=self.env, capture_output=True, check=True).stdout
            path.write_bytes(blob)
        code = """import json
import amc_package, amc_paths, amc_core, amc_manage, amc_review
assert amc_paths.COMMON_ROOT == amc_paths.PLUGIN_ROOT / 'common'
assert amc_package.identity() == json.load(open(amc_paths.PLUGIN_ROOT / 'amc-package.json'))['hash']
print('portable')
"""
        result = subprocess.run([sys.executable, '-B', '-c', code], cwd=installed,
                                env={**self.env, 'PYTHONPATH': str(installed / 'scripts')}, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        local = self.root / 'local'
        package.build(local, self.source / 'codex', self.source / 'common')
        self.assertEqual((local / 'LICENSE').read_bytes(), expected['LICENSE'][0])
        self.assertEqual((local / 'assets/amc.png').read_bytes(), expected['assets/amc.png'][0])
        self.assertEqual(package.manifest(installed, installed / 'common'), marker)
        self.assert_source_refs()

    def test_repeat_is_idempotent_and_changed_tree_appends(self):
        first = self.built()
        package_ref = 'refs/heads/codex-package'
        self.assertEqual(self.refs(self.destination).splitlines(), [package_ref + ' ' + first['commit']])
        self.assertEqual(self.built(), first)
        self.assertEqual(self.refs(self.destination).splitlines(), [package_ref + ' ' + first['commit']])
        self.git(self.destination, 'update-ref', 'refs/heads/unrelated', first['commit'])
        self.write('codex/README.md', b'changed committed runtime\n')
        self.commit()
        self.refs_before = self.refs(self.source), self.refs(self.origin)
        second = self.built()
        self.assertNotEqual(first['tree'], second['tree'])
        self.assertEqual(self.git(self.destination, 'rev-parse', second['commit'] + '^'), first['commit'])
        self.assertEqual(self.refs(self.destination).splitlines(),
                         [package_ref + ' ' + second['commit'], 'refs/heads/unrelated ' + first['commit']])
        self.assert_source_refs()

    def test_codex_icon_owns_local_and_release_package_identity(self):
        def identities():
            local = package.manifest(self.source / 'codex', self.source / 'common')
            tip = self.built()['commit']
            remote = json.loads(self.git(self.destination, 'show', tip + ':amc-package.json'))
            self.assertEqual(remote, local)
            return local['hash'], tip

        first = identities()
        self.write('claude/.claude-plugin/icon.png', b'Independent Claude artwork')
        self.commit()
        self.assertEqual(identities(), first)
        self.write('codex/assets/amc.png', b'Updated Codex artwork')
        self.commit()
        changed_hash, changed_tip = identities()
        self.assertNotEqual(changed_hash, first[0])
        self.assertNotEqual(changed_tip, first[1])

    def test_rejects_missing_inputs_symlinks_and_submodules_without_advancing(self):
        first = self.built()
        baseline = self.git(self.source, 'rev-parse', 'HEAD')
        for kind in ('missing', 'symlink', 'submodule', 'ancestor-submodule'):
            with self.subTest(kind=kind):
                self.git(self.source, 'reset', '--hard', baseline)
                if kind == 'missing':
                    self.git(self.source, 'rm', 'common/defaults.json')
                elif kind == 'symlink':
                    path = self.source / 'codex/scripts/link'
                    path.symlink_to('amc_package.py')
                    self.git(self.source, 'add', 'codex/scripts/link')
                elif kind == 'submodule':
                    self.git(self.source, 'update-index', '--add', '--cacheinfo', '160000', baseline, 'codex/scripts/submodule')
                else:
                    self.git(self.source, 'rm', '-r', 'codex/scripts')
                    self.git(self.source, 'update-index', '--add', '--cacheinfo', '160000', baseline, 'codex/scripts')
                self.git(self.source, 'commit', '-qm', 'invalid committed input')
                result = self.release()
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.git(self.destination, 'rev-parse', 'refs/heads/codex-package'), first['commit'])
                self.assertNotIn('Traceback', result.stderr)
        self.git(self.source, 'reset', '--hard', baseline)

    def test_destination_boundary_linked_worktree_and_nested_bare(self):
        self.built()
        git_dir = self.source / '.git'
        link = self.root / 'linked'
        self.git(self.source, 'worktree', 'add', '-q', '-b', 'linked', str(link))
        self.refs_before = self.refs(self.source), self.refs(self.origin)
        linked_git = Path(self.git(link, 'rev-parse', '--absolute-git-dir'))
        alias = self.root / 'alias'
        alias.symlink_to(self.destination, target_is_directory=True)
        for bad in (self.source, git_dir, git_dir / 'objects', linked_git, alias, self.root):
            with self.subTest(destination=str(bad)):
                result = self.release(bad)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn('Traceback', result.stderr)
        nested = self.source / 'codex/.package/release.git'
        nested.parent.mkdir(parents=True, exist_ok=True)
        self.new_bare(nested)
        self.assertEqual(self.git(self.source, 'check-ignore', str(nested)), str(nested))
        self.built(nested)
        self.assert_source_refs()

    def test_bare_common_directory_and_descendant_are_rejected_from_its_linked_worktree(self):
        linked = self.root / 'bare-linked-worktree'
        self.git(self.origin, 'worktree', 'add', '-q', '-b', 'bare-linked', str(linked), 'main')
        common = Path(self.git(linked, 'rev-parse', '--path-format=absolute', '--git-common-dir'))
        private = Path(self.git(linked, 'rev-parse', '--absolute-git-dir'))
        self.assertEqual(common.resolve(), self.origin.resolve())
        self.assertNotEqual(private.resolve(), common.resolve())
        self.assertEqual(self.git(common, 'rev-parse', '--is-bare-repository'), 'true')
        descendant = self.new_bare(common / 'nested-destination.git')
        before = self.refs(self.source), self.refs(common), self.refs(descendant)
        for destination in (common, descendant):
            with self.subTest(destination=destination.relative_to(self.root).as_posix()):
                result = self.release(destination, cwd=linked)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('isolated from the source Git repository', result.stderr)
                self.assertNotIn('Traceback', result.stderr)
                self.assertEqual((self.refs(self.source), self.refs(common), self.refs(descendant)), before)
                self.assertFalse(list(destination.glob('amc-package-index.*')))

    def test_identity_and_signing_failures_preserve_destination_refs_and_cleanup_index(self):
        missing = self.new_bare(self.root / 'missing.git', identity=False)
        self.git(missing, 'config', 'user.useConfigOnly', 'true')
        result = self.release(missing)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.refs(missing), '')
        first = self.built()
        self.write('codex/README.md', b'force new tree\n')
        self.commit()
        self.git(self.destination, 'config', 'commit.gpgsign', 'true')
        self.git(self.destination, 'config', 'gpg.program', str(self.root / 'absent-signing-program'))
        result = self.release()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.git(self.destination, 'rev-parse', 'refs/heads/codex-package'), first['commit'])
        self.assertFalse(list(self.destination.glob('amc-package-index.*')))

    def test_destination_rejects_symlinked_loose_object_fanout(self):
        outside = self.root / 'dummy-object-storage'
        outside.mkdir()
        fanout = self.destination / 'objects/ab'
        fanout.symlink_to(outside, target_is_directory=True)
        before = self.refs(self.destination)
        code = """import sys
from pathlib import Path
import amc_package_release as release
try:
    release.validate_destination(Path.cwd(), Path(sys.argv[1]))
except release.Failed as error:
    print(error)
    sys.exit(1)
"""
        result = subprocess.run([sys.executable, '-B', '-c', code, str(self.destination)],
                                cwd=self.source,
                                env={**self.env, 'PYTHONPATH': str(PACKAGE / 'scripts')},
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('storage cannot be symlinked', result.stdout)
        self.assertEqual(self.refs(self.destination), before)
        self.assert_source_refs()
        self.assertTrue(fanout.is_symlink())
        self.assertEqual(list(outside.iterdir()), [])

    def test_destination_subfolder_is_not_a_bare_repository_root(self):
        self.built()
        self.write('codex/README.md', b'changed tree for boundary failure\n')
        self.commit()
        before = self.refs(self.destination)
        subfolder = self.destination / 'objects'
        self.assertEqual(self.git(subfolder, 'rev-parse', '--is-bare-repository'), 'true')
        result = self.release(subfolder)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.refs(self.destination), before)

    def test_symbolic_package_ref_cannot_advance_another_branch(self):
        first = self.built()
        self.write('codex/README.md', b'changed tree for symbolic ref failure\n')
        self.commit()
        self.git(self.destination, 'update-ref', 'refs/heads/other', first['commit'])
        self.git(self.destination, 'symbolic-ref', 'refs/heads/codex-package', 'refs/heads/other')
        before = self.refs(self.destination)
        result = self.release()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.refs(self.destination), before)
        self.assertEqual(self.git(self.destination, 'symbolic-ref', 'refs/heads/codex-package'), 'refs/heads/other')

    def test_invalid_signing_boolean_fails_without_advancing(self):
        self.built()
        self.write('codex/README.md', b'changed tree for signing configuration failure\n')
        self.commit()
        self.git(self.destination, 'config', 'commit.gpgsign', 'invalid-boolean')
        before = self.refs(self.destination)
        result = self.release()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.refs(self.destination), before)

    def test_package_selection_refuses_unsafe_paths(self):
        for path in ('/codex/plugin.json', 'codex/scripts/../escape',
                     'codex//scripts/file.py', 'codex/scripts/./file.py', 'codex/scripts\\file.py'):
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    package.package_path(path)

    def test_environment_git_overrides_cannot_redirect_writes(self):
        hostile = self.new_bare(self.root / 'hostile.git')
        env = {**self.env, 'GIT_DIR': str(hostile), 'GIT_WORK_TREE': str(self.source),
               'GIT_INDEX_FILE': str(hostile / 'redirected-index'),
               'GIT_OBJECT_DIRECTORY': str(hostile / 'objects'), 'GIT_COMMON_DIR': str(hostile)}
        self.built(env=env)
        self.assertEqual(self.refs(hostile), '')
        self.assertFalse((hostile / 'redirected-index').exists())
        self.assert_source_refs()

    def test_directory_metadata_icon_and_license(self):
        metadata = json.loads((PACKAGE / 'plugin.json').read_text())
        self.assertEqual(metadata['author'], {'name': 'ChironMind'})
        self.assertEqual(metadata['license'], 'MIT')
        interface = metadata['extensions']['com.openai']['interface']
        for field, value, limit in (('displayName', 'AMC', 30), ('shortDescription', 'Auditable development', 30),
                                    ('developerName', 'ChironMind', 80)):
            self.assertEqual(interface[field], value)
            self.assertLessEqual(len(value), limit)
        self.assertTrue(interface['longDescription'])
        self.assertLessEqual(len(interface['longDescription']), 4000)
        self.assertEqual(interface['category'], 'Productivity')
        self.assertEqual(interface['logo'], './assets/amc.png')
        self.assertEqual(interface['composerIcon'], './assets/amc.png')
        self.assertTrue((PACKAGE / 'assets/amc.png').read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))
        record = self.built()
        for field in ('logo', 'composerIcon'):
            path = interface[field].removeprefix('./')
            self.assertTrue(self.git(self.destination, 'ls-tree', record['commit'], path).startswith('100644 blob '))
        self.assertIn('MIT License', self.git(self.destination, 'show', record['commit'] + ':LICENSE'))
        local = json.loads((PACKAGE / '.agents/plugins/marketplace.json').read_text())
        self.assertEqual(local['name'], 'amc-local')
        self.assertEqual(local['plugins'][0]['source'], {'source': 'local', 'path': './.package/amc'})


class CodexMarketplaceDiscovery(unittest.TestCase):
    candidates = ('.agents/plugins/marketplace.json', '.agents/plugins/api_marketplace.json',
                  '.claude-plugin/marketplace.json', '.cursor-plugin/marketplace.json')

    def discover(self, root):
        for name in self.candidates:
            path = root / name
            if path.is_file():
                for part in (path, path.parent, path.parent.parent):
                    self.assertFalse(part.is_symlink())
                return path
        return None

    def test_real_root_is_discovered_ahead_of_claude(self):
        root = Path(__file__).resolve().parents[2]
        self.assertEqual(self.discover(root), root / '.agents/plugins/marketplace.json')
        self.assertTrue((root / '.claude-plugin/marketplace.json').is_file())
        data = json.loads((root / '.agents/plugins/marketplace.json').read_text())
        self.assertEqual(data['name'], 'amc-codex')
        self.assertEqual(len(data['plugins']), 1)
        self.assertEqual(data['plugins'][0]['name'], 'amc')
        self.assertEqual(data['plugins'][0]['source'], {
            'source': 'url', 'url': 'https://github.com/chironmind/agents-of-mass-construction.git',
            'ref': 'codex-package'})
        self.assertNotIn('claude-package', json.dumps(data))

    def test_nested_local_marketplace_alone_does_not_discover(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / 'codex/.agents/plugins/marketplace.json'
            target.parent.mkdir(parents=True)
            target.write_text('{"name":"amc-local"}')
            self.assertIsNone(self.discover(root))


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
