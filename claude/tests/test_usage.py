"""Tests for the Claude host module, claude/scripts/amc_host.py: usage and the usage gate
(the gate), status's usage block and a lap's metadata. Standard library only.

Run: python3 -m unittest discover -s claude/tests
"""
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock
from pathlib import Path

CLAUDE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("amc_check", CLAUDE.parent / "common" / "scripts" / "amc_check.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
amc = core.set_host(CLAUDE)  # the host module: usage, budget and the transcript readers


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = core.main(["--host", str(CLAUDE)] + [str(a) for a in argv])
    return code, out.getvalue()


class TempDir(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        # usage paths never reach the real home (status reads them without options)
        self._env = mock.patch.dict(os.environ, {
            "AMC_CLAUDE_PROJECTS": str(self.dir / ".empty-claude"),
            "AMC_CODEX_SESSIONS": str(self.dir / ".empty-codex")})
        self._env.start()

    def tearDown(self):
        self._env.stop()
        self._tmp.cleanup()

    def write(self, name, text):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path


class GitRepo(TempDir):
    def setUp(self):
        super().setUp()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "t")
        self.git("config", "user.email", "t@t")
        self.git("config", "commit.gpgsign", "false")
        self.write("README.md", "x\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")

    def git(self, *argv, cwd=None):
        r = subprocess.run(["git", "-C", cwd or self.dir, *argv], check=True, capture_output=True, text=True)
        return r.stdout.strip()


class StatusUsage(TempDir):
    def test_status_has_usage(self):
        subprocess.run(["git", "-C", self.dir, "init", "-q", "-b", "main"], check=True, capture_output=True)
        status = core.project_status(self.dir, "testing")
        usage = status["usage"]
        self.assertEqual(usage, {"windows": {"codex_weekly": None}})
        self.assertEqual(status["next"], "/amc:intake")

    def test_status_usage_has_only_codex_weekly(self):
        subprocess.run(["git", "-C", self.dir, "init", "-q", "-b", "main"], check=True, capture_output=True)
        usage = core.project_status(self.dir, "testing")["usage"]
        self.assertEqual(list(usage["windows"]), ["codex_weekly"])

    def test_status_reads_no_transcript_and_builds_no_report(self):
        subprocess.run(["git", "-C", self.dir, "init", "-q", "-b", "main"], check=True, capture_output=True)
        with mock.patch.object(amc, "read_claude_messages", side_effect=AssertionError("transcripts read")), \
                mock.patch.object(amc, "read_codex_sessions", side_effect=AssertionError("codex sessions read")), \
                mock.patch.object(amc, "usage_report", side_effect=AssertionError("report built")):
            usage = core.project_status(self.dir, "testing")["usage"]
        self.assertEqual(usage, {"windows": {"codex_weekly": None}})


NOW = "2026-11-02T12:00:00+00:00"
RESET = "2026-11-02T15:00:00+00:00"
NEXT_WEEK = "2026-11-09T03:00:00+00:00"


class UsageFixture(GitRepo):
    """A fake ~/.claude and ~/.codex in the temp dir, and a project root inside it."""

    def setUp(self):
        super().setUp()
        self.root = self.dir / "proj"
        self.root.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", self.root], check=True)
        self.git("config", "user.name", "t", cwd=self.root)
        self.git("config", "user.email", "t@t", cwd=self.root)
        self.git("config", "commit.gpgsign", "false", cwd=self.root)
        (self.root / "a").write_text("x")
        self.git("add", "-A", cwd=self.root)
        self.git("-c", "commit.gpgsign=false", "commit", "-q", "-m", "root", cwd=self.root)
        self.claude = self.dir / "claude"
        self.codex = self.dir / "codex"
        self.folder = self.claude / amc.claude_slug(self.root)
        os.environ.update({"AMC_CLAUDE_PROJECTS": str(self.claude), "AMC_CODEX_SESSIONS": str(self.codex)})  # the patch in TempDir restores them

    def jl(self, path, rows):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows))

    def msg(self, mid, ts, model="claude-opus-5-5", inp=1, cw=10, cr=100, out=5):
        return {"type": "assistant", "timestamp": ts, "uuid": "u" + mid,
                "message": {"id": mid, "model": model, "usage": {
                    "input_tokens": inp, "cache_creation_input_tokens": cw,
                    "cache_read_input_tokens": cr, "output_tokens": out}}}

    def agent(self, session, agent_id, agent_type, description, rows, parent=None):
        base = self.folder / session / "subagents"
        meta = {"agentType": agent_type, "description": description}
        if parent:
            meta["parentAgentId"] = parent
        base.mkdir(parents=True, exist_ok=True)
        (base / f"agent-{agent_id}.meta.json").write_text(json.dumps(meta))
        self.jl(base / f"agent-{agent_id}.jsonl", rows)

    def codex_session(self, tid, cwd, start, total, weekly=None, last_ts=None):
        events = [{"timestamp": start, "type": "session_meta", "payload": {"id": tid, "cwd": str(cwd)}}]
        if total:
            rl = None if weekly is None else {"primary": {"used_percent": 1, "window_minutes": 300,
                                                          "resets_at": 1},
                                              "secondary": {"used_percent": weekly[0], "window_minutes": 10080,
                                                            "resets_at": weekly[1]}}
            events.append({"timestamp": last_ts or start, "type": "event_msg", "payload": {
                "type": "token_count", "rate_limits": rl, "info": {"total_token_usage": {
                    "input_tokens": total, "cached_input_tokens": 0, "output_tokens": 0,
                    "total_tokens": total}}}})
        day = start[:10].replace("-", "/")
        self.jl(self.codex / day / f"rollout-{start}-{tid}.jsonl", events)

    def budget(self, *argv, now=NOW):
        return run("budget", "--root", self.root, *argv, "--now", now)

    def log(self):
        path = self.root / ".git" / "amc-usage-log.jsonl"
        return [json.loads(x) for x in path.read_text().splitlines()] if path.exists() else []


