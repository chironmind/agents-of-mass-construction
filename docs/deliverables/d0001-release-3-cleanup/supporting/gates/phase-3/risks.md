---
type: log
summary: Pre-review gate of phase-3/risks: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The minor note G1-1 goes to a fresh scout and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

I spot-checked the evidence against the repo, and the claims hold. I found one minor note on a mitigation's wording, no other problems, and no mitigation that gives work to the session or to the user that an agent could do.

What I confirmed:
- `f7e6c6cb^` resolves to `714719d1`, and `git show f7e6c6cb^:common/reference/stage-common.md` is 679 lines.
- `wc -l` gives 558 for `stage-common.md`, 1989 for `amc_check.py`, 268 for `session.md` and 499 for `test_readiness.py`.
- `git diff --stat 1ed9fae8 HEAD` shows only the plan and its gate record changed.
- `~/Projects/amc-probes/` exists.
- `git grep -c` of the S3 pattern over `codex/` gives 3, 1, 2, 1, 1 in 5 files.
- `codex/scripts/amc_policy_adoption.py:15` is `POLICY = check.POLICY_PATH`, and `claude/templates/progress.html:239` reads `deferred_findings`.
- `POLICY` appears 15 times in `codex/` as a whole word, so S2 as written would hit it.
- `f7e6c6cb` touched 39 files.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/risks.md:109-111 — The Question 7 mitigation tells row 7's handoff to call Codex's change complete when "the Codex suite passes with row 8's removals simulated or the handoff's list done". Nothing says how Codex would simulate row 8, and "or" leaves the stop condition open. Evidence: code path. Row 8 edits only common, and Codex cannot run its suite against code that has not landed. Consequence: Codex or the next agent cannot tell when to stop, which weakens the stop the mitigation is meant to make checkable. Origin: new in this work. Change: drop "simulated" and state one checkable end, for example "S3 returns nothing and the Codex suite passes at Codex's commit". The handoff already carries that suite condition in plan.md:232-233.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/risks.md:109 — The Question 7 mitigation says Codex's change is complete when the suite passes "with row 8's removals simulated or the handoff's list done". The simulation is undefined and the "or" leaves two stop conditions, so Codex cannot tell when its change is done (code path: row 8 lands only after Codex's change) — state one checkable end: S3 returns nothing and the Codex suite passes at Codex's commit.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

G1-1 [minor] resolved. The diff replaces the "simulated or handoff's list" wording at risks.md:109-111 with one end: S3 (`-- codex`) returns nothing and the Codex suite passes at Codex's commit, before row 8 lands.

Both parts are checkable against the plan. S3 is defined at plan.md:113-114 as `git grep -n -E "check\.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)\b" -- codex`, with target 0 after Codex's change. The suite condition at plan.md:232-233 is "the Codex suite passes at Codex's commit", so it matches.

The diff adds no new problem. The row 8 line in the plan's checks (plan.md:116-117) still runs the Codex tests without editing them, and nothing else in the diff changed.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md

pass
