"""Tests for tools/release_package.py, the release script
(docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, "### Tests that prove it", row 3).

Each test runs the script beside this file in a bare clone of a throwaway source repo; the last
packages this repo's tracked claude/, common/, README.md and LICENSE and validates the result
with `claude plugin validate` (claude on PATH, no network). Run from the repo root with TMPDIR
set to a folder from `temp --label <x>` (nothing under /tmp):
    python3 -m unittest discover -s tools
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'release_package.py'
ROOT = Path(__file__).resolve().parent.parent
REF = 'refs/heads/claude-package'

SKILL = ('---\nname: s\n---\n'
         'Common root: ${CLAUDE_PLUGIN_ROOT}/../common\n'
         'Read ${CLAUDE_PLUGIN_ROOT}/../common/reference/x.md first.\n')
SKILL_PACKAGED = ('---\nname: s\n---\n'
                  'Common root: ${CLAUDE_PLUGIN_ROOT}/common\n'
                  'Read ${CLAUDE_PLUGIN_ROOT}/common/reference/x.md first.\n')
FILES = {
    'claude/skills/s/SKILL.md': SKILL,
    'claude/reference/r.md': 'The common root is ${CLAUDE_PLUGIN_ROOT}/../common here.\n',
    'claude/README.md': 'The plugin README.\n',
    'claude/.claude-plugin/plugin.json': '{"name": "p"}\n',
    'claude/scripts/run.sh': '#!/bin/sh\necho run\n',
    'claude/tests/t.py': 'pass\n',
    'common/reference/x.md': 'x\n',
    'common/tests/t.py': 'pass\n',
    'LICENSE': 'A licence.\n',
    'README.md': 'The repo README.\n',
    'codex/c.txt': 'codex\n',
    'docs/d.md': 'docs\n',
}
PACKAGE = {
    '.claude-plugin/plugin.json': 'claude/.claude-plugin/plugin.json',
    'README.md': 'claude/README.md',
    'reference/r.md': 'claude/reference/r.md',
    'scripts/run.sh': 'claude/scripts/run.sh',
    'skills/s/SKILL.md': 'claude/skills/s/SKILL.md',
    'common/reference/x.md': 'common/reference/x.md',
    'LICENSE': 'LICENSE',
}


def git(*argv, cwd, check=True):
    r = subprocess.run(['git', '-C', str(cwd), *argv], capture_output=True, check=check)
    return r.stdout.decode().strip()


def identity(repo):
    git('config', 'user.name', 't', cwd=repo)
    git('config', 'user.email', 't@t', cwd=repo)
    git('config', 'commit.gpgsign', 'false', cwd=repo)


def make_source(repo, files):
    repo.mkdir(parents=True)
    git('init', '-q', '-b', 'main', cwd=repo)
    identity(repo)
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode())
    git('add', '-A', cwd=repo)
    git('commit', '-q', '-m', 'source', cwd=repo)


class ReleasePackageTests(unittest.TestCase):

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.homes = 0
        self.src = self.tmp / 'src'
        make_source(self.src, FILES)
        git('update-index', '--chmod=+x', 'claude/scripts/run.sh', cwd=self.src)
        git('commit', '-q', '-m', 'executable', cwd=self.src)
        self.origin = self.tmp / 'origin.git'
        git('init', '-q', '--bare', str(self.origin), cwd=self.tmp)
        self.bare = self.clone_bare(self.src, 'bare.git')

    def clone_bare(self, src, name, with_identity=True):
        bare = self.tmp / name
        git('clone', '-q', '--bare', str(src), str(bare), cwd=self.tmp)
        if with_identity:
            identity(bare)
        git('remote', 'set-url', 'origin', str(self.origin), cwd=bare)
        return bare

    def env(self):
        self.homes += 1
        home = self.tmp / f'home-{self.homes}'
        home.mkdir()
        env = {k: v for k, v in os.environ.items()
               if k != 'EMAIL' and not k.startswith(('GIT_AUTHOR_', 'GIT_COMMITTER_'))}
        env.update(HOME=str(home), GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_NOSYSTEM='1',
                   LC_ALL='C')
        return env

    def run_script(self, ref='main', bare=None):
        return subprocess.run([sys.executable, str(SCRIPT), '--from', ref], cwd=bare or self.bare,
                              env=self.env(), capture_output=True, text=True)

    def build(self, ref='main', bare=None):
        r = self.run_script(ref, bare)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.splitlines()

    def tip(self, bare=None):
        return git('rev-parse', '--verify', '--quiet', REF, cwd=bare or self.bare, check=False)

    def tree(self, ref, repo=None):
        out = git('ls-tree', '-r', ref, cwd=repo or self.bare)
        rows = {}
        for line in out.splitlines():
            meta, path = line.split('\t', 1)
            mode, _kind, sha = meta.split(' ')
            rows[path] = (mode, sha)
        return rows

    def test_tree(self):
        self.build()
        names = git('ls-tree', '-r', '--name-only', 'claude-package', cwd=self.bare).splitlines()
        self.assertEqual(sorted(names), sorted([
            '.claude-plugin/plugin.json', 'README.md', 'reference/r.md', 'scripts/run.sh',
            'skills/s/SKILL.md', 'common/reference/x.md', 'LICENSE']))
        for absent in ('tests/t.py', 'common/tests/t.py', 'codex/c.txt', 'docs/d.md'):
            self.assertNotIn(absent, names)
        readme = git('cat-file', 'blob', 'claude-package:README.md', cwd=self.bare)
        self.assertEqual(readme, 'The plugin README.')

    def test_modes(self):
        self.build()
        modes = {path: mode for path, (mode, _sha) in self.tree('claude-package').items()}
        self.assertEqual(modes.pop('scripts/run.sh'), '100755')
        self.assertEqual(set(modes.values()), {'100644'})

    def test_rewrite_only(self):
        self.build()
        package, source = self.tree('claude-package'), self.tree('main')
        skill = subprocess.run(['git', '-C', str(self.bare), 'cat-file', 'blob',
                                'claude-package:skills/s/SKILL.md'], capture_output=True,
                               check=True).stdout
        self.assertEqual(skill, SKILL_PACKAGED.encode())
        for path, src in PACKAGE.items():
            if path == 'skills/s/SKILL.md':
                continue
            self.assertEqual(package[path], source[src], path)
        reference = git('cat-file', 'blob', 'claude-package:reference/r.md', cwd=self.bare)
        self.assertIn('${CLAUDE_PLUGIN_ROOT}/../common', reference)

    def test_root_then_child(self):
        first = self.build()
        self.assertEqual(git('rev-list', '--parents', 'claude-package', cwd=self.bare), first[0])
        (self.src / 'common/reference/x.md').write_text('x changed\n')
        git('commit', '-q', '-am', 'change', cwd=self.src)
        git('push', '-q', str(self.bare), 'main', cwd=self.src)
        second = self.build()
        self.assertEqual(len(second), 2)
        self.assertEqual(second[1], 'git push origin claude-package')
        self.assertEqual(self.tip(), second[0])
        parents = git('rev-list', '--parents', '-n', '1', 'claude-package', cwd=self.bare)
        self.assertEqual(parents.split(), [second[0], first[0]])
        self.assertEqual(git('cat-file', 'blob', 'claude-package:common/reference/x.md',
                             cwd=self.bare), 'x changed')

    def test_message(self):
        sha = git('rev-parse', 'main', cwd=self.bare)
        self.build()
        self.assertEqual(git('log', '-1', '--format=%s', 'claude-package', cwd=self.bare),
                         f'package: main {sha}')
        self.build(sha)
        self.assertEqual(git('log', '-1', '--format=%s', 'claude-package', cwd=self.bare),
                         f'package: {sha} {sha}')

    def test_origin_untouched(self):
        refs = ['for-each-ref', '--format=%(refname)']
        self.assertEqual(git(*refs, cwd=self.origin), '')
        before = git(*refs, cwd=self.bare).splitlines()
        self.build()
        self.assertEqual(git(*refs, cwd=self.origin), '')
        after = git(*refs, cwd=self.bare).splitlines()
        self.assertEqual(sorted(after), sorted(before + [REF]))
        self.assertFalse([r for r in after if r.startswith(('refs/remotes/', 'refs/tags/'))])

    def test_signing_fails(self):
        git('config', 'commit.gpgsign', 'true', cwd=self.bare)
        git('config', 'gpg.program', 'false', cwd=self.bare)
        self.assertNotEqual(self.run_script().returncode, 0)
        self.assertEqual(self.tip(), '')
        git('config', 'commit.gpgsign', 'false', cwd=self.bare)
        old = self.build()[0]
        git('config', 'commit.gpgsign', 'true', cwd=self.bare)
        self.assertNotEqual(self.run_script().returncode, 0)
        self.assertEqual(self.tip(), old)

    def test_no_identity(self):
        bare = self.clone_bare(self.src, 'anon.git', with_identity=False)
        git('config', 'user.useConfigOnly', 'true', cwd=bare)
        r = self.run_script(bare=bare)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('auto-detection is disabled', r.stderr)
        self.assertNotIn('claude-package', git('for-each-ref', cwd=bare))

    def test_real_content(self):
        tracked = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '-z', '--', 'claude',
                                  'common', 'README.md', 'LICENSE'], capture_output=True,
                                 check=True).stdout.decode().split('\0')
        real = self.tmp / 'real'
        make_source(real, {name: (ROOT / name).read_bytes() for name in filter(None, tracked)})
        bare = self.clone_bare(real, 'real.git')
        lines = self.build(bare=bare)
        marketplace = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text())
        ref = marketplace['plugins'][0]['source']['ref']
        self.assertEqual(git('rev-parse', '--verify', f'refs/heads/{ref}', cwd=bare), lines[0])
        pkg = self.tmp / 'pkg'
        git('clone', '-q', '--branch', ref, str(bare), str(pkg), cwd=self.tmp)

        r = subprocess.run(['claude', 'plugin', 'validate', str(pkg), '--profile', 'directory',
                            '--json'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        report = json.loads(r.stdout)
        self.assertEqual(report['manifest']['errors'], [])
        self.assertEqual(report['manifest']['warnings'], [])
        self.assertEqual(report['advice'], [])
        self.assertEqual(report['directory']['findings'], [])
        self.assertEqual(report['directory']['notes'], [])
        self.assertEqual(len(report['provides']['skills']), 8)
        self.assertEqual(len(report['provides']['agents']), 6)
        r = subprocess.run(['claude', 'plugin', 'validate', str(pkg), '--profile', 'directory',
                            '--strict'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

        rows = self.tree('HEAD', repo=pkg)
        self.assertFalse([p for p, (mode, _) in rows.items() if mode in ('120000', '160000')])
        self.assertFalse([p for p in rows if p.startswith(('tests/', 'common/tests/'))])
        self.assertEqual((pkg / 'README.md').read_bytes(), (ROOT / 'claude/README.md').read_bytes())
        skills = [p for p in rows if p.startswith('skills/') and p.endswith('/SKILL.md')]
        self.assertEqual(len(skills), 8)
        for path in skills:
            self.assertNotIn('/../common', (pkg / path).read_text(), path)
        r = subprocess.run([sys.executable, str(pkg / 'common/scripts/amc_check.py'), '--host',
                            str(pkg), 'settings', '--raw'], cwd=pkg, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == '__main__':
    unittest.main()
