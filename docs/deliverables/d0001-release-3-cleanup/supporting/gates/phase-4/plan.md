---
type: log
summary: Pre-review gate of phase-4/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): G1-1 is blocking and goes to a fresh writer. The six minor notes, G1-2 to G1-7, go to the same writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. G1-1's evidence checked by the orchestrator: `codex/tests/test_review_policy.py:229` asserts `'redefines'` around `check.read_open_findings(out)`, `:191` is `test_forged_provider_model_or_known_author_metadata_refused`, and `codex/scripts/amc_review.py` calls `core.validate_meta` at `:140, 315, 818` and `core.read_open_findings` at `:310, 320`. The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/closeout.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/procedures-and-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md (lines 296-305), ~/Projects/amc/common/scripts/amc_check.py, ~/Projects/amc/common/scripts/amc_context.py, ~/Projects/amc/common/scripts/amc_review_policy.py (head), ~/Projects/amc/common/defaults.json, ~/Projects/amc/common/reference/stage-common.md, ~/Projects/amc/common/reference/settings.md, ~/Projects/amc/common/templates/review-document.md, ~/Projects/amc/common/templates/review-briefs.md, ~/Projects/amc/common/templates/review-change.md, ~/Projects/amc/common/tests/test_amc_check.py, ~/Projects/amc/common/tests/test_common_layer.py, ~/Projects/amc/common/tests/test_deliverables.py, ~/Projects/amc/claude/scripts/amc_host.py, ~/Projects/amc/codex/scripts/amc_review.py, ~/Projects/amc/codex/scripts/amc_host.py, ~/Projects/amc/codex/scripts/amc_manage.py, ~/Projects/amc/codex/scripts/amc_run.py, ~/Projects/amc/codex/scripts/amc_core.py, ~/Projects/amc/codex/reference/host-codex.md, ~/Projects/amc/codex/codex-defaults.json, ~/Projects/amc/codex/tests/test_review_policy.py, ~/Projects/amc/codex/tests/test_deliverables.py, ~/Projects/amc/codex/tests/test_shared_runtime.py, ~/Projects/amc/codex/tests/test_runtime.py, ~/Projects/amc/docs/BACKLOG.md (lines 560-575), ~/Projects/amc/tools/backlog.py (grep), diff not applicable (full round on a draft)

Checks 2, 3 and 4 raise no note. The plan puts no work on the session beyond the Codex-suite run the spec itself gives it, no owner question is left to look up, wave 1's two rows share no file, and phase 5's share is stated (lines 54-61). Check 5 gets one minor note, G1-7. Check 6 found wrong facts, in G1-1 to G1-6. The counts I re-ran as the plan gives them hold: S1 80 lines in 7 files, S2 73 in 19, S3 16 in 7, S4 9 in 5. The "already gone" grep returns nothing.

notes:
G1-1 [blocking] plan.md:72-86 (table; "One handoff is enough" at :85-86; row 3 at :177-189) — The plan says no Codex test pins a refusal that rows 4 or 5 remove, with a `git grep -c` of 0. That is false, and the table omits two shared calls whose behaviour row 4 changes.
 - Evidence (code path, not run):
   - `codex/tests/test_review_policy.py:229` has `assertRaisesRegex(check.CheckError,'redefines')` around `check.read_open_findings(out)`. That message is `_immutable_review_data`'s "Review appendix redefines a reviewer-owned section" (`amc_check.py:585`). Row 4 makes `read_open_findings` read the file alone, so that call no longer raises.
   - `test_forged_provider_model_or_known_author_metadata_refused` in the same file expects `review.validate_bundle_meta` to raise for a forged `model` or a `forbidden_sessions` entry holding the session id. `amc_review.py:140` gets that refusal only from common's `validate_meta` selection block (`amc_check.py:721-735`: "does not match its requested binding", "independence is not established"). For `provider='claude'`, `validate_bundle_meta`'s own checks (`amc_review.py:144-165`) are skipped, so nothing else raises. Row 4 removes that block.
   - `git grep -c "controller or host transition" -- codex` is not 0: it hits `codex/scripts/amc_manage.py:26`, a message, not a test pin.
   - The phrase list searched messages only. The tests pin through `assertRaises(CheckError)` or a different word ("redefines").
   - Unlisted shared calls: `core.validate_meta` at `amc_review.py:140, 315, 601, 818` and `amc_review_session.py:525`, and `core.read_open_findings` at `amc_review.py:310, 320`, `amc_review_session.py:396, 411` and `test_review_policy.py:229`. S3 does not match them.
 - Consequence: Codex is not told to take those two checks into `codex/`, and the handoff's end condition ("its suite depends on none of the behaviours") is not checkable by S3 or S4. Row 4's own `test` runs the Codex suite and would fail after the one handoff. The spec's Constraints require the plan to name each shared call, its handoff and its brief. Origin: new in this work.
 - Fix: add two table rows, `validate_meta`'s `selection`/receipt/binding/`forbidden_sessions`/session checks and `read_open_findings`' sidecar-hash and appendix refusal. Each gets its call sites and `test_review_policy.py` pins (the 'redefines' test, `test_forged_...`, and other tests that reach them through `verify_lap`, `subject_scope` and `record_lap`), stopped by handoff 1 and removed by row 4. Correct the "0" claim. Extend S3 or give the handoff a checkable end for these pins. Say whether one handoff still suffices, or add a second before row 4.

