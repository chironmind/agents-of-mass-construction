---
type: log
summary: Orchestrator triage of the phase 2 brief set's reviews - laps 1 to 3's blocking findings were fixed and lap 4 found them resolved; lap 4's one minor finding is fixed on the owner's standing answer, with no further lap; nothing is deferred or accepted.
---

# Triage: phase 2 briefs

The fenced record below binds the latest lap, lap 4. Lap 1's pass is kept as written; its record bound `lap-1.md` (sha256 `dc384970e118259ee41ee61aa96a8e963cf44c15f144b2b9b65cf95604c155fd`) and is in this file's history at 7d0affaf.

## Lap 1

One triage pass by the orchestrator, 2026-11-23, over the six open findings of `lap-1.md`. Each severity is the reviewer's and is not changed. The session read the lines each finding names before this pass.

- L1-1 (BLOCKING) stands as blocking and is fixed. Read in `phase-2/wave-1/remove-rule-citations-from-the-guides.md` line 10: the `test` runs the two suites, then `; rm -rf ~/Projects/amc-probes/b3; git grep -nE 'RULE-[0-9]+|RULE id|cites the charter rule' -- AGENTS.md CLAUDE.md claude/AGENTS.md` with no `!`, so its status is the search's: failure once no id is left, success while ids remain, and the suites' status is lost.
- L1-2 (BLOCKING) stands as blocking and is fixed. Read in `phase-2/wave-1/write-codex-handoff-1.md`: line 38 says Codex's suite "passes before and after", while line 28 says `References.test_shared_named_actions_and_host_rules_are_defined` fails from brief 5's merge, and Codex starts only after that merge.
- L1-3 (BLOCKING) stands as blocking and is fixed. Read in the same brief, line 10: the `test` starts `cd ~/Projects/amc`, the main checkout, where the handoff the builder writes in its worktree does not exist until the brief merges.
- L1-4 (BLOCKING) stands as blocking and is fixed. Read in `phase-2/wave-1/remove-the-rule-citation-tests.md` line 10: `rc=$?` is taken after the suites and before the leftover `git grep`, and the command ends `exit $rc`, so the search's result never decides the outcome.
- L1-5 (BLOCKING) stands as blocking and is fixed. Read in `phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md` line 10: the chain ends `; rm -rf ~/Projects/amc-probes/b5`, so the command's status is the clean-up's.
- L1-6 (BLOCKING) stands as blocking and is fixed. Read in `phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md` lines 10 and 31: the tools suite runs with its output hidden and outside `rc`, on the ground that `StatusCommand.test_revision_tracks_head_independently_of_working_tree` fails in the tools suite. That test is in `common/tests/test_amc_check.py` (line 591), not in the tools suite, and the plan ignores it only for its simulations in a copy that is not a git checkout (`phase-2/plan.md`, the paragraph on simulations); a build worktree is a git checkout. The brief's own round-1 gate note (G1-1 of `supporting/gates/phase-2/brief/remove-rule-citations-from-commons-reference-texts.md`) carried the wrong suite name, and the round-2 fix followed it. The fix includes the tools suite in the result and corrects line 31.

Each origin is new functionality: the reviewer calls each a new defect of this brief set. Five briefs changed, each by a fresh writer with its findings, then its gate (a recheck). Lap 2 found all six resolved. No finding was deferred or accepted.

## Lap 2

One triage pass by the orchestrator, 2026-11-23, over the two open findings of `lap-2.md`; lap 1's six are RESOLVED there. Each severity is the reviewer's and is not changed. The session read the lines each finding names before this pass.

- L2-1 (BLOCKING) stands as blocking and is fixed. Read in `phase-2/wave-1/write-codex-handoff-1.md`: the `test` (line 10) checks only that the handoff's first lines hold `type: log`; its other commands run `backlog.py check` and print two counts over `codex/`, so a handoff with only that header passes, while lines 24-40 require its purpose and order, the expected failure, the searches with their results, and the boundaries.
- L2-2 (BLOCKING) stands as blocking and is fixed. Read in `phase-2/wave-3/remove-rule-ids-from-the-backlog.md`: the `test` (line 10) runs `backlog.py check` and the tools suite only; the leftover check at lines 48-49 runs "after the test" and is not part of it, and line 53 says no test reads `docs/BACKLOG.md`'s wording, so unchanged ids pass.

