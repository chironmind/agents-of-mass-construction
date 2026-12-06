"""The common layer (vendor split step 1): the shared procedures say what to do, never how one
host does it.

common/reference holds no step that belongs to one host (Claude Code's or Codex's): those go
in the edition's host file, named as `<host>` → "<action>". Every section reference between
common files resolves inside common/; a `<host>` reference is checked by each edition's own
suite, against its host file. `$ARGUMENTS` is substituted in an entry point only.
"""

import re
import unittest
from pathlib import Path

COMMON = Path(__file__).resolve().parent.parent

# Steps that belong in a host file, never in a shared procedure: Claude Code's, then Codex's.
HOST_ONLY = [
    "AskUserQuestion", "ArtifactData", "Artifact tool", "SendMessage", "ToolSearch",
    "Agent call", "Agent tool", "codex exec", "CLAUDE_PLUGIN_ROOT", "amc:amc-", "/clear",
    "claude --version", "CLAUDE.md", ".claude/",
    "amc_ask_user", "app-server", "$amc:", "host-codex", "amc_evidence", "amc_git", "claude -p",
    "/amc:", "progress_url", "claude.ai",
]
MODEL_ALIASES = re.compile(r"\b(sonnet|opus)\b", re.IGNORECASE)
REFERENCE = re.compile(r"`([^`\s]+\.md)`\s*→\s*\"([^\"]+)\"")


def shared_files():
    return sorted((COMMON / "reference").rglob("*.md"))


def headings(path):
    return {re.sub(r"\s*\(RULE[^)]*\)\s*$", "", line.lstrip("#").strip())
            for line in path.read_text().splitlines() if re.match(r"#{1,6} ", line)}


def resolve(name):
    name = name.replace("<common-root>/", "")
    for candidate in (COMMON / name, COMMON / "reference" / name):
        if candidate.exists():
            return candidate
    return None


class SharedFiles(unittest.TestCase):
    def test_no_host_only_step(self):
        self.assertTrue(shared_files())
        for path in shared_files():
            text = path.read_text()
            for token in HOST_ONLY:
                self.assertNotIn(token, text, f"{path.relative_to(COMMON)} names {token!r}")
            self.assertIsNone(MODEL_ALIASES.search(text),
                              f"{path.relative_to(COMMON)} names a model alias")

    def test_no_arguments_placeholder(self):
        for path in shared_files():
            self.assertNotIn("$ARGUMENTS", path.read_text(), path)


class TemplatesFollowReviewRules(unittest.TestCase):
    def read(self, name):
        return (COMMON / "templates" / f"{name}.md").read_text()

    def test_review_templates(self):
        for name in ("review-document", "review-briefs", "review-change"):
            text = self.read(name)
            for gone in ("release-readiness-v1", "Project policy", "triage", "Under legacy", "continued reviewer session"):
                self.assertNotIn(gone, text, f"{name}: {gone}")
            self.assertIn("A finding is BLOCKING when it stops the deliverable or its next stage", text, name)

    def test_closeout_fields(self):
        text = self.read("closeout")
        for field in ("- **Built:**", "- **Why:**", "- **Findings that changed something:**",
                      "- **Findings the user chose to leave unfixed:**"):
            self.assertIn(field, text)
        for gone in ("Policy-deferred", "Risks explicitly accepted"):
            self.assertNotIn(gone, text)

    def test_known_issues(self):
        text = self.read("known-issues")
        self.assertIn("decision: <the decision record's path>", text)
        self.assertIn("<deliverable-root>/supporting/issue-candidates.md", text)
        for gone in ("deferral", "polic", "RULE-"):
            self.assertNotIn(gone, text)


class IntakeResemblesQuestion(unittest.TestCase):
    def test_intake_asks_which_repo_to_resemble_and_reads_only_that(self):
        text = re.sub(r"\s+", " ", (COMMON / "reference" / "stages" / "intake.md").read_text())
        interview = text[text.index("## The interview"):text.index("## Design")]
        rule = interview[
            interview.index("Always ask how each phase merges into main: a local `git merge` or a GitHub PR."):
            interview.index("Right after each answer")
        ]
        for part in (
            "whether the project should resemble an existing repo",
            "by path, or none",
            "only a repo named in the answer is read",
            "no repo, file, memory or transcript of another project is read otherwise",
            '`stage-common.md` → "Run boundary"',
            "`## Q<n>`",
            "`Resembles:`",
        ):
            self.assertIn(part, rule)

    def test_spec_template_records_the_resembles_decision(self):
        text = re.sub(r"\s+", " ", (COMMON / "templates" / "spec.md").read_text())
        decisions = text[text.index("## Decisions"):]
        first = "- <decision> (intake Q<n>)"
        second = "- Resembles: <the repo by path, or none> (intake Q<n>)"
        self.assertIn(first, decisions)
        self.assertIn(second, decisions)
        self.assertLess(decisions.index(first), decisions.index(second))
        self.assertIn("## Checks", text)


class References(unittest.TestCase):
    def test_common_references_resolve_in_common(self):
        seen = 0
        for folder in ["reference", "templates"]:
            for path in sorted((COMMON / folder).rglob("*.md")):
                text = re.sub(r"\s+", " ", path.read_text())
                for name, section in REFERENCE.findall(text):
                    if name.startswith("<plugin-root>/"):
                        continue  # a host's own file, checked by that edition's suite
                    target = resolve(name)
                    where = f"{path.relative_to(COMMON)}: `{name}` → \"{section}\""
                    self.assertIsNotNone(target, f"{where}: no such file")
                    self.assertIn(section, headings(target), f"{where}: no such heading")
                    seen += 1
        self.assertGreater(seen, 30)


