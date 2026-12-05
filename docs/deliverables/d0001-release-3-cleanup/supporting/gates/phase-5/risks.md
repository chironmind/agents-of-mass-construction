---
type: log
summary: Pre-review gate of phase-5/risks: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): no blocking note. G1-1 to G1-3 are minor, their severity unchanged, and are fixed now, not deferred, by the owner's standing answer (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`), by a fresh scout. G1-2's call sites checked by the orchestrator: `git grep -n "\.recover(" -- codex` at 48313ed2 lists them (the plan gate's G2-1, `supporting/gates/phase-5/plan.md` → `## Round 2`). The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc-release/common/templates/risks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Checked and found sound:
- The frontmatter fields `questions_for` and `checked_with` carry the required values.
- The level counts (high 0, medium 2, low 4) match the sections.
- All nine questions are answered, in order.
- I re-ran the evidence commands and the figures match: the `wc -l` counts, S1 to S5 (64/11, 73/13, 19/3, 79/16, 99/11), C1 (43/12), C2 (43), C3 (18/17), the 16 "index hash" lines, C4 (106/13), `git diff --stat 2d72a935 HEAD` (five files, all under the deliverable folder), the clean worktree list, the empty brief branches, `~/Projects/amc-probes`, the ignored `__pycache__`, and the tool versions.
- The medium mitigations are plan changes (additions to row 3's handoff end and row 7's `test`), not session work.

notes:
G1-1 [minor] risks.md:44-46 (section 4) — The report says the two real Codex 0.167.2 review laps of 2026-11-17 ran "not under a sandbox". `claude/AGENTS.md` → "Verified tool facts" does not say this. Those laps were read-only reviews, so they do not show that a Codex session can write and commit in `codex/`, which is what handoff 1 needs. Evidence level: unverified. The project already holds better evidence: `docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md` exists, so a Codex handoff of this shape was written in phase 4. Change: drop "not under a sandbox", cite the fact only for what it states (read-only review laps, 0.167.2), and say whether phase 4's Codex handoff ran and committed in `codex/` (look it up in the phase 4 records the report may read).
G1-2 [minor] risks.md:105-113 (further finding) — The report says Codex's `Controller.recover` has more call sites than row 3 lists, and that this is known. The extra sites are real: `test_pbbm.py:292`, `test_questions.py:267, 291, 303, 327`, `test_runtime.py:244, 291, 302`. Row 3 (plan.md:185-186) lists only `test_iteration.py` and `test_pbbm.py:272, 286`. The mitigation does not close the gap, so handoff 1 hands Codex an incomplete list. "The checker's note" is cited with no path. Change: add to the mitigation that row 3's handoff names all `.recover(` call sites by `git grep -n '\.recover(' -- codex`, or says "every call site". Replace "the checker's note" with the record's path.
G1-3 [minor] risks.md:92-98 (section 9) — Question 9 asks which facts and which questions the plan relies on that may no longer hold. The report names the facts (worktrees and branch names, `claude plugin validate`) but says nothing about which risk questions are at stake. It also concludes "no fact ... is known to have changed" without saying that nothing was re-probed on 2.1.330 / 0.167.2. Change: name the questions involved (4 sandbox limits and 7 shared resources, which rest on the 2.1.316 worktree facts and the Codex handoff), and state that the facts were not re-probed.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): G1-1 to G1-3 are settled by the send-back's diff. No blocking note. G2-1 and G2-2 are minor, their severity unchanged, and are fixed now, not deferred, by the owner's standing answer (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`), by a fresh scout (send-back 2 of 2). Evidence checked by the orchestrator: `codex/scripts/amc_run.py:330` is `def recover(self):`, not a `.recover(` hit, and `codex/tests/test_pbbm.py:286` is one, so 8 of the 22 hits are listed and 14 are not; `git show --stat d7027dd5` touches only `docs/supporting/codex-d0001-phase-4/handback.md` and a lap file under `docs/supporting/`. The record the checker could not read (`supporting/gates/phase-5/plan.md` → `## Round 2 (recheck)`) does hold G2-1, the plan's note on the same gap.

read: docs/deliverables/d0001-release-3-cleanup/phase-5/risks.md, diff (`git diff d5fb7ee6`), plus the evidence files the task named (`phase-4/closeout.md`, plan.md row 3, `risk-questions.md`) and the `.recover(` grep and `git log` output. One read of the plan checker's record was blocked, so I did not verify its cited G2-1.

- G1-1 [minor] settled. "Not under a sandbox" is gone. The report now cites the 0.167.2 laps only as read-only reviews. It cites `phase-4/closeout.md` for the owner running Codex on `codex-handoff-1.md`, and for 19 `codex/` files landing between `e039a853` and `d7027dd5`. That matches the closeout (line 57). The `git log` output agrees: ChironMind authors, 2026-11-24, and the report says the author does not tell Codex's commits from the owner's.
- G1-2 [minor] settled, but the fix put in a new miscount (see G2-1). The mitigation now has row 3's handoff name all `.recover(` call sites, by grep or "every call site". The record is cited by path, `supporting/gates/phase-5/plan.md` → `## Round 2 (recheck)`. I could not read that record, so "G2-1" there is unverified.
- G1-3 [minor] settled. Questions 4 and 7 are named, and the report now says nothing was re-probed on 2.1.330 or 0.167.2 and that it only read `claude/AGENTS.md`.

Frontmatter counts match the sections: high 0, medium 2 (section 7 and the further finding), low 4 (sections 4, 6, 9 and the line-numbers finding).

Notes:
- G2-1 [minor] risks.md:116-118 — The count "15 are unlisted" is wrong. `git grep -n '\.recover(' -- codex` gives 22 hits (`amc_run.py` 1, `test_iteration.py` 5, `test_pbbm.py` 3, `test_questions.py` 4, `test_runtime.py` 9), which matches the report's per-file counts. Row 3 (plan.md:185-186) names `amc_run.py:330, 753`, `test_iteration.py` x5 and `test_pbbm.py:272, 286`. Of these, `amc_run.py:753` and 7 test lines are real `.recover(` call sites, so 8 of the 22 are listed. `amc_run.py:330` is not one of the 22 hits, so it is not a call site the grep finds. The unlisted ones are `test_pbbm.py:292`, 4 in `test_questions.py` and 9 in `test_runtime.py`, which makes 14. Evidence: code path, the grep output. Origin: new in this revision. Change: "15" to "14", or reword to "row 3 lists 8 of the 22".
- G2-2 [minor] risks.md:48-49 — The report says the `git log ... -- codex` command lists "those commits" (`e039a853` through `d7027dd5`). `d7027dd5` touches only `docs/supporting/codex-d0001-phase-4/handback.md`, so it is not in that output. Evidence: `git show --stat d7027dd5`. Origin: new in this revision. Change: say the command lists the `codex/` commits from `e039a853`, and that the closeout gives the range through `d7027dd5`.

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G2-1 [minor] risks.md:116-118 — "15 are unlisted" should be 14 (22 hits, 8 listed); `amc_run.py:330` is not a `.recover(` hit — change the count.
G2-2 [minor] risks.md:48-49 — `git log -- codex` does not list `d7027dd5` (it touches only `docs/supporting/`) — reword the claim.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): G2-1 and G2-2 are settled by the send-back's diff; no note is open. The gate passes.

read: diff

- G2-1 settled. The grep still gives 22 hits. Line 330 of `amc_run.py` is `def recover(self):`, so the revised text is right to call it the definition and not a hit. Row 3 lists `amc_run.py:753` and 7 test lines (5 in `test_iteration.py`, 2 in `test_pbbm.py`), which is 8 of the 22, so 14 are unlisted. The revision says exactly that.
- G2-2 settled. `d7027dd5` changes only `docs/supporting/codex-d0001-phase-4/handback.md` and `lap-4.md`, with no `codex/` file. The `git log` output ends at `1015f5f6` and does not list `d7027dd5`. The revised wording says the command lists the `codex/` commits from `e039a853` and that the closeout gives the range through `d7027dd5`, which matches.
- New problems: none. Only the two wording fixes changed, and the rest of the diff is unchanged.

pass