G1-2 [minor] plan.md:23-24, 205-207 — The line ranges in "What goes" and row 4 are wrong at HEAD.
 - `render_lap`: the plan gives `:752-762`. The `bundle_hash` to `review_route` lines are `:749-758`. `:759` (`reviewed`) and `:760-762` (the frontmatter close, `# <Reviewer> lap`, the body start) must stay.
 - `validate_meta`: the plan says it keeps `:708-715` and the revisions/selection/session parts are `:716-737`. The four-key check runs to `:717`. The `revisions` block starts at `:718`.
 - Followed literally, the builder deletes `reviewed:` and the model/effort loop. Tests would catch it, but the plan states these as checked.
 - Fix: `render_lap` `:749-758`, `validate_meta` keeps `:708-717` and drops `:718-737`.

G1-3 [minor] plan.md:59 — "`git grep -n index_hash -- common claude` gives 17 lines". At HEAD it gives 20: `host-claude.md` 3, `amc_host.py` 2, `test_host_layer.py` 1, `test_takeover.py` 1, `session.md` 1, `amc_check.py` 7, `amc_context.py` 5. The conclusion that no row 2, 4 or 5 line is among them holds. Fix: say 20.

G1-4 [minor] plan.md:45-47 — The plan says `git grep -n amc-controller -- common claude` gives two lines, `amc_context.py:233` and the `test_takeover.py:123` exclusion. That pattern also matches `claude/tests/test_takeover.py:149` and `:226`, which are `amc-controller.json`, Codex's state file. Fix: use `amc-controller.lock` in the command, or state all four lines.

G1-5 [minor] plan.md:104-116 — S2 for `AGENTS.md` expects only `AGENTS.md:227` after the phase. Row 1 (plan :150-153) rewrites `AGENTS.md:10-12` to say "the Claude edition has no fallback reviewer", which matches S2 (`fallback`, case-insensitive). Row 1's own leftover check then returns an unlisted line, or the builder must avoid the word. Fix: add the new `AGENTS.md` line to S2's allowed list, or word the sentence without S2 terms.

G1-6 [minor] plan.md:215-218 — Row 4 deletes the two tests that use `ReviewRecords.scope` (`test_amc_check.py:892-893`, called at `:897-907`). The helper then has no caller. The plan names the docstring and `hashlib` but not `scope`. The helper is not an import, so it falls outside "every import or name left without a use", which is stated for `amc_check.py` only (`:208`). Fix: add the `scope` helper to the test edits.

G1-7 [minor] plan.md:43-53 — Check 5. The plan's reading of the controller lock is sound and it does state what it drops: a Codex controller between stages versus a Claude start in another process, which phase 5 removes with the host takeover. The spec's phase 4 line (`:128`) supports the controller parameter's removal and the order "Codex first stops passing `controller=True`", and Constraints put Codex's direct `start` call in phases 4 and 5. Codex does start inside its own flock (`amc_run.py:709`, held at `:890`), so the flock must go before Codex can stop passing the parameter. Neither the phase 4 line nor any Decision names removing the flock. The only support is the floor in `host-and-context-scripts.md` → "5. Floors" (i), "the run lock covering the start (no lock of its own)", which is phase 5's design. The plan does not say that this is its own choice, beyond the spec's words, pulled forward from phase 5. Fix: say so in the "The controller lock" bullet, so the owner sees it at the plan stop.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): every round 1 note, G1-1 to G1-7, is settled by the send-back's diff; no note is open. The gate passes.

