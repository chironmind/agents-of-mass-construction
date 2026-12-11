"""The host layer (v1.4 step 1): shared procedures name host actions, the host file says how.

The shared files hold no Claude-Code-only step; every cross-file section reference resolves;
every entry point names its host file, and the commands that take an argument keep
`$ARGUMENTS` in the entry point, the only place it is substituted.
"""

import re
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
COMMON = REPO.parent / "common"
HOST = REPO / "reference" / "host-codex.md"
sys.path.insert(0,str(REPO/'scripts'))
from amc_package import inputs

# Steps that belong in the host file, never in a shared procedure.
HOST_ONLY = [
    "AskUserQuestion", "ArtifactData", "Artifact tool", "SendMessage", "ToolSearch",
    "Agent call", "Agent tool", "codex exec", "CLAUDE_PLUGIN_ROOT", "amc:amc-", "/clear",
    "claude --version", "CLAUDE.md", ".claude/",
]
MODEL_ALIASES = re.compile(r"\b(sonnet|opus)\b", re.IGNORECASE)
REFERENCE = re.compile(r"`([^`\s]+\.md|<host>)`\s*→\s*\"([^\"]+)\"")


def shared_files():
    return sorted(p for p in (REPO / "reference").rglob("*.md") if not p.name.startswith("host-"))


def headings(path):
    return {re.sub(r"\s*\(RULE[^)]*\)\s*$", "", line.lstrip("#").strip())
            for line in path.read_text().splitlines() if re.match(r"#{1,6} ", line)}


def resolve(name):
    if name == "<host>":
        return HOST
    for prefix, root in (("<common-root>/", COMMON), ("<plugin-root>/", REPO), ("${CLAUDE_PLUGIN_ROOT}/", REPO)):
        if name.startswith(prefix):
            target = root / name.removeprefix(prefix)
            return target if target.exists() else None
    for candidate in (REPO / name, REPO / "reference" / name, COMMON / name, COMMON / "reference" / name):
        if candidate.exists():
            return candidate
    return None


class References(unittest.TestCase):
    def test_shared_named_actions_and_host_rules_are_defined(self):
        for path in (COMMON/'reference').rglob('*.md'):
            for name, section in REFERENCE.findall(re.sub(r'\s+',' ',path.read_text())):
                if name=='<host>' and not section.startswith('<'):
                    self.assertIn(section,headings(HOST),(path,section))

        charter = (COMMON / "CHARTER.md").read_text()
        defined = set(re.findall(r"^- \*\*(RULE-\d+)\b", charter, re.MULTILINE))
        addendum = (REPO / "CHARTER.md").read_text()
        cited = set(re.findall(r"\bRULE-\d+\b", addendum))
        self.assertTrue(cited, "Codex addendum has no rule keys")
        self.assertEqual(cited - defined, set(), "Undefined common rule in Codex addendum")

    def test_runtime_root_paths_resolve_in_both_package_layouts(self):
        paths={name for name,_ in inputs()}
        for folder in ('skills','agents','reference','templates','scripts'):
            for path in (REPO/folder).rglob('*'):
                if path.suffix not in ('.md','.py'):continue
                text=path.read_text()
                self.assertNotIn('<plugin-root>/scripts/amc_check.py',text,path)
                for root,name in re.findall(r'<(plugin|common)-root>/([\w./-]+)',text):
                    if name in ('common','../common'):continue # two explicitly documented layouts
                    # Directory and file tokens are tested against the runtime allowlist.
                    target=REPO if root=='plugin' else COMMON
                    self.assertTrue((target/name).exists(),(path,name))
                    label=('common/' if root=='common' else '')+name
                    self.assertTrue(label in paths or any(p.startswith(label.rstrip('/')+'/') for p in paths),(path,label))

    def test_every_section_reference_resolves(self):
        seen = 0
        for folder in ["reference", "skills", "agents", "templates"]:
            for path in sorted((REPO / folder).rglob("*.md")):
                text = re.sub(r"\s+", " ", path.read_text())
                for name, section in REFERENCE.findall(text):
                    if section.startswith("<"):
                        continue  # the placeholder in a definition, `<host>` → "<action>"
                    target = resolve(name)
                    where = f"{path.relative_to(REPO)}: `{name}` → \"{section}\""
                    self.assertIsNotNone(target, f"{where}: no such file")
                    self.assertIn(section, headings(target), f"{where}: no such heading")
                    seen += 1
        self.assertGreater(seen, 0)

    def test_resolution_catches_a_missing_heading(self):
        self.assertEqual(resolve("<common-root>/CHARTER.md"), COMMON / "CHARTER.md")
        self.assertEqual(resolve("<plugin-root>/CHARTER.md"), REPO / "CHARTER.md")
        self.assertNotIn("No such action", headings(HOST))
        self.assertIsNone(resolve("stages/no-such-stage.md"))


