"""Tests for the Claude host's settings defaults: claude_reviewer and the roles.
Standard library only.

Run: python3 -m unittest discover -s claude/tests
"""
import contextlib
import importlib.util
import io
import json
import os
import tempfile
import unittest
from unittest import mock
from pathlib import Path

CLAUDE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("amc_check", CLAUDE.parent / "common" / "scripts" / "amc_check.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
core.set_host(CLAUDE)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = core.main(["--host", str(CLAUDE)] + [str(a) for a in argv])
    return code, out.getvalue()


class ClaudeSettings(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self._env = mock.patch.dict(os.environ, {
            "AMC_CLAUDE_PROJECTS": str(self.dir / ".empty-claude"),
            "AMC_CODEX_SESSIONS": str(self.dir / ".empty-codex")})
        self._env.start()

    def tearDown(self):
        self._env.stop()
        self._tmp.cleanup()

    def settings(self, override=None):
        if override is not None:
            (self.dir / "amc.json").write_text(json.dumps(override))
        code, out = run("settings", "--root", self.dir)
        return code, out

    def test_defaults(self):
        code, out = self.settings()
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(data["claude_reviewer"], "fallback")
        self.assertEqual(data["roles"]["reviewer"], {"model": "opus", "effort": "xhigh"})

    def test_shared_roles_unchanged(self):
        data = json.loads(self.settings()[1])
        self.assertEqual(data["roles"]["writer"], {"model": "sonnet", "effort": "medium"})
        self.assertEqual(data["roles"]["checker"], {"model": "sonnet", "effort": "medium"})
        self.assertEqual(data["roles"]["scout"], {"model": "sonnet", "effort": "medium"})
        self.assertEqual(data["roles"]["design_writer"], {"model": "opus", "effort": "high"})

    def test_claude_reviewer_override(self):
        code, out = self.settings({"claude_reviewer": "always"})
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["claude_reviewer"], "always")
        code, out = self.settings({"claude_reviewer": "never"})
        self.assertEqual(code, 1)
        self.assertIn("FAIL", out)

    def test_reviewer_effort_override_keeps_model(self):
        code, out = self.settings({"roles": {"reviewer": {"effort": "max"}}})
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["roles"]["reviewer"], {"model": "opus", "effort": "max"})


if __name__ == "__main__":
    unittest.main()
