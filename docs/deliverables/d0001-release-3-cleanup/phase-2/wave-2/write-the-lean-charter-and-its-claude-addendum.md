---
type: brief
summary: Replace release 2's charter and Claude addendum with the lean charter (about 30 rules, 165 to 190 lines, numbered from 1) and its addendum, move RULE-22's indexed tree to session.md, re-pin the addendum test, and report each old rule's fate.
phase: 2
wave: 2
model: opus
effort: high
depends_on: [wave-1/remove-the-rule-citation-tests, wave-1/stop-the-backlog-check-reading-touches, wave-1/remove-rule-citations-from-the-guides]
files: [common/CHARTER.md, claude/CHARTER.md, common/reference/session.md, claude/tests/test_host_layer.py]
test: "mkdir -p ~/Projects/amc-probes/b5 && export TMPDIR=~/Projects/amc-probes/b5 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 tools/backlog.py check; s=$?; rm -rf ~/Projects/amc-probes/b5; exit $s"
status: merged
---

# Write the lean charter and its Claude addendum

## Task

Rewrite `common/CHARTER.md` as the lean charter and `claude/CHARTER.md` as its addendum, as the plan's `### The lean charter` says. Add RULE-22's indexed tree to `common/reference/session.md`. Re-pin `ADDENDUM` and its test in `claude/tests/test_host_layer.py`. Report each release-2 rule's fate. Draft the words yourself from the inputs; the owner approves them word for word at the stop after this wave.

## Context

Read first: the plan `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `## Approach` → `### The lean charter` and `### The owner's approval of the wording`; its `### Notes for the brief writers` → "Brief 5"; and `### Leftover checks`, row 5. The spec `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Lean charter", "Rule ids", "Demo logic removed", "Token report on demand" and "Reviewer". Inputs: intake Q1, Q2, Q4, Q10-Q12, Q15-Q18, Q26, Q27 (`docs/deliverables/d0001-release-3-cleanup/supporting/intake.md`); `docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md` → `## 1.` to `## 4.` and `## 7.`.

Charter form (the plan):
- `# AMC charter`; about 30 rules, 165 to 190 lines; numbered from 1 as `- **RULE-<n> <Name>.**` bullets, the form `tools/backlog.py` `_md_keys` (93-120) keys. Check by running `python3 tools/backlog.py check`.
- No sentence asks texts to cite ids or keeps ids from reuse (Q17).
- It keeps the audit trail, the staged process, independent review, the barriers.
- It states: purpose with the owner's barrier sentence (Q1); the test for what stays; minors always fixed (Q2) and the lap rule (Q18); "The plugin starts small" about what gets built, and that an idea needs no incident to be a backlog entry (Q26); the reviewer (Q4); one layout (Q27) and a one-commit start (Q10); progress keeps the three window meters and shows no token use on every call (Q11).
- It and the addendum name no demo tool, demo project or demo run.
- Leaves it: `## Not in v1`, `## v1 is done when`, RULE-26, RULE-18's "After the demo project" clause; the deferral sentences of RULE-11, 12, 13, 36; the fallback sentences of `## Why this exists`, RULE-3 and RULE-32; RULE-22's legacy tree and its legacy and byte rules; token use in RULE-28 and RULE-32 and the addendum's transcripts; the addendum's host transfer.

Addendum (`claude/CHARTER.md`): keys its entries by the lean ids; states this edition's reviewer: a fresh read-only Codex session each lap, no fallback, no continued session (`ADDENDUM`, `claude/tests/test_host_layer.py` 187-192 holds the old meaning). Codex's continuation and fallback are Codex's addendum's, not written here.

Moves (do each, then check as the column says; the table is in the plan's `### The lean charter`):
- RULE-22's indexed tree (`common/CHARTER.md` → `## Where records live`, the RULE-22 bullet "The layout shows the order of the work.", the code block after "New records resolve below fixed indexed roots:") goes to `common/reference/session.md` → `## Setup`, less the legacy tree; nothing else in `session.md` changes (brief 6 removes its ids later). The project/deliverable split is already there ("The spec, intake, design, risks, phase records, reviews, gates and decisions belong to this deliverable."). Check with three separate searches, each no hit, over `common/reference` and `claude/reference`: `git grep -n "wave-1/"`, `git grep -nF "<brief>.md"`, `git grep -nE "^  spec\.md$"` (the legacy tree's own line; the indexed tree has no such line).
- RULE-13's list: already `session.md` → "Asking the user", the bullet "One plain question per call". Read it.
- RULE-19's caps, RULE-29's values: `common/defaults.json` key `caps`; `common/reference/settings.md` → "The questions" (Document caps, Risk check); `common/reference/stage-common.md` → "Risk check". `git grep` them.
- RULE-31's models, RULE-34's host details: `claude/CHARTER.md` (old) and `claude/reference/host-claude.md` → "Models", "Design". Read.
- RULE-30: `claude/AGENTS.md` → "At each new Claude Code or Codex release". RULE-25: `AGENTS.md` → "How changes are made" (brief 3 adds "Each release is tried on other projects"); `grep "tried on"` over the guides must hit.

Test edit: in `claude/tests/test_host_layer.py`, re-pin `ADDENDUM` (187-192) and `ReviewLap.test_the_addendum_carries_the_approved_wording` (224-227) to the addendum's new reviewer entry, same meaning, lean ids. Keep the `assertNotIn` of the old wording `**RULE-3 The reviewer** is Codex, run read-only`. Change nothing else in the file (brief 8 removes the other ids there; `ReviewLap`'s docstring and `section` are its).

Leftover checks (plan row 5): over the two charter files, `git grep -n -iwE 'demos?'`, `git grep -n v1`, `legacy`, `never reused` each return none. Over the live areas (`common`, `claude`, `codex`, `tools`, `AGENTS.md`, `CLAUDE.md`, `docs/` less records), `-iwE 'demos?'` returns only the lines the plan lists under "Brief 5's whole-word hits"; any other hit is a blocker in your report, never edited.

Report (read by the gate's checker with both files): a rule-by-rule table of every release-2 rule (RULE-1 to RULE-37 of the old `common/CHARTER.md`, and the old addendum's rules) as lean rule `<n>`, moved (path → heading), or dropped (the decision). Also the line count of each file, and the Codex failure the plan names: `References.test_shared_named_actions_and_host_rules_are_defined` in `codex/tests/test_host_layer.py` fails from this merge until Codex's commit. Never edit `codex/`.

Run the suites with `TMPDIR` under `~/Projects/amc-probes/`, removed after. No test weakened, skipped or deleted. The Codex suite is not run here.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py`: `ReviewLap.test_the_addendum_carries_the_approved_wording` (`ADDENDUM` inside `claude/CHARTER.md`, the old wording absent); `ReviewLap.test_the_removed_route_is_named_nowhere` (215-222; forbids words in `claude/CHARTER.md`).
- `claude/tests/test_host_layer.py` `CharterCitations` and `common/tests/test_amc_check.py` `CharterCitations` pinned the charter's ids: brief 1 deletes them first, which is why this brief depends on it.
- `codex/tests/test_host_layer.py` `References.test_shared_named_actions_and_host_rules_are_defined` (54-58) reads `common/CHARTER.md` and fails after this brief; Codex's, never edited here.
- `tools/test_backlog.py` (`SectionKeys`, 203-218) uses a fake charter, not the real one; unaffected.

## New names

none
