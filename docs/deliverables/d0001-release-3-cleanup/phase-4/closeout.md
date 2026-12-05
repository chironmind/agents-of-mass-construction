---
type: closeout
summary: Phase 4 (reviewer) delivered - the Codex-only review code, review_fallback, Context.branch(brief=) and Lifecycle's controller parameter and flock are out of common; Codex's change landed in between (not read here); no finding on the Claude-side briefs and their reviews is open or deferred, no known issues added.
phase: 4
---

# Phase 4 closeout

Branch `amc/d0001/phase-4`, policy release-readiness-v1 (`docs/supporting/review-policy.md`). Plan: 5 briefs, 4 waves, one Codex handoff, all merged. The final lap of each review subject (plan lap 2, brief set lap 2, each brief lap 1) ended `ready`; plan lap 1 and brief-set lap 1 were `not ready`, their findings fixed and resolved in lap 2. On the Claude-side briefs and their reviews no finding is open, deferred or accepted. Codex's own change and records (`codex/` files, its plan and implementation laps, handback disclosures) were not read for this closeout, so the claim does not cover them. Nothing was added to `docs/KNOWN-ISSUES.md`.

## docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/remove-continuation-and-fallback-from-the-review-texts.md

- **Built:** `common/reference/stage-common.md` → "Review lap" keeps its lap-3 sentence only and step 1 loses the fallback, route and vendor-switch sentences; the three review templates keep only "Report missing necessary context instead of guessing."; `common/reference/settings.md` loses the review-fallback question; `AGENTS.md` says the Claude edition reviews each lap with a fresh Codex session and no other reviewer; `"continued reviewer session"` added to `test_review_templates`'s `gone` tuple. 7 files, +10/-40.
- **Why:** the Claude edition has a fresh Codex reviewer each lap and no fallback (spec → `## Decisions`, "Reviewer"); continuation and fallback are Codex's own.
- **Findings that changed something:** none. Gate round 1 was incomplete (checker read the touched files by grep and excerpts); round 2 was a full read, no note. Codex lap 1: ready, no findings.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/drop-the-controller-lock-from-the-deliverable-start.md

- **Built:** `Lifecycle.locked` (`common/scripts/amc_context.py`) loses its `controller` parameter, the `.git/amc-controller.lock` flock and `import fcntl`; the run lock stays; `start` calls `self.locked()`. Two tests in `common/tests/test_deliverables.py`: a start succeeds (`id == 'd0001'`) while another open file holds the controller flock; a start with `amc-run.lock` present raises `ContextError` ("Project run lock is held"). 2 files, +27/-18.
- **Why:** only Codex took that flock, around its whole controller; Codex can stop passing `controller=True` only once the flock is gone (plan → "The controller lock"). Pulled forward from phase 5.
- **Findings that changed something:** brief gate (briefs stage) G1-1 [blocking] (`test` held an unquoted parenthetical, a bash syntax error) and G1-2 [minor] (`rm -rf` masked the exit status): both fixed by a fresh writer, round 2 passed. Build gate round 1 incomplete (spec `## Decisions` not opened), round 2 full, no note. Codex lap 1: ready, no findings.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** the flock removal, accepted at the plan approval (see Changes). Consequence until phase 5 removes `Lifecycle`: `start`, `recover` and `resolve_boundary` take only the run lock, so a Codex controller between stages and a Claude start in another process are no longer kept apart; that needs both editions on one project at once (the host takeover phase 5 removes). The run lock still refuses a start during a run.

## docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md

