---
type: brief
summary: Remove every RULE id and `(RULE-…)` heading list from the checker agent, the Claude host file and their test file, keeping the pinned strings and the test file's two lean-charter pins in step.
phase: 2
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/remove-the-rule-citation-tests, wave-2/write-the-lean-charter-and-its-claude-addendum]
files: [claude/agents/amc-checker.md, claude/reference/host-claude.md, claude/tests/test_host_layer.py]
test: "mkdir -p ~/Projects/amc-probes/b8 && TMPDIR=~/Projects/amc-probes/b8 python3 -m unittest discover -s claude/tests && TMPDIR=~/Projects/amc-probes/b8 python3 -m unittest discover -s common/tests; rc=$?; rm -rf ~/Projects/amc-probes/b8; [ $rc -eq 0 ] && [ $(git grep -nE 'RULE-[0-9]+' -- claude/agents/amc-checker.md claude/reference/host-claude.md claude/tests/test_host_layer.py | grep -vc -e 'ADDENDUM = ' -e 'assertNotIn') -eq 0 ]"
status: merged
---

# Remove rule citations from the checker, the host file and their test

## Task

In the three files, remove every `RULE-<n>` id and every `(RULE-…)` list after a heading; where a line means a rule, say so in words. Keep each pinned string and its test in step. Leave only the two hits the leftover check below names.

## Context

- Scope: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`, "Rule ids"; plan `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `### Notes for the brief writers` (briefs 6 to 10), `### Leftover checks` (brief 8), `### What each simulation broke`.
- Ids now: `claude/agents/amc-checker.md` 11 lines (7, 18, 29-36, 52, 65, 68-72); `claude/reference/host-claude.md` about 37 lines, mostly `##` headings (8, 20, 30, 36, 55, 61, 81, 86, 117, 140, 153, 239, 277, 298, 343, 358, 363, 368) and inline (4, 40, 47, 72, 143, 157, 182, 249, 269, 311, 319, 335, 340-341); `claude/tests/test_host_layer.py` 12 lines (97, 150-151, 183, 187, 196, 227, 243-244, 256, 295-300).
- Inline ids become words naming the rule's content (the lean charter, `common/CHARTER.md`, is the new rule list; it exists when you build, after wave 2). For an old-to-new mapping read the report of brief 5 and the charter's rule names; never keep an old id, and never write a lean id: texts cite no ids. If a line means a rule, say what the rule says, as the sentence around it already does; if the id is only a pointer, delete it with its parentheses. An example is `(RULE-1)`: delete it when the sentence already says why.
- Headings: drop the `(RULE-…)` list, keep the title (`## Scratch`, `## Review lap`, …). Other texts name these sections by title only (`<host>` → "Review lap"); no other file needs to change. Tests reading host headings by prefix (`claude/tests/test_host_layer.py`: `"## Deliverable boundary"`, `"## Design"`, `"## Clear"`, `"## An approval with the clear"`, 100-111) keep working.
- Pinned strings, each changed with its test in this brief:
  - `AgentReplies.test_the_checker_tags_each_note_under_the_one_policy` (183) pins `amc-checker.md` → `## Both`, the bullet "Tag each note (RULE-11, RULE-12), under `release-readiness-v1`:" (52). New bullet text: "Tag each note, under `release-readiness-v1`:"; change the assertion to the same string. Keep `assertNotIn("legacy", text)`.
  - `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp` (256) pins `"\n## Scratch (RULE-22)\n"`; change it to `"\n## Scratch\n"`.
  - `ReviewLap.section` (199-202) finds `f"\n## {name} ("`; change it to find the heading without a list: start at `f"\n## {name}\n"`, the rest unchanged. Its callers pass `"Review lap"` and other titles; the headings after the change are exactly those titles.
- Inline docstrings and comments of the test file (97, 150-151, 196, 243-244) lose their ids, naming the behaviour in words; the docstring at 196 keeps its `docs/supporting/reviewer-route-removal/plan.md` path.
- What stays in `claude/tests/test_host_layer.py` (brief 5's re-pin, brief 1's deletion): `ADDENDUM` (187-192) holds its lean ids, same meaning, as brief 5 wrote it; the line `assertNotIn("**RULE-3 The reviewer** is Codex, run read-only", text)` (227) is the old wording that test keeps. Do not edit either. `class CharterCitations` (295-301) is gone by brief 1; if still present, a blocker, not yours.
- Leftover check, after the suites: `git grep -nE 'RULE-[0-9]+' -- claude/agents/amc-checker.md claude/reference/host-claude.md claude/tests/test_host_layer.py` returns only `ADDENDUM`'s lines and the `assertNotIn` line. A hit in another file is a blocker in your report, never edited.
- No test weakened, skipped or deleted beyond those this brief names; `host-claude.md` must keep every non-id word the tests assert (the Review lap phrases at 205-212, the Clear counts, the boundary kinds).
- Probes: set `TMPDIR` under `~/Projects/amc-probes/` and remove it after (`AGENTS.md` → `## Commands`). The ignored baseline failure `StatusCommand.test_revision_tracks_head_independently_of_working_tree` needs a git checkout; it is not yours.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py`, in `files`: the checker's "Tag each note" bullet (`AgentReplies`), the `## Scratch` heading (`SmallItems`), heading lookup (`ReviewLap.section`), `ADDENDUM` and the old reviewer wording (`ReviewLap`), and `CharterCitations` until brief 1 deletes it.
- `common/tests/test_amc_check.py`, `claude/tests/test_usage.py`, `claude/tests/test_amc_statusline.py`, `claude/tests/test_takeover.py`: hold ids in docstrings only, not these files' strings; other briefs' (6 to 10) files. Plan simulation 3 found no other test reading the checker or host file's ids.

## New names

none