class CodexProjectRoots(unittest.TestCase):
    def test_marketplace_install_instructions(self):
        row = next(line for line in (REPO / 'reference/offerings.md').read_text().splitlines()
                   if line.startswith('| Native skills/'))
        limit = row.strip('|').split('|')[2]
        for fact in ('local build', '.agents/plugins/marketplace.json', 'codex-package'):
            self.assertIn(fact, limit)
        with self.subTest(source='offerings'):
            self.assertNotIn('owner publishes', limit.casefold())
        with self.subTest(source='README'):
            self.assertNotIn('owner publishes', (REPO / 'README.md').read_text().casefold())

    status_command = 'python3 <common-root>/scripts/amc_check.py --host <plugin-root> status --compact'
    absolute_location = re.compile(r"(?<![^\s`'\"(=])(?:~/|/)[^\s`'\"]*")

    def assert_symbolic_roots(self, text):
        self.assertIn('`' + self.status_command + '`', text)
        self.assertIsNone(self.absolute_location.search(text), 'Literal absolute/cache location in template')

    def test_project_files_and_template_resolve_current_skill_and_child_common_first(self):
        section = HOST.read_text().split('## Project files\n', 1)[1].split('\n## ', 1)[0]
        template = (REPO / 'templates/project-agents.md').read_text()
        host_intro, host_body = section.split('Resolve roots ', 1)
        host_lookup = host_body.split('\n\nWrite the marked AMC section', 1)[0]
        template_lookup = template.split('Resolve roots ', 1)[1].split('\n\n`python3 ', 1)[0]
        self.assertEqual(host_lookup.split(), template_lookup.split())
        observation = ('In a Codex CLI 0.175.0 test, after a marketplace upgrade and plugin list, '
                       'the new version was active and the old version directory was gone.')
        self.assertIn(observation, ' '.join(host_intro.split()))
        for marker in ('Codex CLI 0.175.0', 'old version directory was gone'):
            self.assertNotIn(marker, ' '.join(template.split()))
        self.assertIn('from the active skill again after an update or in a fresh session',
                      ' '.join(template_lookup.split()))
        for name, text in (('Project files', section), ('project template', template)):
            with self.subTest(document=name):
                text = ' '.join(text.split())
                for phrase in ('currently installed AMC skill', 'skills/<stage>/SKILL.md',
                               'common/` child first', 'sibling', 'literal', '<plugin-root>', '<common-root>',
                               'absolute', 'source checkout', 'incomplete package',
                               'replace root tokens only in command lines',
                               'Preserve this lookup paragraph literally'):
                    self.assertIn(phrase, text)
                self.assertIn('even if', text)
                self.assertIn('before running', text)
        self.assert_symbolic_roots(template)
        self.assertIn('## Project files', HOST.read_text())

    def test_root_assertions_detect_literal_locations_and_missing_status_tokens(self):
        template = re.sub(r'\s+', ' ', (REPO / 'templates/project-agents.md').read_text())
        for location in ('/root/amc', '/Users/user/amc', '~/.codex/plugins/cache/amc/1', '/opt/amc'):
            with self.subTest(location=location):
                with self.assertRaises(AssertionError):
                    self.assert_symbolic_roots(template + ' `' + location + '`')
        for token in ('<common-root>', '<plugin-root>'):
            with self.subTest(missing=token):
                command = self.status_command.replace(token, 'previous-install')
                mutated = template.replace(self.status_command, command)
                with self.assertRaises(AssertionError):
                    self.assert_symbolic_roots(mutated)
        for relative in ('<common-root>/scripts/amc_check.py', 'skills/<stage>/SKILL.md',
                         '../common', 'reference/host-codex.md', 'wave-*/*.md', 'https://example.org/plugins'):
            with self.subTest(relative=relative):
                self.assertIsNone(self.absolute_location.search(relative))

    def test_checkout_substitution_preserves_lookup_prose(self):
        template = (REPO / 'templates/project-agents.md').read_text()
        lookup = template.split('Resolve roots ', 1)[1].split('`python3 ', 1)[0]
        generated = template.replace(self.status_command,
                                     'python3 /opt/amc/common/scripts/amc_check.py '
                                     '--host /opt/amc/codex status --compact')
        self.assertIn(lookup, generated)
        self.assertIn('`<plugin-root>` and `<common-root>` tokens', generated)
        self.assertIn('--host /opt/amc/codex status --compact', generated)


