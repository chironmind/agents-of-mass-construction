---
type: brief
summary: Remove every rule id and the "demo project" row from both plugin glossaries, and reword the rows that contradict the approved lean charter (deferral, reviewer, legacy paths, token use, deliverable context).
phase: 2
wave: 3
model: opus
effort: medium
depends_on: [wave-2/write-the-lean-charter-and-its-claude-addendum, wave-1/remove-the-rule-citation-tests]
files: [common/GLOSSARY.md, claude/GLOSSARY.md]
test: "mkdir -p ~/Projects/amc-probes/b11 && TMPDIR=~/Projects/amc-probes/b11 python3 -m unittest discover -s claude/tests; rc=$?; rm -rf ~/Projects/amc-probes/b11; test $rc -eq 0 && ! git grep -nE 'RULE-[0-9]+|demo project' -- common/GLOSSARY.md claude/GLOSSARY.md"
status: merged
---

# Fix the plugin glossaries to match the lean charter

## Task

Edit `common/GLOSSARY.md` and `claude/GLOSSARY.md` so they hold no rule id, no "demo project" row, and nothing that contradicts the approved lean charter. Rename or remove no other term.

## Context

- Plan: `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `### Notes for the brief writers`, the "Brief 11" note, and `### Leftover checks`, row 11 (search `RULE-[0-9]+`, `demo project` over both glossaries; nothing stays). Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`: "Minor findings always fixed (release 3)", "Lap rule (release 3)", "Reviewer", "Lean charter", "No compatibility with earlier releases", "Rule ids".
- The charter to match is the approved lean charter, already merged on this branch: `common/CHARTER.md` and `claude/CHARTER.md` (brief 5's output). Read both whole before editing. Release 2's wording is gone from them; where a row and the charter differ, the charter wins. Do not edit either charter.
- Ids: `common/GLOSSARY.md` has 79, `claude/GLOSSARY.md` 8 (84 outside a trailing id list, from the plan's table). Delete every trailing `RULE-n` sentence and every inline `(RULE-n)` or `RULE-n to RULE-m`. Where a row means a rule (stage's "The spec is revisited only under RULE-16"; deliverable context's "(RULE-5, RULE-22)"), say it in words, e.g. "only by a change to an approved document". Do not replace ids with the lean ids.
- Intro sentences to rewrite: `common/GLOSSARY.md`, 3-5 ("Where a term comes from a rule in `common/CHARTER.md`, the rule's id is given.") and `claude/GLOSSARY.md`, 3-5 (same promise, adding the addendum). Keep the rest of each intro.
- Rows to delete: `common/GLOSSARY.md` → "demo project" (21).
- Rows contradicting the lean charter, to reword by what the approved charter says (read it; do not guess), no term renamed or removed:
  - Deferral rows, `common/GLOSSARY.md`: candidate issue (12), checker note (16), finding (24), follow-up lap (25), known issue (33), known issues list (34), readiness policy (45), triage (46), outcome (39, "policy deferral"). The lean charter fixes every finding, blocking or minor; a finding stays open only by the owner's recorded decision on that finding, which puts it on the known issues list. Drop "policy-deferred", "Other notes are recorded and deferred", "Policy-deferred issues and bookkeeping cause no lap", "blocker" severity tests and policy deferral vs owner acceptance. Keep the lap definition (five laps; from the third a lap checks only earlier findings and the fix's diff) as the charter words it, and the readiness policy's role only as far as the charter keeps it.
  - Reviewer (47) and reviewer session (54): `common/GLOSSARY.md` drops "Required in v1" and any fallback or retained-session wording. Reviewer: the other provider (Codex in the Claude edition, Claude in the Codex edition). Reviewer session: as the charter states it; `claude/CHARTER.md` states this edition's reviewer (a fresh read-only Codex session each lap, no fallback, no continued session). A common row stays edition-neutral, so a "fresh session each lap" claim only if `common/CHARTER.md` makes it.
  - Legacy paths: closeout (18, `docs/phase-<N>/closeout.md`), decision record (20), gate record (27), handoff note (28), outcome, `common/GLOSSARY.md`; design (22), `claude/GLOSSARY.md` design artifact (11, "`docs/design/` in the legacy layout"). Name the one layout the charter and `common/reference/session.md` → `## Setup` give; drop legacy-layout mentions. Take the paths from there, not from memory.
  - Progress (43): drop "its token use" (progress keeps window meters, shows no token use on every call). Also read run, usage gate, settings file (55; its ids list and any removed setting such as `review_fallback`, checked against `common/defaults.json`), stage (57), stop (59), status (58), risk check, risk questions (49; "updated at each release" is `claude/AGENTS.md` → "At each new Claude Code or Codex release") and the `claude/GLOSSARY.md` rows status line, clear, progress page against the charter and fix only a real contradiction.
  - `## Deliverable context` (67-73): drop "A legacy project without an index is implicitly d0001 and is read without migration" (no compatibility with earlier releases; one layout) and the ids; keep what the charter keeps (stable ID, index hash, fixed paths, branch names, fresh intake/spec, independent phase numbering, no authorizing of a new scope by prior approvals).
- Pinning: only `claude/tests/test_host_layer.py` → `ReviewLap.test_the_removed_route_is_named_nowhere` (212-222) reads a glossary: it fails if `claude/GLOSSARY.md` contains `codex-review`, `codex-qualify`, `amc_codex_review`, `amc_codex_rpc`, `claude-app-server-v1` or `reviewer_cwd`. Introduce none.
- `docs/GLOSSARY.md` (the project's) and the terms stay as they are; the test file names no row. Use only the glossaries' existing terms; add no term.
- Keep the table sorted as it is (the "reviewer session" row sits after "send-back"; leave order). Keep rows terse (agents read them). The `tools/test_backlog.py` use of `codex/GLOSSARY.md` is its own fake data; nothing to do.
- Run the leftover check after the suite, over these two files only: `git grep -nE 'RULE-[0-9]+|demo project' -- common/GLOSSARY.md claude/GLOSSARY.md` must return nothing. A hit elsewhere is a blocker in the report; edit nothing else. Also report, per reworded row, the charter text it now matches (heading or rule name, not a lean id number that may move).
- `TMPDIR` is under `~/Projects/amc-probes/` and removed after (`AGENTS.md` → `## Commands`).

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` → `ReviewLap.test_the_removed_route_is_named_nowhere`: forbids six old review-route words in `claude/GLOSSARY.md`. No test reads `common/GLOSSARY.md` for content; the `CharterCitations` class that read both glossaries (273-301) is removed by brief 1. `common/tests` and `tools` read neither glossary's words (searched `git grep -n GLOSSARY` over `common/tests`, `claude/tests`, `tools`). The test file is not changed, so it is not in `files`.

## New names

none