I re-ran the plan's commands against HEAD, and the diff settles all seven notes. I found nothing new on the changed lines.

- G1-1 settled. The two missing rows are added (`validate_meta` checks and `read_open_findings` refusal) with handoff 1 and row 4. Their call sites match the code: `amc_review.py:140, 310, 315, 320, 600-601, 726, 818` and `amc_review_session.py:396, 411, 423, 525`.
  - The pins `test_review_policy.py:191-195` and `:229` are named correctly. `git grep -n -F redefines -- codex` has that single hit.
  - The "0" claim is replaced. The per-file counts for the `record_lap`/`verify_lap`/`subject_scope` regex match: 26, 9, 7, 6, 2, 2, 2.
  - New S5 returns exactly 10 lines in 3 files as stated.
  - The handoff end now has a checkable condition: Codex's plan must name the `codex/` function that raises for the forged-metadata test and the 'redefines' assertion.
  - The plan says one handoff still suffices.
- G1-2 settled. `render_lap` is now `:749-758`, which is the `bundle_hash` to `review_route` lines, leaving `reviewed:` at `:759`. `validate_meta` keeps `:708-717` and drops `:718-737`.
- G1-3 settled. The `index_hash` count is 20, as `git grep` returns.
- G1-4 settled. The command uses `amc-controller.lock` and returns exactly the two lines named (`amc_context.py:233`, `test_takeover.py:123`).
- G1-5 settled. The new `AGENTS.md:10-12` sentence ("reviews each lap with a fresh Codex session and no other reviewer") contains none of S2's terms. S2's allowed list is therefore still right.
- G1-6 settled. The `scope` helper (`test_amc_check.py:892-893`) is added to the test edits. Its only callers are the two deleted tests.
- G1-7 settled. The "For the owner at the plan stop" text now says removing the flock is this plan's own choice, beyond the spec's words, pulled forward from phase 5's floor, and cites "5. Floors" (i).

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc/common/scripts/amc_check.py, ~/Projects/amc/codex/tests/test_review_policy.py, ~/Projects/amc/common/tests/test_amc_check.py, ~/Projects/amc/AGENTS.md

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-24): no note; the gate passes. The mitigation writer reported one claim it could not verify by probe (a second `LOCK_NB` flock in one process is refused), stated in the plan as resting on flock(2); the checker judged that wording accurate and the claim not load-bearing.

read: docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md (diff and the surrounding sections: Approach, Waves 1-4, Briefs table), docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md (§7 and Further findings (medium)), docs/deliverables/d0001-release-3-cleanup/spec.md (line 128), ~/Projects/amc-release/common/reference/stages/build.md (## Waves), common/scripts/amc_context.py, codex/scripts/amc_run.py, codex/scripts/amc_manage.py, codex/scripts/amc_sites.py (grep), diff

The risk report's two medium mitigations are applied as the report says. I found no new note.

1. Mitigations applied
- Shared resources: the start and wave-3 conditions are now commands, not prose. Codex runs the start check before it writes (row 3), and row 4 runs the wave-3 check as its first step and reports `unsettled:` if one fails. Handoff 1's end adds a clean `git status --porcelain` and the commit on the phase branch. Every Codex suite run carries `PYTHONDONTWRITEBYTECODE=1`: the row 2/4/5 `test` lines, handoff 1's end, the session's run before the merge question, and row 5.
- Controller flock: the owner text states what drops, from which wave until phase 5, the three callers, the decline alternative and what it changes in the waves. Row 2's test pins both outcomes.
- No work for the session: the diff assigns the session nothing new. Its run of the Codex suite before the merge question is existing text; the diff only adds the flag to it.
- Facts left to the owner: none. Every fact is looked up, with its command.

2. Facts at HEAD (c99a2603)
- `git worktree list` shows only the main checkout.
- `git branch --list 'amc/d0001/brief/*'` is empty. The pattern matches the build stage's brief branch name, `<branch-root>/brief/phase-<N>/<S>`.
- The `git grep` for `.locked(` returns `amc_context.py:299, 439, 515` and `amc_sites.py:207, 220`.
- `locked(self, controller=False)` is at `:227`, and the flock and its refusal are at `:233-237`.
- `amc_run.py:709` is the `start(..., controller=True)` call, and `:890` is the `controller_lock` call.
- `amc_manage.py:337-339` is the run-lock creation for the host transition.
- `build.md` → `## Waves` step 6 removes the worktree and deletes the brief's branch at merge, so "no brief building" holds as the plan states.
- The flock claim is worded as resting on flock(2) ("flock(2): the lock belongs to the open file description"), not as checked. That is accurate. The claim is also not load-bearing: it only explains why Codex must keep `controller=True` on the decline path. Nothing more is needed.

3. Decline alternative
- It is consistent with the waves and the table: wave 1 is row 1 alone, and wave 4 is row 2 and a handoff-2 row in parallel with no shared file. Wave 5 is row 5, which edits `amc_context.py` after row 2 has changed it in wave 4.
- It matches the spec's phase 4 line, since Codex still stops passing `controller=True` before the parameter is removed.
- The report's decline mitigation said only "row 2 moves after Codex's change"; the plan adds a second Codex handoff. That extension is needed, because Codex's `controller=True` call has to go before row 5.

4. Standing rules on the changed lines
- The added lines add no file to any row, so the table's file lists hold.
- Briefs in one wave still share no file.
- Row 4's new first step names its own check commands.
- The added text is a few lines per brief, so the 150-line fit is not visibly threatened. I did not re-measure the briefs.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): Codex's lap 1 findings L1-1 and L1-2 are settled by the fix's diff; no note is open. The gate passes. The plan is at its cap, 300 of 300 lines.

