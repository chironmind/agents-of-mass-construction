"""The Claude host layer (v1.4 step 1, vendor split step 1): the common procedures name host
actions, this edition's host file says how.

Every cross-file section reference in the Claude edition and in common/ resolves, the `<host>`
actions the common procedures name included; every entry point names its plugin root, the
common root and its host file, and the commands that take an argument keep `$ARGUMENTS` in the
entry point, the only place it is substituted. The common files' own host-neutral rules are
tested in common/tests/test_common_layer.py.
"""

import hashlib
import json
import re
import struct
import unittest
from pathlib import Path

CLAUDE = Path(__file__).resolve().parent.parent
COMMON = CLAUDE.parent / "common"
HOST = CLAUDE / "reference" / "host-claude.md"
HOST_STOPS = CLAUDE / "reference" / "host-claude-stops.md"
HOST_INTAKE = CLAUDE / "reference" / "host-claude-intake.md"
REFERENCE = re.compile(r"`([^`\s]+\.md|<host>)`\s*→\s*\"([^\"]+)\"")
PREFIXES = ("${CLAUDE_PLUGIN_ROOT}/../common/", "${CLAUDE_PLUGIN_ROOT}/", "<plugin-root>/", "<common-root>/")


def shared_files():
    return sorted((COMMON / "reference").rglob("*.md"))


def headings(path):
    return {re.sub(r"\s*\(RULE[^)]*\)\s*$", "", line.lstrip("#").strip())
            for line in path.read_text().splitlines() if re.match(r"#{1,6} ", line)}


def resolve(name):
    if name == "<host>":
        return HOST
    for prefix in PREFIXES:
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    for candidate in (CLAUDE / name, CLAUDE / "reference" / name, COMMON / name, COMMON / "reference" / name):
        if candidate.exists():
            return candidate
    return None


class HostFile(unittest.TestCase):
    def test_the_host_file_has_every_action(self):
        names = headings(HOST)
        for action in ["Plugin root", "Ask", "Approval", "Subagent", "Continue a subagent", "Review lap",
                       "Versions", "Progress page", "Usage", "Clear", "Design",
                       "Project files", "Models"]:
            self.assertIn(action, names)


class References(unittest.TestCase):
    def test_every_section_reference_resolves(self):
        seen = 0
        folders = [(CLAUDE, f) for f in ["reference", "skills", "agents", "templates"]] + \
                  [(COMMON, f) for f in ["reference", "templates"]]
        for base, folder in folders:
            for path in sorted((base / folder).rglob("*.md")):
                text = re.sub(r"\s+", " ", path.read_text())
                for name, section in REFERENCE.findall(text):
                    if section.startswith("<"):
                        continue  # the placeholder in a definition, `<host>` → "<action>"
                    target = resolve(name)
                    where = f"{path.relative_to(CLAUDE.parent)}: `{name}` → \"{section}\""
                    self.assertIsNotNone(target, f"{where}: no such file")
                    self.assertIn(section, headings(target), f"{where}: no such heading")
                    seen += 1
        self.assertGreater(seen, 40)

    def test_resolution_catches_a_missing_heading(self):
        self.assertNotIn("No such action", headings(HOST))
        self.assertIsNone(resolve("stages/no-such-stage.md"))