class EntryPoints(unittest.TestCase):
    def test_relocatable_explicit_entry_points(self):
        skills = sorted((REPO / "skills").glob("*/SKILL.md"))
        stages = {"intake","spec","plan","briefs","build","merge","pbbm","settings"}
        self.assertEqual({p.parent.name for p in skills}, stages | {"status","visuals"})
        for path in skills:
            text = path.read_text()
            self.assertIn("name: " + path.parent.name, text)
            self.assertIn("reference/host-codex.md", text)
            self.assertNotIn("CLAUDE_PLUGIN_ROOT", text)
            self.assertNotIn("/home/", text)
            if path.parent.name in stages:
                self.assertIn("allow_implicit_invocation: false", (path.parent / "agents/openai.yaml").read_text())


class AgentRules(unittest.TestCase):
    """Pin new agent rules separately from the report and format they preserve."""

    def text(self, path):
        return re.sub(r"\s+", " ", (REPO / path).read_text(encoding="utf-8"))

    def section(self, text, start, end, label):
        with self.subTest(kind="preservation", section=label, check="anchors"):
            self.assertIn(start, text)
            self.assertIn(end, text[text.find(start) + len(start):])
        i = text.find(start)
        j = text.find(end, i + len(start)) if i >= 0 else -1
        return text[i:j] if i >= 0 and j >= 0 else ""

    def needs(self, label, text, strings, kind="new"):
        for expected in strings:
            with self.subTest(kind=kind, section=label, expected=expected):
                self.assertIn(expected, text)

    def test_agent_rules(self):
        builder = self.text("agents/amc-builder.md")
        writer = self.text("agents/amc-writer.md")
        scout = self.text("agents/amc-scout.md")
        host = self.text("reference/host-codex.md")
        step1 = self.section(builder, "1. Work only inside", "2. Read the brief", "builder step 1")
        self.needs("builder step 1", step1, (
            "test temp folder", "<check> temp --root <worktree> --label brief-test",
            "TMPDIR", "every command that writes temporary files", "Nothing under `/tmp`"))
        step3 = self.section(builder, "3. Do only the brief", "4. A fake", "builder step 3")
        self.needs("builder step 3", step3, (
            "to fit with", "not a model to copy",
            "proposal: <path:line> — <the pattern> — <what the conventions say instead>",
            "one per pattern"))
        report = self.section(builder, "End with exactly these lines", "Give one `suppression:`", "builder report")
        preserved = ("commits", "test", "checks", "suppression", "permission", "unsettled", "candidate issue")
        self.needs("builder report", report, tuple(k + ": <" for k in preserved), "preservation")
        for left, right in zip(preserved, preserved[1:]):
            with self.subTest(kind="preservation", section="builder report", order=(left, right)):
                self.assertGreaterEqual(report.find(left + ": <"), 0)
                self.assertGreater(report.find(right + ": <"), report.find(left + ": <"))
        self.needs("builder report", report, ("proposal: <",))
        for left, right in (("unsettled", "proposal"), ("proposal", "candidate issue")):
            with self.subTest(kind="new", section="builder report", order=(left, right)):
                self.assertGreaterEqual(report.find(left + ": <"), 0)
                self.assertGreaterEqual(report.find(right + ": <"), 0)
                self.assertLess(report.find(left + ": <"), report.find(right + ": <"))
        closing = self.section(builder, "Replace every placeholder", "Deliverable scope", "builder closing")
        self.needs("builder closing", closing, ("One `proposal:` line per",))
        self.needs("writer", writer, ("to fit with", "not a model to copy"))
        with self.subTest(kind="new", section="writer", check="poor pattern destination"):
            self.assertRegex(writer, r"poor pattern[^.]{0,150}docs/PROPOSALS\.md")
        self.needs("writer", writer, ("- YYYY-MM-DD — idea — why it is not planned",), "preservation")
        inspect = self.section(scout, "- Inspect; never change anything", "- Answer every question", "scout Inspect")
        self.needs("scout Inspect", inspect, (
            "runs no suite or build", "never other projects' files", "question 5", "briefs and records"))
        outside = ("read or run nothing outside the project except installed tools, the files and "
                   "tool build the task gives, and the user's own instruction files")
        for label, text in (("builder", builder), ("writer", writer), ("scout Inspect", inspect)):
            self.needs(label, text, (outside,))
        ask = self.section(host, "## Ask", "## Approval", "host Ask")
        self.needs("host Ask", ask, ("file none, all, or some", "typed numbers", "not an authorization answer"))
        with self.subTest(kind="new", section="host Ask", check="verbatim proximity"):
            i = ask.find("typed numbers")
            self.assertGreaterEqual(i, 0)
            self.assertIn("verbatim", ask[max(0, i - 400):i + 400])
        subagent = self.section(host, "## Subagent", "## Continue a subagent", "host Subagent")
        self.needs("host Subagent", subagent, (
            "test temp folder", "TMPDIR", "<check> temp --root <worktree> --label brief-test", "its path in the task"))
        for expected in ("<common-root>/reference/stage-common.md", "Run boundary"):
            with self.subTest(kind="new", section="host Subagent", proximity=expected):
                i = subagent.find("test temp folder")
                self.assertGreaterEqual(i, 0)
                self.assertIn(expected, subagent[max(0, i - 500):i + 500])


