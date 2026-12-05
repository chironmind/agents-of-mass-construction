---
type: log
summary: Pre-review gate of phase-1/brief/remove-readiness-and-status-leftovers: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): two minor notes, G1-1 and G1-2. Both go to a fresh writer and are fixed now, neither deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The session has not checked them against the draft's body; the writer does. The checker reports one read of `common/reference/readiness.md` refused by its host, so the draft's claims about that file's lines 88-90 and 93-94 are unchecked in this round; that file is not in its `Must read:` list, so the round is complete. No known-issues line is written.

Extra checks: (1) `wave` 3, the title and the six `files` match the plan's row for brief 5 exactly. (2) The brief has no wave mate, so nothing to compare. No design check applies.

I checked the brief against the plan, spec, glossaries and charter. I also ran a few read-only `git grep`/`sed` commands on `common/scripts/amc_readiness.py`, `amc_check.py`, `amc_context.py` and `test_readiness.py` to confirm the line claims. A last `sed` on `common/reference/readiness.md` was denied by the auto-mode classifier, so the 88-90 and 93-94 line claims are unchecked. The line-number claims I did check hold for `OLDER`, `allowed_parent`, the settlements block, `REVIEW_ROOT`, `DECISIONS`, `hasattr` and `status['review_policy']`. Those same claims also line up with the plan's S6, S7, S10 and S12 rows.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md:4 — Problem (code path, new in this work): the frontmatter summary says "after three handoff 1 searches", but Step 1 lists four commands. There is one each for S6 and S7 and two for S12, and the plan's S12 row also gives two. A builder or the next stage counting from the summary expects three and may skip one of the S12 searches. — Change the summary to name the searches by item ("the S6, S7 and S12 handoff 1 searches") or say four.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md:8 — Problem (code path, new in this work): the `test` command ends with `python3 tools/backlog.py check`, and S10 deletes `_saved_review_json`. The plan's brief-writer notes say brief 1 drops that Touches item from B21 so `check` still passes after the deletion. `depends_on` lists only brief 2 and brief 4, so brief 1 is not named, and the brief's text never says why `check` will pass. Wave order makes brief 1 merge first in practice, but a builder whose `check` fails has no stated cause or remedy. `docs/BACKLOG.md` is not in this brief's `files`. — Add `wave-1/remove-the-demo-tools` to `depends_on`, and add one sentence under S10 that brief 1 already dropped `_saved_review_json` from B21's Touches. A `check` failure naming it would then be a blocker for the report, not something to edit.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1 and G1-2 (the fixed draft was committed with the usage stop, `ef2fe37d`). The checker finds both resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

G1-1 and G1-2 are both settled by the diff. The summary now names the S6, S7 and S12 searches and says four commands. `depends_on` now lists `wave-1/remove-the-demo-tools`. S10 now says brief 1 already dropped `_saved_review_json` from B21's Touches, and that a `check` failure naming it is a blocker for the report. I raised no new note.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed finding L1-1 of review lap 1 of the brief set (`supporting/reviews/phase-1/briefs/lap-1.md`) as far as it concerns this brief: only the `test` line changed. The command now saves the chain's status, removes the probe folder and returns the saved status from a subshell (`…; s=$?; rm -rf $d; (exit $s)`). The writer proved the shape with a failing and a passing chain; the session ran the same shape once with a passing chain (status 0, folder removed). The checker finds L1-1 resolved for this brief and raises no note: the gate passes. Both writers of this fix report that a proof of theirs with `rm -rf` on a shell variable inside `bash -c` was refused by their host's safety check; the session's own run of the shape was not refused. Nothing is deferred and no known-issues line is written.

L1-1 is resolved for this brief (remove-readiness-and-status-leftovers.md); I raised no new note. I settled it by reading the new `test` line as shell, not by running it.

- **Exit status:** the `&&` chain (mkdir, the four suites, `python3 tools/backlog.py check`) ends at `;`, so `s=$?` captures the chain's status. If mkdir or any suite fails, the chain short-circuits and `s` is non-zero. If the backlog check fails, `s` is also non-zero. `s` is zero only when everything passes. `(exit $s)` then returns that status after cleanup.
- **Cleanup:** `rm -rf $d` runs unconditionally, so the probe folder is removed whether the chain passed or failed.
- **Same checks:** the four suites and the backlog check run in the same order as before. `TMPDIR=$d` is set on each suite and not on the backlog check, as before.
- **Calling shell:** `(exit $s)` runs in a subshell, so there is no bare top-level `exit` to end a calling shell.
- **Frontmatter:** it is still one double-quoted line. The only quotes inside are single quotes around the `-p` patterns.

pass