class StatusUsageCodex(UsageFixture):
    def test_status_reports_a_codex_weekly_reading(self):
        self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(37, 4102444800))
        usage = core.project_status(self.root, "testing")["usage"]
        self.assertEqual(usage["windows"],
                         {"codex_weekly": {"pct": 37, "resets_at": "2100-01-01T00:00:00+00:00"}})


class UsageCommand(UsageFixture):
    D1 = "docs/deliverables/d0001-fixture"

    def setUp(self):
        super().setUp()
        index = {"version": 1, "active": "d0001",
                 "entries": [{"id": "d0001", "title": "Fixture", "slug": "fixture"}]}
        for name, text in {
                "docs/deliverables.md": "---\ntype: deliverables\nsummary: s\n---\n\n```amc-deliverables\n"
                                        + json.dumps(index) + "\n```\n",
                self.D1 + "/supporting/intake.md": "---\ntype: intake\nsummary: i\nstatus: open\n---\n"}.items():
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text(text)

    def test_attribution_dedup_window_and_codex(self):
        t = "2026-11-02T10:00:00Z"
        self.jl(self.folder / "s1.jsonl", [
            self.msg("m1", t), self.msg("m2", "2026-11-02T10:01:00Z"),
            self.msg("old", "2000-01-01T00:00:00Z"),
            {"type": "assistant", "timestamp": t, "message": {"id": "syn", "model": "<synthetic>",
                                                               "usage": {"output_tokens": 9}}}])
        # a v1.2 stage agent (removed in v1.3): archived runs' transcripts still attribute by it
        self.agent("s1", "A", "amc:amc-stage", "amc plan phase 1",
                   [self.msg("m3", t, out=7), self.msg("m1", t)])  # m1 repeats the main session's
        self.agent("s1", "B", "amc:amc-writer", "Brief: runner", [self.msg("m4", t, out=3)], parent="A")
        self.agent("s1", "C", "amc:amc-scout", "Hurdles", [self.msg("m5", t)])
        (self.root / self.D1 / "supporting/reviews/phase-1/wave-1/x").mkdir(parents=True)
        (self.root / self.D1 / "supporting/reviews/phase-1/wave-1/x/lap-2.md").write_text(
            "---\ntype: review\nsummary: r\nlap: 2\nverdict: ready\ncodex_session: T1\n---\n")
        inside = self.root / ".git" / "amc-worktrees" / "w"
        self.codex_session("T1", inside, "2026-11-02T10:05:00Z", 1000, weekly=(12, 1794000000), last_ts=t)
        self.codex_session("T2", self.root, "2026-11-02T10:06:00Z", 250,
                           weekly=(15, 1794000000), last_ts="2026-11-02T10:30:00Z")
        self.codex_session("T3", self.dir / "elsewhere", "2026-11-02T10:07:00Z", 999)
        self.codex_session("T4", self.root, "2000-01-01T00:00:00Z", 77)
        code, out = run("usage", "--root", self.root, "--json", "--from", "2026-01-01T00:00:00Z",
                        "--to", "2026-12-01T00:00:00Z")
        self.assertEqual(code, 0)
        d = json.loads(out)
        rows = {(r["stage"], r["role"]): r for r in d["claude"]}
        self.assertEqual(set(rows), {("session", "session"), ("plan phase 1", "stage"),
                                     ("plan phase 1", "writer"), ("session", "scout")})
        self.assertEqual((rows[("session", "session")]["calls"], rows[("session", "session")]["output"]), (2, 10))
        self.assertEqual(rows[("plan phase 1", "stage")]["output"], 7)
        self.assertEqual(rows[("plan phase 1", "writer")]["output"], 3)
        laps = d["codex"]["laps"]
        self.assertEqual([(e["subject"], e["lap"], e["session"], e["total"]) for e in laps],
                         [("phase-1/wave-1/x", 2, "T1", 1000)])
        self.assertEqual([(e["session"], e["total"]) for e in d["codex"]["unattributed"]], [("T2", 250)])
        self.assertEqual(d["codex_weekly"]["pct"], 15)  # newest rate limit, any project
        code, text = run("usage", "--root", self.root, "--from", "2026-01-01T00:00:00Z")
        self.assertIn("plan phase 1", text)
        self.assertIn("codex weekly: 15%", text)

    def test_a_label_counts_for_the_stage_it_starts_with(self):
        """launches-and-usage/plan.md, design 3: `<start>: <role> <model>/<effort>[ <brief>]` counts by its start."""
        t = "2026-11-02T10:00:00Z"
        labels = {"A": ("amc build phase 1: builder opus/high wave-1/x", None),
                  "B": ("amc build phase 1", None),
                  "C": ("amc build: anything", None),
                  "D": ("amc buildx", "A"),             # not a stage label: its parent's stage
                  "E": ("amc build phase 1\n", None),   # a trailing newline is not a label's end: "session"
                  "F": ("amc build phase 1\n", "C"),
                  "G": ("amc buildx", None)}
        self.jl(self.folder / "s1.jsonl", [self.msg("m0", t)])
        for agent, (label, parent) in labels.items():
            self.agent("s1", agent, "amc:amc-builder", label, [self.msg("x" + agent, t)], parent=parent)
        stages = {f["agent"]: f["stage"] for f in amc.claude_transcripts(self.claude, self.root) if f["agent"]}
        self.assertEqual(stages, {"A": "build phase 1", "B": "build phase 1", "C": "build", "D": "build phase 1",
                                  "E": "session", "F": "build", "G": "session"})

    def bash(self, mid, ts, command, split=False):
        """An assistant line with a Bash tool_use; with split, a text line precedes it (same id)."""
        use = {"type": "assistant", "timestamp": ts, "uuid": "u" + mid + "b",
               "message": {"id": mid, "model": "claude-opus-5-5", "usage": {"output_tokens": 5},
                           "content": [{"type": "tool_use", "name": "Bash", "input": {"command": command}}]}}
        if not split:
            return [use]
        first = self.msg(mid, ts)
        first["message"]["content"] = [{"type": "text", "text": "x"}]
        return [first, use]

    def test_session_turns_follow_stage_markers(self):
        mark = "python3 /p/scripts/amc_check.py stage "
        rows = (self.bash("a", "2026-11-02T10:00:00Z", "python3 /p/scripts/amc_check.py lock take --what x")
                + self.bash("b", "2026-11-02T10:01:00Z", mark + "plan --phase 1")
                + [self.msg("c", "2026-11-02T10:02:00Z")]
                + self.bash("d", "2026-11-02T10:03:00Z", mark + "build --phase 1", split=True)
                + [self.msg("e", "2026-11-02T10:04:00Z")]  # the stage call above was split: its message began under plan
                + self.bash("f", "2026-11-02T10:05:00Z", "cd x && python3 /p/scripts/amc_check.py lock release")
                + [self.msg("g", "2026-11-02T10:06:00Z")]  # finishing turn stays with the stage
                + self.bash("h", "2026-11-02T10:07:00Z", "python3 /p/scripts/amc_check.py lock take --what y")
                + [self.msg("i", "2026-11-02T10:08:00Z")]  # after /clear, a new run
                + self.bash("j", "2026-11-02T10:09:00Z", mark + "spec")
                + [self.msg("k", "2026-11-02T10:10:00Z")])
        self.jl(self.folder / "s1.jsonl", rows)
        self.jl(self.folder / "s2.jsonl", [self.msg("n", "2026-11-02T11:00:00Z")])  # a new transcript
        self.jl(self.folder / "s3.jsonl", [self.msg("p", "2026-11-02T12:00:00Z"),
                                           *self.bash("q", "2026-11-02T12:01:00Z", "ls")])  # no stage call
        self.agent("s1", "A", "amc:amc-designer", "amc intake", [self.msg("m", "2026-11-02T10:11:00Z")])
        by_id = {m["time"].strftime("%H:%M"): m["stage"]
                 for m in amc.read_claude_messages(self.claude, self.root)}
        self.assertEqual(by_id, {
            "10:00": "session", "10:01": "plan phase 1", "10:02": "plan phase 1",
            "10:03": "plan phase 1", "10:04": "build phase 1", "10:05": "build phase 1",
            "10:06": "build phase 1", "10:07": "session", "10:08": "session", "10:09": "spec",
            "10:10": "spec", "10:11": "intake", "11:00": "session", "12:00": "session",
            "12:01": "session"})

    def test_markers_through_a_shell_variable_or_a_quoted_path(self):
        """Run 3's session ran the script through a variable for 4 of 6 markers."""
        c = 'C="python3 /p/scripts/amc_check.py"'
        rows = (self.bash("a", "2026-11-02T10:00:00Z", c + '; $C lock take --what x')
                + self.bash("b", "2026-11-02T10:01:00Z", c + "; $C stage briefs --phase 1; $C budget --role writer")
                + [self.msg("c", "2026-11-02T10:02:00Z")]
                + self.bash("d", "2026-11-02T10:03:00Z", c + " && $C stage merge --phase 2 && git branch")
                + [self.msg("e", "2026-11-02T10:04:00Z")]
                + self.bash("f", "2026-11-02T10:05:00Z", 'python3 "/p/scripts/amc_check.py" stage build --phase 3')
                + [self.msg("g", "2026-11-02T10:06:00Z")]
                + self.bash("h", "2026-11-02T10:07:00Z", "$C stage spec")  # names no amc_check.py
                + [self.msg("i", "2026-11-02T10:08:00Z")]
                + self.bash("j", "2026-11-02T10:09:00Z", "C=x; ${C} lock take --what y; echo amc_check.py")
                + [self.msg("k", "2026-11-02T10:10:00Z")])
        self.jl(self.folder / "s1.jsonl", rows)
        by_id = {m["time"].strftime("%H:%M"): m["stage"]
                 for m in amc.read_claude_messages(self.claude, self.root)}
        self.assertEqual(by_id, {
            "10:00": "session", "10:01": "briefs phase 1", "10:02": "briefs phase 1",
            "10:03": "merge phase 2", "10:04": "merge phase 2", "10:05": "build phase 3",
            "10:06": "build phase 3", "10:07": "build phase 3", "10:08": "build phase 3",
            "10:09": "session", "10:10": "session"})

    def test_markers_with_the_host_argument(self):
        """From the vendor split, `<check>` is `python3 <common>/scripts/amc_check.py --host <claude>`:
        the markers are read through it, quoted or not, and through a variable."""
        check = "python3 /a/common/scripts/amc_check.py --host /a/claude"
        c = f'C="{check}"'
        rows = (self.bash("a", "2026-11-02T10:00:00Z", check + " lock take --what x")
                + self.bash("b", "2026-11-02T10:01:00Z", check + " stage plan --phase 1")
                + [self.msg("c", "2026-11-02T10:02:00Z")]
                + self.bash("d", "2026-11-02T10:03:00Z",
                            'python3 "/a b/common/scripts/amc_check.py" --host "/a b/claude" stage build --phase 1')
                + [self.msg("e", "2026-11-02T10:04:00Z")]
                + self.bash("f", "2026-11-02T10:05:00Z", c + "; $C stage merge --phase 2")
                + [self.msg("g", "2026-11-02T10:06:00Z")]
                + self.bash("h", "2026-11-02T10:07:00Z", "python3 /a/common/scripts/amc_check.py --host=/a/claude stage spec")
                + [self.msg("i", "2026-11-02T10:08:00Z")])
        self.jl(self.folder / "s1.jsonl", rows)
        by_id = {m["time"].strftime("%H:%M"): m["stage"]
                 for m in amc.read_claude_messages(self.claude, self.root)}
        self.assertEqual(by_id, {
            "10:00": "session", "10:01": "plan phase 1", "10:02": "plan phase 1",
            "10:03": "build phase 1", "10:04": "build phase 1", "10:05": "merge phase 2",
            "10:06": "merge phase 2", "10:07": "spec", "10:08": "spec"})

    def test_default_window_starts_at_mains_root_commit(self):
        self.jl(self.folder / "s1.jsonl", [self.msg("old", "2000-01-01T00:00:00Z"),
                                           self.msg("new", "2099-01-01T00:00:00Z")])
        code, out = run("usage", "--root", self.root, "--json", "--to", "2100-01-01T00:00:00Z")
        self.assertEqual(sum(r["calls"] for r in json.loads(out)["claude"]), 1)

    CHECK = "python3 /p/common/scripts/amc_check.py --host /p/claude "

    def call(self, mid, ts, command):
        row = self.msg(mid, ts)
        row["message"]["content"] = [{"type": "tool_use", "id": "t" + mid, "name": "Bash", "input": {"command": command}}]
        return row

    def result(self, mid, ts, text, blocks=False):
        return {"type": "user", "timestamp": ts, "message": {"content": [{
            "type": "tool_result", "tool_use_id": "t" + mid, "content": [{"type": "text", "text": text}] if blocks else text}]}}

    def usage(self, *extra):
        code, out = run("usage", "--root", self.root, "--from", "2026-01-01T00:00:00Z", "--to", "2026-12-01T00:00:00Z", *extra)
        self.assertEqual(code, 0, out)
        return out

    def test_a_stage_result_that_names_a_deliverable_adds_no_deliverable_to_a_row(self):
        self.jl(self.folder / "s1.jsonl", [
            self.call("c1", "2026-11-02T10:01:00Z", self.CHECK + "stage build --phase 1"),
            self.result("c1", "2026-11-02T10:02:00Z", "stage build deliverable d0002 phase 1\n"),
            self.msg("m1", "2026-11-02T10:03:00Z")])
        report = json.loads(self.usage("--json"))
        self.assertEqual([(set(r), r["stage"]) for r in report["claude"]],
                         [({"calls", "stage", "role", "model", "input", "cache_write", "cache_read", "output", "total"},
                           "build phase 1")])
        self.assertTrue(self.usage().splitlines()[2].startswith(f"{'stage':<16}{'role':<10}{'model':<24}"))

    def test_laps_of_two_deliverables_carry_no_deliverable(self):
        index = {"version": 1, "active": "d0002", "entries": [{"id": "d0001", "title": "Fixture", "slug": "fixture"},
                                                              {"id": "d0002", "title": "Next", "slug": "next"}]}
        base = "docs/deliverables/d0002-next"
        files = {"docs/deliverables.md": "---\ntype: deliverables\nsummary: s\n---\n\n```amc-deliverables\n" + json.dumps(index) + "\n```\n",
                 base + "/supporting/intake.md": "---\ntype: intake\nsummary: s\nstatus: open\n---\n",
                 self.D1 + "/supporting/reviews/spec/lap-1.md": "---\ntype: review\nsummary: r\nlap: 1\nverdict: ready\ncodex_session: T1\n---\n",
                 base + "/supporting/reviews/spec/lap-1.md": "---\ntype: review\nsummary: r\nlap: 1\nverdict: ready\ncodex_session: T2\n---\n",
                 base + "/supporting/reviews/spec/lap-0.md": "---\ntype: review\nsummary: r\nlap: 0\nverdict: ready\ncodex_session: T5\n---\n",
                 base + "/supporting/reviews/spec/lap-01.md": "---\ntype: review\nsummary: r\nlap: 1\nverdict: ready\ncodex_session: T6\n---\n"}
        for name, text in files.items():
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text(text)
        self.git("add", "-A", cwd=self.root)
        self.git("commit", "-q", "-m", "indexed", cwd=self.root)
        for tid, minute in (("T1", 5), ("T2", 6)):
            self.codex_session(tid, self.root, f"2026-11-02T10:0{minute}:00Z", 100 * minute)
        self.assertEqual(amc._lap_sessions(self.root), {"T1": ("spec", 1), "T2": ("spec", 1)})
        laps = json.loads(self.usage("--json"))["codex"]["laps"]
        self.assertTrue(all("deliverable" not in e for e in laps))
        self.assertEqual([(e["subject"], e["lap"], e["session"]) for e in laps],
                         [("spec", 1, "T1"), ("spec", 1, "T2")])
        self.assertIn("  spec  lap-1  T2  ", self.usage())
        self.assertEqual(self.budget("--role", "writer", "--count", "1")[0], 0)
        self.assertNotIn("deliverable", self.log()[-1])

    def test_epoch_reads_numbers_and_iso_times(self):
        self.assertEqual(amc._epoch(1794000000), 1794000000.0)
        self.assertEqual(amc._epoch("2026-11-02T15:00:00+00:00"), 1793631600.0)
        self.assertIs(amc._epoch(True), None)
        self.assertIs(amc._epoch("soon"), None)