- **Built:** `phase-4/codex-handoff-1.md` (`type: log`), base `ebefb07a`: start condition and wave-3 condition as commands, one checkable end (S3 nothing; S4 and S5 only lines Codex's plan names; `PYTHONDONTWRITEBYTECODE=1` Codex suite passes; commit on the phase branch, clean tree), what rows 4 and 5 remove from common, the Codex calls and pins to stop (S3 16 lines, S4 9, S5 10), what stays. Counts re-measured, none moved from the plan; per-file counts of `record_lap`-type calls differ from the plan's wider grep and the handoff says why.
- **Why:** the spec's sequential-handoff rule: Codex stops its calls into the shared code before common removes it (spec → `## Constraints`).
- **Findings that changed something:** brief set lap 1 L1-1 [BLOCKING]: the brief's `test` passed on a frontmatter-only handoff; fixed (95c2a164, content assertions: real base hash, six headings, counts), resolved by lap 2. Build gate round 1 read the plan by excerpts only, round 2 full, no note. Codex lap 1: ready.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-4/wave-3/remove-the-codex-only-review-code-from-the-check-script.md

- **Built:** `common/scripts/amc_review_policy.py` deleted; `amc_check.py` loses `immutable_review_text`, `_immutable_review_data`, `validate_review_scope`, `validate_review_session`, `validate_meta`'s revisions/selection/session parts, `render_lap`'s provenance lines, `cmd_review`'s session, scope and `--reviewed`/`revisions` checks; `read_open_findings` reads the lap file alone; `review_fallback` leaves `validate_settings` and `common/defaults.json`. The previous-lap check now runs for every lap. Tests: four new (Claude lap ignores every other metadata key; sidecar ignored; `review_fallback` an unknown setting; three refused `--previous` cases), `SessionMetadata` and obsolete `ReviewRecords`/`Settings` tests removed. Base held Codex's change first (S3 empty, clean tree).
- **Why:** Codex-only review code does not belong in common (spec → `## Decisions`, "Reviewer"); intake step 5 keeps the previous-lap check unconditional (plan lap 1 L1-1).
- **Findings that changed something:** plan lap 1 L1-1 [BLOCKING] (plan deleted the previous-lap check) fixed in the plan and lap 2 resolved it. Brief gate: the `test` was not valid shell (O1-1 [blocking]), sent back by the owner (see Changes), fixed, round 2 passed; brief lap 1 L1-2 [MINOR] (S2 allowances omitted wave 1's `gone` entry), fixed now (round 3). Build gate round 1 full, no note. Codex lap 1: ready, no findings.
- **Policy-deferred findings and consequences:** none.
- **Risks explicitly accepted by the owner:** none.

## docs/deliverables/d0001-release-3-cleanup/phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase.md

- **Built:** `Context.branch(self, number)` returns `f'{prefix}/phase-{number}'` (the "Invalid brief slug" refusal gone); `Lifecycle.boundary(self, context)` and `start(self, title, slug, idea)` lose `controller` and `controller_pid` (and `boundary`'s unused `import os`). `common/scripts/amc_context.py` only, +5/-11, no new test. Leftover sweep S1 to S5: only lines the plan allows; Codex's remaining `review_fallback` lines are its own setting (`codex/codex-defaults.json:12`, `codex/reference/host-codex.md`, `codex/scripts/amc_codex_review_policy.py:5`), two `validate_meta`/`read_open_findings` lines in `codex/scripts/amc_review_records.py` follow a Codex-owned check.
- **Why:** after wave 1 and Codex's change nothing passes `brief=` or `controller=`.
- **Findings that changed something:** brief gate G1-1 [blocking] (`;` before `rm -rf` masked the exit status) and G1-2 [minor] (S1 to S5 not proved by `test`; now S3 is an exact `! git grep` in `test`, the others reported in `unsettled:`): fixed. Departure from the plan (Wave 4 row 5 and `## Approach` "Leftover check" say `test` runs S1 to S5), settled at that gate round, not by a RULE-16 commit. Consequence: only S3 is a command in `test`; S1, S2, S4 and S5 are judged by the orchestrator from the brief's `unsettled:` lines, not proved by a command, so the sweep is not fully machine-checked. L1-2 [MINOR] fixed (round 3). RULE-16 correction `321df538` (see Changes). Build gate round 1 full, no note. Codex lap 1: ready, no findings.
- **Policy-deferred findings and consequences:** none. Limit stated by the build gate: its checker could not confirm Codex's plan names each remaining S4/S5 line (that plan was not its input); lap 1 records the lines were checked against Codex's plan at wave 3's start.
- **Risks explicitly accepted by the owner:** none.

## Before this phase

Not phase 1. Phase 4's plan was rebuilt from `main` after the spec change (decision records `20261124T162714Z-plan-phase-4-split-the-phase.md`, `20261124T163431Z-plan-phase-4-rebuild-from-main.md`, in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/`, not read for this closeout).

Plan stage: risk report no high, 2 medium (shared working tree across the Codex handoff; the flock removal beyond the spec), 4 low; both mediums mitigated in the plan. Plan gate 4 rounds (round 1: 1 blocking, 6 minor, all fixed); risks gate 2 rounds (5 minor, fixed). Codex plan laps: 2 of 5 (lap 1 not ready, L1-1 and L1-2 blocking; lap 2 ready, both resolved). Brief laps: 2 of 5 (lap 1 not ready, L1-1 blocking and L1-2 minor; lap 2 ready, both resolved).

Between waves 2 and 3 the owner ran Codex on `phase-4/codex-handoff-1.md`: 19 files under `codex/` plus Codex's own `docs/supporting/codex-d0001-phase-4/` records, on this branch (`e039a853` through `d7027dd5`); its own plan used its 5 review laps (`3dd6a1ea`). Not read or reviewed here. Wave 3's start condition (S3 empty, clean tree) was confirmed before the build.

## Changes under RULE-16

Corrections and changes:
- `321df538` (RULE-16 correction): wave 4 brief's `test` S3 step used `-w` and `import .*review_policy`, which also matched 8 lines of Codex's own `import amc_codex_review_policy`; it now runs the plan's S3 pattern exactly. Meaning unchanged: only S3 is in `test` (the brief's own scope, see the wave-4 entry), and the correction makes that S3 step match the plan's S3 pattern. Rechecked in brief gate round 4: pass.
- Gate fixes on `test` lines (controller-lock, check-script and sweep briefs) and the handoff brief's content assertions were send-backs, not corrections of approved text.

User answers (decision records under `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/`):
- Plan approval (`20261124T180458Z-plan-phase-4-approval.md`, `0409a3fe`): approved, accepting the plan's one choice beyond the spec, removing the controller flock in wave 1 (alternative: keep it, a sixth brief, second handoff, fifth wave). Effective readiness ready; nothing deferred or accepted.
- Wave-3 brief `test` send-back (`20261124T182310Z-briefs-phase-4-wave-3-test-send-back.md`, `e00d7931`; gate record `## User decision`): "Send it back now (Recommended)" over "Leave it to Codex" or "Stop". The checker had passed a `test` that `bash -n` rejects; a fresh writer rewrote it as O1-1 [blocking], round 2 passed.
- Wave 1 approved (`20261124T202332Z-build-phase-4-wave-1-approved.md`, `ebefb07a`): "Continue (Recommended)". Both changes ready, 1 of 5 laps each, flock removal as approved at the plan stop.
- Wave 2 approved (`20261124T205518Z-build-phase-4-wave-2-approved.md`, `38bbe6bf`): "Continue, Codex next". Codex to work from handoff 1 on the phase branch; wave 3 only once its change is committed and the tree clean.
- Stop for Codex (`20261124T215630Z-build-phase-4-stop-for-codex.md`, `6126eda0`): wave 3 could not start (no Codex commit, S3 still 16 lines). Owner chose "Stop, Codex first (Recommended)" over "Wait here": handoff note committed, run lock released; the owner ran Codex, then resumed with `/amc:pbbm` and wave 3 started once the handoff's end held.
- Wave 3 approved (`20261124T235537Z-build-phase-4-wave-3.md`, `20ccbfde`): "Continue (Recommended)". 305 Codex tests passed with the brief's `test`.
- Wave 4 approved (`20261125T005342Z-build-phase-4-wave-4-approved.md`, `99a1ab18`): "Continue (Recommended)". Includes the `321df538` correction. The owner's approval brief gave the plan's "`test` runs S1–S5" (plan → Waves → Wave 4) as the reason, "so the meaning is unchanged". The brief's own scope is S3 only (see the wave-4 entry), and the approval did not address that departure from the plan. Nothing deferred or accepted; next is the merge stage.
- Standing: minor findings fixed now (`20261122T175241Z-intake-minor-findings-fixed-now.md`); applied to brief lap 1 L1-2, and each fix got another lap while laps remained.

No answer changed the spec or `docs/KNOWN-ISSUES.md`.

## Known issues

None added: `git log -p main..amc/d0001/phase-4 -- docs/KNOWN-ISSUES.md` is empty. No issue candidate was triaged in this phase. C24 (16 Codex texts carrying "index hash"), reported on the earlier set-aside phase 4 plan, is the only phase-4-labelled candidate; its disposition, made before this phase, sends it to phase 5's plan (plan → "Index hash"); no candidate came from this plan's own runs. On the Claude-side records no release blocker is unresolved, and the checks the gates and laps ran passed; Codex's records were not read for this closeout.

## Extra review laps

None. Plan 2, brief set 2, each brief 1 of 5 laps; no lap beyond the limit was chosen.
