---
type: review
summary: Lap 2 of the change that writes the lean charter and its Claude addendum: ready, L1-1 resolved, no new findings.
phase: 2
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a20af4-d0bc-7240-946d-3e3cbe8220b2
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 475a7c51a6191c000dac18f0d3074cb70e0cdb5d
---

# Codex lap 2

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

This is lap 2; the change has been revised since lap 1. Read
everything the first paragraph lists, in full. These findings were open after lap 1;
`resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `common/CHARTER.md:95` — New RULE-12 requires every fix to pass “the brief's test”, although RULE-6–8 place spec and plan reviews before briefs exist; the previous RULE-12 required focused checks without this prerequisite. A correction following either document review therefore cannot satisfy the mandatory gate, blocking the staged process the brief requires preserving. **Fix:** Require the applicable document gate for document corrections, reserving the brief's test, project checks and diff checker for build corrections.
Committed triage (`triage.md` beside lap 1): L1-1 stays BLOCKING, disposition blocking, fixed in 475a7c51.
Standing owner decision on this subject (gate note G1-1, a checker note, not a review finding): the records tree moved into `common/reference/session.md` → `## Setup` keeps `legacy-d0001-handoff.md`, `review-policy.md`, `start-recovery/` and "legacy d0001 stays above", because today's code still writes or reads them; the later phases that remove that code remove each line. Owner's answer: "Keep the tree (Recommended)".
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — common/CHARTER.md:95–96 now requires document checks for document corrections and the brief's test plus project checks for build corrections, with checker review for both.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-24)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true; nothing open, deferred, accepted or not re-reviewed).
- L1-1 (BLOCKING): fixed in `475a7c51` and reviewed in this lap: RESOLVED. No new findings, so no triage record is written for this lap and `docs/KNOWN-ISSUES.md` gains nothing.
- Laps: 2 used of 5, 3 left. No extra lap was asked for. Reviewed revision: `475a7c51` on `amc/d0001/brief/phase-2/write-the-lean-charter-and-its-claude-addendum`; the lap read the whole change.
- Checks: at `475a7c51` in the worktree the brief's `test`, the spec's five checks and `diff` pass. The gate (`supporting/gates/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md`): round 1 incomplete, round 2 full with one minor note G1-1 kept as it is by the owner's decision (`supporting/decisions/20261124T002049Z-build-phase-2-g1-1-keep-the-tree.md`), round 3 recheck of the L1-1 fix passed.
- Follow-up: complete. The change merges into the phase branch. The owner approves both charter files word for word at the stop after this wave.
