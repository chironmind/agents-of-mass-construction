"""Tests for common/scripts/amc_check.py.
Standard library only. The script runs bound to tests/fixture_host, a neutral test host (its
defaults.json only, no amc_host.py); each edition's own suite covers its host module.

Run: python3 -m unittest discover -s common/tests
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

REPO = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("amc_check", REPO / "scripts" / "amc_check.py")
amc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(amc)
FIXTURE = Path(__file__).resolve().parent / "fixture_host"
amc.set_host(FIXTURE)

BRIEF = """---
type: brief
summary: Add the feed fetcher.
phase: 1
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/config]
files: [src/fetch.py, "tests/test_fetch.py", src/feeds/*.toml]
test: "python3 -m unittest tests.test_fetch"
status: draft
---

# Add the feed fetcher
"""

SPEC = """---
type: spec
summary: The AI news reader.
status: draft
phases: [fetch, render]
checks: ["python3 -m unittest", "ruff check ."]
merge: local
---
"""

D1 = "docs/deliverables/d0001-fixture"
INDEX = ("---\ntype: deliverables\nsummary: The fixture's deliverables.\n---\n\n```amc-deliverables\n"
         '{"version": 1, "active": "d0001", "entries": [{"id": "d0001", "title": "Fixture", '
         '"slug": "fixture"}]}\n```\n')
D1_INTAKE = "---\ntype: intake\nsummary: i\nstatus: open\n---\n"


def write_index(test):
    """The one-entry deliverables index and the entry's intake record, in a test's temp repo."""
    test.write("docs/deliverables.md", INDEX)
    test.write(f"{D1}/supporting/intake.md", D1_INTAKE)


PLAN = "---\ntype: plan\nsummary: p\nphase: 1\nstatus: draft\nui: no\n---\n\n# Plan\nbody  \n"


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = amc.main(["--host", str(FIXTURE)] + [str(a) for a in argv])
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


class ParseFrontmatter(TempDir):
    def test_scalars_lists_and_quotes(self):
        fields = amc.parse_frontmatter(self.write("b.md", BRIEF))
        self.assertEqual(fields["wave"], "2")
        self.assertEqual(fields["files"], ["src/fetch.py", "tests/test_fetch.py", "src/feeds/*.toml"])
        self.assertEqual(fields["test"], "python3 -m unittest tests.test_fetch")

    def test_quoted_list_item_keeps_its_comma(self):
        fields = amc.parse_frontmatter(self.write("s.md", SPEC.replace('"ruff check ."', '"echo a, b"')))
        self.assertEqual(fields["checks"], ["python3 -m unittest", "echo a, b"])

    def test_empty_list(self):
        fields = amc.parse_frontmatter(self.write("b.md", BRIEF.replace("[wave-1/config]", "[]")))
        self.assertEqual(fields["depends_on"], [])

    def test_missing_or_unclosed_or_malformed(self):
        for text in ["# no frontmatter\n", "---\ntype: brief\n", "---\n- not a key\n---\n"]:
            with self.assertRaises(amc.CheckError):
                amc.parse_frontmatter(self.write("x.md", text))


class FrontmatterCommand(TempDir):
    def test_valid_brief_and_spec_pass(self):
        code, out = run("frontmatter", self.write("b.md", BRIEF), self.write("s.md", SPEC),
                        "--root", self.dir)
        self.assertEqual((code, out.strip()), (0, "ok"))

    def test_agents_and_reference_types_pass(self):
        """E2 (run 6): AMC's own AGENTS.md (`type: agents`) and reference documents pass."""
        for doc_type in ("agents", "reference"):
            path = self.write(f"{doc_type}.md", f"---\ntype: {doc_type}\nsummary: s.\n---\n\n# X\n")
            self.assertEqual(run("frontmatter", path, "--root", self.dir)[0], 0, doc_type)

    def test_plan_ui_passes_and_design_is_not_checked(self):
        """`ui` is yes or no; the design lives in docs/deliverables/d0001-fixture/design/, so `design` is not checked."""
        for text in [PLAN, PLAN.replace("ui: no", "ui: yes"),
                     PLAN.replace("ui: no", "ui: yes\ndesign: later")]:
            code, out = run("frontmatter", self.write("p.md", text), "--root", self.dir)
            self.assertEqual((code, out.strip()), (0, "ok"), text)

    def test_bad_values_fail(self):
        cases = [
            BRIEF.replace("model: sonnet", "model: gpt-6"),
            BRIEF.replace("effort: medium", "effort: extreme"),
            BRIEF.replace("status: draft", "status: done"),
            BRIEF.replace("wave: 2", "wave: two"),
            BRIEF.replace("files: [src/fetch.py, \"tests/test_fetch.py\", src/feeds/*.toml]", "files: []"),
            BRIEF.replace("test: \"python3 -m unittest tests.test_fetch\"\n", ""),
            SPEC.replace("merge: local", "merge: rebase"),
            SPEC.replace("phases: [fetch, render]", "phases: fetch"),
            SPEC.replace("merge: local", "merge: local\ndoc_checks: ruff format --check docs"),
            PLAN.replace("ui: no", "ui: maybe"),
            PLAN.replace("ui: no\n", ""),
            "---\ntype: intake\nsummary: i\nstatus: closed\n---\n",
            "---\ntype: memo\nsummary: x\n---\n",
            "---\ntype: intake\n---\n",
        ]
        for text in cases:
            code, out = run("frontmatter", self.write("x.md", text), "--root", self.dir)
            self.assertEqual(code, 1, text)
            self.assertIn("FAIL", out)

    def test_settings_file_can_extend_models(self):
        self.write("amc.json", json.dumps({"models": amc.load_settings(self.dir)["models"] + ["gpt-6"]}))
        code, _ = run("frontmatter", self.write("b.md", BRIEF.replace("sonnet", "gpt-6")),
                      "--root", self.dir)
        self.assertEqual(code, 0)


class RisksReport(TempDir):
    """The risk report's frontmatter carries its releases and risk counts."""
    REPORT = ("---\ntype: risks\nsummary: One high risk: live news in tests.\nphase: 2\n"
              "questions_for: Claude Code 2.1.316, Codex 0.165.0\n"
              "checked_with: Claude Code 2.1.320, Codex 0.165.0\n"
              "high: 1\nmedium: 0\nlow: 3\n---\n\n# Risk report: phase 2's plan\n")

    def test_valid_report_passes(self):
        code, _ = run("frontmatter", self.write("h.md", self.REPORT), "--root", self.dir)
        self.assertEqual(code, 0)

    def test_missing_or_non_numeric_counts_fail(self):
        for text in [self.REPORT.replace("high: 1\n", ""), self.REPORT.replace("low: 3", "low: few"),
                     self.REPORT.replace("checked_with: Claude Code 2.1.320, Codex 0.165.0\n", ""),
                     self.REPORT.replace("questions_for: Claude Code 2.1.316, Codex 0.165.0\n", "")]:
            code, out = run("frontmatter", self.write("h.md", text), "--root", self.dir)
            self.assertEqual(code, 1, text)

    def test_shipped_template_and_questions_are_well_formed(self):
        questions = amc.parse_frontmatter(REPO / "reference" / "risk-questions.md")
        self.assertTrue({"claude_code", "codex", "reviewed"} <= set(questions))
        self.assertNotIn("model", questions)  # releases, not a model
        template = amc.parse_frontmatter(REPO / "templates" / "risks.md")
        self.assertEqual(set(amc.REQUIRED["risks"]) - set(template), set())


class ProposalsTemplate(TempDir):
    """The spec stage copies it to a project's docs/PROPOSALS.md."""

    def test_template_passes_the_frontmatter_check(self):
        path = REPO / "templates" / "proposals.md"
        fields = amc.parse_frontmatter(path)
        self.assertEqual(fields["type"], "proposals")
        self.assertEqual(amc.check_fields(path, fields, amc.load_settings(self.dir)), [])

    def test_known_issues_template_passes_the_frontmatter_check(self):
        """The spec stage copies it to a project's docs/KNOWN-ISSUES.md."""
        path = REPO / "templates" / "known-issues.md"
        fields = amc.parse_frontmatter(path)
        self.assertEqual(fields["type"], "known-issues")
        self.assertEqual(amc.check_fields(path, fields, amc.load_settings(self.dir)), [])

    def test_log_and_the_plugins_own_list_pass(self):
        """A handoff note or maintainer notes (type log), and PROPOSALS.md."""
        log = self.dir / "handoff.md"
        log.write_text("---\ntype: log\nsummary: where the run stopped\n---\n\n# Handoff\n")
        settings = amc.load_settings(self.dir)
        self.assertEqual(amc.check_fields(log, amc.parse_frontmatter(log), settings), [])
        own = REPO / "PROPOSALS.md"
        self.assertEqual(amc.check_fields(own, amc.parse_frontmatter(own), settings), [])


class CapsCommand(TempDir):
    def plan(self, lines):
        header = "---\ntype: plan\nsummary: p\nphase: 1\nstatus: draft\nui: no\n---\n"
        return header + "x\n" * (lines - 7)

    def test_over_cap_fails_and_settings_file_raises_it(self):
        self.write("docs/deliverables/d0001-fixture/phase-1/plan.md", self.plan(301))
        code, out = run("caps", self.dir / "docs", "--root", self.dir)
        self.assertEqual(code, 1)
        self.assertIn("over the plan cap of 300", out)
        self.write("amc.json", json.dumps({"caps": {"plan": 350}}))
        code, _ = run("caps", self.dir / "docs", "--root", self.dir)
        self.assertEqual(code, 0)

    def test_at_cap_passes(self):
        self.write("docs/deliverables/d0001-fixture/phase-1/plan.md", self.plan(300))
        self.assertEqual(run("caps", self.dir / "docs", "--root", self.dir)[0], 0)


class DiffCommand(TempDir):
    def git(self, *argv):
        subprocess.run(["git", "-C", self.dir, "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", *argv], check=True, capture_output=True)

    def setUp(self):
        super().setUp()
        self.git("init", "-q", "-b", "main")
        self.write("README.md", "x\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "base")
        self.git("switch", "-q", "-c", "work")
        brief_dir = tempfile.TemporaryDirectory()
        self.addCleanup(brief_dir.cleanup)
        self.brief = Path(brief_dir.name) / "brief.md"
        self.brief.write_text(BRIEF)

    def commit(self, name):
        self.write(name, "change\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", name)

    def test_allowed_files_and_globs_pass(self):
        self.commit("src/fetch.py")
        self.commit("src/feeds/ai.toml")
        code, out = run("diff", self.brief, "--base", "main", "--repo", self.dir)
        self.assertEqual((code, out.strip()), (0, "ok"))

    def test_directory_entry_matches_everything_under_it(self):
        self.brief.write_text(BRIEF.replace("files: [", "files: [docs/deliverables/d0001-fixture/design/, ", 1))
        self.commit("docs/deliverables/d0001-fixture/design/a.html")
        self.commit("docs/deliverables/d0001-fixture/design/sub/b.md")
        code, out = run("diff", self.brief, "--base", "main", "--repo", self.dir)
        self.assertEqual((code, out.strip()), (0, "ok"))
        self.commit("docs/deliverables/d0001-fixture/designs/c.md")  # a sibling that only shares the prefix text
        code, out = run("diff", self.brief, "--base", "main", "--repo", self.dir)
        self.assertEqual(code, 1)
        self.assertIn("outside the brief's files: docs/deliverables/d0001-fixture/designs/c.md", out)

    def test_file_outside_the_brief_fails(self):
        self.commit("src/fetch.py")
        self.commit("src/render.py")
        code, out = run("diff", self.brief, "--base", "main", "--repo", self.dir)
        self.assertEqual(code, 1)
        self.assertIn("outside the brief's files: src/render.py", out)

    def test_uncommitted_work_fails(self):
        self.write("src/fetch.py", "not committed\n")
        code, out = run("diff", self.brief, "--base", "main", "--repo", self.dir)
        self.assertEqual(code, 1)
        self.assertIn("uncommitted change", out)


class DocChecks(TempDir):
    def test_doc_checks_is_an_optional_list(self):
        for extra in ("", "\ndoc_checks: []", '\ndoc_checks: ["uv run ruff format --check docs"]'):
            code, out = run("frontmatter", self.write("s.md", SPEC.replace("merge: local", "merge: local" + extra)),
                            "--root", self.dir)
            self.assertEqual(code, 0, out)


class OpenFindingsSection(TempDir):
    def test_a_user_decision_after_the_list_is_not_read_as_a_finding(self):
        """stage-common "Codex lap" step 6 appends `## User decision` to the lap file."""
        lap = self.dir / "lap-5.md"
        lap.write_text("# Codex lap 5\n\n## Open findings\n\n"
                       "1. **L1-1** **BLOCKING** — `a.py:3` — p **Fix:** f\n\n"
                       "## User decision\n\n**Asked:** accept it?\n**Answer:** one more lap\n")
        self.assertEqual(amc.read_open_findings(lap),
                         [("L1-1", "BLOCKING", "`a.py:3` — p **Fix:** f")])

    def test_a_lap_is_read_alone_whatever_metadata_lies_beside_it(self):
        """No `.meta.json` beside a lap changes what its open findings are."""
        lap = self.dir / "lap-1.md"
        lap.write_text("## Open findings\n\n1. **L1-1** **BLOCKING** — x\n\n"
                       "## User decision\n\nAccept it.\n")
        (self.dir / "lap-1.meta.json").write_text(json.dumps({"selection": {}, "record_bytes": 1}))
        self.assertEqual(amc.read_open_findings(lap), [("L1-1", "BLOCKING", "x")])


class GitRepo(TempDir):
    def setUp(self):
        super().setUp()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "t")
        self.git("config", "user.email", "t@t")
        self.git("config", "commit.gpgsign", "false")
        self.write("README.md", "x\n")
        write_index(self)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")

    def git(self, *argv, cwd=None):
        r = subprocess.run(["git", "-C", cwd or self.dir, *argv], check=True, capture_output=True, text=True)
        return r.stdout.strip()


class ReviewCommand(GitRepo):
    REPLY = {
        "verdict": "not ready",
        "resolved": [{"finding": 1, "status": "RESOLVED", "evidence": "Fixed at spec.md:12."}],
        "findings": [
            {"severity": "BLOCKING", "file": "docs/deliverables/d0001-fixture/spec.md", "line": 40,
             "problem": "No check command.", "fix": "Name the test command."},
            {"severity": "MINOR", "file": "docs/deliverables/d0001-fixture/spec.md", "line": None,
             "problem": "Term undefined.", "fix": "Add it to the glossary."},
        ],
    }

    META = {"provider": "codex", "session_id": "abc-123", "model": "m-1", "effort": "high"}
    REVIEWS = "docs/deliverables/d0001-fixture/supporting/reviews/spec/"
    OPEN = "## Open findings\n\n1. **L1-1** **BLOCKING** — `a.md:1` — x **Fix:** y\n"

    def path(self, n):
        return self.dir / self.REVIEWS / f"lap-{n}.md"

    def prior(self, body=OPEN, n=1):
        """Commit lap `n` in the ledger: admission wants lap n-1 committed there, with its metadata."""
        self.write(self.REVIEWS + f"lap-{n}.md",
                   f"---\ntype: review\nsummary: Spec lap {n}.\nlap: {n}\nverdict: not ready\n---\n\n{body}")
        self.git("add", "-A")
        self.git("commit", "-qm", f"review lap {n}")

    def commit_laps(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "review laps")

    def review(self, reply, lap=2, previous="lap-1.md", extra=(), meta=None):
        """`previous` names a ledger lap ("lap-N.md") or a file outside it; lap-1 is committed when missing."""
        self.write("reply.json", json.dumps(reply))
        self.write("prompt.md", "Review docs/deliverables/d0001-fixture/spec.md.\n")
        self.write("meta.json", json.dumps(self.META if meta is None else meta))
        if lap > 1 and not self.path(lap - 1).exists():
            self.prior(n=lap - 1)
        before = previous if previous is None or not previous.startswith("lap-") else self.REVIEWS + previous
        argv = ["--previous", self.dir / before] if lap > 1 and previous else []
        return run("review", self.dir / "reply.json", "--prompt", self.dir / "prompt.md",
                   "--out", self.path(lap), "--summary", f"Spec lap {lap}.",
                   "--lap", lap, "--meta", self.dir / "meta.json", *argv, *extra)

    def test_valid_reply_renders_a_lap_file_with_frontmatter(self):
        code, out = self.review(self.REPLY)
        self.assertEqual(code, 0)
        self.assertIn("open_blocking=1 open_minor=1 verdict=not ready", out)
        lap = (self.path(2)).read_text()
        self.assertEqual(amc.parse_frontmatter(self.path(2))["verdict"], "not ready")
        for text in ["Review docs/deliverables/d0001-fixture/spec.md.", "`docs/deliverables/d0001-fixture/spec.md:40`", "`docs/deliverables/d0001-fixture/spec.md` — Term undefined.",
                     "**RESOLVED** — Fixed at spec.md:12.", "**Verdict:** not ready"]:
            self.assertIn(text, lap)
        code, _ = run("frontmatter", self.path(2), "--root", self.dir)
        self.assertEqual(code, 0)

    def test_invalid_replies_fail_and_write_nothing(self):
        bad = [
            {**self.REPLY, "verdict": "looks good"},
            {**self.REPLY, "extra": 1},
            {k: v for k, v in self.REPLY.items() if k != "resolved"},
            {**self.REPLY, "findings": [{**self.REPLY["findings"][0], "severity": "MAJOR"}]},
            {**self.REPLY, "findings": [{**self.REPLY["findings"][0], "line": "40"}]},
            {**self.REPLY, "findings": [{**self.REPLY["findings"][0], "fix": ""}]},
            {**self.REPLY, "findings": {"severity": "MINOR"}},  # E1: not a list
            {**self.REPLY, "resolved": [{**self.REPLY["resolved"][0], "finding": True}]},  # E1: bool is no number
            {**self.REPLY, "findings": [{**self.REPLY["findings"][0], "line": False}]},
        ]
        for reply in bad:
            code, out = self.review(reply)
            self.assertEqual(code, 1, reply)
            self.assertFalse((self.path(2)).exists())

    def lap(self, n, resolved, findings, prev=None, **kw):
        reply = {"verdict": "not ready", "resolved": [
            {"finding": f, "status": s, "evidence": "e."} for f, s in resolved], "findings": findings}
        return self.review(reply, lap=n, previous=prev, **kw)

    def open_section(self, n):
        return (self.path(n)).read_text().split("## Open findings\n\n")[1].splitlines()

    def test_a_finding_carries_unresolved_through_three_laps(self):
        weird = {"severity": "BLOCKING", "file": "a.md", "line": 3,
                 "problem": "Uses — and **bold** and `code`.", "fix": "Fix it."}
        minor = {"severity": "MINOR", "file": "b.md", "line": None, "problem": "p.", "fix": "f."}
        code, out = self.lap(1, [], [weird, minor])
        self.assertEqual(out.split(" written=")[0], "open_blocking=1 open_minor=1 verdict=not ready")
        carried_text = "`a.md:3` — Uses — and **bold** and `code`. **Fix:** Fix it."
        self.assertEqual(self.open_section(1), [
            f"1. **L1-1** **BLOCKING** — {carried_text}", "2. **L1-2** **MINOR** — `b.md` — p. **Fix:** f."])
        self.commit_laps()
        new = {**minor, "problem": "q."}
        code, out = self.lap(2, [(1, "NOT RESOLVED"), (2, "RESOLVED")], [new], "lap-1.md")
        self.assertIn("open_blocking=1 open_minor=1 ", out)
        self.assertEqual(self.open_section(2), [
            f"1. **L1-1** **BLOCKING** — {carried_text}", "2. **L2-1** **MINOR** — `b.md` — q. **Fix:** f."])
        self.commit_laps()
        code, out = self.lap(3, [(1, "NOT RESOLVED")], [], "lap-2.md")
        self.assertIn("open_blocking=1 open_minor=1 ", out)
        self.assertEqual(self.open_section(3), [
            f"1. **L1-1** **BLOCKING** — {carried_text}", "2. **L2-1** **MINOR** — `b.md` — q. **Fix:** f."])

    def test_carried_minor_not_resolved_counts_as_minor(self):
        self.prior("## Open findings\n\n1. **L1-1** **MINOR** — `a.md` — x **Fix:** y\n")
        code, out = self.lap(2, [(1, "NOT RESOLVED")], [], "lap-1.md")
        self.assertIn("open_blocking=0 open_minor=1 ", out)

    def test_the_reviewer_its_session_model_effort_and_reviewed_go_in_the_frontmatter(self):
        """D25: every lap records the reviewer that ran, its model and its effort."""
        code, _ = self.review(self.REPLY, extra=["--reviewed", "7c04e0d"])
        self.assertEqual(code, 0)
        fields = amc.parse_frontmatter(self.path(2))
        self.assertEqual((fields["reviewer"], fields["codex_session"], fields["reviewer_model"],
                          fields["reviewer_effort"], fields["reviewed"]),
                         ("codex", "abc-123", "m-1", "high", "7c04e0d"))
        self.assertIn("# Codex lap 2", (self.path(2)).read_text())
        code, _ = run("frontmatter", self.path(2), "--root", self.dir)
        self.assertEqual(code, 0)

    def test_a_claude_lap_ignores_every_other_metadata_key(self):
        """Only the four identity keys are read; the frontmatter names none of the others."""
        claude = {"provider": "claude", "session_id": "s-9", "model": "m-2", "effort": "xhigh",
                  "bundle_hash": "h1", "revisions": {"base": "b1", "head": "x"}, "selection": {},
                  "review_scope": {"subject": "other"}, "review_session": {"mode": "continued"}}
        code, out = self.review(self.REPLY, meta=claude, extra=["--reviewed", "7c04e0d"])
        self.assertEqual(code, 0, out)
        fields = amc.parse_frontmatter(self.path(2))
        self.assertEqual((fields["reviewer"], fields["claude_session"], fields["reviewed"]),
                         ("claude", "s-9", "7c04e0d"))
        for key in ("bundle_hash", "reviewed_base", "reviewed_head", "review_subject",
                    "review_lap_limit", "preferred_reviewer", "review_route"):
            self.assertNotIn(key, fields)
        self.assertIn("# Claude lap 2", (self.path(2)).read_text())

    def test_bad_or_mismatched_metadata_fails_and_writes_nothing(self):
        cases = [self.review(self.REPLY, meta={**self.META, "model": ""}),
                 self.review(self.REPLY, meta={**self.META, "provider": "gemini"}),
                 self.review(self.REPLY, meta=[1])]
        for code, out in cases:
            self.assertEqual(code, 1, out)
        self.assertFalse((self.path(2)).exists())

    def test_a_lap_with_a_decision_and_an_outcome_still_carries_its_findings(self):
        """D2: the next lap reads `## Open findings` up to the next section, so a User decision
        and an Outcome appended below it change nothing; an accepted finding stays in the raw
        list (the procedure, not the script, keeps it out of fixes and laps)."""
        self.prior("## Open findings\n\n"
                   "1. **L1-1** **BLOCKING** — `a.md:1` — x **Fix:** y\n"
                   "2. **L1-2** **MINOR** — `b.md` — p **Fix:** q\n\n"
                   "## User decision\n\nL1-1: accept it as is.\n\n"
                   "## Outcome\n\n2026-11-06. Laps used: 1 of 5. follow-up review: due\n")
        code, out = self.lap(2, [(1, "NOT RESOLVED"), (2, "RESOLVED")], [], "lap-1.md")
        self.assertEqual(code, 0)
        self.assertIn("open_blocking=1 open_minor=0 ", out)
        self.assertEqual(self.open_section(2), ["1. **L1-1** **BLOCKING** — `a.md:1` — x **Fix:** y"])

    def test_the_lap_files_adding_commit_keeps_the_fix_in_the_next_diff(self):
        """D2: a later outcome append is the lap file's latest commit, so diffing from it hides
        the fix; the commit that added the lap (`--diff-filter=A`) keeps it."""
        repo = self.dir / "r"
        g = lambda *a: subprocess.run(["git", "-C", repo, "-c", "user.name=t", "-c", "user.email=t@t",
                                       "-c", "commit.gpgsign=false", *a], check=True, capture_output=True,
                                      text=True).stdout.strip()
        repo.mkdir()
        g("init", "-q", "-b", "main")
        (repo / "spec.md").write_text("v1\n")
        (repo / "lap-1.md").write_text("## Open findings\n")
        g("add", "-A"); g("commit", "-q", "-m", "review lap 1")
        (repo / "spec.md").write_text("v2, the fix\n")
        g("commit", "-qam", "fix minor findings of lap 1")
        with open(repo / "lap-1.md", "a") as f:
            f.write("\n## Outcome\n\nfollow-up review: due\n")
        g("commit", "-qam", "outcome of lap 1")
        latest = g("log", "-1", "--format=%H", "--", "lap-1.md")
        added = g("log", "-1", "--diff-filter=A", "--format=%H", "--", "lap-1.md")
        self.assertNotIn("spec.md", g("diff", "--name-only", latest, "HEAD"))
        self.assertIn("spec.md", g("diff", "--name-only", added, "HEAD"))

    def test_previous_and_resolved_numbers_are_checked(self):
        self.write("bare.md", "# Codex lap 1\n")
        # First, while the ledger holds no lap: admission would refuse a lap 1 once one is committed.
        lap_one = self.lap(1, [], [], "lap-1.md", extra=["--previous", self.dir / "bare.md"])
        self.assertEqual(lap_one[0], 1)
        self.assertIn("--previous must not be given for lap 1", lap_one[1])
        cases = [
            self.review(self.REPLY, previous=None),
            self.review(self.REPLY, previous="bare.md"),
            self.lap(2, [(2, "RESOLVED")], [], "lap-1.md"),
            self.lap(2, [(1, "RESOLVED"), (1, "NOT RESOLVED")], [], "lap-1.md"),
        ]
        for code, _ in cases:
            self.assertEqual(code, 1)
        self.assertIn("bare.md", cases[1][1])
        self.assertFalse((self.path(2)).exists())

    def test_previous_must_be_the_immediately_preceding_lap_of_this_subject(self):
        """For every lap and any metadata: another subject's lap, an older lap, or lap k-1's file
        rewritten at another `lap` is refused."""
        def refused(lap, previous):
            code, out = self.review(self.REPLY, lap=lap, previous=previous)
            self.assertEqual(code, 1, out)
            self.assertIn("Previous lap must be the immediately preceding lap of this subject", out)
            self.assertFalse(self.path(lap).exists())
        self.prior()
        self.path(1).write_text(self.path(1).read_text().replace("lap: 1\n", "lap: 2\n"))
        refused(2, "lap-1.md")  # uncommitted: admission reads HEAD, this check the file
        self.git("checkout", "--", self.REVIEWS + "lap-1.md")
        self.write("docs/deliverables/d0001-fixture/supporting/reviews/other/lap-1.md",
                   "---\ntype: review\nsummary: Other lap 1.\nlap: 1\nverdict: not ready\n---\n\n" + self.OPEN)
        refused(2, "docs/deliverables/d0001-fixture/supporting/reviews/other/lap-1.md")
        self.prior(n=2)
        refused(3, "lap-1.md")

    def test_an_out_outside_the_ledger_is_refused(self):
        """Admission always runs: an --out beside no subject ledger records no lap."""
        self.write("reply.json", json.dumps(self.REPLY))
        self.write("prompt.md", "Review docs/deliverables/d0001-fixture/spec.md.\n")
        self.write("meta.json", json.dumps(self.META))
        self.prior()
        out_path = self.dir / "lap-2.md"
        code, out = run("review", self.dir / "reply.json", "--prompt", self.dir / "prompt.md",
                        "--out", out_path, "--summary", "Spec lap 2.", "--lap", 2,
                        "--meta", self.dir / "meta.json", "--previous", self.path(1))
        self.assertEqual(code, 1, out)
        self.assertIn("Review output must stay in the shared subject ledger", out)
        self.assertFalse(out_path.exists())
        self.assertFalse(self.path(2).exists())

    def test_a_removed_command_and_option_are_refused(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                run("deliverables", "--root", self.dir)
            self.assertEqual(raised.exception.code, 2)
            with self.assertRaises(SystemExit) as raised:
                run("context", "--deliverable", "x", "--root", self.dir)
            self.assertEqual(raised.exception.code, 2)
        code, out = run("context", "--root", self.dir)
        self.assertEqual(code, 0)
        self.assertIn("id", json.loads(out))

    def test_schema_and_validator_agree_on_keys(self):
        schema = json.loads((REPO / "schemas" / "review.schema.json").read_text())
        self.assertEqual(set(schema["required"]), {"verdict", "resolved", "findings"})
        finding = schema["properties"]["findings"]["items"]
        self.assertEqual(set(finding["required"]), set(self.REPLY["findings"][0]))
        resolved = schema["properties"]["resolved"]["items"]
        self.assertEqual(set(resolved["required"]), set(self.REPLY["resolved"][0]))


class TempCommand(TempDir):
    """D25: scratch files live in the project's docs/supporting/temp/, which ignores itself."""

    def test_a_folder_that_git_ignores_in_any_project(self):
        subprocess.run(["git", "-C", self.dir, "init", "-q"], check=True)
        code, out = run("temp", "--label", "writer-snapshot", "--root", self.dir)
        self.assertEqual(code, 0)
        folder = Path(out.strip())
        self.assertTrue(folder.is_dir())
        self.assertEqual(folder.parent, (self.dir / "docs/supporting/temp").resolve())
        self.assertRegex(folder.name, r"^writer-snapshot-\d{8}T\d{6}Z-\d+$")
        (folder / "body.txt").write_text("x")
        status = subprocess.run(["git", "-C", self.dir, "status", "--porcelain", "--untracked-files=all"],
                                capture_output=True, text=True, check=True).stdout
        self.assertEqual(status, "")
        code, again = run("temp", "--label", "writer-snapshot", "--root", self.dir)
        self.assertNotEqual(again.strip(), out.strip())
        snap = Path(again.strip()) / "before.json"
        self.assertEqual(run("snapshot", "--out", snap, "--root", self.dir)[0], 0)
        self.write("docs/deliverables/d0001-fixture/spec.md", "x\n")
        code, out = run("stray", "--since", snap, "--allow", "docs/deliverables/d0001-fixture/spec.md", "--root", self.dir)
        self.assertEqual((code, out.strip()), (0, "ok"))

    def test_temp_adds_missing_gitignore(self):
        subprocess.run(["git", "-C", self.dir, "init", "-q"], check=True)
        (self.dir / "docs/supporting/temp").mkdir(parents=True)
        code, out = run("temp", "--label", "x", "--root", self.dir)
        self.assertEqual(code, 0)
        self.assertTrue((self.dir / "docs/supporting/temp/.gitignore").exists())
        file = Path(out.strip()) / "body.txt"
        file.write_text("x")
        self.assertEqual(subprocess.run(["git", "-C", self.dir, "check-ignore", "-q", file]).returncode, 0)

    def test_temp_in_worktree_is_ignored(self):
        subprocess.run(["git", "-C", self.dir, "init", "-q"], check=True)
        subprocess.run(["git", "-C", self.dir, "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "first"],
                       check=True, capture_output=True)
        tree = self.dir / "wt"
        subprocess.run(["git", "-C", self.dir, "worktree", "add", "-q", tree], check=True, capture_output=True)
        code, out = run("temp", "--label", "x", "--root", tree)
        self.assertEqual(code, 0)
        folder = Path(out.strip())
        self.assertTrue(folder.is_relative_to(tree.resolve()))
        file = folder / "body.txt"
        file.write_text("x")
        self.assertEqual(subprocess.run(["git", "-C", tree, "check-ignore", "-q", file]).returncode, 0)

    def test_a_bad_label_fails(self):
        self.assertEqual(run("temp", "--label", "../x", "--root", self.dir)[0], 1)


class StatusCommand(TempDir):
    """The progress page's snapshot follows a project through its stages."""

    def git(self, *argv):
        subprocess.run(["git", "-C", self.dir, "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", *argv], check=True, capture_output=True)

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def status(self):
        return amc.project_status(self.dir, "testing")

    def test_revision_tracks_head_independently_of_working_tree(self):
        # TMPDIR may sit inside a repository (the project's temp folder, CI's $RUNNER_TEMP)
        with mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.dir.parent)}):
            self.assertIsNone(self.status()["revision"])  # No repository yet.
            self.git("init", "-q", "-b", "main")
            self.assertIsNone(self.status()["revision"])  # Unborn HEAD.
            self.write("README.md", "First commit\n")
            self.commit("first")
            first = subprocess.check_output(["git", "-C", str(self.dir), "rev-parse", "HEAD"], text=True).strip()
            self.assertEqual(self.status()["revision"], first)
            self.write("README.md", "Uncommitted change\n")
            self.assertEqual(self.status()["revision"], first)
            self.commit("second")
            second = subprocess.check_output(["git", "-C", str(self.dir), "rev-parse", "HEAD"], text=True).strip()
            self.assertNotEqual(first, second)
            self.assertEqual(self.status()["revision"], second)
            self.git("checkout", "-q", "--detach", first)
            self.assertEqual(self.status()["revision"], first)

    def test_walks_a_project_through_its_stages(self):
        self.git("init", "-q", "-b", "main")
        s = self.status()
        self.assertEqual((s["stage"], s["next"], s["intake"]["questions"]), ("intake", "amc:intake", 0))

        write_index(self)
        intake = "---\ntype: intake\nsummary: i\n---\n\n## Rough idea\n\nnews\n\n## Q1\n\n## Q2\n"
        self.write("docs/deliverables/d0001-fixture/supporting/intake.md", intake)
        s = self.status()
        self.assertEqual((s["stage"], s["intake"]["questions"]), ("intake", 2))

        self.commit("intake: record")  # no status: a record from before v1.3
        self.write("docs/deliverables/d0001-fixture/spec.md", SPEC)
        self.assertEqual(self.status()["stage"], "spec")
        self.write("docs/deliverables/d0001-fixture/spec.md", SPEC.replace("status: draft", "status: approved"))
        self.write("docs/deliverables/d0001-fixture/risks.md", "---\ntype: risks\nsummary: r\nhigh: 1\nmedium: 0\nlow: 2\n---\n")
        self.write("docs/deliverables/d0001-fixture/supporting/reviews/spec/lap-1.md",
                   "---\ntype: review\nsummary: r\nlap: 1\nverdict: not ready\n---\n")
        self.write("docs/deliverables/d0001-fixture/supporting/reviews/spec/lap-2.md",
                   "---\ntype: review\nsummary: r\nlap: 2\nverdict: ready\n---\n")
        self.commit("spec: approved by user")
        s = self.status()
        self.assertEqual((s["stage"], s["active_phase"]), ("plan", 1))
        self.assertEqual(s["risks"], {"high": 1, "medium": 0, "low": 2})
        self.assertEqual(s["reviews"]["spec"], {"laps": 2, "verdict": "ready"})
        self.assertEqual([p["name"] for p in s["phases"]], ["fetch", "render"])

        self.git("switch", "-q", "-c", "amc/d0001/phase-1")
        self.write("docs/deliverables/d0001-fixture/phase-1/plan.md", "---\ntype: plan\nsummary: p\nphase: 1\nstatus: approved\nui: no\n---\n")
        self.write("docs/deliverables/d0001-fixture/phase-1/risks.md", "---\ntype: risks\nsummary: r\nphase: 1\nhigh: 0\nmedium: 2\nlow: 1\n---\n")
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/fetch-feeds.md", BRIEF.replace("status: draft", "status: merged"))
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-2/parse.md", BRIEF.replace("status: draft", "status: approved"))
        self.write("docs/deliverables/d0001-fixture/supporting/reviews/phase-1/wave-2/parse/lap-1.md",
                   "---\ntype: review\nsummary: r\nphase: 1\nlap: 1\nverdict: ready with edits\n---\n")
        self.commit("briefs phase 1: approved by user")
        self.git("switch", "-q", "main")
        s = self.status()  # phase 1 is read from its branch while main is checked out
        self.assertEqual((s["stage"], s["branch"]), ("build", "main"))
        self.assertEqual(s["next"], "amc:build")
        self.assertEqual(s["phases"][0]["risks"], {"high": 0, "medium": 2, "low": 1})
        waves = s["phases"][0]["waves"]
        self.assertEqual([w["wave"] for w in waves], [1, 2])
        parse = waves[1]["briefs"][0]
        self.assertEqual((parse["title"], parse["status"], parse["laps"], parse["verdict"]),
                         ("Add the feed fetcher", "approved", 1, "ready with edits"))

        self.git("switch", "-q", "amc/d0001/phase-1")
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-2/parse.md", BRIEF.replace("status: draft", "status: merged"))
        self.assertEqual(self.status()["stage"], "merge")  # working tree, uncommitted edit
        self.write("docs/deliverables/d0001-fixture/phase-1/closeout.md", "---\ntype: closeout\nsummary: s\nphase: 1\n---\n")
        self.commit("merge phase 1: closeout")
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "--no-ff", "amc/d0001/phase-1", "-m", "merge phase 1: approved by user")
        s = self.status()
        self.assertTrue(s["phases"][0]["complete"])
        self.assertEqual((s["stage"], s["next"], s["active_phase"]), ("plan", "amc:plan", 2))

    def test_open_intake_keeps_the_stage_until_done_is_committed(self):
        self.git("init", "-q", "-b", "main")
        head = "---\ntype: intake\nsummary: i\nstatus: %s\n---\n\n## Q1\n"
        write_index(self)
        self.write("docs/deliverables/d0001-fixture/supporting/intake.md", head % "open")
        self.commit("intake: open")
        s = self.status()
        self.assertEqual((s["stage"], s["next"], s["intake"]["status"]), ("intake", "amc:intake", "open"))
        self.assertTrue(s["intake"]["committed"])
        self.write("docs/deliverables/d0001-fixture/supporting/intake.md", head % "done")  # not committed yet
        self.assertEqual(self.status()["stage"], "intake")
        self.commit("intake: done")
        s = self.status()
        self.assertEqual((s["stage"], s["intake"]["status"]), ("spec", "done"))

    def test_compact_status_is_the_current_work_only(self):
        """D20: `--compact` keeps the orchestrator's context small."""
        self.git("init", "-q", "-b", "main")
        code, out = run("status", "--root", self.dir, "--compact")
        self.assertEqual(code, 0)
        s = json.loads(out)
        self.assertEqual((s["stage"], s["next"], s["briefs_total"], s["current_wave"]), ("intake", "amc:intake", 0, None))
        self.assertNotIn("phases", s)
        self.assertNotIn("handoff", s)
        self.assertIsNone(s["deliverable"])
        self.assertEqual(s["deliverables"], [])
        write_index(self)
        self.write(f"{D1}/supporting/handoff.md", "---\ntype: log\nsummary: s\n---\n")
        s = json.loads(run("status", "--root", self.dir, "--compact")[1])
        self.assertEqual(s["handoff"], f"{D1}/supporting/handoff.md")
        self.assertEqual(s["deliverable"], {"id": "d0001", "title": "Fixture"})
        self.assertEqual(s["deliverables"], [{"id": "d0001", "title": "Fixture", "complete": False}])

    def test_status_usage_comes_from_the_host(self):
        """No usage_status hook (the fixture host has no amc_host.py): no usage block."""
        self.git("init", "-q", "-b", "main")
        self.assertIsNone(self.status()["usage"])

    def test_awaiting_documents(self):
        self.git("init", "-q", "-b", "main")
        self.write("docs/a.md", "---\ntype: x\n---\n\n\n# A\nbody\n")
        self.write("docs/b/c.md", "# C\n")
        out = self.dir / "s.json"
        code, _ = run("status", "--root", self.dir, "--question", "ok?",
                      "--awaiting", "docs/a.md", "--awaiting", "docs/b/c.md", "--out", out)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out.read_text())["awaiting"], {"question": "ok?", "documents": [
            {"path": "docs/a.md", "markdown": "# A\nbody"},
            {"path": "docs/b/c.md", "markdown": "# C"}]})

    def test_awaiting_errors(self):
        self.git("init", "-q", "-b", "main")
        self.write("docs/a.md", "# A\n")
        self.assertIsNone(self.status()["awaiting"])
        code, out = run("status", "--root", self.dir, "--awaiting", "docs/a.md")
        self.assertEqual(code, 1)
        self.assertIn("FAIL", out)
        target = self.dir / "s.json"
        code, out = run("status", "--root", self.dir, "--question", "q", "--awaiting", "docs/nope.md",
                        "--out", target)
        self.assertEqual(code, 1)
        self.assertIn("docs/nope.md", out)
        self.assertFalse(target.exists())

    def test_proposals(self):
        self.git("init", "-q", "-b", "main")
        self.assertEqual(self.status()["proposals"], [])
        self.write("docs/PROPOSALS.md", "---\ntype: proposals\n---\n\n"
                   "- 2026-11-02 — add x — too big\n"
                   "- 2026-11-03 — add y — costs — and more\n"
                   "- no date here\n"
                   "- 2026-11-04 — only one separator\n"
                   "  continues here\n")
        self.assertEqual(self.status()["proposals"], [
            {"date": "2026-11-02", "idea": "add x", "why": "too big"},
            {"date": "2026-11-03", "idea": "add y", "why": "costs — and more"},
            {"date": None, "idea": "no date here", "why": ""},
            {"date": None, "idea": "2026-11-04 — only one separator continues here", "why": ""}])

    def test_known_issues(self):
        self.git("init", "-q", "-b", "main")
        self.assertEqual(self.status()["known_issues"], [])
        self.write("docs/KNOWN-ISSUES.md", "---\ntype: known-issues\n---\n\n"
                   "- 2026-11-03 — Reddit comment counts dropped — src/reddit.py — listing 403s"
                   " — an OAuth key is available — decision: docs/supporting/decisions/x.md\n"
                   "- 2026-11-04 — stderr only — cli.py — no design element\n"
                   "  for it\n")
        self.assertEqual(self.status()["known_issues"], [
            {"date": "2026-11-03", "issue": "Reddit comment counts dropped", "where": "src/reddit.py",
             "why": "listing 403s", "when": "an OAuth key is available",
             "decision": "docs/supporting/decisions/x.md"},
            {"date": None, "issue": "2026-11-04 — stderr only — cli.py — no design element for it",
             "where": "", "why": "", "when": "", "decision": ""}])

    def test_cli_writes_json(self):
        self.git("init", "-q", "-b", "main")
        code, _ = run("status", "--root", self.dir, "--activity", "x", "--out", self.dir / "s.json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads((self.dir / "s.json").read_text())["activity"], "x")


class LapPastTheLimit(GitRepo):
    """The review-admit rule: lap k is the next lap after the highest committed one, and past
    `review_laps` (five by default) committed lap k-1 holds the user's recorded answer. Plain
    metadata, as the Claude edition's `codex-meta` writes it, is enough."""
    REVIEWS = 'docs/deliverables/d0001-fixture/supporting/reviews/spec/'
    ANSWER = '\n## User decision\n\n**Asked:** accept it, fix it, or one more lap?\n**Answer:** one more lap\n'

    def laps(self, upto, tail='', prompt='Review docs/deliverables/d0001-fixture/spec.md.\n'):
        """Commit laps 1 to `upto`, one blocking finding open throughout; the last gets `prompt` and `tail`."""
        carried = []
        for n in range(1, upto + 1):
            reply = {'verdict': 'not ready', 'resolved': [], 'findings': [
                {'severity': 'BLOCKING', 'file': 'a.py', 'line': 3, 'problem': 'p', 'fix': 'f'}]}
            if n > 1:
                reply = {'verdict': 'not ready', 'findings': [], 'resolved': [
                    {'finding': 1, 'status': 'NOT RESOLVED', 'evidence': 'Still at a.py:3.'}]}
            carried = amc.open_after_lap(reply, n, carried)
            last = n == upto
            self.write(self.REVIEWS + f'lap-{n}.md', amc.render_lap(
                reply, prompt if last else 'Review docs/deliverables/d0001-fixture/spec.md.\n', 'fixture', n, None, carried, ReviewCommand.META) + (tail if last else ''))
        self.git('add', '-A');self.git('commit', '-qm', 'laps')

    def admit(self, lap):
        return run('review-admit', '--root', self.dir, '--subject', 'spec', '--lap', lap)

    def record(self, lap):
        self.write('reply.json', json.dumps({'verdict': 'not ready', 'findings': [], 'resolved': [
            {'finding': 1, 'status': 'NOT RESOLVED', 'evidence': 'Still at a.py:3.'}]}))
        self.write('prompt.md', 'Review docs/deliverables/d0001-fixture/spec.md.\n')
        self.write('meta.json', json.dumps(ReviewCommand.META))
        return run('review', self.dir / 'reply.json', '--prompt', self.dir / 'prompt.md',
                   '--meta', self.dir / 'meta.json', '--out', self.dir / self.REVIEWS / f'lap-{lap}.md',
                   '--summary', f'Spec lap {lap}.', '--lap', lap,
                   '--previous', self.dir / self.REVIEWS / f'lap-{lap - 1}.md')

    def test_lap_past_the_limit_is_refused_without_the_answer_and_admitted_with_it(self):
        self.laps(5)
        code, out = self.admit(6)
        self.assertEqual(code, 1, out);self.assertIn('lap 5 holds no recorded answer', out)
        lap = self.dir / self.REVIEWS / 'lap-5.md'
        lap.write_text(lap.read_text() + self.ANSWER)
        self.assertEqual(self.admit(6)[0], 1)  # written, and not committed yet
        self.git('commit', '-qam', 'the answer')
        code, out = self.admit(6)
        self.assertEqual((code, json.loads(out)), (0, {'subject': 'spec', 'lap': 6, 'limit': 5, 'deliverable': 'd0001'}))

    def test_decision_pasted_into_the_prompt_does_not_admit(self):
        self.laps(5, prompt='Review docs/deliverables/d0001-fixture/spec.md.\n' + self.ANSWER)
        self.assertIn('\n## User decision\n', (self.dir / self.REVIEWS / 'lap-5.md').read_text())
        code, out = self.admit(6)
        self.assertEqual(code, 1, out);self.assertIn('lap 5 holds no recorded answer', out)

    def test_dated_answer_admits_and_lap_6_is_recorded(self):
        self.laps(5, tail='\n## User decision (2026-11-09)\n\nOne more lap, then we stop.\n')
        self.assertEqual(self.admit(6)[0], 0)
        code, out = self.record(6)
        self.assertEqual(code, 0, out)
        self.assertIn('open_blocking=1 open_minor=0 verdict=not ready', out)
        lap = self.dir / self.REVIEWS / 'lap-6.md'
        self.assertIn('1. **L1-1** **BLOCKING** — `a.py:3` — p **Fix:** f', lap.read_text())
        self.assertEqual(list((self.dir / self.REVIEWS).glob('extra-lap-*.json')), [])

    def test_heading_with_nothing_under_it_is_no_answer(self):
        self.laps(5, tail='\n## User decision (2026-11-09)\n\n## Outcome\n\nThe lap limit is reached.\n')
        self.assertEqual(self.admit(6)[0], 1)

    def test_only_the_next_lap_is_admitted(self):
        code, out = self.admit(6)
        self.assertEqual(code, 1, out);self.assertIn('highest committed lap is 0', out)
        self.assertEqual(json.loads(self.admit(1)[1]), {'subject': 'spec', 'lap': 1, 'limit': 5, 'deliverable': 'd0001'})
        self.laps(2)
        self.assertEqual(json.loads(self.admit(3)[1])['lap'], 3)
        for lap in (1, 2, 4):
            code, out = self.admit(lap)
            self.assertEqual(code, 1, out);self.assertIn(f'Lap {lap} is not the next lap of spec', out)

    def test_committed_lap_is_not_overwritten(self):
        self.laps(2)
        lap = self.dir / self.REVIEWS / 'lap-2.md';before = lap.read_bytes()
        code, out = self.record(2)
        self.assertEqual(code, 1, out);self.assertIn('Lap 2 is not the next lap of spec', out)
        self.assertEqual(lap.read_bytes(), before)

    def test_lap_k_is_never_written_over_another_laps_file(self):
        """Pre-review of group 4, finding 2: plain metadata carries no scope, so --out's lap and
        --lap are compared before admission."""
        self.laps(2)
        lap = self.dir / self.REVIEWS / 'lap-2.md';before = lap.read_bytes()
        self.write('reply.json', json.dumps({'verdict': 'not ready', 'findings': [], 'resolved': [
            {'finding': 1, 'status': 'NOT RESOLVED', 'evidence': 'Still at a.py:3.'}]}))
        self.write('prompt.md', 'Review docs/deliverables/d0001-fixture/spec.md.\n')
        self.write('meta.json', json.dumps(ReviewCommand.META))
        code, out = run('review', self.dir / 'reply.json', '--prompt', self.dir / 'prompt.md',
                        '--meta', self.dir / 'meta.json', '--out', lap, '--summary', 'Spec lap 3.',
                        '--lap', 3, '--previous', lap)
        self.assertEqual(code, 1, out);self.assertIn('--out names lap-2.md, not lap-3.md', out)
        self.assertEqual(lap.read_bytes(), before)


class MachineryGone(GitRepo):
    """The release-readiness machinery is gone: admission needs no adoption record, `status`
    keeps only `laps` and `verdict`, `readiness` is not a command, and `issues` takes no triage record."""
    POLICY_FILE = 'docs/supporting/review-policy.md'

    def commit(self, message):
        self.git('add', '-A')
        self.git('commit', '-qm', message)

    def test_a_lap_is_admitted_with_no_review_policy_record(self):
        self.assertFalse((self.dir / self.POLICY_FILE).exists())
        code, out = run('review-admit', '--root', self.dir, '--subject', 'spec', '--lap', 1)
        self.assertEqual((code, json.loads(out)), (0, {'subject': 'spec', 'lap': 1, 'limit': 5, 'deliverable': 'd0001'}))

    def test_status_reports_only_laps_and_verdict_whatever_a_policy_record_says(self):
        self.write(self.POLICY_FILE, '**Asked:** Adopt release-readiness-v1 for this project?\n**Answer:** Approved\n')
        self.write('docs/deliverables/d0001-fixture/supporting/intake.md', '---\ntype: intake\nsummary: i\n---\n\n## Rough idea\n\nnews\n')
        self.write('docs/deliverables/d0001-fixture/spec.md', SPEC.replace('status: draft', 'status: approved'))
        self.write('docs/deliverables/d0001-fixture/supporting/reviews/spec/lap-1.md',
                   '---\ntype: review\nsummary: r\nlap: 1\nverdict: ready with edits\n---\n\n'
                   '## Open findings\n\n1. **L1-1** **MINOR** — `a.py:3` — p **Fix:** f\n')
        self.commit('spec: approved by user')
        status = amc.project_status(self.dir, 'testing')
        self.assertEqual(status['reviews']['spec'], {'laps': 1, 'verdict': 'ready with edits'})
        self.assertEqual(status['stage'], 'plan')

    def test_a_command_named_readiness(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                run('readiness', '--root', self.dir)
        self.assertEqual(raised.exception.code, 2)

    def test_a_triage_shaped_record_is_not_a_decision_record(self):
        self.git('switch', '-q', '-c', 'topic')
        record = 'docs/deliverables/d0001-fixture/supporting/reviews/spec/triage.md'
        self.write(record, '**Asked:** Defer it?\n**Answer:** defer\n\n```amc-review-triage\n{"policy":"release-readiness-v1"}\n```\n')
        self.commit('triage: record')
        self.write('docs/KNOWN-ISSUES.md', '---\ntype: known-issues\nsummary: fixture\n---\n'
                   f'- 2026-11-06 — Contributors placeholder — UI — later — launch — decision: {record}\n')
        self.commit('known issue')
        code, out = run('issues', '--root', self.dir)
        self.assertEqual(code, 1, out)
        self.assertIn('owner answer must be in a project or deliverable decisions directory', out)


class ReviewRecords(GitRepo):
    """Where a lap may be written."""
    REVIEWS = 'docs/deliverables/d0001-fixture/supporting/reviews/spec/'

    def test_wrong_output_filename_cannot_record_an_unaccounted_review(self):
        self.write('reply.json', json.dumps({'verdict': 'ready', 'findings': [], 'resolved': []}))
        self.write('meta.json', json.dumps(ReviewCommand.META))
        self.write('prompt.md', 'fixture')
        for name in ('result.md', 'lap-2.md'):
            path = self.dir / self.REVIEWS / name
            code, out = run('review', self.dir / 'reply.json', '--prompt', self.dir / 'prompt.md',
                            '--meta', self.dir / 'meta.json', '--out', path, '--lap', 1, '--summary', 'fixture')
            self.assertEqual(code, 1, out);self.assertIn('shared subject ledger', out);self.assertFalse(path.exists())


class ApproveCommand(GitRepo):
    def test_approves_all_and_commits_with_staged_extras(self):
        docs = {"docs/deliverables/d0001-fixture/phase-1/plan.md": PLAN,
                "docs/deliverables/d0001-fixture/phase-1/wave-1/a.md": BRIEF + "tail\n",
                "docs/deliverables/d0001-fixture/phase-1/wave-1/b.md": BRIEF.replace("Add the", "Add another")}
        for name, text in docs.items():
            self.write(name, text)
        self.write("docs/supporting/risks.md", "risks\n")
        self.git("add", "docs/supporting/risks.md")
        code, out = run("approve", *docs, "--message", "approve phase 1", "--root", self.dir)
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"^ok [0-9a-f]+ approve phase 1$")
        for name, text in docs.items():
            self.assertEqual((self.dir / name).read_text(),
                             text.replace("status: draft", "status: approved", 1))
        self.assertEqual(self.git("log", "-1", "--format=%s"), "approve phase 1")
        files = self.git("show", "--name-only", "--format=", "HEAD").splitlines()
        self.assertEqual(sorted(files), sorted([*docs, "docs/supporting/risks.md"]))
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_absolute_paths_work(self):
        path = self.write(f"{D1}/plan.md", PLAN)
        code, _ = run("approve", path, "--message", "m", "--root", self.dir)
        self.assertEqual(code, 0)

    def test_failures_change_nothing(self):
        draft = self.write(f"{D1}/draft.md", PLAN)
        approved = self.write(f"{D1}/done.md", PLAN.replace("draft", "approved"))
        review = self.write(f"{D1}/rev.md", "---\ntype: review\nsummary: r\nlap: 1\nverdict: ready\n---\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "docs")
        head = self.git("rev-parse", "HEAD")
        before = {p: p.read_text() for p in (draft, approved, review)}
        for bad, message in ((approved, "already approved"), (self.dir / D1 / "missing.md", "cannot read")):
            code, out = run("approve", draft, bad, "--message", "m", "--root", self.dir)
            self.assertEqual(code, 1)
            self.assertIn(message, out)
            self.assertEqual({p: p.read_text() for p in before}, before)
            self.assertEqual(self.git("rev-parse", "HEAD"), head)


    def test_untyped_paths_are_committed_unchanged_and_need_one_approvable(self):
        plan = self.write(f"{D1}/plan.md", PLAN)
        glossary = self.write(f"{D1}/glossary.md", "---\ntype: glossary\nsummary: g\n---\n\nterm  \n")
        before = glossary.read_text()
        code, out = run("approve", plan, glossary, "--message", "m", "--root", self.dir)
        self.assertEqual(code, 0, out)
        self.assertEqual(glossary.read_text(), before)
        self.assertEqual(sorted(self.git("show", "--name-only", "--format=", "HEAD").splitlines()),
                         [f"{D1}/glossary.md", f"{D1}/plan.md"])
        head = self.git("rev-parse", "HEAD")
        other = self.write(f"{D1}/log.md", "---\ntype: log\nsummary: l\n---\n")
        code, out = run("approve", other, "--message", "m", "--root", self.dir)
        self.assertEqual(code, 1)
        self.assertIn("nothing to approve", out)
        code, out = run("approve", other, self.dir / D1 / "gone.md", "--message", "m", "--root", self.dir)
        self.assertEqual(code, 1)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

    def test_body_and_body_file_become_the_commit_body(self):
        code, out = run("approve", self.write(f"{D1}/a.md", PLAN), "--message", "approve a",
                        "--body", "Q: ok?\nA: yes", "--root", self.dir)
        self.assertEqual(code, 0, out)
        self.assertEqual(self.git("log", "-1", "--format=%s"), "approve a")
        self.assertEqual(self.git("log", "-1", "--format=%b"), "Q: ok?\nA: yes")
        body = self.write("body.txt", "Q2\nA2\n")
        code, out = run("approve", self.write(f"{D1}/b.md", PLAN), "--message", "approve b",
                        "--body-file", body, "--root", self.dir)
        self.assertEqual(code, 0, out)
        self.assertEqual(self.git("log", "-1", "--format=%b"), "Q2\nA2")
        with self.assertRaises(SystemExit):  # mutually exclusive
            with contextlib.redirect_stderr(io.StringIO()):
                run("approve", self.write(f"{D1}/c.md", PLAN), "--message", "m", "--body", "x",
                    "--body-file", body, "--root", self.dir)


class DecisionsAndKnownIssues(GitRepo):
    """D8 and D5: a decision record per answer; a known issue only by the
    user's decision, linked from its line (the checks ported from the Codex edition, run 6)."""

    def decide(self, question, answer="defer", options="Defer — later | Fix — now", label="fixture"):
        self.write("body.txt", f"Question: {question}\nOptions: {options}\nAnswer: {answer}\n")
        code, out = run("decision", "--body-file", self.dir / "body.txt", "--label", label, "--root", self.dir)
        self.assertEqual(code, 0, out)
        record = out.strip()
        self.git("add", record)
        self.git("commit", "-q", "-m", "decision")
        return record

    def issues(self):
        return run("issues", "--root", self.dir)

    def test_a_decision_record_holds_the_answer_word_for_word(self):
        record = self.decide("Defer the Contributors placeholder in the UI?", answer="defer it\nuntil launch")
        self.assertRegex(record, r"^docs/deliverables/d0001-fixture/supporting/decisions/\d{8}T\d{6}Z-fixture\.md$")
        text = (self.dir / record).read_text()
        self.assertIn("**Asked:** Defer the Contributors placeholder in the UI?", text)
        self.assertIn("**Options:** Defer — later | Fix — now", text)
        self.assertIn("**Answer:** defer it\nuntil launch", text)
        self.assertEqual(run("frontmatter", self.dir / record, "--root", self.dir)[0], 0)
        self.write("bad.txt", "just text\n")
        self.assertEqual(run("decision", "--body-file", self.dir / "bad.txt", "--label", "x",
                             "--root", self.dir)[0], 1)

    def test_new_known_issue_requires_committed_matching_decision(self):
        line = "- 2026-11-06 — Contributors placeholder — UI — later — launch"
        self.write("docs/KNOWN-ISSUES.md", f"---\ntype: known-issues\nsummary: fixture\n---\n{line}\n")
        self.assertEqual(self.issues()[0], 1)
        record = self.decide("Defer Contributors placeholder at UI?")
        self.write("docs/KNOWN-ISSUES.md", f"---\ntype: known-issues\nsummary: fixture\n---\n{line} — decision: {record}\n")
        self.assertEqual(self.issues(), (0, "ok\n"))
        self.write("docs/KNOWN-ISSUES.md", f"---\ntype: known-issues\nsummary: fixture\n---\n"
                   f"- 2026-11-06 — Different issue — UI — later — launch — decision: {record}\n")
        self.assertEqual(self.issues()[0], 1)
        (self.dir / record).write_text((self.dir / record).read_text() + "edited\n")  # uncommitted change
        self.write("docs/KNOWN-ISSUES.md", f"---\ntype: known-issues\nsummary: fixture\n---\n{line} — decision: {record}\n")
        code, out = self.issues()
        self.assertEqual(code, 1)
        self.assertIn("committed and unchanged", out)

    def test_known_issue_prose_and_alternate_lists_cannot_bypass_the_check(self):
        template = (REPO / "templates" / "known-issues.md").read_text().replace("<Project>", "Fixture").replace("<project>", "Fixture")
        for extra in ("A limitation accepted without asking.", "* 2026-11-06 — unapproved issue", "1. Unapproved limitation"):
            self.write("docs/KNOWN-ISSUES.md", template + "\n" + extra + "\n")
            self.assertEqual(self.issues()[0], 1, extra)
        self.write("docs/KNOWN-ISSUES.md", template)
        self.assertEqual(self.issues()[0], 0)

    def test_a_short_issue_or_place_must_match_a_whole_word(self):
        record = self.decide("Defer Contributors placeholder in build?")
        self.write("docs/KNOWN-ISSUES.md", f"- 2026-11-06 — Contributors placeholder — UI — later — launch — decision: {record}\n")
        self.assertEqual(self.issues()[0], 1)

    def test_a_line_already_on_main_is_not_checked_again(self):
        self.write("docs/KNOWN-ISSUES.md", "- 2026-11-01 — old — x — y — z\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "older list")
        self.assertEqual(self.issues()[0], 0)
        self.assertEqual(run("issues", "--base", "no-such-ref", "--root", self.dir)[0], 1)


class CommittedBytes(GitRepo):
    """S22: one `committed(src, path)` serves every committed-and-unchanged check."""
    RECORD = 'docs/deliverables/d0001-fixture/supporting/decisions/record.md'

    def setUp(self):
        super().setUp()
        self.write(self.RECORD, 'saved\n')
        self.git('add', '-A');self.git('commit', '-qm', 'record')

    def test_committed_and_unchanged_returns_its_bytes(self):
        self.assertEqual(amc.committed(amc.Source(self.dir), self.RECORD), b'saved\n')

    def test_changed_after_commit_is_not_committed(self):
        self.write(self.RECORD, 'edited\n')
        with self.assertRaises(amc.NotCommitted) as raised:
            amc.committed(amc.Source(self.dir), self.RECORD)
        self.assertIsInstance(raised.exception, amc.CheckError)
        self.assertEqual(str(raised.exception), 'Not committed and unchanged: ' + self.RECORD)

    def test_written_and_not_committed_is_missing_at_head(self):
        path = 'docs/deliverables/d0001-fixture/supporting/decisions/new.md'
        self.write(path, 'new\n')
        with self.assertRaises(amc.CheckError) as raised:
            amc.committed(amc.Source(self.dir), path)
        self.assertNotIsInstance(raised.exception, amc.NotCommitted)
        self.assertEqual(str(raised.exception), 'Missing committed review evidence: ' + path)

    def test_a_ref_returns_its_bytes_and_compares_nothing(self):
        self.write(self.RECORD, 'edited\n')
        self.assertEqual(amc.committed(amc.Source(self.dir, 'HEAD'), self.RECORD), b'saved\n')

    def test_a_path_outside_supporting_data_is_refused(self):
        with self.assertRaises(amc.CheckError) as raised:
            amc.committed(amc.Source(self.dir), 'README.md')
        self.assertNotIsInstance(raised.exception, amc.NotCommitted)
        self.assertEqual(str(raised.exception), 'Review evidence must be project supporting data')


class HostHooks(TempDir):
    """The host interface (vendor split): a host's defaults.json over the common one, and the
    hooks in its scripts/amc_host.py: COMMAND_PREFIX, register, effective_settings and git."""

    def setUp(self):
        super().setUp()
        self.host = self.dir / "host"
        (self.host / "scripts").mkdir(parents=True)
        (self.host / "defaults.json").write_text((FIXTURE / "defaults.json").read_text())
        (self.host / "scripts" / "amc_host.py").write_text('''
import subprocess
COMMAND_PREFIX = "$x:"
CALLS = []
USAGE = []
def usage_status(root):
    USAGE.append(str(root))
    return {"windows": {}}
def effective_settings(root, settings):
    return {**settings, "stops": []}
def git(repo, argv, text=True):
    CALLS.append(argv)
    return subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=text)
def register(sub):
    p = sub.add_parser("hello")
    p.add_argument("--root", default=".")
    return {"hello": lambda args: print("hi") or []}
''')
        subprocess.run(["git", "-C", self.dir, "init", "-q", "-b", "main"], check=True)

    def tearDown(self):
        amc.set_host(FIXTURE)
        super().tearDown()

    def main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = amc.main(["--host", str(self.host)] + [str(a) for a in argv])
        return code, out.getvalue()

    def test_the_hooks_apply(self):
        code, out = self.main("settings", "--root", self.dir)
        self.assertEqual((code, json.loads(out)["stops"]), (0, []))
        code, out = self.main("settings", "--root", self.dir, "--raw")
        self.assertEqual(json.loads(out)["stops"], ["plan", "merge"])
        self.assertEqual(self.main("hello"), (0, "hi\n"))
        code, out = self.main("status", "--root", self.dir, "--compact")
        self.assertEqual(json.loads(out)["next"], "$x:intake")
        self.assertTrue(any(c[:1] == ["status"] or "rev-parse" in c for c in amc.HOST_MODULE.CALLS))

    def test_compact_status_calls_no_usage_hook(self):
        code, out = self.main("status", "--root", self.dir, "--compact")
        self.assertEqual(code, 0)
        self.assertEqual(amc.HOST_MODULE.USAGE, [])
        code, out = self.main("status", "--root", self.dir)
        self.assertEqual((code, json.loads(out)["usage"]), (0, {"windows": {}}))
        self.assertEqual(len(amc.HOST_MODULE.USAGE), 1)

    def test_a_host_without_defaults_fails(self):
        (self.host / "defaults.json").unlink()
        code, out = self.main("settings", "--root", self.dir)
        self.assertEqual(code, 1)
        self.assertIn("no defaults.json", out)


class StageCommand(TempDir):
    def test_prints_the_marker_and_validates(self):
        # a root with no deliverable index, not the repository the suite runs from
        run = lambda *argv: globals()["run"](*argv, "--root", self.dir)
        self.assertEqual(run("stage", "intake"), (0, "stage intake\n"))
        self.assertEqual(run("stage", "spec"), (0, "stage spec\n"))
        self.assertEqual(run("stage", "build", "--phase", "2"), (0, "stage build phase 2\n"))
        write_index(self)
        self.assertEqual(run("stage", "build", "--phase", "2"), (0, "stage build phase 2\n"))
        for argv in (["plan"], ["merge"], ["intake", "--phase", "1"], ["spec", "--phase", "1"],
                     ["plan", "--phase", "0"], ["deploy"], ["briefs", "--phase", "-1"]):
            code, out = run("stage", *argv)
            self.assertEqual(code, 1, argv)
            self.assertIn("FAIL", out)


class MarkCommand(GitRepo):
    def marker(self, phase=1, slug="fetch"):
        return self.dir / ".git" / "amc-runs" / "d0001" / f"phase-{phase}" / f"{slug}.json"

    def test_writes_marker(self):
        code, out = run("mark", 1, "fetch", "lap-2", "--root", self.dir)
        self.assertEqual((code, out.strip()), (0, "ok"))
        data = json.loads(self.marker().read_text())
        self.assertEqual((data["phase"], data["slug"], data["state"]), (1, "fetch", "lap-2"))
        self.assertTrue(data["time"])
        self.assertEqual(data["deliverable"], "d0001")
        for state in ("building", "gate", "fixing", "merged", "lap-12"):
            self.assertEqual(run("mark", 1, "fetch", state, "--root", self.dir)[0], 0)

    def test_bad_state_fails(self):
        for state in ("done", "lap-0", "lap-", "building2"):
            code, out = run("mark", 1, "fetch", state, "--root", self.dir)
            self.assertEqual(code, 1, state)
            self.assertFalse(self.marker().exists())

    def test_marker_from_a_worktree_lands_in_the_main_repo(self):
        tree = self.dir / ".git" / "amc-worktrees" / "w"
        self.git("worktree", "add", "-q", "-b", "amc/w", str(tree))
        code, _ = run("mark", 1, "fetch", "building", "--root", tree)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(self.marker().read_text())["state"], "building")

    def test_status_shows_run_state(self):
        self.git("switch", "-q", "-c", "amc/d0001/phase-1")
        self.write("docs/deliverables/d0001-fixture/spec.md", SPEC.replace("draft", "approved"))
        self.write("docs/deliverables/d0001-fixture/supporting/intake.md", "---\ntype: intake\nsummary: i\n---\n")
        self.write("docs/deliverables/d0001-fixture/phase-1/plan.md", PLAN.replace("draft", "approved"))
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/fetch.md", BRIEF.replace("draft", "approved"))
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/other.md", BRIEF.replace("draft", "approved"))
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "docs")
        run("mark", 1, "fetch", "gate", "--root", self.dir)
        briefs = {b["slug"]: b for b in
                  amc.project_status(self.dir)["phases"][0]["waves"][0]["briefs"]}
        self.assertEqual((briefs["fetch"]["run"], briefs["other"]["run"]), ("gate", None))


class LockCommand(GitRepo):
    def test_take_show_release(self):
        root = ("--root", self.dir)
        self.assertEqual(run("lock", "show", *root), (0, "free\n"))
        self.assertEqual(run("lock", "take", "--what", "phase 1 build", *root), (0, "ok\n"))
        code, out = run("lock", "take", "--what", "second", *root)
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith("held "))
        self.assertIn("phase 1 build", out)
        code, out = run("lock", "show", *root)
        self.assertEqual(json.loads(out)["what"], "phase 1 build")
        self.assertEqual(json.loads(out)["deliverable"], "d0001")
        self.assertEqual(run("lock", "release", *root), (0, "ok\n"))
        self.assertEqual(run("lock", "show", *root), (0, "free\n"))
        self.assertEqual(run("lock", "release", *root), (0, "ok\n"))


def failing_fdopen(fd, *args, **kwargs):
    """os.fdopen's stand-in: the write of a new file fails (its descriptor closed, as on a real failure)."""
    os.close(fd)
    raise OSError("fixture: the write failed")


class RunLockTake(GitRepo):
    """The one take of the run lock: a failed write and a held lock, through a start and `lock take`."""

    def lock(self):
        return self.dir / ".git" / "amc-run.lock"

    def test_a_start_whose_write_fails_raises_it_and_leaves_no_lock(self):
        with mock.patch.object(amc.os, "fdopen", failing_fdopen):
            with self.assertRaisesRegex(OSError, "the write failed"):
                amc.start_deliverable(self.dir, "Second", "second", "idea")
        self.assertFalse(self.lock().exists())

    def test_lock_take_whose_write_fails_raises_it_and_leaves_the_file(self):
        with mock.patch.object(amc.os, "fdopen", failing_fdopen):
            with self.assertRaisesRegex(OSError, "the write failed"):
                run("lock", "take", "--what", "phase 1 build", "--root", self.dir)
        self.assertTrue(self.lock().exists())

    def test_a_start_with_the_lock_held_refuses_and_keeps_it(self):
        self.lock().write_text("{}")
        with self.assertRaisesRegex(amc.amc_context.ContextError,
                                    "^Project run lock is held; resume or recover its owner first$"):
            amc.start_deliverable(self.dir, "Second", "second", "idea")
        self.assertEqual(self.lock().read_text(), "{}")


class LabelGuard(GitRepo):
    """One `--label` pattern for `temp` and `decision`; a label with a path in it writes nothing."""

    def test_the_label_pattern(self):
        self.assertEqual(amc.LABEL.pattern, r"[A-Za-z0-9][A-Za-z0-9._-]*")

    def test_a_label_with_a_path_writes_no_record(self):
        self.write("body.txt", "Question: q\nOptions: a | b\nAnswer: a\n")
        for argv in (("temp", "--label", "../x"),
                     ("decision", "--body-file", self.dir / "body.txt", "--label", "../x")):
            with self.subTest(argv=argv[0]):
                code, out = run(*argv, "--root", self.dir)
                self.assertEqual(code, 1, out)
                self.assertIn("--label must be letters", out)
                self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all"), "?? body.txt")


class LapLedger(GitRepo):
    """The one lap lister: one index read per call, and only `lap-<N>.md` (N from 1, no leading 0) is a lap."""
    REVIEWS = f"{D1}/supporting/reviews"

    def commit_laps(self, names):
        for name in names:
            number = name[len("lap-"):-len(".md")]
            self.write(f"{self.REVIEWS}/spec/{name}",
                       f"---\ntype: review\nsummary: Lap {number}.\nverdict: not ready\nlap: {number}\n---\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "laps")
        return amc.Source(self.dir, "HEAD")

    def test_each_lister_reads_the_index_once(self):
        src = self.commit_laps(["lap-1.md", "lap-2.md", "lap-3.md"])
        for name, call in (("_reviews", lambda: amc._reviews(src, self.REVIEWS)),
                           ("_subject_laps", lambda: amc._subject_laps(src, "spec"))):
            with self.subTest(name), mock.patch.object(amc.amc_context, "index",
                                                       wraps=amc.amc_context.index) as index:
                result = call()
                self.assertEqual(index.call_count, 1)
        self.assertEqual(amc._reviews(src, self.REVIEWS), {"spec": {"laps": 3, "verdict": "not ready"}})
        self.assertEqual(result, [(n, f"{self.REVIEWS}/spec/lap-{n}.md") for n in (1, 2, 3)])

    def test_lap_zero_and_a_leading_zero_are_not_counted(self):
        src = self.commit_laps(["lap-1.md", "lap-2.md", "lap-0.md", "lap-01.md"])
        self.assertEqual(amc._reviews(src, self.REVIEWS)["spec"]["laps"], 2)


class LapReader(unittest.TestCase):
    def test_a_heading_at_the_start_of_the_file(self):
        text = "## Open findings\n1. **L1-1** **BLOCKING** — x\n## User decision\n\nAccept it.\n"
        self.assertFalse(amc._owner_answer(text))
        self.assertEqual(amc._open_findings_text(text, "lap-1.md"), [("L1-1", "BLOCKING", "x")])

    def test_an_answer_counts_only_after_a_newline(self):
        self.assertFalse(amc._owner_answer("x\n## Open findings\n\r## User decision\nbody\n"))
        self.assertTrue(amc._owner_answer("x\n## Open findings\n## User decision\nbody\n"))


class Settings(TempDir):
    def fails(self, override):
        self.write("amc.json", json.dumps(override))
        code, out = run("settings", "--root", self.dir)
        self.assertEqual(code, 1, override)
        self.assertIn("FAIL", out)
        return out

    def passes(self, override):
        self.write("amc.json", json.dumps(override))
        code, out = run("settings", "--root", self.dir)
        self.assertEqual(code, 0, override)
        return json.loads(out)

    def test_defaults_validate_and_print(self):
        code, out = run("settings", "--root", self.dir)
        data = json.loads(out)
        self.assertEqual((code, data["review_laps"], data["roles"]["writer"]["model"]), (0, 5, "sonnet"))

    def test_nested_override_keeps_siblings(self):
        data = self.passes({"roles": {"writer": {"model": "opus"}}})
        self.assertEqual(data["roles"]["writer"], {"model": "opus", "effort": "medium"})
        data = self.passes({"usage": {"codex_weekly_max": 80}})
        self.assertEqual(data["usage"]["codex_weekly_max"], 80)
        self.assertEqual(data["usage"]["claude_weekly_max"], 95)

    def test_review_fallback_is_an_unknown_setting(self):
        self.assertNotIn("review_fallback", self.passes({}))
        self.fails({"review_fallback": "never"})

    def test_claude_reviewer_always_passes(self):
        self.assertEqual(self.passes({"claude_reviewer": "always"})["claude_reviewer"], "always")
        self.assertNotIn("claude_reviewer", self.passes({}))

    def test_claude_reviewer_other_values_fail(self):
        for value in ("sometimes", "Always", None, True):
            self.assertIn("amc.json: `claude_reviewer` must be one of ['fallback', 'always']",
                          self.fails({"claude_reviewer": value}))

    def test_reviewer_role_passes(self):
        data = self.passes({"roles": {"reviewer": {"model": "opus", "effort": "xhigh"}}})
        self.assertEqual(data["roles"]["reviewer"], {"model": "opus", "effort": "xhigh"})
        self.assertIn("amc.json: `roles.reviewer.model` must be one of ['sonnet', 'opus', 'haiku', 'fable']",
                      self.fails({"roles": {"reviewer": {"model": "gpt", "effort": "xhigh"}}}))
        self.assertIn("amc.json: `roles.reviewer` must have exactly `model` and `effort`",
                      self.fails({"roles": {"reviewer": {"model": "opus", "effort": "xhigh", "extra": 1}}}))

    def test_bad_settings_fail(self):
        for override in [{"clear_context": "phase"}, {"caps": {"hurdles": 100}},
                         {"stops": ["deploy"]}, {"stops": ["plan", "plan"]},
                         {"risk_check": "always"}, {"design": "on"},
                         {"models": ["haiku"]},
                         {"roles": {"writer": {"model": "opus", "extra": 1}}},
                         {"roles": {"stage": {"model": "opus", "effort": "high"}}},
                         {"review_laps": 0}, {"review_laps": True},
                         {"usage": {"claude_five_hour_max": 101}}, {"progress_url": 5}]:
            self.fails(override)

    def test_empty_stops_and_null_url_pass(self):
        data = self.passes({"stops": [], "progress_url": None})
        self.assertEqual((data["stops"], data["progress_url"]), ([], None))

    def test_invalid_file_fails_every_command(self):
        self.write("amc.json", json.dumps({"clear_context": "phase"}))
        code, out = run("caps", self.dir / "docs", "--root", self.dir)
        self.assertEqual(code, 1)
        self.assertIn("FAIL", out)


class StrayCommand(TempDir):
    """A writer changes only the files its task names; drafts dirty before it are not its own."""

    def git(self, *argv):
        subprocess.run(["git", "-C", self.dir, "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", *argv], check=True, capture_output=True)

    def setUp(self):
        super().setUp()
        self.git("init", "-q", "-b", "main")
        self.write("README.md", "x\n")
        self.write("docs/plan.md", "plan\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "base")
        snaps = tempfile.TemporaryDirectory()
        self.addCleanup(snaps.cleanup)
        self.snap = Path(snaps.name) / "snap.json"

    def snapshot(self):
        code, out = run("snapshot", "--out", self.snap, "--root", self.dir)
        self.assertEqual((code, out.strip()), (0, "ok"))

    def stray(self, *allow):
        return run("stray", "--since", self.snap, "--root", self.dir, "--allow", *allow)

    def test_only_allowed_changes_pass(self):
        self.snapshot()
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/a.md", "brief\n")
        self.write("docs/PROPOSALS.md", "idea\n")
        code, out = self.stray("docs/deliverables/d0001-fixture/phase-1/wave-1/a.md", "docs/PROPOSALS.md")
        self.assertEqual((code, out.strip()), (0, "ok"))

    def test_a_change_outside_the_task_fails(self):
        self.snapshot()
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/a.md", "brief\n")
        self.write("docs/plan.md", "edited\n")
        self.write("src/x.py", "code\n")
        code, out = self.stray("docs/deliverables/d0001-fixture/phase-1/wave-1/a.md")
        self.assertEqual(code, 1)
        self.assertEqual(out.splitlines(), ["FAIL outside the task's files: docs/plan.md",
                                            "FAIL outside the task's files: src/x.py"])

    def test_sibling_drafts_dirty_before_are_not_stray(self):
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/b.md", "sibling draft\n")
        self.write("docs/plan.md", "edited before\n")
        self.snapshot()
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/a.md", "send-back\n")
        code, out = self.stray("docs/deliverables/d0001-fixture/phase-1/wave-1/a.md")
        self.assertEqual((code, out.strip()), (0, "ok"))

    def test_a_file_dirty_before_and_changed_after_is_stray(self):
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/b.md", "sibling draft\n")
        self.snapshot()
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/b.md", "overwritten\n")
        code, out = self.stray("docs/deliverables/d0001-fixture/phase-1/wave-1/a.md")
        self.assertEqual((code, out.strip()), (1, "FAIL outside the task's files: docs/deliverables/d0001-fixture/phase-1/wave-1/b.md"))

    def test_reverting_or_deleting_counts_as_a_change(self):
        self.write("docs/deliverables/d0001-fixture/phase-1/wave-1/b.md", "sibling draft\n")
        self.snapshot()
        (self.dir / "docs/deliverables/d0001-fixture/phase-1/wave-1/b.md").unlink()
        (self.dir / "README.md").unlink()
        code, out = self.stray()
        self.assertEqual(code, 1)
        self.assertEqual(out.splitlines(), ["FAIL outside the task's files: README.md",
                                            "FAIL outside the task's files: docs/deliverables/d0001-fixture/phase-1/wave-1/b.md"])

    def test_a_directory_entry_covers_its_files(self):
        self.snapshot()
        self.write("docs/deliverables/d0001-fixture/design/a.html", "x\n")
        code, out = self.stray("docs/deliverables/d0001-fixture/design/")
        self.assertEqual((code, out.strip()), (0, "ok"))

    def test_a_bad_snapshot_fails(self):
        self.snap.write_text("not json")
        code, out = self.stray()
        self.assertEqual(code, 1)
        self.assertIn("not a snapshot", out)


if __name__ == "__main__":
    unittest.main()