class BudgetCommand(UsageFixture):
    UNKNOWN = "unknown: claude_five_hour (not read); claude_weekly (not read)"

    def test_ok_and_each_call_appends_a_record(self):
        code, out = self.budget("--codex-laps", "1")  # no Codex data yet
        self.assertEqual((code, out.split()[0]), (0, "unknown:"))
        self.assertIn("codex_weekly (no Codex rate limits)", out)
        self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(10, 1794000000))
        code, out = self.budget("--role", "writer", "--count", "2")
        self.assertEqual((code, out.strip()), (0, self.UNKNOWN))
        log = self.log()
        self.assertEqual(len(log), 2)
        self.assertEqual((log[1]["kind"], log[1]["role"], log[1]["count"], log[1]["admitted"]),
                         ("claude", "writer", 2, True))
        self.assertEqual(list(log[1]["readings"]), ["codex_weekly"])
        self.assertEqual(self.budget("--codex-laps", "1")[1].strip(), "ok")
        self.assertEqual(self.log()[-1]["kind"], "codex")

    def test_claude_windows_are_never_read(self):
        home = self.dir / "home"
        old = home / ".claude" / "amc-usage.json"
        named = self.dir / "named.json"
        snap = json.dumps({"time": NOW, "rate_limits": {
            "five_hour": {"used_percentage": 99, "resets_at": RESET},
            "seven_day": {"used_percentage": 99, "resets_at": NEXT_WEEK}}})
        old.parent.mkdir(parents=True)
        old.write_text(snap)
        named.write_text(snap)
        with mock.patch.dict(os.environ, {"HOME": str(home), "AMC_CLAUDE_USAGE": str(named)}):
            code, out = self.budget("--role", "writer", "--count", "1")
        self.assertEqual((code, out.strip()), (0, self.UNKNOWN))
        log = self.log()
        self.assertEqual(len(log), 1)
        self.assertTrue(log[0]["admitted"])
        self.assertFalse([k for k in log[0]["readings"] if k.startswith("claude_")])

    def test_the_status_line_script_is_gone(self):
        self.assertFalse((CLAUDE / "scripts" / "amc_statusline.py").exists())

    def test_dead_usage_keys_and_snapshot_age_are_gone(self):
        defaults = json.loads((CLAUDE / "defaults.json").read_text())
        self.assertEqual(sorted(defaults["usage"]), ["codex_weekly_max", "default_lap_pct", "save_reserve_pct"])
        self.assertNotIn("SNAPSHOT_MAX_AGE", (CLAUDE / "scripts" / "amc_host.py").read_text())

    def test_codex_stop_over_the_max(self):
        self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(92, 1794000000))
        code, out = self.budget("--codex-laps", "1")  # 92 + 1 + 3 = 96 >= 95
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith("stop: codex_weekly 92% "), out)
        self.assertFalse(self.log()[0]["admitted"])

    def test_the_largest_codex_batch_that_fits_starts(self):
        self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(90, 1794000000))
        code, out = self.budget("--codex-laps", "1")  # 90 + 1 + 3 = 94 < 95
        self.assertEqual((code, out.strip()), (0, "ok"))
        code, out = self.budget("--codex-laps", "3")  # 90 + 2 + 3 = 95 does not fit; one does
        self.assertEqual((code, out.strip()), (0, "fits 1 of 3: codex_weekly 90% resets 2026-11-06T21:20:00+00:00 "
                                                  "(needs 1% each + reserve 3%, max 95%)"))
        log = self.log()
        self.assertEqual((log[1]["count"], log[1]["asked"], log[1]["admitted"]), (1, 3, True))

    def test_an_expired_codex_window_is_unknown(self):
        self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(99, 1793000000))
        code, out = self.budget("--codex-laps", "1")
        self.assertEqual(code, 0)
        self.assertIn("codex_weekly (Codex snapshot expired", out)

    def test_a_lap_pair_over_five_hours_is_not_measured(self):
        """This repo, 2026-11-14 to 19: lap pairs 13 -> 22 (3 h 28 min) and 22 -> 92 (59 h) made a lap "39.5%"."""
        reset = 1794000000
        def rec(time, pct, admitted=True):
            return {"time": time, "kind": "codex", "role": "codex", "count": 1, "admitted": admitted,
                    "readings": {"codex_weekly": {"pct": pct, "resets_at": amc._iso(reset)}}}
        path = self.root / ".git" / "amc-usage-log.jsonl"
        self.jl(path, [rec("2026-10-29T00:00:00+00:00", 13), rec("2026-10-29T03:28:00+00:00", 22),
                       rec("2026-10-31T14:28:00+00:00", 92, admitted=False)])
        records = amc._read_log(path)
        self.assertEqual(amc._estimate(records, "codex", "codex", "codex_weekly", 1), 1)
        with mock.patch.object(amc, "LEARN_AFTER", 1):  # the 5-hour rule alone: only 13 -> 22 is measured
            self.assertEqual(amc._estimate(records, "codex", "codex", "codex_weekly", 1), 9)
        self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(50, reset))
        self.assertEqual(self.budget("--codex-laps", "1")[1].strip(), "ok")
        self.codex_session("T2", self.root, "2026-11-02T11:00:00Z", 5, weekly=(92, reset))
        code, out = self.budget("--codex-laps", "1")
        self.assertEqual(code, 1)
        self.assertIn("stop: codex_weekly 92% ", out)
        self.assertIn("(needs 1% + reserve 3%, max 95%)", out)

    def test_no_data_is_unknown(self):
        code, out = self.budget("--role", "scout", "--count", "1")
        self.assertEqual((code, out.strip()), (0, self.UNKNOWN))
        log = self.log()
        self.assertEqual(len(log), 1)
        self.assertEqual(log[0]["readings"], {})

    def test_bad_arguments(self):
        self.assertEqual(self.budget("--role", "writer")[0], 1)
        self.assertEqual(self.budget("--role", "nope", "--count", "1")[0], 1)
        self.assertEqual(self.budget("--codex-laps", "1", "--role", "writer", "--count", "1")[0], 1)

    def test_reviewer_role_is_unknown_and_logged(self):
        code, out = self.budget("--role", "reviewer", "--count", "1")
        self.assertEqual((code, out.strip()), (0, self.UNKNOWN))
        log = self.log()
        self.assertEqual(len(log), 1)
        self.assertEqual((log[0]["kind"], log[0]["role"], log[0]["count"], log[0]["admitted"]),
                         ("claude", "reviewer", 1, True))

    def test_estimate_is_a_ratio_of_sums_and_ignores_resets(self):
        def rec(time, role, count, five, reset=RESET, admitted=True, kind="claude"):
            return {"time": time, "kind": kind, "role": role, "count": count, "admitted": admitted,
                    "readings": {"claude_five_hour": {"pct": five, "resets_at": reset}}}
        other = "2026-11-02T20:00:00+00:00"
        t = "2026-11-02T%s:00+00:00"
        records = [rec(t % "06:00", "writer", 1, 10), rec(t % "06:10", "writer", 3, 13),
                   rec(t % "06:20", "writer", 5, 20), rec(t % "06:30", "scout", 5, 21),
                   rec(t % "06:40", "writer", 4, 30),
                   rec(t % "11:41", "writer", 1, 40),   # 5 h 1 min after the last: not measured
                   rec(t % "11:50", "writer", 1, 2, reset=other), rec(t % "12:00", "writer", 2, 3, reset=other),
                   rec("not a time", "checker", 1, 6, reset=other)]
        path = self.root / ".git" / "amc-usage-log.jsonl"
        path.write_text("".join(json.dumps(r) + "\n" for r in records))
        est = amc._estimate(amc._read_log(path), "claude", "writer", "claude_five_hour", 2)
        # writer pairs measured: 10->13 (n=1), 13->20 (n=3), 20->21 (n=5), 2->3 after the reset (n=1): 10 launches.
        # Ignored: 30->40 (over 5 hours), 40->2 (crosses a reset), 3->6 (a time that cannot be read).
        self.assertAlmostEqual(est, (3 + 7 + 1 + 1) / (1 + 3 + 5 + 1))
        # the scout's one pair (21->30, n=5) is under 10 launches: the default
        self.assertEqual(amc._estimate(amc._read_log(path), "claude", "scout", "claude_five_hour", 2), 2)
        self.assertEqual(amc._estimate(amc._read_log(path), "claude", "checker", "claude_five_hour", 2), 2)
        # one launch fewer and the writer is back on the default
        records[0]["count"] = 0
        path.write_text("".join(json.dumps(r) + "\n" for r in records))
        self.assertEqual(amc._estimate(amc._read_log(path), "claude", "writer", "claude_five_hour", 2), 2)