class CodexReviewerSettings(unittest.TestCase):
    def section(self, heading):
        text=HOST.read_text()
        start=text.index('## '+heading+'\n')
        end=text.find('\n## ',start+1)
        return re.sub(r'\s+',' ',text[start:end if end>=0 else None])

    def test_settings_offer_codex_choice_only(self):
        text=self.section('Settings')
        for expected in ('Who reviews each lap?', 'codex_reviewer', '`fallback (Recommended)`', '`always`', 'current value first'):
            with self.subTest(expected=expected): self.assertIn(expected,text)
        self.assertNotIn("common settings page's Claude-edition reviewer choice", text)
        for heading in ('Settings','Review lap'):
            self.assertNotIn('claude_reviewer',self.section(heading))
            self.assertNotIn('roles.reviewer',self.section(heading))

    def test_review_choice_absence_predicate_and_safety_contract(self):
        text=self.section('Review lap')
        for expected in ('setting: always','configured executable absent','indeterminate','negative verdict','malformed reply',
                'packet overflow','codex_reviewer','review_fallback: never','Codex usage stop','prior-attempt recovery',
                'selected provider','binding_record','counter method','host approval'):
            with self.subTest(expected=expected): self.assertIn(expected,text)
        self.assertIn('Claude windows are not read',self.section('Usage'))
        self.assertIn('invocation cwd is unknown during this lookup', text)
        self.assertNotIn('invalid cwd', text)

if __name__ == "__main__":
    unittest.main()
