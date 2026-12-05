---
type: brief
summary: Write phase 2's Codex handoff 1, the log note Codex reads before it re-keys and cleans its side after the lean charter is approved, with each search, its hits now and the result allowed after.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [docs/deliverables/d0001-release-3-cleanup/phase-2/codex-handoff-1.md]
test: "f=docs/deliverables/d0001-release-3-cleanup/phase-2/codex-handoff-1.md && head -4 $f | grep -qx 'type: log' && grep -qxF -e '- Start: briefs 1 to 5 are merged on amc/d0001/phase-2, the owner has approved the charter wording at the wave 2 stop, no Claude brief is building, and git status is clean.' $f && grep -qxF -e '- Wave 3 starts only when the Codex change is committed on amc/d0001/phase-2, git status is clean, and the Codex suite and python3 tools/backlog.py check pass there.' $f && grep -qxF -e '- Validate: run the Codex suite with TMPDIR in a new folder under ~/Projects/amc-probes/, removed after (see Commands in AGENTS.md); run python3 tools/backlog.py check.' $f && grep -qxF -e '- Codex edits only codex/, .codex/ and its own record folders; no Claude brief builds while it works.' $f && grep -qxF -e '- Expected pre-adaptation failure: References.test_shared_named_actions_and_host_rules_are_defined, from the merge of brief 5; record it in the commit message; the full Codex suite passes after the adaptation.' $f && grep -qxF -e '- The commit message gives each search below with its result, and says whether exclude_archives is kept or removed and what happened to the citation test.' $f && grep -qxF -e '- One handoff is enough: waves 1 and 3 need nothing from Codex; simulations 1 and 3 passed the Codex suite, 299 tests.' $f && grep -qxF -e '- Citation test References.test_shared_named_actions_and_host_rules_are_defined: removed, or kept only for the Codex addendum, as Codex judges.' $f && grep -qxF -e '- Re-key codex/CHARTER.md and codex/GLOSSARY.md to the approved lean charter, keeping the reviewer continuation and fallback.' $f && grep -qxF -e '- Removed: codex/demo/permissions.toml; demo/permissions.toml in HOST_FILES of codex/scripts/amc_package.py; in codex/README.md the two paragraphs on the demo profile and the deny profile; in codex/reference/host-codex.md Project files the paragraph on a demo with denied historical solutions.' $f && grep -qxF -e '- Allowed demo hits after: demo/rough-idea.md in SHARED_FILES of codex/scripts/amc_package.py; the demo run 5 notes in codex/reference/host-codex.md and the docstring of codex/tests/test_evidence.py; the owner-acceptance lines in codex/README.md and codex/reference/visuals.md.' $f && grep -qxF -e '- exclude_archives: Codex keeps or removes it; if removed, no hit remains and the suite passes.' $f && grep -qxF -e '- A mention of the demo profile left elsewhere by its removal is removed too.' $f && n=$(git grep -cE RULE-[0-9]+ -- codex .codex | wc -l) && grep -qxF -e '- search: git grep -cE RULE-[0-9]+ -- codex .codex | wc -l; now: '$n'; after: only files of the Codex addendum keyed by the lean charter ids' $f && n=$(git grep -ohE RULE-[0-9]+ -- codex .codex | wc -l) && grep -qxF -e '- search: git grep -ohE RULE-[0-9]+ -- codex .codex | wc -l; now: '$n'; after: only ids of the Codex addendum, each naming a lean rule that exists' $f && n=$(git grep -n RULE- -- codex/CHARTER.md codex/GLOSSARY.md | wc -l) && grep -qxF -e '- search: git grep -n RULE- -- codex/CHARTER.md codex/GLOSSARY.md | wc -l; now: '$n'; after: every remaining id names a lean rule that exists' $f && n=$(git grep -n -i demo -- codex | wc -l) && grep -qxF -e '- search: git grep -n -i demo -- codex | wc -l; now: '$n'; after: 9, the allowed demo hits above' $f && n=$(git grep -n exclude_archives -- codex | wc -l) && grep -qxF -e '- search: git grep -n exclude_archives -- codex | wc -l; now: '$n'; after: 0 if removed, else 15, the hits outside the demo text removed above' $f && n=$(git grep -n permissions.toml -- codex | wc -l) && grep -qxF -e '- search: git grep -n permissions.toml -- codex | wc -l; now: '$n'; after: 0' $f && python3 tools/backlog.py check"
status: merged
---

# Write Codex handoff 1

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-2/codex-handoff-1.md` (frontmatter `type: log`, a one-line `summary`): the note Codex reads before it changes `codex/` and `.codex/` for this phase. No other file changes; `codex/` and `.codex/` are read-only for you.

## Context

Source of every fact: `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `## Waves` → `### Codex handoff 1`; also `### The lean charter (brief 5)`, `### The owner's approval of the wording (intake Q15)`, `### Where the ids are (live areas)` (the `codex/` row) and `### What each simulation broke` (simulation 2, Codex). Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Constraints` (sequential-handoff rule), `## Decisions` → "Demo logic removed", "Rule ids", "Lean charter". Shape only: `docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md`. The handoff cites the plan by path and section heading, never line numbers into another document.

