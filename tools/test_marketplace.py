"""Tests for the repo's marketplace file and the root README's install lines; the cases are
docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md -> "### Tests that prove it" (Row 2).
Expected values are the plan's literals, LICENSE and claude/.claude-plugin/plugin.json.
"""
import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / '.claude-plugin' / 'marketplace.json'
REPO = 'chironmind/agents-of-mass-construction'


class MarketplaceFileTest(unittest.TestCase):

    def test_marketplace_file_content(self):
        data = json.loads(MARKETPLACE.read_text())
        plugin = json.loads((ROOT / 'claude' / '.claude-plugin' / 'plugin.json').read_text())
        holder = None
        for line in (ROOT / 'LICENSE').read_text().splitlines():
            m = re.match(r'Copyright \(c\) \d{4} (.+)$', line)
            if m:
                holder = m.group(1)
                break
        self.assertEqual(data['name'], 'amc')
        self.assertEqual(data['owner']['name'], holder)
        self.assertTrue(data['description'])
        self.assertEqual(len(data['plugins']), 1)
        entry = data['plugins'][0]
        self.assertEqual(entry['name'], plugin['name'])
        self.assertEqual(entry['description'], plugin['description'])
        self.assertEqual(entry['source'], {'source': 'github', 'repo': REPO, 'ref': 'claude-package'})
        self.assertNotIn('version', entry)
        self.assertNotIn('version', data)

    def test_validate_strict(self):
        result = subprocess.run(
            ['claude', 'plugin', 'validate', '.claude-plugin/marketplace.json', '--strict'],
            cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_readme_install_lines(self):
        lines = [re.sub(r'\s+', ' ', line).strip() for line in (ROOT / 'README.md').read_text().splitlines()]
        start = lines.index('## Claude Code edition')
        end = lines.index('## Codex edition')
        section = lines[start:end]
        clone = next(i for i, line in enumerate(section) if 'claude --plugin-dir' in line)
        for want in (f'/plugin marketplace add {REPO}', '/plugin install amc@amc',
                     f'/plugin install amc --marketplace {REPO}'):
            hits = [i for i, line in enumerate(section) if re.fullmatch(re.escape(want), line)]
            self.assertTrue(hits, want)
            self.assertLess(hits[0], clone, want)


if __name__ == '__main__':
    unittest.main()
