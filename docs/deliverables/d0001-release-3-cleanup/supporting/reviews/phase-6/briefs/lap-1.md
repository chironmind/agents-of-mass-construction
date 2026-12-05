---
type: review
summary: Codex lap 1 on phase 6's brief set
phase: 6
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a224e7-95e6-7123-b1dd-5c8d88ea2144
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md:10` — The new handoff's content check accepts an empty document with the expected frontmatter and nine numbered headings: an in-memory probe passed all three handoff-specific assertions without any start conditions, end conditions or changed contracts. This is a validation gap, not a confirmed regression; MINOR because the brief specifies the required content and no actual incomplete handoff or blocked stage is evidenced. **Fix:** Extend the handoff-specific assertions to require the start/end commands and changed common contracts, ensuring an empty nine-section handoff fails.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `docs/deliverables/d0001-release-3-cleanup/phase-6/wave-3/write-codex-handoff-1-and-sweep-the-phase.md:10` — The new handoff's content check accepts an empty document with the expected frontmatter and nine numbered headings: an in-memory probe passed all three handoff-specific assertions without any start conditions, end conditions or changed contracts. This is a validation gap, not a confirmed regression; MINOR because the brief specifies the required content and no actual incomplete handoff or blocked stage is evidenced. **Fix:** Extend the handoff-specific assertions to require the start/end commands and changed common contracts, ensuring an empty nine-section handoff fails.

## Outcome (2026-11-29)

- Raw verdict: ready, unchanged. Effective readiness: ready, with one fix not yet re-reviewed (`readiness`: `gate_complete` true, no open, deferred or accepted finding, L1-1 fixed and not re-reviewed); the follow-up lap below is still due before approval.
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the brief set as committed at cbcae6a8 (the lap file was added in 07959665). Fixed revision: bae2bd00.
- L1-1 (MINOR): fixed now by the owner's standing answer at intake, by a fresh writer of `write-codex-handoff-1-and-sweep-the-phase` (gate round 3, bae2bd00). Its `test` now requires, inside each of the handoff's nine sections, the strings the task tells the builder to write there: the start and end commands, the names rows 1 and 4 change in `common/`, the Codex calls and files, and three counts re-measured over `codex/` in the `test` itself. The round's checker read the `test` and found that a handoff with the frontmatter and nine empty sections fails at the first section, that every required string is one the task has the builder write, and that the string is valid bash; the fix's writer reported a probe handoff failing empty and passing filled. The whole `test` was not run: waves 1 and 2 have not merged. Reported as not re-reviewed until lap 2.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-6/briefs/triage.md`. No finding is deferred or accepted, so `docs/KNOWN-ISSUES.md` gains nothing.
- Before this lap, every checker note of the five briefs' gates (`supporting/gates/phase-6/brief/`: one blocking and nine minor notes over four briefs) and candidate issue C31 were fixed and rechecked, so the lap read the briefs with those fixes in them; none is deferred or accepted.
- Follow-up: due, lap 2 on the fixed set, to review the minor fix and the brief it changed.