Line numbers below are the plan's "now" values; at ab81aad0 they hold. Re-run every search at HEAD and write what it returns; if a hit differs from the lines below, write what you find and name the difference in your final message.

### What the file holds
Frontmatter `type: log` and a one-line `summary`, then a title and these lines, each a whole line, word for word (the `test` checks each with `grep -qxF`). Facts: `plan.md` → `### Codex handoff 1`. The last six are the searches; `N` is the number the search prints when run from the worktree root at HEAD, and only `N` is the builder's. The searches are written without quotes so the `test` can hold them. Around the lines, give a short Why: the approved lean charter (`common/CHARTER.md`, one set of ids) replaces release 2's, Codex's ids then name other rules, the demo logic goes (`spec.md` → `## Decisions` → "Demo logic removed"), and `exclude_archives` is Codex's to judge.
```
- Start: briefs 1 to 5 are merged on amc/d0001/phase-2, the owner has approved the charter wording at the wave 2 stop, no Claude brief is building, and git status is clean.
- Wave 3 starts only when the Codex change is committed on amc/d0001/phase-2, git status is clean, and the Codex suite and python3 tools/backlog.py check pass there.
- Validate: run the Codex suite with TMPDIR in a new folder under ~/Projects/amc-probes/, removed after (see Commands in AGENTS.md); run python3 tools/backlog.py check.
- Codex edits only codex/, .codex/ and its own record folders; no Claude brief builds while it works.
- Expected pre-adaptation failure: References.test_shared_named_actions_and_host_rules_are_defined, from the merge of brief 5; record it in the commit message; the full Codex suite passes after the adaptation.
- The commit message gives each search below with its result, and says whether exclude_archives is kept or removed and what happened to the citation test.
- One handoff is enough: waves 1 and 3 need nothing from Codex; simulations 1 and 3 passed the Codex suite, 299 tests.
- Citation test References.test_shared_named_actions_and_host_rules_are_defined: removed, or kept only for the Codex addendum, as Codex judges.
- Re-key codex/CHARTER.md and codex/GLOSSARY.md to the approved lean charter, keeping the reviewer continuation and fallback.
- Removed: codex/demo/permissions.toml; demo/permissions.toml in HOST_FILES of codex/scripts/amc_package.py; in codex/README.md the two paragraphs on the demo profile and the deny profile; in codex/reference/host-codex.md Project files the paragraph on a demo with denied historical solutions.
- Allowed demo hits after: demo/rough-idea.md in SHARED_FILES of codex/scripts/amc_package.py; the demo run 5 notes in codex/reference/host-codex.md and the docstring of codex/tests/test_evidence.py; the owner-acceptance lines in codex/README.md and codex/reference/visuals.md.
- exclude_archives: Codex keeps or removes it; if removed, no hit remains and the suite passes.
- A mention of the demo profile left elsewhere by its removal is removed too.
- search: git grep -cE RULE-[0-9]+ -- codex .codex | wc -l; now: N; after: only files of the Codex addendum keyed by the lean charter ids
- search: git grep -ohE RULE-[0-9]+ -- codex .codex | wc -l; now: N; after: only ids of the Codex addendum, each naming a lean rule that exists
- search: git grep -n RULE- -- codex/CHARTER.md codex/GLOSSARY.md | wc -l; now: N; after: every remaining id names a lean rule that exists
- search: git grep -n -i demo -- codex | wc -l; now: N; after: 9, the allowed demo hits above
- search: git grep -n exclude_archives -- codex | wc -l; now: N; after: 0 if removed, else 15, the hits outside the demo text removed above
- search: git grep -n permissions.toml -- codex | wc -l; now: N; after: 0
```
Expected `N` at f665f0bd, in order: 51 (files), 296 (ids), 14, 19, 19, 2. The `test` re-runs each of the six searches and checks that the line states that same `N`. If a result differs, write what you run and name the difference in your final message. Plan facts, for the builder only: 296 ids in 51 files (295 in 50 under `codex/`, plus `.codex/config.toml` line 1); the 19 demo lines are in 6 files.

### Steps
1. Run each search at HEAD, compare with the "now" values above.
2. Write the file with the lines above, `N` filled in from step 1. The `test` fails on any other wording of them.
3. Leftover check: this brief removes nothing; none (plan → `### Leftover checks` has no row for it).

## Tests that pin this behaviour

none. The file is a record no test reads: `git grep -n "codex-handoff" -- common claude codex tools` finds nothing. The Codex test it names (`References.test_shared_named_actions_and_host_rules_are_defined`) pins Codex's citations, not this task.

## New names

- `docs/deliverables/d0001-release-3-cleanup/phase-2/codex-handoff-1.md`: Codex handoff 1 for phase 2, a `type: log` note listing what Codex changes, each with search, hits now and allowed result after.
