"""Tests for tools/backlog.py, the backlog check (docs/supporting/backlog/plan.md, design 2).

Run from the repo root with TMPDIR set to a folder from `temp --label <x>` (nothing under /tmp;
no suite needs a folder outside the repository):
    python3 -m unittest discover -s tools
"""
import contextlib
import io
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog  # noqa: E402


def entry(bid, title, *, priority='Next', status='open', date='2026-11-20', source='docs/src.md',
          area='common', plan='none', words=None, known='- a fact',
          missing='- nothing'):
    words = words if words is not None else '- none recorded · an idea'
    return textwrap.dedent(f'''\
        ## {bid} · {title}

        - Priority: {priority}
        - Status: {status}
        - Date: {date}
        - Source: {source}
        - Area: {area}
        - Plan: {plan}

        ### Your words
        {{words}}

        ### What is known
        {{known}}

        ### What is still missing
        {{missing}}
        ''').format(words=words, known=known, missing=missing)


HEAD = '---\ntype: backlog\nsummary: s\n---\n\n# AMC backlog\n\n'


class Repo(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 't')
        self.git('config', 'user.email', 't@t')
        self.git('config', 'commit.gpgsign', 'false')
        self.write('docs/src.md', '# Title\n\nThe owner said: keep it small and plain.\n\n## Part\n\nmore\n')
        self.write('docs/KNOWN-ISSUES.md', '# AMC known issues\n\n')
        self.commit('base')

    def tearDown(self):
        self._tmp.cleanup()

    def git(self, *argv):
        return subprocess.run(['git', '-C', str(self.root), *argv], check=True, capture_output=True,
                              text=True).stdout.strip()

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def commit(self, msg):
        self.git('add', '-A')
        self.git('commit', '-q', '--allow-empty', '-m', msg)
        return self.git('rev-parse', 'HEAD')

    def backlog(self, *entries):
        self.write('docs/BACKLOG.md', HEAD + '\n'.join(entries))

    def run_cmd(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = backlog.main(['--root', str(self.root), *argv])
        return code, out.getvalue()


class Check(Repo):
    def test_a_valid_backlog_passes(self):
        self.backlog(entry('B1', 'One'), entry('B2', 'Two', priority='Later'))
        code, out = self.run_cmd('check')
        self.assertEqual(code, 0, out)

    def test_missing_field_and_bad_values_are_errors(self):
        bad = entry('B1', 'One', priority='Soon', status='thinking', date='20 Nov', area='x')
        bad = bad.replace('- Plan: none\n', '')
        self.backlog(bad)
        code, out = self.run_cmd('check')
        self.assertEqual(code, 1)
        for text in ('Plan missing', "priority 'Soon'", "status 'thinking'", 'date', "area 'x'"):
            self.assertIn(text, out)

    def test_ids_must_increase(self):
        self.backlog(entry('B2', 'Two'), entry('B1', 'One'))
        code, out = self.run_cmd('check')
        self.assertEqual(code, 1)
        self.assertIn('ids', out)

    def test_quote_word_for_word_with_whitespace_collapsed(self):
        words = '- 2026-11-20 · docs/src.md · said\n  > keep it   small\n  > and plain.'
        self.backlog(entry('B1', 'One', words=words))
        self.assertEqual(self.run_cmd('check')[0], 0)

    def test_retyped_quote_is_an_error(self):
        words = '- 2026-11-20 · docs/src.md · said\n  > keep it short and plain.'
        self.backlog(entry('B1', 'One', words=words))
        code, out = self.run_cmd('check')
        self.assertEqual(code, 1)
        self.assertIn('not word for word', out)

    def test_quote_citing_outside_the_repo_or_a_file_with_entries_is_an_error(self):
        outside = '- 2026-11-20 · /etc/hostname · said\n  > x'
        self.write('docs/draft.md', '# Draft\n\n' + entry('B9', 'Copy'))
        circular = '- 2026-11-20 · docs/draft.md · said\n  > a fact'
        self.backlog(entry('B1', 'One', words=outside), entry('B2', 'Two', words=circular))
        code, out = self.run_cmd('check')
        self.assertEqual(code, 1)
        self.assertIn('B1: quote must cite a repo path', out)
        self.assertIn('B2: quote cites docs/draft.md, which holds backlog entries', out)

    def test_an_entry_inside_a_code_fence_does_not_count(self):
        self.write('docs/plan.md', '# Plan\n\nThe words.\n\n```\n## B1 · <title>\n```\n')
        words = '- 2026-11-20 · docs/plan.md · said\n  > The words.'
        self.backlog(entry('B1', 'One', words=words))
        self.assertEqual(self.run_cmd('check')[0], 0)

    def test_a_planned_status_needs_a_plan(self):
        self.backlog(entry('B1', 'One', status='planned'))
        code, out = self.run_cmd('check')
        self.assertEqual(code, 1)
        self.assertIn('B1: plan required', out)

    def test_every_check_error_names_its_entry_and_problem(self):
        cases = [
            (dict(source='docs/nope.md'), "source 'docs/nope.md' not found"),
            (dict(plan='docs/nope.md'), "plan 'docs/nope.md' not found"),
            (dict(known=''), '"What is known" is empty'),
            (dict(words='just text, no item'), '"Your words" has no item'),
            (dict(words='- 2026-11-20 · docs/src.md · said'), 'words item 2026-11-20 · docs/src.md has no quote'),
            (dict(words='- 2026-11-20 · docs/missing.md · said\n  > x'), 'quote cites docs/missing.md, which does not exist'),
        ]
        for fields, message in cases:
            with self.subTest(message=message):
                self.backlog(entry('B1', 'One', **fields))
                code, out = self.run_cmd('check')
                self.assertEqual(code, 1, out)
                self.assertIn(f'B1: {message}', out)

    def test_a_known_gap_needs_its_known_issues_line(self):
        self.backlog(entry('B1', 'One', priority='Known gap', status='closed'))
        code, out = self.run_cmd('check')
        self.assertEqual(code, 1)
        self.assertIn('B1: no docs/KNOWN-ISSUES.md line', out)
        self.write('docs/KNOWN-ISSUES.md', '# AMC known issues\n\n- 2026-11-20 — B1: a gap — x\n')
        self.assertEqual(self.run_cmd('check')[0], 0)


class List(Repo):
    def test_order_by_priority_and_closed_only_with_all(self):
        self.write('docs/KNOWN-ISSUES.md', '# AMC known issues\n\n- 2026-11-20 — B4: gap — x\n')
        self.backlog(entry('B1', 'Later one', priority='Later'), entry('B2', 'Now one', priority='Now'),
                     entry('B3', 'Next one'), entry('B4', 'Gap', priority='Known gap', status='closed'))
        code, out = self.run_cmd('list')
        self.assertEqual(code, 0)
        self.assertLess(out.index('Now one'), out.index('Next one'))
        self.assertLess(out.index('Next one'), out.index('Later one'))
        self.assertNotIn('Gap', out)
        self.assertIn('Gap', self.run_cmd('list', '--all')[1])


if __name__ == '__main__':
    unittest.main()