class EntryPoints(unittest.TestCase):
    def test_every_entry_point_names_its_roots_and_host_file(self):
        skills = sorted((CLAUDE / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 8)
        for path in skills:
            text = path.read_text()
            self.assertIn("Plugin root: ${CLAUDE_PLUGIN_ROOT}\n", text, path)
            self.assertIn("Common root: ${CLAUDE_PLUGIN_ROOT}/../common\n", text, path)
            self.assertIn("Host file: ${CLAUDE_PLUGIN_ROOT}/reference/host-claude.md\n", text, path)

    def test_arguments_stay_in_the_entry_point(self):
        for name in ["intake", "spec"]:
            self.assertIn("$ARGUMENTS", (CLAUDE / "skills" / name / "SKILL.md").read_text(), name)
        for path in shared_files():
            self.assertNotIn("$ARGUMENTS", path.read_text(), path)


class Deliverables(unittest.TestCase):
    """Repeated deliverables (docs/supporting/deliverables-claude/plan.md, step 3): this edition's
    instructions take record paths from the shared context, and both clear forms pin the scope."""

    def test_the_host_file_has_no_boundary_hook(self):
        self.assertNotIn("def deliverable_boundary", (CLAUDE / "scripts" / "amc_host.py").read_text())

    def test_both_clear_forms_pin_the_deliverable(self):
        text = HOST.read_text()
        stops = HOST_STOPS.read_text()
        clear = text[text.index("## Clear"):text.index("\n## ", text.index("## Clear"))] + \
            stops[stops.index("## Approve form"):stops.index("\n## ", stops.index("## Approve form"))]
        self.assertEqual(clear.count("   Deliverable: <id, or none>\n"), 2)
        self.assertEqual(clear.count("check the Deliverable line"), 2)
        self.assertIn("`Deliverable:`, `Plugin root:`", clear)  # a change request keeps the pin
        self.assertIn("changes nothing and stops", clear)

    def test_record_paths_come_from_the_shared_context(self):
        fixed = re.compile(r"docs/(spec\.md|risks\.md|phase-<N>|design/|supporting/(intake|reviews|gates|decisions|handoff))")
        files = [HOST, HOST_STOPS, HOST_INTAKE, *sorted((CLAUDE / "skills").glob("*/SKILL.md")), *sorted((CLAUDE / "agents").glob("*.md")),
                 *sorted((CLAUDE / "templates").glob("*.md"))]
        for path in files:
            for n, line in enumerate(path.read_text().splitlines(), 1):
                if fixed.search(line):
                    self.fail(f"{path.relative_to(CLAUDE)}:{n}: a fixed record path")
        template = (CLAUDE / "templates" / "project-agents.md").read_text()
        for needed in ("`<deliverable-root>/spec.md`", "`<deliverable-root>/phase-<N>/closeout.md`", "`deliverable`",
                       "`/amc:intake <idea>` starts the next deliverable"):
            self.assertIn(needed, template)

    def test_the_intake_host_file_hands_the_designer_repo_relative_paths(self):
        text = " ".join(HOST_INTAKE.read_text().split())
        self.assertNotIn("absolute", text)
        self.assertIn("path from the project root, as its hand-in", text)
        self.assertIn("the URL and the output folder `<deliverable-root>/design/`", text)
        self.assertNotIn("<project root>/<deliverable-root>", text)

    def test_the_progress_page_reads_the_deliverable_fields(self):
        """Static: the page's script was also run by hand against real status output for a project without an
        index, one with a second deliverable, and a state with every field absent (the plan, step 5)."""
        page = (CLAUDE / "templates" / "progress.html").read_text()
        for needed in ('id="scope" hidden', 'id="next-more" hidden', 'id="deliverables-panel"', "[hidden] { display: none !important; }",
                       "s.deliverable", "s.deliverables", "s.next_deliverable", "s.revision",
                       "renderDeliverables, renderAwaiting", 'db.doc("state/current")'):
            self.assertIn(needed, page)
        for gone in ("u.tokens", "renderClaude", "renderCodex", "Token use"):
            self.assertNotIn(gone, page)
        for meters in ('id="meters"', "Codex weekly", "Usage windows"):
            self.assertIn(meters, page)
        for gone in ("Claude 5-hour", "Claude weekly"):
            self.assertNotIn(gone, page)
        self.assertNotIn("start_blockers", page)
        self.assertNotIn(".indexed", page)
        self.assertIn("names the active deliverable", HOST.read_text())

    def test_the_progress_page_shows_the_raw_verdict_only(self):
        page = (CLAUDE / "templates" / "progress.html").read_text()
        for gone in ("effective_verdict", "deferred_findings", "accepted_findings", "r.unsettled"):
            self.assertNotIn(gone, page)
        self.assertIn("VERDICT[r.verdict]", page)
        self.assertIn("An issue the user decided to leave open goes in docs/KNOWN-ISSUES.md", page)

    def test_entry_points_route_a_finished_deliverable(self):
        intake = (CLAUDE / "skills" / "intake" / "SKILL.md").read_text()
        spec = (CLAUDE / "skills" / "spec" / "SKILL.md").read_text()
        self.assertIn("starts the next\ndeliverable", intake)
        self.assertIn("is never reopened", intake)
        self.assertIn("while `stage` is `done`: the deliverable is complete and is not reopened", spec)


class AgentReplies(unittest.TestCase):
    """The agents' replies carry the evidence, in the shape the shared procedures and checks
    read."""

    def agent(self, name):
        return re.sub(r"\s+", " ", (CLAUDE / "agents" / name).read_text())

    def test_the_builder_report_has_every_line_the_build_stage_reads(self):
        build = re.sub(r"\s+", " ", (COMMON / "reference" / "stages" / "build.md").read_text())
        report = re.search(r"\*\*Report\.\*\*(.*?)Without them", build)
        self.assertIsNotNone(report, "build.md → Report no longer names the builder's lines")
        required = re.findall(r"`([a-z ]+:)`", report.group(1))
        self.assertGreaterEqual(len(required), 4, required)
        block = re.search(r"```\n(commits:.*?)```", (CLAUDE / "agents" / "amc-builder.md").read_text(), re.S)
        lines = [line.split(":")[0] + ":" for line in block.group(1).splitlines() if line]
        self.assertEqual([line for line in lines if line in required], required)
        self.assertIn("candidate issue:", lines)

    def test_candidate_issues_keep_their_four_parts_and_carry_the_evidence(self):
        origins_written_out = {"confirmed regression", "incomplete earlier fix", "existing limitation",
                               "new functionality", "unknown"}
        for name in ["amc-builder.md", "amc-writer.md"]:
            text = self.agent(name)
            self.assertIn("candidate issue: <issue> — <where> — <why not now> — <worth fixing when>", text, name)
            for part in ["the trigger", "the impact", "the evidence", "the recovery"]:
                self.assertIn(part, text, name)
            origins = re.search(r"the origin \(([^)]*)\)", text)
            self.assertIsNotNone(origins, name)
            self.assertEqual(set(re.findall(r"`([^`]+)`", origins.group(1))), origins_written_out, name)

    def test_the_agents_give_repo_relative_paths(self):
        removed = ["gives absolute paths", "absolute paths under it", "worktree's absolute path",
                   "absolute output folder"]
        for name in ["amc-builder.md", "amc-checker.md", "amc-designer.md", "amc-reviewer.md", "amc-scout.md", "amc-writer.md"]:
            text = self.agent(name)
            self.assertIn("the output of `pwd`", text, name)
            for phrase in removed:
                self.assertNotIn(phrase, text, name)
        checker = self.agent("amc-checker.md")
        self.assertIn("read: <every path you read, as your task gave it, comma-separated; diff for the diff>",
                      checker)
        self.assertNotIn("every path you read, comma-separated", checker)

    def test_the_checker_tags_each_note_by_severity(self):
        text = self.agent("amc-checker.md")
        self.assertIn("G<r>-<n> [blocking|minor] <path:line> — <problem> — <what to change>", text)
        self.assertIn("Tag each note by its severity:", text)
        self.assertIn("breaks behaviour that worked", text)
        self.assertNotIn("release-readiness-v1", text)
        self.assertNotIn("legacy", text)


ADDENDUM = """- **RULE-3, RULE-12 The reviewer.** It is Codex by default. Each lap is a fresh read-only Codex
  session in the project's checkout, or in the brief's worktree for a change, started with the
  model, effort and context window the host file names; the lap records the session and the model
  and effort it ran with. When Codex cannot run or the usage gate stops it, the Claude reviewer
  takes that lap, and a setting can choose it for every lap: a fresh Claude subagent, never the
  orchestrator or an agent that wrote, built or checked the work, on its role's model and effort;
  the run says so in chat and the lap records it. No reviewer session is continued; when neither
  can review, the run saves its work and stops.
"""


class AgentConventions(unittest.TestCase):
    """The builder, writer and scout follow the project's conventions, stay inside the project, and
    the builder reports poor patterns as `proposal:` lines."""

    def agent(self, name):
        return re.sub(r"\s+", " ", (CLAUDE / "agents" / name).read_text())

    def test_the_builder_uses_the_test_temp_folder_its_task_gives(self):
        text = self.agent("amc-builder.md")
        self.assertIn("`TMPDIR` is the test temp folder your task gives", text)
        self.assertIn("for every command that writes temporary files", text)
        self.assertNotIn("make a folder under `docs/supporting/temp/`", text)

    def test_the_builder_and_writer_follow_conventions_over_existing_code(self):
        for name in ["amc-builder.md", "amc-writer.md"]:
            text = self.agent(name)
            self.assertIn("guide files, linters, formatters and checks", text, name)
            self.assertIn("to fit with, not a model to copy", text, name)

    def test_the_builder_reports_a_poor_pattern_as_a_proposal_line(self):
        text = self.agent("amc-builder.md")
        self.assertIn("proposal: <path:line> — <the pattern> — <what the conventions say instead>", text)
        self.assertIn("One `proposal:` line per", text)
        self.assertIn("none otherwise", text)
        raw = (CLAUDE / "agents" / "amc-builder.md").read_text()
        block = re.search(r"```\ncommits:.*?```", raw, re.S).group(0)
        order = ["commits:", "test:", "checks:", "permission:", "unsettled:", "proposal:", "candidate issue:"]
        at = [block.index("\n" + key) if key != "commits:" else 0 for key in order]
        self.assertEqual(at, sorted(at), at)

    def test_build_routes_proposal_lines_to_the_proposals_list(self):
        build = re.sub(r"\s+", " ", (COMMON / "reference" / "stages" / "build.md").read_text())
        before, after = build.split("Without them", 1)
        self.assertNotIn("proposal:", before)
        for phrase in ["`proposal:`", "`docs/PROPOSALS.md`", "- YYYY-MM-DD — idea — why it is not planned",
                       "with the candidates file commit"]:
            self.assertIn(phrase, after)

    def test_the_writer_puts_a_poor_pattern_on_the_proposals_list(self):
        text = self.agent("amc-writer.md")
        self.assertRegex(text, r"poor pattern.{0,200}`docs/PROPOSALS.md`")

    def test_the_scout_inspects_without_running_or_leaving_the_project(self):
        text = self.agent("amc-scout.md")
        for phrase in ["runs no suite or build", "reads the tools on the machine",
                       "never reads files of other projects", "answered from briefs and records"]:
            self.assertIn(phrase, text)

    def test_every_agent_that_reads_code_stays_inside_the_project(self):
        for name in ["amc-builder.md", "amc-writer.md", "amc-scout.md"]:
            self.assertIn("Read or run nothing outside the project except installed tools, the files and "
                          "tool build your task gives, and the user's own instruction files.",
                          self.agent(name), name)


class ReviewerAgent(unittest.TestCase):
    """The Claude reviewer: a read-only subagent whose only write is the reply file."""

    PATH = CLAUDE / "agents" / "amc-reviewer.md"

    def raw(self):
        self.assertTrue(self.PATH.exists())
        return self.PATH.read_text()

    def text(self):
        return re.sub(r"\s+", " ", self.raw())

    def front(self):
        return self.raw().split("---")[1].strip().splitlines()

    def line(self, key):
        return next(l for l in self.front() if l.startswith(key + ":"))

    def test_the_frontmatter(self):
        self.assertEqual("name: amc-reviewer", self.line("name"))
        description = self.line("description")
        self.assertTrue(description.endswith("not for general use."))
        self.assertIn("reviews one lap", description)
        self.assertIn("reply file", description)
        for key in ("permissionMode", "model", "effort", "hooks", "mcpServers"):
            self.assertFalse([l for l in self.front() if l.startswith(key + ":")], key)

    def test_the_tools_line_has_no_edit(self):
        tools = self.line("tools")
        self.assertEqual("tools: Read, Glob, Grep, Bash, Write", tools)
        self.assertNotIn("Edit", [t.strip() for t in tools.split(":", 1)[1].split(",")])
        self.assertNotIn("NotebookEdit", self.text())
        self.assertIsNone(re.search(r"\bEdit\b", self.text()))

    def test_the_body_says_what_it_may_read_and_write(self):
        text = self.text()
        for phrase in ["the output of `pwd`", "`git -C <dir>`", "never `cd`",
                       "`<common-root>/schemas/review.schema.json`", "Bash only for read-only commands",
                       "`/tmp`", "the scratchpad directory Claude Code names", "the filled prompt",
                       "the directory under review", "the reply path",
                       "The prompt is your authority: read what it lists, nothing else",
                       "only write is the reply `$P.json`", "`verdict`", "`resolved`", "`findings`"]:
            self.assertIn(phrase, text)

    def test_it_ends_with_the_reply_line_instruction(self):
        self.assertTrue(self.text().strip().endswith(
            "End with exactly one line `reply: <path>`, the `$P.json` path as your task gave it, "
            "and nothing after."))

    def test_the_host_file_and_layout_name_it(self):
        host = re.sub(r"\s+", " ", HOST.read_text())
        section = host.split("## Subagent", 1)[1].split(" ## ", 1)[0]
        self.assertIn("`amc:amc-reviewer`", section)
        self.assertIn("`reviewer`", section)
        layout = next(l for l in (CLAUDE / "AGENTS.md").read_text().splitlines() if "`claude/agents/`" in l)
        self.assertIn("amc-reviewer", layout)


class ReviewLap(unittest.TestCase):
    """Review lap (docs/supporting/reviewer-route-removal/plan.md): a review lap is one `codex exec`
    command with the reviewer's model, effort and window as flags, then `codex-meta`; the app-server route is gone."""

    def section(self, name):
        text = HOST.read_text()
        start = text.index(f"\n## {name}\n")
        return re.sub(r"\s+", " ", text[start:text.find("\n## ", start + 1)])

    def test_the_review_lap_is_one_command_with_the_reviewer_set_by_flags(self):
        lap = self.section("Review lap")
        for phrase in ["codex exec --json -s read-only -C <dir>", "-m gpt-6-astra", "-c model_reasoning_effort=xhigh",
                       "-c model_context_window=500000", "--output-schema <common-root>/schemas/review.schema.json",
                       '-o "$P.json" - < "$P" > "$P.events"', '<check> codex-meta --session <id> --out "$P.meta.json"',
                       "<check> budget --codex-laps 1", "Every lap is a fresh session"]:
            self.assertIn(phrase, lap)
        self.assertNotIn("fallback reviewer", lap)

    def test_the_removed_route_is_named_nowhere(self):
        for name in ["amc_codex_review.py", "amc_codex_rpc.py"]:
            self.assertFalse((CLAUDE / "scripts" / name).exists(), name)
        paths = [CLAUDE / name for name in ("AGENTS.md", "GLOSSARY.md", "CHARTER.md")]
        for folder in ["scripts", "reference", "skills", "agents", "templates"]:
            paths += [p for p in (CLAUDE / folder).rglob("*") if p.suffix in (".py", ".md", ".json", ".html")]
        for path in paths:
            text = path.read_text()
            for word in ["codex-review", "codex-qualify", "amc_codex_review", "amc_codex_rpc", "claude-app-server-v1",
                         "reviewer_cwd"]:
                self.assertNotIn(word, text, path)

    def test_the_addendum_carries_the_approved_wording(self):
        text = (CLAUDE / "CHARTER.md").read_text()
        self.assertIn(ADDENDUM, text)
        self.assertNotIn("**RULE-3 The reviewer** is Codex, run read-only", text)

    def test_no_script_imports_or_names_the_codex_edition(self):
        names = re.compile(r"\b(amc_rpc|amc_review_codex|amc_review_budget|amc_review_session|amc_evidence|amc_core|"
                           r"amc_state|amc_usage|amc_paths|amc_package|amc_review)\b|(?<![\w.~-])codex/")
        for path in sorted((CLAUDE / "scripts").glob("*.py")):
            self.assertIsNone(names.search(path.read_text()), path)

    def test_the_layout_names_the_host_script_and_its_commands(self):
        text = (CLAUDE / "AGENTS.md").read_text()
        start = text.index("\n## Layout")
        files = text[start:text.find("\n## ", start + 1)]
        for name in ["scripts/amc_host.py", "`codex-meta`", "`claude-meta`"]:
            self.assertIn(name, files)


class ReviewLapFallback(unittest.TestCase):
    """The Claude reviewer takes a lap (d0003 phase 2, review-lap-fallback): who reviews and why, the
    preflight that no longer stops a fallback run, the lap's chat line, record and usage gate, and the
    host's own settings. Every expected string comes from the brief, not from the files under test."""

    REASONS = ["setting: always", "Codex cannot run: <failed command and exit>", "usage stop: <stop line>"]

    def section(self, name, path=HOST):
        text = path.read_text()
        start = text.index(f"\n## {name}\n")
        return re.sub(r"\s+", " ", text[start:text.find("\n## ", start + 1)])

    def bullet(self, label):
        """The Review lap bullet that starts with `- **<label>`, its nested lines included."""
        text = HOST.read_text()
        start = text.index("\n## Review lap\n")
        lap = text[start:text.find("\n## ", start + 1)]
        at = lap.index(f"\n- **{label}")
        end = lap.find("\n- ", at + 1)
        return re.sub(r"\s+", " ", lap[at:end if end != -1 else len(lap)])

    def test_the_review_lap_names_who_reviews_and_why(self):
        lap = self.section("Review lap")
        for phrase in ["`claude_reviewer`", "`setting: always`", *self.REASONS,
                       "Claude reviewer takes lap <k> of <subject>: <reason>", "Claude reviewer (<reason>): ",
                       "<check> budget --role reviewer --count 1",
                       '<check> claude-meta --agent <id> --out "$P.meta.json"', "`amc:amc-reviewer`"]:
            self.assertIn(phrase, lap)
        self.assertRegex(lap, r"Neither can review.{0,200}\"Stopping\"")
        self.assertRegex(lap, r"invalid reply or metadata.{0,120}never a trigger")

    def test_the_three_triggers_come_in_order(self):
        lap = self.section("Review lap")
        who = lap[lap.index("**Who reviews."):]
        at = [who.index(s) for s in ["codex --version", "budget --codex-laps 1", "`codex exec` exits non-zero"]]
        self.assertEqual(at, sorted(set(at)), at)

    def test_always_runs_no_codex_budget(self):
        self.assertRegex(self.bullet("Who reviews"), r"`budget --codex-laps`[^.;]{0,20}not run")

    def test_the_claude_reviewer_bullet_gives_the_four_paths(self):
        text = self.bullet("The Claude reviewer")
        for phrase in ["`$P`", "the directory under review", "`$P.json`", "review.schema.json", "writes only"]:
            self.assertIn(phrase, text)

    def test_a_failed_preflight_hands_the_laps_to_the_claude_reviewer(self):
        text = self.bullet("Preflight")
        for phrase in ["tells the user what failed", "Claude reviewer takes the laps"]:
            self.assertIn(phrase, text)

    def test_the_usage_section_names_the_claude_lap_gate_and_metadata_read(self):
        usage = self.section("Usage")
        for phrase in ["budget --role reviewer --count 1", "claude-meta",
                       "the reviewer's session files, for the usage gate and a lap's metadata"]:
            self.assertIn(phrase, usage)

    def test_the_settings_ask_the_hosts_own_two(self):
        settings = self.section("Settings")
        for phrase in ["Who reviews each lap?", "The Claude reviewer's model and effort", "`fallback`", "`always`",
                       "`roles.reviewer`", "(Recommended)"]:
            self.assertIn(phrase, settings)
        self.assertNotIn("no settings of its own", settings)
        self.assertRegex(settings, r"`reviewer` in \"Which to change\"")
        self.assertRegex(settings, r"`claude_reviewer` at `amc.json`'s top level")

    def test_the_preflight_stops_only_when_no_other_reviewer_is_named(self):
        text = self.section("Reviewer preflight", COMMON / "reference" / "session.md")
        self.assertIn("names no other reviewer", text)
        self.assertIn("AMC v1 requires the reviewer", text)
        self.assertNotIn("If it fails, stop and tell the user that AMC v1 requires the reviewer and what failed. "
                         "Do nothing else.", text)

    def test_the_usage_gate_asks_the_host_first(self):
        text = self.section("Usage gate", COMMON / "reference" / "stage-common.md")
        self.assertIn('Before a review lap, `<host>` → "Review lap" says first whether another reviewer takes the '
                      'lap; only when none can, follow "Stopping".', text)

    def test_the_host_file_spells_each_reason_and_drops_the_old_phrase(self):
        text = re.sub(r"\s+", " ", HOST.read_text())
        self.assertNotIn("fallback reviewer", text.lower())
        for reason in self.REASONS:
            self.assertIn(f"`{reason}`", text)

    def test_the_tool_facts_name_the_reviewer(self):
        text = (CLAUDE / "AGENTS.md").read_text()
        start = text.index("\n## Verified tool facts")
        facts = re.sub(r"\s+", " ", text[start:text.find("\n## ", start + 1)])
        for phrase in ["Checked 2026-12-07", "agentId:", "amc:amc-reviewer"]:
            self.assertIn(phrase, facts)
        first = facts[facts.index("Checked 2026-11-01"):facts.index("Checked 2026-11-02")]
        agents = first[first.index("Plugin agents load as"):]
        self.assertIn("`amc:amc-reviewer`", agents[:agents.index(" - ")])

    def test_the_tool_facts_are_rechecked_at_phase_3(self):
        text = (CLAUDE / "AGENTS.md").read_text()
        start = text.index("\n## Verified tool facts")
        section = text[start:text.find("\n## ", start + 1)]
        facts = re.sub(r"\s+", " ", section)
        new = "Checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0"
        self.assertIn(new, facts)
        self.assertIn("Checked 2026-12-07 with Claude Code 2.1.337 (transcript facts", facts)
        self.assertNotIn("marketplace distribution is not in v1", facts)
        block = facts[facts.index(new):]
        for token in ['"ref": 5', "README_MISSING", "commit-tree", "installPath", "README_TRIVIAL"]:
            self.assertIn(token, block)
        mark = re.compile(r"(Re-checked \d{4}-\d{2}-\d{2} with Claude Code 2\.1\.337"
                          r"|Not re-checked at 2\.1\.337:)")
        dates = ["2026-11-01", "2026-11-02", "2026-11-02", "2026-11-03", "2026-11-03",
                 "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-17", "2026-11-18",
                 "2026-11-19", "2026-12-03"]
        at = 0
        for date in dates:
            at = section.index("\nChecked " + date, at) + 1
            after = section[section.index("\n\n", at) + 2:]
            self.assertTrue(mark.match(after.splitlines()[0]), date)
        for bullet in ["- Context can't be cleared programmatically.", "- **Plan-mode clear.**"]:
            at = facts.index(bullet)
            self.assertIn("needs the owner's session", facts[at:facts.find(" - ", at + 1)], bullet)


class ReviewerWording(unittest.TestCase):
    def flat(self, path):
        return re.sub(r"\s+", " ", path.read_text())

    def test_the_glossary_rows(self):
        text = self.flat(CLAUDE / "GLOSSARY.md")
        self.assertIn("| **Codex** | The reviewer in this edition by default: each lap is a fresh read-only Codex session "
                      "on a document, brief set or change; the Claude reviewer takes a lap when Codex cannot run or "
                      "the usage gate stops it, or every lap when `claude_reviewer` is `always`. |", text)
        row = ("| **Claude reviewer** | The subagent (`amc:amc-reviewer`) that reviews a lap in Codex's place: fresh for "
               "each lap, never the orchestrator or an agent that wrote, built or checked the work, on "
               "`roles.reviewer` (Opus at xhigh by default); the chat and the lap's summary say why it took the lap. |")
        self.assertIn(row, text)
        self.assertLess(text.index(row), text.index("| **clear** |"))
        self.assertNotIn("fallback reviewer", text)

    def test_agents_opening_names_the_claude_reviewer(self):
        text = self.flat(CLAUDE.parent / "AGENTS.md")
        self.assertIn("session, or with the Claude reviewer when Codex cannot run, the usage gate stops it or the "
                      "settings choose it (`claude/CHARTER.md`)", text)
        self.assertNotIn("no other reviewer", text)

    def test_the_progress_page_labels(self):
        text = self.flat(CLAUDE / "templates" / "progress.html")
        self.assertIn('<h2 id="h-rev">Reviews</h2>', text)
        self.assertIn("No review laps yet.", text)
        self.assertNotIn("Codex reviews", text)
        self.assertNotIn("No Codex review laps", text)


class DesignerFilesInProject(unittest.TestCase):
    @staticmethod
    def _flat(text):
        return re.sub(r"\s+", " ", text)

    @staticmethod
    def _section(text, heading, end="\n## "):
        start = text.index(heading)
        stop = text.find(end, start + len(heading))
        return text[start:stop if stop != -1 else len(text)]

    @staticmethod
    def _step(section, n):
        start = section.index("\n%d. " % n)
        stop = section.find("\n%d. " % (n + 1), start)
        return section[start:stop if stop != -1 else len(section)]

    def test_designer_file_gives_a_project_folder_and_ends_refused_calls(self):
        # The designer authors, reads and publishes in a project folder; a call that asks the user ends the run.
        text = (CLAUDE / "agents" / "amc-designer.md").read_text()
        for heading in ("\n## create\n", "\n## revise\n", "\n## save\n"):
            self.assertIn("Your task also gives a project folder (`<check> temp --label design`)",
                          self._flat(self._section(text, heading)), heading)
        self.assertIn("into `out_dir` set to the given folder", self._flat(self._section(text, "\n## save\n")))
        tasks = self._flat(self._section(text, "\n## All tasks\n"))
        self.assertIn("Write only in the project folder your task gives and in the output folder", tasks)
        self.assertIn("neither answer it nor route around it", tasks)
        self.assertIn("`unavailable: <the call and its message>`", tasks)
        whole = self._flat(text)
        self.assertNotIn("Write only in the scratchpad", whole)
        self.assertNotIn("default `out_dir`", whole)

    def test_intake_design_steps_give_each_designer_a_folder(self):
        # Steps 2, 3, 5 and 6 each hand their designer a folder made for it.
        text = HOST_INTAKE.read_text()
        design = self._section(text, "\n## Design\n", "\n## Create the progress page")
        for n in (2, 3, 5, 6):
            self.assertIn('"$(<check> temp --label design)"', self._flat(self._step(design, n)), n)
        self.assertIn("An `unavailable:` may be a refused call and is recorded as any other.", self._flat(design))

    def test_scratch_names_no_agent_scratchpad(self):
        # No agent uses the scratchpad any more.
        text = self._flat(HOST.read_text())
        scratch = text[text.index("## Scratch "):text.index("## Ask ")]
        self.assertIn("No agent uses the scratchpad", scratch)
        self.assertNotIn("only the designer uses the scratchpad", scratch)


class SmallItems(unittest.TestCase):
    """Small Claude-edition items (docs/supporting/small-claude-items/plan.md): C5, each phase line shows its plan's
    summary; C6, the session and every agent write nothing under /tmp, the scratchpad included; C7, a new project's AGENTS.md asks for brevity."""

    def test_each_phase_line_shows_its_plan_summary(self):
        """Static: the page's script was also run under Node against project-a's real status (the plan, step 1)."""
        page = (CLAUDE / "templates" / "progress.html").read_text()
        lines = page[page.index("function renderLines("):page.index("function focusPhase(")]
        board = page[page.index("function renderBoard("):page.index("function renderReviews(")]
        self.assertIn('if (p.plan && p.plan.summary) row.append(el("p", "psum", p.plan.summary));', lines)
        self.assertIn(".line .psum { grid-column: 1 / -1;", page)
        self.assertNotIn("summary", board)

    def test_the_session_and_every_agent_keep_scratch_out_of_tmp(self):
        self.assertIn("\n## Scratch\n", HOST.read_text())
        agents = sorted((CLAUDE / "agents").glob("*.md"))
        # every agent, an added one included, must carry the line; these five at least exist
        self.assertLessEqual({"amc-builder", "amc-checker", "amc-designer", "amc-reviewer", "amc-scout", "amc-writer"},
                             {p.stem for p in agents})
        for path in [HOST, *agents]:
            text = re.sub(r"\s+", " ", path.read_text())
            self.assertIn("`/tmp`", text, path)
            self.assertIn("the scratchpad directory Claude Code names", text, path)

    def test_the_project_template_asks_for_brevity_before_the_reviewer_line(self):
        text = (CLAUDE / "templates" / "project-agents.md").read_text()
        self.assertIn('"lap 2 prompt ready" is not worth saying', text)
        self.assertLess(text.index("lap 2 prompt ready"), text.index("A reviewer's prompt is its authority"))
        self.assertLess(text.index("lap 2 prompt ready"), text.index("<!-- AMC:END -->"))


class PluginManifest(unittest.TestCase):
    """The plugin folder's own files for the directory: manifest author, README, icon."""

    def test_manifest_author(self):
        manifest = json.loads((CLAUDE / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual(manifest["author"], {"name": "ChironMind", "url": "https://github.com/chironmind"})
        licence = (CLAUDE.parent / "LICENSE").read_text()
        holder = next(l for l in licence.splitlines() if l.startswith("Copyright (c) 2026 "))
        self.assertEqual(manifest["author"]["name"], holder[len("Copyright (c) 2026 "):].strip())
        self.assertEqual(manifest["name"], "amc")
        self.assertNotIn("icon", manifest)

    def test_readme(self):
        raw = (CLAUDE / "README.md").read_text()
        text = re.sub(r"\s+", " ", raw)
        self.assertGreaterEqual(len(text.split()), 40)
        self.assertTrue(any(l.startswith("/plugin install amc --marketplace chironmind/agents-of-mass-construction")
                            for l in raw.splitlines()))
        self.assertIn("/plugin marketplace add chironmind/agents-of-mass-construction", text)
        self.assertIn("/plugin install amc@amc", text)
        for name in ("intake", "spec", "plan", "briefs", "build", "merge", "pbbm", "settings"):
            self.assertIn("/amc:" + name, text)
        self.assertIn("Codex", text)
        self.assertIn("MIT", text)

    def test_icon(self):
        data = (CLAUDE / ".claude-plugin" / "icon.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(data[12:16], b"IHDR")
        width, height = struct.unpack(">II", data[16:24])
        self.assertEqual(width, height)
        self.assertTrue(512 <= width <= 2048)
        self.assertLess(len(data), 2000000)
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "03e906c7b3bb9ffb754088ae4f5948eb2673d20669a3b64ea45f3bf6b85dc768")


class InstallRouteTexts(unittest.TestCase):
    @staticmethod
    def section(text, heading):
        start = text.index(heading)
        return text[start:text.index("\n## ", start)]

    def test_texts_name_both_install_routes(self):
        collapse = lambda text: re.sub(r"\s+", " ", text)
        session = collapse((COMMON / "reference" / "session.md").read_text())
        self.assertIn('`<plugin-root>` and `<common-root>` as `<host>` → "Project files" says', session)
        self.assertNotIn("`<plugin-root>` by the plugin root", session)
        host = HOST.read_text()
        files = collapse(self.section(host, "## Project files"))
        for needed in ("plugins/cache/", "installPath", "claude plugin list --json"):
            self.assertIn(needed, files)
        template = (CLAUDE / "templates" / "project-claude.md").read_text()
        self.assertNotIn("<plugin-root>", template)
        stops = HOST_STOPS.read_text()
        glossary = next(line for line in (CLAUDE / "GLOSSARY.md").read_text().splitlines()
                        if line.startswith("| **plugin root** |"))
        for text in (self.section(host, "## Clear"), self.section(stops, "## Approve form"), template, glossary):
            text = collapse(text)
            self.assertIn("amc@amc", text)
            self.assertIn("claude --plugin-dir", text)


if __name__ == "__main__":
    unittest.main()
