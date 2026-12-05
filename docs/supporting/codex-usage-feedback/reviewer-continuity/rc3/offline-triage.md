---
type: log
summary: Orchestrator triage of offline RC3 findings: fix the real recording collision, retain a nonblocking cross-host usage-reporting limitation, and distinguish two probe setup errors from product defects.
---

# Offline RC3 triage — 2026-11-16

Author/orchestrator: Codex. Authority: the approved reviewer-continuity RC3 work,
the Codex-first instruction and `docs/supporting/review-policy.md`. These are
integration observations, not a new independent review or an owner acceptance.

## RC3-LOCAL-1 — required fix: recording ignores the other host's lock

At `40d18221`, a separate process held the real Claude adapter's dispatch lock.
Codex's `record_lap` still wrote a canonical review and metadata pair. Dispatch
and qualification correctly refused the same lock. This is a pre-existing gap
in cross-host serialization, not a regression from H1/H2. Concurrent writers can
race on a shared subject, so this is a release blocker rather than defensive polish.

Correction: acquire the existing Git-common-dir lock at Codex's recording entry
point, before checking or creating outputs, and hold it through canonical recording
and the session checkpoint. Contention leaves the completed native result available
for retry. No new lock type or review allowance is introduced.

Evidence: `offline_integration.py`, both cross-process recording directions and
dispatch/qualification contention; the permanent
`ProductionSession.test_recording_lock_refuses_then_retries_without_native_resend`
also checks byte-preserved evidence and successful retry with one original provider
invocation. `offline-validation.json` records the final outcomes and source hashes.

## RC3-LOCAL-2 — MINOR, deferred: Codex omits foreign-host usage

The real Claude wrapper records a review through its scripted transport. Its usage
reader attributes that native identity once; repeated reads are stable. Codex's
`amc_usage.report` does not discover it from the other edition's sidecar/attempts,
so its per-project session report omits that work. This is incomplete cross-host
reporting, not evidence of duplicated billing or a newly broken execution path.

Impact: after host switching, Codex's local session totals are incomplete.
Workaround: consult the originating edition's usage report and native account
readings. Codex's admission gate (`amc_usage.budget`) uses provider window readings
and configured estimates, not these per-session totals. That separate gate was
not changed or bypassed by this probe.

Disposition: policy-deferred reporting limitation, recorded in `docs/KNOWN-ISSUES.md`.
The RC3 mixed-usage criterion is **not passed** by this observation. The eventual
integration review must see this exception and disposition; this note does not
declare RC3 ready or silently remove the criterion. Reopen for owner scheduling,
if complete cross-host reporting becomes release-critical, or if evidence shows
an effect on admission, billing attribution or execution correctness. No individual
owner acceptance is inferred.

## Probe setup corrections

Two failures were in newly written verification setup, not additional product
defects. A replacement-session probe initially reused the old synthetic history;
it now supplies a distinct session/history while preserving the original. The new
recording-lock unit initially took its snapshot before its helper created the
caller prompt; it now prepares that input before measuring nonmutation. The original
failed logs remain in the ignored `dump/rc3-offline-2026-11-16/` folder and are
hashed in the validation record. No Claude test or production assertion was weakened.

## Historical activity evidence

`activity-audit.json` reconciles all 33 retained Codex review metadata records with
their ledgers. Every lap has an exact-ID native rollout and retained notification
stream; no tool activity was observed in those channels. Reasoning and message
content was not inspected or reported. The old callback separates server requests
from notifications, so complete server-request coverage remains unknown. Under B1,
that unknown neither clears nor reopens historical verdicts and triggers no rerun.
