---
type: log
summary: Pre-review gate of phase-4/brief/remove-the-controller-and-brief-parameters-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): G1-1 is blocking, as the checker tagged it, and goes to a fresh writer as send-back 1. The minor note G1-2 goes with it and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/scripts/amc_context.py (grep and lines 105-125, 248-262, via git grep and sed), grep hits in codex/, wave-4 sibling briefs' `test:` lines (grep only)

Extra checks: wave 4, title and `files` match the plan row 300. It is the only brief in its wave and creates nothing (`## New names` is none). The source claims check out. `Context.branch` is at :113-120 with the `brief` refusal. `boundary` has the `controller_pid` line at :256 and `start` takes `controller`. `import os` inside `boundary` is used only by that line. The only caller found outside `codex/` is `amc_check.py:1136`, and Codex's `amc_run.py:65` and `:709` still pass `'placeholder'` and `controller=True` until Codex's change, as the brief's start condition expects.

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md:10 — The `test` command ends `... && python3 -m unittest discover -s codex/tests; rm -rf <dir>`. The `;` makes the command's exit status that of `rm -rf`, which is always 0, so a failed signature assert, suite, `claude plugin validate`, backlog check or Codex suite still exits 0. Evidence: code path (shell semantics). The gate and build stage prove "done" with this test, so it would pass without the task. The sibling phase-3 briefs avoid this with `rc=$?; rm -rf $D; exit $rc`. Origin: new in this work. — Capture the status and exit with it: `...; rc=$?; rm -rf ~/Projects/amc-probes/remove-the-controller-and-brief-parameters-and-sweep-the-phase; exit $rc`.

G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md:10 — The plan (`## Waves`, Wave 4, row 5) says the brief's `test` runs the suites and then S1 to S5. The brief's `test` runs only the signature assert and the suites. S1 to S5 are a manual last step (`:33-38`), so the machine check never sees a leftover hit. Evidence: code path (compare plan :290 with the brief's `test`). Origin: new in this work. Risk: the sweep's pass or fail is never proved by the `test`. — Either add S1 and S2 as `! git grep ...` checks that exclude the allowed lines, or state in `## Task` that the sweep is reported in `unsettled:` and not proved by `test`. The plan's wording could also be aligned.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 and G1-2 are reported resolved and no new note is raised; no note of this subject is open. Orchestrator evidence: `bash -n -c` on the full `test` value at this commit exits 0. The checker records that the brief still differs from the plan's Wave 4 text (`test` runs S1 to S5) and that the brief states and justifies the difference (only S3 is exact; S1, S2, S4 and S5 hits are judged and reported in `unsettled:`); it goes to the review lap as it is.

Round 2 recheck: both notes resolved, no new note.

- G1-1: the `test` command now ends `...; rc=$?; rm -rf ~/Projects/amc-probes/remove-the-controller-and-brief-parameters-and-sweep-the-phase; exit $rc`, so the command exits with the status of the last check. I extracted the value, unescaped it, and `bash -n` parsed it. The new `! git grep -q ... && python3 -m unittest ...` link is also correct: a hit makes `!` return 1 and stops the chain, and the status is captured by `rc`.
- G1-2: the `## Task` now says leftover hits are reported in `unsettled:`, and a new `## Context` bullet says only S3 is proved by `test` and why S1, S2, S4 and S5 are not. S3 is now a `! git grep -q` check in `test`. The brief still differs from the plan's Wave 4 row 5, which says `test` runs S1 to S5, but the brief states and justifies the difference, so I treat the note as settled.

Evidence for the S3 pattern: at the current phase branch HEAD it still matches `codex/` (amc_host.py:105, amc_preflight.py:16, amc_review.py:18/339/352/354, amc_review_session.py:247/398/412/555/616/618, amc_run.py:65/709, and test_review_policy.py:12 and test_review_sessions.py:14). These are the Codex-side lines the brief says Codex's change removes, and the brief depends on that change landing first. This is expected, not a defect in the brief, but `test` will fail until Codex's change is in.

read: diff, plan.md lines 279-291, plan.md line 129 grep

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1's minor finding
- Disposition (orchestrator, 2026-11-24): pass. This brief's part of review finding L1-2 (minor, fixed now by the owner's standing answer at intake, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`) is reported resolved and no new note is raised; no note of this subject is open.

The part of L1-2 that falls on this brief is resolved. The diff adds wave 1's `"continued reviewer session"` entry to S2's allowed list. It names `common/tests/test_common_layer.py` and the `gone` tuple of `TemplatesFollowReviewRules.test_review_templates`, and it marks the entry as wave 1's and kept as it is.

The stated count of "13 lines in 10 files" matches the allowed list, which has 13 lines across 10 files. The entry matches S2's pattern (`continued review`, case-insensitive) and agrees with wave 1's brief and the plan's leftover check. It is absent from the `git grep` at HEAD only because wave 1 has not been built yet. I did not check wave 3's own S2 instruction, which belongs to the other brief. The diff brings in no new problem.

read: diff, plan.md (lines 120-140), wave-1 brief (lines 50-62), git grep of S2's pattern at HEAD

notes:
L1-2 [minor] resolved

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: RULE-16 correction (`321df538`: the test's S3 step runs the plan's S3 pattern)

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md (lines 146-152 and 289-291)

The new step's pattern matches the plan's S3 pattern once the frontmatter is decoded. Only the S3 step and the `status` line changed. I ran the decoded search with `-n` in the worktree. It printed nothing and exited with 1, which means no match.

pass
