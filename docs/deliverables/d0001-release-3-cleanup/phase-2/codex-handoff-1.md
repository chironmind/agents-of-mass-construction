---
type: log
summary: Codex handoff 1 for phase 2 (lean charter): what Codex changes in codex/ and .codex/ after the charter is approved, each with its search, hits now and allowed result after.
---

# Codex handoff 1

Source: `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → `## Waves` → `### Codex handoff 1`; also `### The lean charter (brief 5)`, `### The owner's approval of the wording (intake Q15)`, `### Where the ids are (live areas)` and `### What each simulation broke`. The hits below were re-run at the HEAD of `amc/d0001/phase-2` when this note was written.

## Why

The approved lean charter (`common/CHARTER.md`, one set of ids) replaces release 2's, so Codex's ids then name other rules. The demo logic goes (`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Demo logic removed"). `exclude_archives` is Codex's to judge.

## Order and scope

- Start: briefs 1 to 5 are merged on amc/d0001/phase-2, the owner has approved the charter wording at the wave 2 stop, no Claude brief is building, and git status is clean.
- Wave 3 starts only when the Codex change is committed on amc/d0001/phase-2, git status is clean, and the Codex suite and python3 tools/backlog.py check pass there.
- Validate: run the Codex suite with TMPDIR in a new folder under ~/Projects/amc-probes/, removed after (see Commands in AGENTS.md); run python3 tools/backlog.py check.
- Codex edits only codex/, .codex/ and its own record folders; no Claude brief builds while it works.
- Expected pre-adaptation failure: References.test_shared_named_actions_and_host_rules_are_defined, from the merge of brief 5; record it in the commit message; the full Codex suite passes after the adaptation.
- The commit message gives each search below with its result, and says whether exclude_archives is kept or removed and what happened to the citation test.
- One handoff is enough: waves 1 and 3 need nothing from Codex; simulations 1 and 3 passed the Codex suite, 299 tests.

## What Codex changes

- Citation test References.test_shared_named_actions_and_host_rules_are_defined: removed, or kept only for the Codex addendum, as Codex judges.
- Re-key codex/CHARTER.md and codex/GLOSSARY.md to the approved lean charter, keeping the reviewer continuation and fallback.
- Removed: codex/demo/permissions.toml; demo/permissions.toml in HOST_FILES of codex/scripts/amc_package.py; in codex/README.md the two paragraphs on the demo profile and the deny profile; in codex/reference/host-codex.md Project files the paragraph on a demo with denied historical solutions.
- Allowed demo hits after: demo/rough-idea.md in SHARED_FILES of codex/scripts/amc_package.py; the demo run 5 notes in codex/reference/host-codex.md and the docstring of codex/tests/test_evidence.py; the owner-acceptance lines in codex/README.md and codex/reference/visuals.md.
- exclude_archives: Codex keeps or removes it; if removed, no hit remains and the suite passes.
- A mention of the demo profile left elsewhere by its removal is removed too.

## Searches

Run from the repository root.

- search: git grep -cE RULE-[0-9]+ -- codex .codex | wc -l; now: 51; after: only files of the Codex addendum keyed by the lean charter ids
- search: git grep -ohE RULE-[0-9]+ -- codex .codex | wc -l; now: 296; after: only ids of the Codex addendum, each naming a lean rule that exists
- search: git grep -n RULE- -- codex/CHARTER.md codex/GLOSSARY.md | wc -l; now: 14; after: every remaining id names a lean rule that exists
- search: git grep -n -i demo -- codex | wc -l; now: 19; after: 9, the allowed demo hits above
- search: git grep -n exclude_archives -- codex | wc -l; now: 19; after: 0 if removed, else 15, the hits outside the demo text removed above
- search: git grep -n permissions.toml -- codex | wc -l; now: 2; after: 0
