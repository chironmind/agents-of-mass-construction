---
type: log
summary: merge-phase-5-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Merge phase 5 of d0001 (`deliverables`) into `main`, by a local merge?

Readiness: Codex reviewed the plan (3 of 5 laps), the brief set (2 of 5) and each of the phase's eight changes in the build stage (1 or 2 laps each). Raw verdicts: plan lap 1 not ready, lap 2 not ready, lap 3 ready; brief set lap 1 ready with edits, lap 2 ready; index guards (wave 4) lap 1 not ready (a blocking regression: a committed lap could be overwritten; fixed in `cda6137a`), lap 2 ready; test fixtures (wave 1) lap 1 ready with one minor (fixed in `5edb95f7`), lap 2 ready; index hash and legacy layout (wave 5) lap 1 ready with one minor (fixed in `1516bf71`), lap 2 ready; the other five changes ready at lap 1. Effective readiness is ready, and no lap went past the limit of 5. Every fix of a review finding was reviewed again by a later lap. The one RULE-16 small correction, `7f78a9c2` (candidate C28: Codex's `layout` and `index_hash` key reads added to the wave-6 sweep), passed gate rechecks only (plan round 6, wave-6 brief round 4), not a lap. The closeout's own gate: round 1 was incomplete (its checker skipped required records), rounds 1 and 2 raised five minor notes, all fixed with 2 of 2 send-backs, and round 3 passed.

