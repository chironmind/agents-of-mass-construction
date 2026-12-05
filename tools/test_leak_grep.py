"""Tests for tools/leak-check.sh, the leak check: each case runs the script beside this file on a
throwaway git repo, with made-up folders and a made-up private list, and asserts its exact output
and exit code. Home paths, emails and the user name are built at run time, so this file holds no hit.

The cases are docs/deliverables/d0002-release-4-open-source/phase-3/plan.md ->
"### The grep script (brief 1)".
"""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name('leak-check.sh')
HOME = '/ho' + 'me'
USERS = '/Us' + 'ers'
TRANSCRIPT = '-ho' + 'me-'
AT = chr(64)
USER = subprocess.run(['id', '-un'], capture_output=True, text=True, check=True).stdout.strip()
FOLDERS = ('Lantern', 'example-forge', 'amc', 'amc-release', 'amc-probes', 'ChironMind', '.toolbox')


def summary(hits, names='read'):
    return f'leak check: {hits} hits; run-time names: {names}'


class LeakGrepTest(unittest.TestCase):

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.projects = root / 'projects'
        for name in FOLDERS:
            (self.projects / name).mkdir(parents=True)
        (self.projects / 'Orchard').write_text('')
        self.private = root / 'private.txt'
        self.private.write_text('never Lantern\nalways EXF\n')
        self.root = root
        self.repo = root / 'repo'
        self.repo.mkdir()
        subprocess.run(['git', 'init', '-q'], cwd=self.repo, check=True)

    def track(self, files):
        for name, text in files.items():
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode() if isinstance(text, str) else text)
        subprocess.run(['git', 'add', '-A'], cwd=self.repo, check=True)

    def check(self, *paths, private=None, projects=None):
        env = dict(os.environ, LEAK_CHECK_PROJECTS=str(projects or self.projects),
                   LEAK_CHECK_PRIVATE=str(private or self.private))
        r = subprocess.run(['bash', str(SCRIPT), *paths], cwd=self.repo, env=env,
                           capture_output=True, text=True)
        return r.returncode, (r.stdout + r.stderr).splitlines()

    def assertCheck(self, code, lines, *paths, **kw):
        self.assertEqual(self.check(*paths, **kw), (code, lines))

    def test_the_spec_examples(self):
        self.track({'a.md': '\n'.join([
            'Lantern notes go to the backlog.', 'the Lantern section of the charter',
            'example-forged', 'EXFIL', "example-forge's tests", 'the EXF report', 'exf',
            'notes in Projects/Lantern', 'see Lantern/notes']) + '\n'})
        self.assertCheck(1, [f'a.md:{n}' for n in range(5, 10)] + [summary(5)])

    def test_two_word_and_joined_forms(self):
        self.track({'a.md': '\n'.join([
            'example forge', 'see example', 'forge notes', 'EXFReport', 'report_EXF', 'EXFIL',
            'EXAMPLE\tforge', 'the example forged', 'examples forge', 'exfil',
            'example-forged']) + '\n'})
        self.assertCheck(1, [f'a.md:{n}' for n in (1, 2, 4, 5, 7)] + [summary(5)])

    def test_the_line_break_form_across_a_crlf_break(self):
        self.track({'a.md': 'clean\r\nsee example\r\nforge notes\r\nsee example \r\n\tforge\r\n'})
        self.assertCheck(1, ['a.md:2', 'a.md:4', summary(2)])

    def test_a_join_before_the_name_needs_a_case_change_in_the_text(self):
        (self.projects / 'Notes').mkdir()
        self.track({'a.md': '\n'.join([
            'footnotes', 'footNotes', 'barexf', 'barEXF', 'REPORTEXF']) + '\n'})
        self.assertCheck(1, ['a.md:2', 'a.md:4', summary(2)])

    def test_a_join_after_the_name_needs_a_case_change_in_the_text(self):
        (self.projects / 'Notes').mkdir()
        self.track({'a.md': '\n'.join([
            'NOTESX', 'notesX', 'NotesReport', 'NOTESReport', 'exfReport', 'EXFReport', 'EXFIL',
            'exfil', 'exfreport']) + '\n'})
        self.assertCheck(1, [f'a.md:{n}' for n in range(2, 7)] + [summary(5)])

    def test_run_time_names(self):
        self.track({'a.md': '\n'.join([
            'Orchard', 'the toolbox', 'amc-release', 'ChironMind', 'chironmind', USER,
            'amc-probes']) + '\n'})
        self.assertCheck(1, ['a.md:6', summary(1)])

    def test_committed_patterns(self):
        flagged = [HOME + '/someone/x', USERS + '/someone', TRANSCRIPT + 'someone-x',
                   'a' + AT + 'mailhost.org', 'a' + AT + 'example.com.other.org',
                   'a' + AT + 'example.community']
        kept = [HOME + '/user/x', HOME + '/private', TRANSCRIPT + 'user-x',
                TRANSCRIPT + 'private-x', 'a' + AT + 'users.noreply.github.com',
                'a' + AT + 'example.com', 'a' + AT + 'example.invalid',
                'write a' + AT + 'example.org.']
        self.track({'a.md': '\n'.join(flagged + kept) + '\n'})
        self.assertCheck(1, [f'a.md:{n}' for n in range(1, 7)] + [summary(6)])

    def test_a_name_in_a_path_is_withheld(self):
        self.track({'notes/example-forge/a.md': 'clean\n', 'ok.md': 'clean\n'})
        code, lines = self.check()
        self.assertEqual((code, lines), (1, ['git ls-files:1', summary(1)]))
        self.assertFalse([line for line in lines if 'example-forge' in line])

    def test_a_name_in_a_files_path_and_text(self):
        self.track({'docs/example-forge-notes.md': 'the EXF report\n',
                    'Lantern/plan.md': 'clean\n', 'ok.md': 'clean\n'})
        self.assertCheck(1, ['git ls-files:1', 'git ls-files:2', 'git ls-files:2:1', summary(3)])
        self.assertCheck(1, ['git ls-files:1', 'git ls-files:1:1', summary(2)], 'docs')
        self.assertCheck(0, [summary(0)], 'ok.md')

    def test_no_private_list(self):
        self.track({'a.md': '\n'.join(['the EXF report', HOME + '/someone/x', USER]) + '\n'})
        self.assertCheck(1, ['a.md:2', summary(1, 'skipped, no private list')],
                         private=self.root / 'none')

    def test_a_folders_root_that_does_not_exist(self):
        self.track({'a.md': '\n'.join(['the EXF report', HOME + '/someone/x', USER]) + '\n'})
        self.assertCheck(1, ['a.md:2', summary(1, 'skipped, folders root unreadable')],
                         projects=self.root / 'missing')

    def test_an_untracked_path(self):
        self.track({'a.md': 'the EXF report\n'})
        self.assertCheck(2, ['leak check: argument 1 is not tracked'], 'nosuch.md')
        self.assertCheck(2, ['leak check: argument 2 is not tracked'], 'a.md', 'nosuch.md')
        self.assertCheck(2, ['leak check: argument 1 is not tracked'], '*.md')

    def test_a_binary_file_is_read_as_text(self):
        self.track({'b.bin': b'x\0\nthe EXF report\n'})
        self.assertCheck(1, ['b.bin:2', summary(1)])

    def test_the_private_list_format(self):
        private = self.root / 'private2.txt'
        private.write_text('# never Cmtword\n\nnever Lantern\nalways EXF somefolder\n')
        self.track({'a.md': '\n'.join([
            'see Cmtword/x', 'the EXF report', 'somefolder', 'clean', 'see Lantern/notes']) + '\n'})
        self.assertCheck(1, ['a.md:2', 'a.md:5', summary(2)], private=private)

    @unittest.skipIf(os.geteuid() == 0, 'root reads a file whatever its mode')
    def test_a_file_that_cannot_be_read_fails_the_scan(self):
        self.track({'a.md': 'the EXF report\n', 'b.md': HOME + '/someone/x\n'})
        (self.repo / 'a.md').chmod(0)
        self.assertCheck(2, ['leak check: the scan failed'])
        self.assertCheck(2, ['leak check: the scan failed'], private=self.root / 'none')

    def test_a_clean_repo(self):
        self.track({'a.md': 'clean\n'})
        self.assertCheck(0, [summary(0)])


if __name__ == '__main__':
    unittest.main()