read: docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md (diff and the changed lines), docs/GLOSSARY.md (diff only, no change), docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (lines 213-230), common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_common_layer.py, codex/scripts/amc_review.py

- Word-diff claim: it holds. Every changed word belongs to the L1-1 or L1-2 fixes, or to the re-wrap and the size line that follow from them. The size line moves from "about 140" to "about 130" lines and from three to four new tests. Row 4 now keeps `:810-817`, which is 8 lines, and adds test (d). `docs/GLOSSARY.md` is unchanged. The plan is 300 lines, at its cap.
- L1-1: settled.
  - The check is unconditional. It now runs just after the `--previous` required and forbidden checks (`amc_check.py:794-797`), outside `if 'review_scope' in meta:`.
  - It matches intake step 5. Intake lines 226-227 ask to keep unconditionally the check that `--previous` is lap k-1 of the same subject.
  - Dropping `review_subject` loses nothing. Subject identity is already carried by the resolved-parent comparison with `--out` (the subject is `--out`'s folder, `:784`). The key was only ever read when `review_scope` was present.
  - Test (d) works as described. `META` (`test_amc_check.py:324`) has no `review_scope`, so none of the three cases is refused after row 4 without the kept check.
    - Another subject's lap 1: refused on the parent.
    - Lap 3 with `--previous` lap-1: refused on the name.
    - Uncommitted `lap: 2` in `lap-1.md`: refused on the `lap` field. `review_admission` reads `HEAD` (`:1075`), so admission passes and only the kept check refuses it. `render_lap` writes `lap: <n>` (`:745`).
    - Lap 3 is under `review_laps` 5.
  - Existing pins are all in row 4's files.
    - `test_amc_check.py:483-498` expects "bare.md" in the refusal. `parse_frontmatter` (`:263-272`) raises "bare.md: no frontmatter", so it still passes.
    - `grep "immediately preceding lap"` finds `amc_check.py:817` only.
    - The other `--previous` hits are refused earlier, use `SessionMetadata` (removed with it), or name lap k-1 beside `--out`.
    - The Codex tests (`test_review_policy.py:165`, `test_review_sessions.py:165`) already pass lap k-1.
    - Codex refuses a lap without `review_scope` (`amc_review.py:258-259`) before `core.cmd_review` (`:268`).
- L1-2: settled.
  - The counts are confirmed. The S1 and S2 patterns over `common/tests/test_common_layer.py` return 17 S1 lines, all within `:118-167`, and 4 S2 lines at `:115, 132, 143, 148`. All sit inside `:109-167`.
  - The allowance is limited to row 1. The text says "Row 1's also allow … rows 4 and 5 allow none". Rows 4 and 5 remove the class. The final S1 and S2 allowances for row 5 are unchanged.
  - The row 1 files hold no other S1 hits. Their S2 hits are the text row 1 removes, plus the unchanged `AGENTS.md:227`.
- Standing rules on the changed lines:
  - Test (d) and the check are both in row 4's files.
  - Row 4 is still alone in wave 3, so the wave rule holds.
  - Handoff 1 (row 3) names the kept check, so Codex is told.
  - No orchestrator work was added.
  - I did not count lines of the brief itself.

pass
