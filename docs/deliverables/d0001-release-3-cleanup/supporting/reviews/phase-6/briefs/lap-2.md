---
type: review
summary: Codex lap 2 on phase 6's brief set
phase: 6
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a224ed-e994-77c1-8b2f-4a2b88eb2637
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of the brief set for phase 6 of the project in
this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, every brief under docs/deliverables/d0001-release-3-cleanup/phase-6/wave-*/,
the frontmatter of docs/deliverables/d0001-release-3-cleanup/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set (RULE-8).

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status (RULE-8).

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave (RULE-9).
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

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

This is lap 2; the briefs have changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md:10` — The new handoff's content check accepts an empty document with the expected frontmatter and nine numbered headings: an in-memory probe passed all three handoff-specific assertions without any start conditions, end conditions or changed contracts. This is a validation gap, not a confirmed regression; MINOR because the brief specifies the required content and no actual incomplete handoff or blocked stage is evidenced. **Fix:** Extend the handoff-specific assertions to require the start/end commands and changed common contracts, ensuring an empty nine-section handoff fails.

Standing triage dispositions for this subject (the orchestrator's, committed in docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-6/briefs/triage.md; no classification differs from the reviewer's): L1-1 MINOR, disposition fixed (the owner's standing answer that minor findings are fixed now), fixed in write-codex-handoff-1-and-sweep-the-phase, fix commit bae2bd00. No finding is deferred or accepted, and no owner decision stands on any of them.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md:10 now checks start commands, end commands and changed common contracts; in-memory probes confirmed that empty headings or missing content in any of those sections fail.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-11-29)

- Raw verdict: ready, unchanged. Effective readiness: ready (`readiness`: `gate_complete` true, no open, deferred, accepted or not-re-reviewed finding).
- Laps: 2 used of 5, 3 left. No extra lap was asked for.
- Reviewed revision: the brief set as committed at bae2bd00 and the lap 1 outcome after it. No fix follows this lap.
- L1-1 (MINOR): reported RESOLVED by this lap; the fix in bae2bd00 is independently reviewed.
- Gate notes: every brief's pre-review gate passed (the compact status brief in round 1; the readers merge, the Claude host's status, the page and the Codex handoff briefs in round 2; the Codex handoff brief again in round 3 after the lap 1 fix). The checkers' one blocking note (the page brief, G1-1) and nine minor notes (readers merge G1-1 to G1-6, the Claude host's status G1-1, the Codex handoff G1-1 and G1-2) and candidate issue C31 were fixed now by the owner's standing answer, not deferred.
- What the briefs hold that the approved plan's wording does not, each recorded in its gate record and left for the build to carry: `_take_run_lock` has two defaulted parameters (`context`, `unlink_on_error`) where the plan's S27 writes `_take_run_lock(root, what)`, so each caller keeps its result of today (C31); `_lap_paths` has an optional `subject` and `_lap_parts` a `strict` flag; the Codex handoff brief lists Codex's `start_deliverable`, `review_admission` and `review_location` uses as measured, which differ from the plan's table on four lines, and has the handoff name those differences. The approved plan is not changed.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-6/briefs/triage.md` (lap 1). No finding is deferred or accepted; `docs/KNOWN-ISSUES.md` gains nothing.
- Follow-up: complete.