class CodexMeta(TempDir):
    """D25: a Codex lap's model and effort come from its session file, never a guess."""

    def session(self, tid, rows):
        path = self.dir / "codex" / "2026" / "11" / "06" / f"rollout-2026-11-06T10-00-00-{tid}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows))

    def setUp(self):
        super().setUp()
        os.environ["AMC_CODEX_SESSIONS"] = str(self.dir / "codex")  # the patch in TempDir restores it

    def meta(self, tid):
        out = self.dir / "meta.json"
        code, text = run("codex-meta", "--session", tid, "--out", out)
        return code, text, (json.loads(out.read_text()) if out.exists() else None)

    def test_reads_the_turn_context(self):
        tid = "01a1b14f-cf80-7993-b5d2-2256a71cb214"
        self.session(tid, [{"type": "session_meta", "payload": {"id": tid, "cli_version": "0.166.0"}},
                           {"type": "turn_context", "payload": {"model": "gpt-x", "effort": "xhigh"}},
                           {"type": "turn_context", "payload": {"model": "later", "effort": "low"}}])
        code, _, meta = self.meta(tid)
        self.assertEqual(code, 0)
        self.assertEqual(meta, {"provider": "codex", "session_id": tid,
                                "model": "gpt-x", "effort": "xhigh"})
        core.validate_meta(meta)

    def test_hidden_path_options_are_refused(self):
        with self.assertRaises(SystemExit):
            run("usage", "--root", self.dir, "--claude-projects", self.dir)
        with self.assertRaises(SystemExit):
            run("budget", "--root", self.dir, "--claude-usage", self.dir)
        with self.assertRaises(SystemExit):
            run("codex-meta", "--session", "x", "--out", self.dir / "m.json", "--codex-sessions", self.dir)

    def test_no_file_or_no_model_fails(self):
        tid = "01a1b14f-0000-7993-b5d2-2256a71cb214"
        self.assertEqual(self.meta(tid)[0], 1)
        self.session(tid, [{"type": "turn_context", "payload": {"effort": "xhigh"}}])
        code, text, meta = self.meta(tid)
        self.assertEqual((code, meta), (1, None))
        self.assertIn("records no model", text)