class RunBoundary(unittest.TestCase):
    def text(self, name):
        return re.sub(r"\s+", " ", (COMMON / name).read_text())

    def section(self, text, heading):
        start = text.index(heading)
        nxt = text.find(" ## ", start + len(heading))
        return text[start:nxt if nxt != -1 else len(text)]

    def test_section_and_order(self):
        lines = (COMMON / "reference/stage-common.md").read_text().splitlines()
        heads = [line for line in lines if line.startswith("## ")]
        self.assertIn("## Run boundary", heads)
        order = [heads.index(h) for h in ("## Hand-in", "## Run boundary", "## Usage gate")]
        self.assertEqual(order, sorted(order))

    def test_section_text(self):
        sec = self.section(self.text("reference/stage-common.md"), "## Run boundary")
        for want in ("/tmp", "TMPDIR", "<check> temp", "--root <worktree>", "Resembles:",
                     "a tool build the plan names for a proving test", "maintainer note", '"Send-back"'):
            self.assertIn(want, sec)

    def test_reads_list(self):
        sec = self.section(self.text("reference/stage-common.md"), "## Run boundary")
        for want in ("user's own instruction files", "reviewer's session files", "session transcripts",
                     "leak check", "private list", "host's user settings", '"Usage"'):
            self.assertIn(want, sec)

    def test_build_and_merge(self):
        ref = '`stage-common.md` → "Run boundary"'
        build = self.text("reference/stages/build.md")
        merge = self.text("reference/stages/merge.md")
        self.assertIn(ref, build)
        self.assertIn("temp --root <worktree-root>/phase-<N>-<S> --label brief-test", build)
        self.assertIn(ref, merge)
        self.assertIn('T="$(<check> temp --label merge-checks)"', merge)
        self.assertIn("TMPDIR", build)
        self.assertIn("TMPDIR", merge)

    def test_hand_in_and_gate(self):
        text = self.text("reference/stage-common.md")
        self.assertIn('"Run boundary"', self.section(text, "## Hand-in"))
        gate = self.section(text, "## Pre-review gate")
        start = gate.index("- Change,")
        end = gate.find(" - ", start + 3)
        bullet = gate[start:end]
        self.assertIn("TMPDIR", bullet)
        self.assertIn('"Run boundary"', bullet)


class IssueRoute(unittest.TestCase):
    def merge_text(self):
        return re.sub(r"\s+", " ", (COMMON / "reference" / "stages" / "merge.md").read_text())

    def route(self):
        t = self.merge_text()
        return t[t.index("## Issue route"):t.index("## Checks on the phase branch")]

    def test_section_sits_between_closeout_and_checks(self):
        t = self.merge_text()
        order = ["## Closeout", "## Issue route", "## Checks on the phase branch", "## Approval"]
        places = [t.index(h) for h in order]
        self.assertEqual(places, sorted(places))

    def test_route_offers_the_notes_once_and_files_in_amc_repo(self):
        r = self.route()
        for part in (
            "`merge` in `stops`", "the notes stay in the maintainer notes",
            "git diff main...<branch-root>/phase-<N> -- docs/supporting/amc-notes.md",
            "skip", "ask once", "numbered", "file none, all, or some", "typed numbers",
            '`<host>` → "Ask"', '`stage-common.md` → "Commits"', "common/CHARTER.md",
            "# AMC charter", "backlog entry", "roles.writer", "Backlog", "AGENTS.md",
            "answer as its words", "leave the notes", 'before "Approval"',
        ):
            self.assertIn(part, r)
        self.assertNotIn("`AGENTS.md`", r)

    def test_route_drafts_and_files_issues_elsewhere(self):
        r = self.route()
        for part in (
            "supporting/issues/phase-<N>.md", "names, paths, files or people", "a rerun",
            "not asked again and not redrafted", "that note stays",
        ):
            self.assertIn(part, r)
        seq = [
            "supporting/issues/phase-<N>.md", 'After "Merge"',
            "gh issue create -R chironmind/agents-of-mass-construction -t <title> -F <body file> -l bug",
            "URL", "leave the notes", "one commit on main", "checks", "on main again",
            "ask the user", "a blocker", "that note stays",
        ]
        pos = -1
        for part in seq:
            pos = r.index(part, pos + 1)

    def test_checks_rerun_and_approval_carries_drafts(self):
        t = self.merge_text()
        checks = t[t.index("## Checks on the phase branch"):t.index("## Approval")]
        approval = t[t.index("## Approval"):t.index("## Merge")]
        self.assertIn("phase-branch commit", checks)
        self.assertIn('reruns them all before "Approval"', checks)
        self.assertIn("word for word", approval)

    def test_merge_section_points_to_the_route_steps_after_merge(self):
        t = self.merge_text()
        merge = t[t.index("## Merge"):]
        self.assertIn("drafted issues", merge)
        self.assertLess(
            merge.index('the "Issue route" steps after "Merge"'),
            merge.index('Go to "Finishing"'),
        )


if __name__ == "__main__":
    unittest.main()
