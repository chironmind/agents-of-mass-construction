---
type: brief
summary: Remove every RULE id and the "every rule cites its charter rule" promise from the three guides, say in words what each id meant, and add RULE-25's "each release is tried on other projects" to AGENTS.md.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [AGENTS.md, CLAUDE.md, claude/AGENTS.md]
test: "mkdir -p ~/Projects/amc-probes/b3 && { TMPDIR=~/Projects/amc-probes/b3 python3 -m unittest discover -s claude/tests && TMPDIR=~/Projects/amc-probes/b3 python3 -m unittest discover -s common/tests ; s=$?; rm -rf ~/Projects/amc-probes/b3; [ $s -eq 0 ] && ! git grep -nE 'RULE-[0-9]+|RULE id|cites the charter rule' -- AGENTS.md CLAUDE.md claude/AGENTS.md ; }"
status: merged
---

# Remove rule citations from the guides

## Task

In `AGENTS.md`, `CLAUDE.md` and `claude/AGENTS.md`, remove every `RULE-<n>` id and every `(RULE-…)` list in a heading; where a line relies on a rule, say it in words. Remove the promise that every plugin rule cites a charter rule. Add one sentence to `AGENTS.md` → "How changes are made": each release is tried on other projects.

## Context

Scope: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Rule ids", "Lean charter". The lean charter (brief 5) renumbers rules, so ids in guides would go stale. Counts now: `AGENTS.md` 22, `CLAUDE.md` 4, `claude/AGENTS.md` 16 (`git grep -oE 'RULE-[0-9]+' -- <file>`).

Edits (line numbers are hints; search the words):
- `AGENTS.md` 16: the last sentence of the intro under `# AGENTS.md — AMC (agents-of-mass-construction)`, "Every rule in the plugin cites the charter rule it serves.", goes.
- `AGENTS.md` 11: "permit an independent same-vendor reviewer under RULE-3 when usage blocks the preferred reviewer": say "under the charter's reviewer rule" or drop the id with the clause unchanged in meaning; do not reword the clause otherwise.
- `AGENTS.md` headings at 18, 46, 148, 218 carry `(RULE-…)` lists: drop each list, keep the heading text. Section keys strip those lists (`tools/backlog.py` `_heading`, 85-86), so no reference breaks.
- `AGENTS.md` 46-: add to `## How changes are made` the sentence "Each release is tried on other projects." (the last sentence of the charter rule "The plugin is built with its own process" in `common/CHARTER.md`; it moves here, plan `### The lean charter`, the moves table). Put it after the intro paragraph or as a closing bullet. Afterwards `grep -n "tried on" AGENTS.md CLAUDE.md claude/AGENTS.md` hits once.
- `AGENTS.md` inline ids (71, 81-86, 100, 152, 243, 261-269): rewrite as words, e.g. "(RULE-37)" after the edit rule is "(each edition's vendor edits its own area)" only if the sentence needs it, else delete. Line 152, "RULE-24's wording changes at the maintainer's charter sitting (B17)": say "the proposals rule's wording changes at the maintainer's charter sitting (B17)". Line 243, "AMC's charter asks for this section (RULE-35)": inside the `<!-- AMC:START -->` to `<!-- AMC:END -->` block (232-271); the 7 ids inside the block go too. Keep both markers and do not touch the `AMC:DELIVERABLE` block (233-238).
- `CLAUDE.md` 16, 24, 31, 37: remove the ids; keep each sentence's meaning ("the release (RULE-25)" → "the release"; "(AMC's RULE-35)" → "(AMC's own rule that the repo says how it is built)").
- `claude/AGENTS.md` 11: drop the sentence "Every rule in the plugin cites the charter rule it serves (`RULE-<n>`)." (keep the rest of the paragraph, starting with "Only the").
- `claude/AGENTS.md` 98-100: delete the whole bullet "A file in `claude/skills/`, … cites at least one existing RULE id of `common/CHARTER.md`; tests enforce this." The sentence "The addendum, `claude/CHARTER.md`, adds no rule." is true: keep it as its own bullet or its own sentence on the next one.
- `claude/AGENTS.md` headings 106, 291, 298 drop their lists; inline ids at 31, 38, 61, 68, 72, 82-83, 94, 104, 126, 130, 203 become words or go. Line 203 names `reference/host-claude.md` → "Clear"; keep that, drop ", RULE-27".
- Write no `RULE-<n>` id, no `(RULE-…)` list and no `RULE id` in these files afterwards, not even in prose. Keep unchanged the two `AGENTS.md` bullets under `## Backlog` → "Touches are section keys" (178-179: "a Markdown heading without its `(RULE-…)` list", "a charter's `RULE-<n>`, or a glossary's term"): they document the key form `tools/backlog.py` `_heading` and `_md_keys` still use, and Touches keep release 2's meaning until phase `backlog-and-records` (plan `### The Touches decision`).
- Leftover check, after the suites: `git grep -nE 'RULE-[0-9]+|RULE id|cites the charter rule' -- AGENTS.md CLAUDE.md claude/AGENTS.md` returns nothing (plan `### Leftover checks`, brief 3). `git grep -n RULE -- AGENTS.md CLAUDE.md claude/AGENTS.md` returns only those two `AGENTS.md` bullets.

Run notes: suites per plan `### Notes for the brief writers` ("Every brief"): `TMPDIR` under `~/Projects/amc-probes/`, removed after (`AGENTS.md` → `## Commands`). Baseline failure to ignore: `StatusCommand.test_revision_tracks_head_independently_of_working_tree` (needs a git checkout). Brief 1 (removing the `CharterCitations` tests) runs in parallel; the test `ReviewLap.test_the_removed_route_is_named_nowhere` (`claude/tests/test_host_layer.py`, 212-222) reads `claude/AGENTS.md` for forbidden words: keep none of `codex-review`, `codex-qualify`, `amc_codex_review`, `amc_codex_rpc`, `claude-app-server-v1`, `reviewer_cwd`. Until brief 1 merges, `CharterCitations` in both suites may fail on the removed bullet; that is expected and is not a failure of this brief.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` → `CharterCitations` (273-301): requires files in `claude/` folders to cite RULE ids; it reads the folders, not the three guides (checked by search: no test reads a guide's ids). Brief 1 deletes it.
- `claude/tests/test_host_layer.py` → `ReviewLap.test_the_removed_route_is_named_nowhere` (212-222): reads `claude/AGENTS.md` for forbidden words only; stays passing.
- `common/tests/test_deliverables.py` (142-201): writes its own `AGENTS.md` fixtures between `AMC:START` and `AMC:END`; does not read this repo's guide; keep the markers.

Search run from `~/Projects/amc`: `git grep -nE "AGENTS\.md|CLAUDE\.md" -- '*test*'`; no test reads `AGENTS.md` or `CLAUDE.md` of this repo for ids. No test file added to `files`.

## New names

none
