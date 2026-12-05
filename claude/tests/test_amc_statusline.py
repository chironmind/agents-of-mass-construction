"""Tests for scripts/amc_statusline.py. Standard library only."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "amc_statusline.py"


class Statusline(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.home = Path(self._tmp.name)
        self.file = self.home / ".claude" / "amc-usage.json"

    def tearDown(self):
        self._tmp.cleanup()

    def run_line(self, stdin):
        result = subprocess.run([sys.executable, str(SCRIPT)], input=stdin, capture_output=True,
                                text=True, env={**os.environ, "HOME": str(self.home)})
        self.assertEqual(result.returncode, 0)
        return result.stdout

    def test_full_input_prints_line_and_saves_snapshot(self):
        limits = {"five_hour": {"used_percentage": 23.4, "resets_at": 1},
                  "seven_day": {"used_percentage": 41, "resets_at": 2}}
        out = self.run_line(json.dumps({"rate_limits": limits, "context_window": {"used_percentage": 7.6}}))
        self.assertEqual(out.strip(), "5h 23% · week 41% · ctx 8%")
        saved = json.loads(self.file.read_text())
        for key, w in limits.items():
            self.assertEqual({k: v for k, v in saved["rate_limits"][key].items() if k != "observed"}, w)
            self.assertIn("observed", saved["rate_limits"][key])
        self.assertEqual(saved["context_window"], {"used_percentage": 7.6})
        self.assertIn("time", saved)

    def test_no_rate_limits_leaves_the_snapshot_alone(self):
        self.file.parent.mkdir()
        self.file.write_text('{"old": true}')
        out = self.run_line(json.dumps({"context_window": {"used_percentage": 8}}))
        self.assertEqual(out.strip(), "ctx 8%")
        self.assertEqual(self.file.read_text(), '{"old": true}')

    def test_a_window_missing_from_a_later_input_keeps_its_last_good_reading(self):
        future = 4102444800  # 2100
        self.run_line(json.dumps({"rate_limits": {"five_hour": {"used_percentage": 30, "resets_at": future},
                                                  "seven_day": {"used_percentage": 40, "resets_at": future}}}))
        first = json.loads(self.file.read_text())["rate_limits"]
        out = self.run_line(json.dumps({"rate_limits": {"seven_day": {"used_percentage": 45, "resets_at": future}}}))
        self.assertEqual(out.strip(), "week 45%")
        saved = json.loads(self.file.read_text())["rate_limits"]
        self.assertEqual(saved["five_hour"], first["five_hour"])  # kept, with its old observed
        self.assertEqual(saved["seven_day"]["used_percentage"], 45)
        # unreadable windows do not replace either
        self.run_line(json.dumps({"rate_limits": {"five_hour": {"used_percentage": None, "resets_at": future},
                                                  "seven_day": {"used_percentage": 50}}}))
        saved = json.loads(self.file.read_text())["rate_limits"]
        self.assertEqual(saved["five_hour"], first["five_hour"])
        self.assertEqual(saved["seven_day"]["used_percentage"], 45)

    def test_a_stored_window_is_dropped_once_its_reset_has_passed(self):
        future = 4102444800
        self.file.parent.mkdir()
        self.file.write_text(json.dumps({"time": "2020-01-01T00:00:00+00:00", "rate_limits": {
            "five_hour": {"used_percentage": 30, "resets_at": 1, "observed": "2020-01-01T00:00:00+00:00"},
            "seven_day": {"used_percentage": 40, "resets_at": future, "observed": "2020-01-01T00:00:00+00:00"}}}))
        self.run_line(json.dumps({"rate_limits": {}}))
        saved = json.loads(self.file.read_text())["rate_limits"]
        self.assertEqual(list(saved), ["seven_day"])
        self.assertEqual(saved["seven_day"]["observed"], "2020-01-01T00:00:00+00:00")

    def test_invalid_json_prints_nothing(self):
        for text in ["not json", "[1]", ""]:
            self.assertEqual(self.run_line(text), "\n")
        self.assertFalse(self.file.exists())


class Install(unittest.TestCase):
    """`--install` adds the status line only where none is set, and repoints a moved AMC one."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.settings = Path(self._tmp.name) / ".claude" / "settings.json"

    def tearDown(self):
        self._tmp.cleanup()

    def install(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--install"], capture_output=True,
                                text=True, env={**os.environ, "HOME": self._tmp.name})
        return result.returncode, result.stdout.strip()

    def test_installs_once_and_keeps_other_keys(self):
        self.assertEqual(self.install(), (0, "installed"))  # no settings file yet
        self.settings.write_text(json.dumps({"model": "opus"}))
        self.assertEqual(self.install(), (0, "installed"))
        saved = json.loads(self.settings.read_text())
        self.assertEqual(saved["model"], "opus")
        self.assertEqual(saved["statusLine"]["refreshInterval"], 60)
        self.assertIn(str(SCRIPT), saved["statusLine"]["command"])
        self.assertEqual(self.install(), (0, "present"))

    def test_a_moved_script_is_repointed(self):
        """The vendor split moved the script to claude/scripts/: an AMC status line naming the old
        path is pointed at this one, its other keys kept."""
        self.settings.parent.mkdir()
        old = {"statusLine": {"type": "command", "command": "python3 /old/amc/scripts/amc_statusline.py",
                              "refreshInterval": 60}, "model": "opus"}
        self.settings.write_text(json.dumps(old))
        self.assertEqual(self.install(), (0, "updated"))
        saved = json.loads(self.settings.read_text())
        self.assertIn(str(SCRIPT), saved["statusLine"]["command"])
        self.assertEqual((saved["statusLine"]["refreshInterval"], saved["model"]), (60, "opus"))
        self.assertEqual(self.install(), (0, "present"))

    def test_other_status_line_and_bad_file_are_left_alone(self):
        self.settings.parent.mkdir()
        for text, expected in [(json.dumps({"statusLine": {"type": "command", "command": "x"}}), (0, "other")),
                               ("not json", (1, "")), ("[1]", (1, ""))]:
            self.settings.write_text(text)
            self.assertEqual(self.install(), expected)
            self.assertEqual(self.settings.read_text(), text)


if __name__ == "__main__":
    unittest.main()
