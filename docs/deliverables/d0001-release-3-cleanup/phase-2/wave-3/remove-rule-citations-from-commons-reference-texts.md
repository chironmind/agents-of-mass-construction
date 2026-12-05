---
type: brief
summary: Remove every RULE id and `(RULE-…)` heading list from common's reference texts and common/PROPOSALS.md, turning inline mentions into words; no test pins them.
phase: 2
wave: 3
model: sonnet
effort: medium
depends_on: [wave-2/write-the-lean-charter-and-its-claude-addendum]
files: [common/reference/readiness.md, common/reference/risk-questions.md, common/reference/session.md, common/reference/settings.md, common/reference/stage-common.md, common/reference/stages/briefs.md, common/reference/stages/build.md, common/reference/stages/intake.md, common/reference/stages/merge.md, common/reference/stages/plan.md, common/reference/stages/spec.md, common/PROPOSALS.md]
test: "mkdir -p ~/Projects/amc-probes/b6 && rc=0; export TMPDIR=~/Projects/amc-probes/b6; python3 -m unittest discover -s common/tests || rc=1; python3 -m unittest discover -s claude/tests || rc=1; python3 -m unittest discover -s codex/tests || rc=1; python3 -m unittest discover -s tools || rc=1; rm -rf ~/Projects/amc-probes/b6; [ $rc -eq 0 ] && ! git grep -nE 'RULE-[0-9]+' -- common/reference common/PROPOSALS.md"
status: merged
---

# Remove rule citations from common's reference texts

## Task

In the 12 files, remove every `RULE-<n>` id: delete each trailing `(RULE-…)` list (heading or sentence) and turn each id used inside a sentence into words. Change nothing else.

## Context

- Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`, "Rule ids" (ids leave the plugin's texts) and "Lean charter". Plan: `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `### Where the ids are`, `### Notes for the brief writers` (briefs 6 to 10), `### Leftover checks`.
- Count now (`git grep -cE 'RULE-[0-9]+'`): `stage-common.md` 72, `session.md` 27, `merge.md` 19, `settings.md` 18, `intake.md` 16, `plan.md` 16, `build.md` 13, `spec.md` 13, `briefs.md` 12, `readiness.md` 4, `risk-questions.md` 4, `common/PROPOSALS.md` 3 ids on 2 lines: the summary (line 3) and line 10. 36 sit outside a `(RULE-…)` list: find them with `git grep -nE 'RULE-[0-9]+' -- common/reference common/PROPOSALS.md | grep -vE '\((RULE-[0-9]+(, )?)+\)'`.
- Inline mentions: read the sentence and say the rule in words, from the lean `common/CHARTER.md` (written by brief 5, merged first; the approved old-to-new mapping is brief 5's report table in the phase-2 wave-2 records, and the charter's rule names). Where the mention names a rule only to justify, drop it. A reference to the charter by rule (e.g. "RULE-16 change", "a RULE-16 question") becomes the thing itself ("a change to an approved document").
- Heading lists: `## Changes to approved documents (RULE-16)` becomes `## Changes to approved documents`. Section keys strip a heading's `(RULE-…)` list (`tools/backlog.py` 85-86; `headings` in `common/tests/test_common_layer.py` 37-39), so no `` `file` → "section" `` reference elsewhere breaks. Never rename a heading beyond removing the list.
- `common/reference/readiness.md`: keep the phrase "That legacy\nfield name" exactly as it is; `common/tests/test_common_layer.py` `OnePolicy.test_no_legacy_review_path_is_left` (64-71) excludes only that line break form.
- `common/reference/session.md`: brief 5 adds the indexed tree to `## Setup` and is merged first; remove ids from its text too, leave its content.
- Do not edit `common/CHARTER.md`, either glossary, `codex/` or any file outside `files`. A hit elsewhere is a blocker in your report, never edited.
- Leftover check, last: `git grep -nE 'RULE-[0-9]+' -- common/reference common/PROPOSALS.md` returns nothing (plan → `### Leftover checks`, brief 6). Other hits in your worktree, for a wave-3 sibling's files, are expected.
- Write `common/PROPOSALS.md`'s summary without "(RULE-24)". Reword line 10, "RULE-24's sentence naming this file changes at the …", to "the charter's sentence naming this file", keeping its meaning (as brief 9 does for `claude/PROPOSALS.md`).
- No test weakened, skipped or deleted. Use `TMPDIR=~/Projects/amc-probes/b6` for suites and remove it after (`AGENTS.md` → `## Commands`).
## Tests that pin this behaviour

none: no test pins these ids (plan simulations 1 and 3: with ids removed, common, Claude and Codex suites pass). Searched `git grep -nE 'reference/|PROPOSALS'` over `common/tests`, `claude/tests`, `tools`: `common/tests/test_common_layer.py` reads these files only for section references, `$ARGUMENTS`, the legacy words in `readiness.md` and heading keys; `common/tests/test_deliverables.py` 18-21 and 101 and `common/tests/test_amc_check.py` 181-202 read them without pinning ids except the `(RULE-24)` / `(RULE-32)` in test docstrings, which brief 7 changes.

## New names

none