class ClaudeMeta(UsageFixture):
    """A Claude reviewer lap's model and effort come from its subagent transcript, never a guess."""

    AID = "a1b2c3d4e5f60718"

    def transcript(self, session, rows, aid=None):
        path = self.folder / session / "subagents" / f"agent-{aid or self.AID}.jsonl"
        self.jl(path, rows)

    def assistant(self, model, effort, aid=None):
        message = {"role": "assistant", "content": [], "usage": {"input_tokens": 1, "output_tokens": 1}}
        if model:
            message["model"] = model
        row = {"type": "assistant", "agentId": aid or self.AID, "isSidechain": True, "sessionId": "s1",
               "version": "0.0.0", "perTurnEffort": "high", "requestedModel": "x", "message": message}
        if effort:
            row["effort"] = effort
        return row

    def head(self):
        return [{"type": "user", "message": {"role": "user", "content": "go"}},
                {"type": "attachment", "attachment": {"type": "x"}}]

    def meta(self, aid=None, extra=()):
        out = self.dir / "meta.json"
        code, text = run("claude-meta", "--agent", aid or self.AID, "--out", out, "--root", self.root, *extra)
        return code, text, (json.loads(out.read_text()) if out.exists() else None)

    def test_reads_the_first_assistant_record(self):
        self.transcript("sess1", self.head() + [self.assistant("claude-test-model-a", "xhigh"),
                                                self.assistant("claude-test-model-b", "low")])
        code, _, meta = self.meta()
        self.assertEqual(code, 0)
        self.assertEqual(meta, {"provider": "claude", "session_id": self.AID,
                                "model": "claude-test-model-a", "effort": "xhigh"})
        core.validate_meta(meta)

    def test_no_file_fails(self):
        code, text, meta = self.meta()
        self.assertEqual((code, meta), (1, None))
        self.assertIn(self.AID, text)

    def test_several_files_use_the_last_sorted(self):
        self.transcript("sess1", self.head() + [self.assistant("claude-test-model-a", "xhigh")])
        self.transcript("sess2", self.head() + [self.assistant("claude-test-model-c", "high")])
        code, _, meta = self.meta()
        self.assertEqual(code, 0)
        self.assertEqual(meta["model"], "claude-test-model-c")

    def test_no_model_or_no_effort_fails(self):
        self.transcript("sess1", self.head() + [self.assistant("claude-test-model-a", None),
                                                self.assistant("claude-test-model-b", "low")])
        code, text, meta = self.meta()
        self.assertEqual((code, meta), (1, None))
        self.assertIn("records no effort", text)
        self.transcript("sess1", self.head() + [self.assistant(None, "xhigh"),
                                                self.assistant("claude-test-model-b", "low")])
        code, text, meta = self.meta()
        self.assertEqual((code, meta), (1, None))
        self.assertIn("records no model", text)

    def test_bad_agent_id_is_refused(self):
        self.transcript("sess1", self.head() + [self.assistant("claude-test-model-a", "xhigh")])
        for bad in ("../x", "abc"):
            code, _, meta = self.meta(bad)
            self.assertEqual((code, meta), (1, None))

    def test_hidden_path_options_are_refused(self):
        self.transcript("sess1", self.head() + [self.assistant("claude-test-model-a", "xhigh")])
        code, _, meta = self.meta()
        self.assertEqual(code, 0)
        self.assertIsNotNone(meta)
        with self.assertRaises(SystemExit):
            self.meta(extra=("--claude-projects", self.dir))


if __name__ == "__main__":
    unittest.main()