Each origin is unknown, as the reviewer says. Each brief went to a fresh writer with its finding, then its gate (a recheck). Lap 3 found both NOT RESOLVED. No finding was deferred or accepted. Lap 2's record bound `lap-2.md` (sha256 `7eb67689fed23fe8e6fe7b2950ae2436aaf42cdad584f87d648dde17c7eb47e4`) and is in this file's history at cd5381b7.

## Lap 3

One triage pass by the orchestrator, 2026-11-23, over the four open findings of `lap-3.md`. Each severity is the reviewer's and is not changed. The session read the lines each finding names before this pass.

- L2-1 (BLOCKING, NOT RESOLVED in lap 3) and L3-1 (BLOCKING) are one defect: the reviewer names L3-1 the incomplete fix of L2-1. Read in `phase-2/wave-1/write-codex-handoff-1.md`: the `test` (line 10) checks eight strings anywhere in the handoff, so a partial handoff that holds them as isolated phrases passes without the start conditions, the boundaries, the validation commands or each search's current and allowed results. Both stand as blocking and are fixed together: the brief gives the handoff's required lines word for word, and the `test` checks those lines and re-runs each search to check the count the handoff states.
- L2-2 (BLOCKING, NOT RESOLVED in lap 3) and L3-2 (BLOCKING) are one defect: the reviewer names L3-2 the incomplete fix of L2-2. Read in `common/scripts/amc_check.py` (`parse_frontmatter_text`, about line 288): a quoted frontmatter value keeps everything between its quotes and nothing is unescaped, as `docs/BACKLOG.md` → B57 ("Quoted frontmatter values are not unescaped") records. The `test` of `phase-2/wave-3/remove-rule-ids-from-the-backlog.md` carries `\"` inside its awk program, so the command run as parsed is not the one the writer proved. Both stand as blocking and are fixed together: the `test` holds no escaped quote.
- The orchestrator found the same defect in two briefs outside lap 3's scope, by `grep -l 'test: ".*\\"'` over the phase's briefs: `phase-2/wave-1/stop-the-backlog-check-reading-touches.md` (its leftover pattern carries `\"Touches\"`; GNU grep still matches it but warns of a stray backslash) and `phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md` (its `[ \"$(…)\" = 0 ]` compares a string that holds the backslash-quotes, so it fails on correct work). Each goes to a fresh writer with that evidence, under L3-2's id, then its gate. These are not reviewer findings; the next lap reviews them through the fix diff.

Origins: L2-1 and L2-2 unknown, as the reviewer said in lap 2; L3-1 and L3-2 incomplete earlier fix, as the reviewer says. Four briefs go to fresh writers, then their gates (rechecks). While laps remain the fixes are reviewed in the next lap (3 of 5 used). No finding of this subject is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.

## Lap 4

One triage pass by the orchestrator, 2026-11-23, over the one open finding of `lap-4.md`; lap 3's four findings (two defects) are RESOLVED there, and the raw verdict is ready. The severity is the reviewer's and is not changed. The session read the lines the finding names before this pass.

- L4-1 (MINOR) stands as minor and is fixed now, not deferred, by the owner's standing answer at intake (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). Read in `phase-2/wave-1/write-codex-handoff-1.md` line 46: the required search line for `exclude_archives` says `after: 0 if removed, else the unchanged hits`; `git grep -n exclude_archives -- codex` gives 19 lines now, and four of them (`codex/README.md` 35 and 39, `codex/demo/permissions.toml` 3, `codex/reference/host-codex.md` 546) are in the demo text the same handoff has Codex remove, so keeping the setting leaves 15. The brief goes to a fresh writer with the finding, then its gate (a recheck). As a `fixed` row on the owner's answer it takes no further lap and is reported as not re-reviewed. Origin: new functionality, as the reviewer says (new in lap 3's fix).

The fix was committed in 535ce40a (gate round 6 of `supporting/gates/phase-2/brief/write-codex-handoff-1.md`). Lap 3's record bound `lap-3.md` (sha256 `b6bf1ab2b1b8bfb0fa148290b904d9cf64d4bcedf7785f89f8f3409ca21361ed`) and is in this file's history at 509c1def; the record below binds lap 4.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md"
  },
  "review": {
    "path": "docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-2/briefs/lap-4.md",
    "sha256": "aee7b32ef7af63ac03faaf8e6c697be29011a7b6cb03aa7361687af1f6831c4c"
  },
  "findings": [
    {
      "id": "L4-1",
      "severity": "MINOR",
      "disposition": "fixed",
      "origin": "new functionality",
      "decision": "docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md",
      "fix_commit": "535ce40af7a9c3c2f129b96f07b45d6db71cecf6"
    }
  ]
}
```
