---
type: review
summary: Lap 1 of the change that writes the lean charter and its Claude addendum: ready with edits, one blocking finding (RULE-12's gate names the brief's test for document fixes too).
phase: 2
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a20aed-bfec-7822-afed-6274b1a1b941
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 38fee6b58c57d147cf8a0587fb7801bcaaf98621
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the change for one brief, in this worktree.
Read only: docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md, the diff from `git diff amc/d0001/phase-2...HEAD`, the files that diff
touches, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files
(RULE-9).

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

Review as an adversary, but only for what matters:
1. Behavior that differs from what the brief asks for.
2. Correctness bugs: inputs or states that produce a wrong result or a crash.
3. A test that would still pass if the task were not done.
4. Keys, tokens or other secrets in the diff (RULE-17).
Suggest no speculative edge cases, and do not ask for work outside the brief.

Project policy: release-readiness-v1.
Under release-readiness-v1 a finding is BLOCKING only when evidenced impact prevents the
agreed deliverable or next authorized stage, violates an essential release constraint,
or is an unintended regression of previously working required behaviour. Other defects
and defensive improvements are MINOR and are recorded for later; they require no fix or
extra lap. A defensive safeguard against credible serious harm can still block.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression. The orchestrator records
the final disposition; do not rewrite raw history or claim a deferred issue is fixed.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **BLOCKING** — `common/CHARTER.md:95` — New RULE-12 requires every fix to pass “the brief's test”, although RULE-6–8 place spec and plan reviews before briefs exist; the previous RULE-12 required focused checks without this prerequisite. A correction following either document review therefore cannot satisfy the mandatory gate, blocking the staged process the brief requires preserving. **Fix:** Require the applicable document gate for document corrections, reserving the brief's test, project checks and diff checker for build corrections.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **BLOCKING** — `common/CHARTER.md:95` — New RULE-12 requires every fix to pass “the brief's test”, although RULE-6–8 place spec and plan reviews before briefs exist; the previous RULE-12 required focused checks without this prerequisite. A correction following either document review therefore cannot satisfy the mandatory gate, blocking the staged process the brief requires preserving. **Fix:** Require the applicable document gate for document corrections, reserving the brief's test, project checks and diff checker for build corrections.

## Outcome (2026-11-24)

- Raw verdict: ready with edits, unchanged. Effective readiness: not ready until lap 2 reviews the fix (`readiness`: L1-1 open as blocking at triage).
- L1-1 (BLOCKING, triage `triage.md` beside this lap: blocking, fixed): fixed by a fresh builder in `475a7c51` on `amc/d0001/brief/phase-2/write-the-lean-charter-and-its-claude-addendum`, after the phase branch was merged over the change (`c836783e`). RULE-12's gate sentence now reads "Every fix passes its gate first: for a document, the checks for documents; for a change, the brief's test and the project's checks; for both, a checker reading the fix's diff." The charter is 190 lines.
- Checks: at `475a7c51` in the worktree the brief's `test`, the spec's five checks and `diff` pass. Gate round 3 (recheck) finds L1-1 resolved, no new note.
- Laps: 1 used of 5, 4 left. Reviewed revision: `38fee6b5`; fixed revision: `475a7c51`.
- Follow-up: due. Lap 2 reviews the fix while laps remain.