Checks on the phase branch at `3e57ae76` (the closeout's commit) all pass:
- common: 126 tests OK
- claude: 55 tests OK
- tools: 32 tests OK
- `claude plugin validate claude` passed with one warning, no author in the manifest
- `backlog.py check`: 62 entries, 0 errors
- the Codex suite: 304 tests OK (146 s)

The only commit since then is `c5b0b08a`: one line in `docs/supporting/amc-notes.md` and one in `docs/PROPOSALS.md`, no code. `issues --base main` prints ok.

Limitations:
- Policy deferral: nothing is deferred under the policy, and the known issues list gains nothing. Candidates C27, C28 and C29 were all fixed.
- Accepted by you individually: nothing in this phase.
- Open and held by you: B62. Codex's charter (`codex/CHARTER.md` RULE-31) still describes the host takeover that this phase removed. Your answer (`d06cca37`) set it to Now: needed for release 3, and you or Codex reword it before the release. It sets no condition on this merge, so `main` carries the stale rule until then.
- Codex's matching change is four commits under `codex/` (45 files, +767/−1,108). Codex made it as its own work from handoff 1; it was not built or reviewed in this Claude run. The Codex suite passes on the branch.

Mitigations (from the plan's risk check: 0 high, 2 medium, both applied at the plan stage, none left unapplied):
- Claude and Codex share one working tree across the handoff. Evidence: Codex works on the same phase branch between waves. The change: wave 3's start condition became commands (a `codex/` commit after row 3's merge, a clean main checkout, no other worktree), every Codex suite run sets `PYTHONDONTWRITEBYTECODE=1`, and the handoff says Codex touches nothing in `common/`, `claude/` or `tools/`. It held.
- Codex's change comes before rows 6 and 7, which it must survive. Evidence: those rows removed names that 43 lines in 12 Codex files read, and row 3 listed only 8 of the 22 `.recover(` call sites. The change: the handoff names every call site and has Codex list the `layout` and missing-index reads it keeps; row 7's `test` runs the Codex suite. It held: Codex committed before rows 6 and 7, and the suite passes.

Merge: `local`. `main` (`2d72a935`) is the branch's merge base and has not moved since the phase branched. The branch holds 150 commits and changes 146 files (+5,930/−2,391), 65 of them outside `docs/` (+1,234/−2,382). The review-policy record is the same on both. The closeout is on the progress page: `docs/deliverables/d0001-release-3-cleanup/phase-5/closeout.md`.

Approving records your answer and merges `amc/d0001/phase-5` into `main` with `--no-ff` ("merge phase 5: approved by user") in the fresh context. Phase 6's plan stage (`scripts`) follows. Approving does not close B62 or release 3. Declining changes nothing.

The approval brief, word for word:

APPROVAL BRIEF, phase 5 (deliverables) of d0001, merge stop. Question: merge `amc/d0001/phase-5` (3e57ae76) into main with `git merge --no-ff`? D = docs/deliverables/d0001-release-3-cleanup.

**Goals** (spec.md:130; plan.md `## Approach`): the deliverables code is down to a one-commit start. The start journal, recover, abandon, legacy hand-over and AGENTS.md block go. So do the host takeover, index guards, index hash and legacy layout, in common, Claude and their texts. Codex stops its calls from one handoff. `_Core` stays for `set_host`. No deliverable yet means status gives stage `intake`, `context` prints `null`, and approve, mark and review-admit refuse. **Non-goals** (spec.md:38-50, plus the plan): no compatibility with earlier releases, no new scripts, no thinning of records. No brief touches `codex/`; Codex's own change was done from the handoff and was not built or reviewed in this run (closeout.md:106).

**Work approved** (8 briefs, 6 waves; closeout.md:11-73):
1. Wave 1: make the deliverable start one commit (`check.start_deliverable`; journal, recover, abandon, legacy hand-over and `test_takeover.py` removed).
2. Wave 1: move the test fixtures to the folder-per-deliverable layout.
3. Wave 2: write Codex handoff 1 (`phase-5/codex-handoff-1.md`; counts C1 43/12, C2 43/7, C3 18/17, C4 106/13).
4. Wave 3: remove the host takeover and the `Lifecycle` class.
5. Wave 3: remove the removed deliverables code from the common texts and guides (C27 fixed here).
6. Wave 4: remove the index guards.
7. Wave 5: remove the index hash and the legacy layout.
8. Wave 6: remove the leftovers from the Claude texts and sweep the phase (S1 to S5 and C1 to C4 passed).

**Decisions** (closeout.md:79-93):
- RULE-16 spec change 1, user-approved at plan approval `4df0399b`: the Codex-in-step bullet now orders the Claude brief that deletes `test_takeover.py` before the Codex handoff. The spec cap was raised to 401 at the user's choice (`aa3c8a41`). Orchestrator correction `7f78a9c2`: Codex key reads of `layout` and `index_hash` added to the wave-6 sweep (C28), meaning unchanged.
- The user approved the plan's four choices beyond the spec: Codex drops its hooks in one handoff; the overwrite guard and unmerged-brief check go, with no incident named; read-only commands work with no deliverable; the takeover test is deleted in row 1.
- The user waived the usage save reserve for the briefs stage only (`e30e2e5e`). At the wave-1 gate the user chose "Fix, then a full round" (`c0b55714`). Waves 1 to 6 each got "Continue (Recommended)". B62 was set to Now (`d06cca37`).

**Checks** (given, at 3e57ae76, all exit 0): common tests 126 OK; claude tests 55 OK; tools tests 32 OK; `claude plugin validate claude` passed with 1 warning (no author in plugin.json); `backlog.py check` 62 entries, 0 errors. Codex suite 304 OK. The branch has 149 commits not on main. The closeout itself claims no merge-check result (closeout.md:9); these results come from this run.

**Risk mitigations applied** (risks.md; 0 high, 2 medium, 4 low; closeout.md:87):
- Medium, shared working tree across the handoff: the wave-3 start condition (Codex commit present, clean tree, no other worktree) held.
- Medium, Codex's change before rows 6 and 7: Codex made its change before those rows, and each brief's `test` runs the Codex suite. The handoff names the call sites and flags four places where the code goes past the patterns (closeout.md:29).
- Low: `PYTHONDONTWRITEBYTECODE=1` on Codex runs and probes folders outside the worktree. The size mitigation (split a brief over 150 lines) was not shown to be needed.

**Policy-deferred / owner-accepted:** none (closeout.md:9, 97). `docs/KNOWN-ISSUES.md` gains no line (`git log -p` empty). Candidates C27 to C29 were all fixed under the standing word (closeout.md:98-101). Standing word: minor findings are fixed now (decision `20261122T175241Z-intake-minor-findings-fixed-now.md`).

**Open owner-held:** B62, Codex charter RULE-31 still describes the host takeover (BACKLOG.md:1965, priority Now, status open). The user's answer: needed for release 3, reworded by the owner or Codex before the release. Closeout.md:97 says it sets no condition on this phase's merge, and the gate checked that (gate record round 2). It is a pre-release item, not a merge blocker.

**Review coverage** (laps of 5; reviews under D/supporting/reviews/phase-5/):

| Subject | Laps | Result |
|---|---|---|
| plan | 3 | lap 1 not ready (3 blocking), lap 2 not ready (2 blocking), lap 3 ready; all fixes re-reviewed |
| briefs | 2 | lap 1 ready with edits (1 blocking, sweep exemption), lap 2 ready |
| start | 1 | ready; its one minor note was fixed before the lap |
| fixtures | 2 | ready with 1 minor (fixed `5edb95f7`), lap 2 resolved |
| handoff | 1 | ready |
| takeover | 1 | ready |
| common texts | 1 | ready |
| index guards | 2 | lap 1 not ready (blocking regression, a committed lap could be overwritten; fixed `cda6137a`), lap 2 ready |
| hash and layout | 2 | minor fixed `1516bf71`, lap 2 resolved |
| wave 6 | 1 | ready |

- Every fix of a finding got a later lap. None is "not re-reviewed" and none is checker-only.
- The briefs' round-3 gate fix `f9bfd31c` was reviewed in brief lap 2.
- The RULE-16 correction `7f78a9c2` got plan gate round 6 and brief gate round 4, both pass. It is gate-checked only, not re-reviewed by a lap.
- No extra laps (closeout.md:110).

**Closeout gate** (D/supporting/gates/phase-5/closeout.md): round 1 was full but incomplete (the checker did not read all inputs) and raised 4 minor notes. Round 2 resolved those 4 and raised G2-1 (minor, wrong cause for the wave-1 round 1). Round 3, a recheck, resolved G2-1 and passed (lines 6-76). Send-backs 2 of 2 used. All notes were minor and fixed, none deferred.

**Approval permits:** the local `git merge --no-ff amc/d0001/phase-5` into main (spec `merge: local`). The phase merges as 149 commits, including 4 Codex commits and the docs and records. After the merge the next stage starts phase 6 (`scripts`, spec.md:5). Approval does not close B62 or release 3.

**Observations (none written):**
- Proposals list: the closeout's gate-round and send-back accounting leaves the user's extra gate round (wave 1) outside "Extra review laps". This is correct, but a template line for "extra gate rounds" might help.
- AMC notes: the gate checks wording attributed to records (closeout.md:23, "neither deferred nor accepted") only after an incomplete first round. This is already in the closeout's own notes.
- Known issues: none new.

candidate issue: none.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
