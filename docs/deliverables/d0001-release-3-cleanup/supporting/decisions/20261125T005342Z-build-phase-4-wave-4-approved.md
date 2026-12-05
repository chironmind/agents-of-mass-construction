---
type: log
summary: build-phase-4-wave-4-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 4, the last wave of phase 4, is merged into the phase branch. The context script's branch method no longer takes a brief name, and the deliverable start and its boundary check no longer take the controller parameters, which nothing passed after waves 1 and 3. Codex's review: ready, no findings (1 of 5 laps used, nothing fixed after it). The checker passed it with no notes; the brief's test, all five checks and Codex's own tests pass. One correction to the brief itself: its test's search for Codex calls to the removed review code used a looser pattern than the plan's and also caught Codex's own policy module's imports, so it failed although the plan's search is clean. I set it to the plan's exact pattern as a small correction (meaning unchanged), and the brief's checker passed it. The phase-wide leftover searches find only lines the plan allows; Codex's remaining lines are its own fallback setting, unchanged since they were checked against Codex's plan before wave 3. Nothing is deferred or accepted. Approving ends the build stage; next is phase 4's merge stage: the closeout, Codex's tests on the phase branch, then the merge question. Approve wave 4?

**Options:** Continue (Recommended) — Wave 4 is recorded as approved and this run ends. Type /clear, then /amc:pbbm, and phase 4's merge stage starts. | Stop — Nothing is approved. A handoff note is committed and the run stops; the next /amc:pbbm asks this again.

**Answer:** Continue (Recommended)

Approval brief (a fresh read-only writer, sonnet/medium, at 2150ea08), word for word:

Approval brief: phase 4, wave 4 (last build wave), row 5 "Remove the controller and brief parameters and sweep the phase". Policy release-readiness-v1. Branch amc/d0001/phase-4 at 2150ea08. Everything below is read from the named records. I did not rerun any checks.

**Goals** (brief → `## Task`; plan.md `### Wave 4`, row 5)
- Drop `brief` from `Context.branch`. Drop `controller` and the `controller_pid` it set from `Lifecycle.boundary` and `Lifecycle.start`. Only `common/scripts/amc_context.py` changed (5 insertions, 11 deletions, commit 6a6246e9).
- Run the leftover sweep S1–S5 over the whole tree (plan.md Approach → "Leftover check", lines 129-155).
- Non-goals: any edit to `codex/`. `Lifecycle`, the run lock, `recover`, `resolve_boundary`, `context --boundary` and the boundary hooks stay for phase 5. No new test, because no test passes either parameter. Hits outside this brief's file go to `unsettled:`.

**Work built and why**
- Wave 1 removed the controller lock and wave 3 removed Codex-only review code. After both, nothing passes `brief=` or `controller=`, so the dead parameters could go.
- `branch(self, number)` returns `f'{prefix}/phase-{number}'`. The "Invalid brief slug" refusal is gone. Brief branches are named by the build stage's `git worktree add`, not by this method.
- `boundary(self, context)` lost its `controller_pid` line and the unused local `import os`.
- `start(self, title, slug, idea)` calls `self.boundary(current)`. `re` is still used.
- The gate (round 1, full) found the diff matches the brief and plan row 5. The plan's S1 allowance `amc_context.py:256` is now gone, as intended.

**Important decisions**
- RULE-16 correction, 321df538 (brief `test`, S3 step only; `status` changed too):
  - The builder's `test` failed at S3. Its `-w` flag and `import .*review_policy` also matched 8 of Codex's own `import amc_codex_review_policy` lines, though the plan's S3 returns nothing.
  - The step now uses the plan's S3 pattern exactly: `\b` boundaries, no `-w`. Plan.md:290 says `test` runs S1–S5 as the leftover check gives them, so the meaning is unchanged. Nothing else in the brief changed.
  - The brief gate's Round 4 (recheck) passed it. The checker decoded the pattern, ran it with `-n`, got no output and exit 1 (no match).
- S1/S2 extra hits, as the gate settled them (gate record, round 1):
  - `common/tests/test_common_layer.py:67`, the `"continued reviewer session"` entry in the `gone` tuple. The brief allows it as wave 1's.
  - `test_deliverables.py:171, 174, 253` are the plan's 156, 159 and 238 ("phase 5's"), each shifted +15 and unchanged. The plan allows shifts.
  - `test_amc_check.py:299, 440-441, 447-448, 1262-1264` are row 4's new tests. They name removed keys to show them ignored or rejected, which plan line 133 allows.
  - The only other S1 hit is `docs/GLOSSARY.md:14`, which is allowed.
- S4 and S5 Codex lines, as the gate settled them:
  - S4 has 5 lines, all Codex's own `review_fallback` setting. They are `codex/codex-defaults.json:12`, `codex/reference/host-codex.md:201, 204, 206` and `codex/scripts/amc_codex_review_policy.py:5`.
  - S5 has `codex/scripts/amc_review_records.py:36` and `:144`. Each follows a Codex-owned check. `read_open_findings` and `validate_meta` still exist in `amc_check.py` (566, 610).
  - Codex has made no commit since d7027dd5, and wave 3 started after Codex's handoff-1 check of S4 and S5. Not mine to alter.
  - Gap: the gate checker could not confirm that Codex's plan names each line, because that plan was not among its inputs. Lap 1's Outcome says the same lines were checked against Codex's plan at wave 3's start.

**Checks run** (Lap 1's `## Outcome`, at 6a6246e9 in the worktree)
- The corrected brief's `test`: `inspect.signature` asserts for the three methods, the spec's five checks (common, claude and tools unittest suites, `claude plugin validate claude`, `tools/backlog.py check`), S3, and the Codex suite. Result: pass.
- Each of the five checks run alone, and `diff`: pass.
- Sweep result: S1 and S2 return only allowed lines. S3 returns nothing. S4 and S5 are unchanged since d7027dd5.
- Gate: round 1, full, pass, no note. Send-backs 0 of 2.

**Mitigations** (phase-4/risks.md)
- Lines 129-131 ("Source lines are read at 861aafe4"): `amc_context.py` ranges move through row 2, then row 5. The brief tells the builder to recheck with `git grep -n -E "controller|brief" -- common/scripts/amc_context.py`.
- Lines 118-122 (row 2's lock change): row 2's new test keeps both outcomes. If the owner declined, row 2 would move to row 5's wave. Row 2 is already merged.
- No other mitigation bears on row 5 or the sweep.

**Policy-deferred limitations and accepted risks:** none. Lap 1 wrote no triage record and `docs/KNOWN-ISSUES.md` gains nothing. The builder reported no candidate issue.

**Review coverage**
- Codex lap 1 read the whole change. Findings: none. Verdict: ready. Open findings: none.
- Effective readiness: ready (`gate_complete` true; nothing open, deferred, accepted or not re-reviewed).
- Laps: 1 used of 5, 4 left. Nothing was fixed, so no correction is waiting for a lap.
- The correction (321df538) is a brief-text change only and was gated separately.

**Approving permits next**
- The build stage ends. The change is already merged into the phase branch (8f016cbd).
- Phase 4's merge stage follows: the closeout, then Codex's tests on the phase branch, then the merge question.
- Phase 5 keeps `Lifecycle`, `recover`, `resolve_boundary`, the boundary hooks and the `test_deliverables.py` continuation and receipt lines.

**Observations for others:** no proposals, known issues or AMC-notes items from me. No file written.
