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


if __name__ == "__main__":
    unittest.main()
