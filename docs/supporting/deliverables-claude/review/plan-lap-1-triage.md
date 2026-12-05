---
type: log
summary: Triage of Codex's lap 1 on the Claude P5 adapter plan - both blocking findings confirmed against the code and fixed in the plan; nothing deferred; the maintainer then asked for lap 2.
---

# Plan lap 1 disposition

The Claude session that wrote the plan agrees with both of the reviewer's BLOCKING
classifications. Each was checked against the code at `870079e2` before the plan was
changed. Both are fixed in `../plan.md`; nothing is deferred, so this triage adds no line
to `docs/KNOWN-ISSUES.md`. The raw verdict stays **not ready**. The plan's decision 2
recommended one lap, with a further lap only when the maintainer asks for one; the
maintainer then asked for lap 2, which reviews these corrections
(`plan-lap-2-request.md`).

- **P1-1, confirmed.** `validate_review_scope` (`common/scripts/amc_check.py:657`) refuses
  a nested review whose scope has no matching `deliverable`, and `admit`
  (`claude/scripts/amc_codex_review.py:347`) builds the ordinary scope without one. Design
  2 now binds the scope, and step 2's check records through the wrapper and the shared
  validation.
- **P1-2, confirmed.** The first plan's last table row made a `validated` attempt, a dead
  attempt with a persisted final completion and a `recovery-needed` attempt withdrawable,
  and a withdrawn attempt final, which would have let the same lap be dispatched again
  over a completed result. `inspect` (`claude/scripts/amc_codex_review.py:926`) never
  starts a new reviewer in those cases. Design 1 now separates results from unfinished
  intent, classifies by `inspect`'s evidence, and allows withdrawal only where no result
  exists. Step 1's check covers the three result cases.

The reviewer's answers are adopted as given: Q1 adds an unfinished brief worktree to what
the hook reports; Q2 leaves H1 and H2 with Codex, with their order; Q3 requires the
withdrawal marker to bind every reviewer entry point; Q4 fixes the marker format, which
carries an ID whenever the project has an index.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/deliverables-claude/review/plan-lap-1.md",
    "sha256": "4e51d61cade10800748f301a785901c0924e86465775ffa7b6506cf8bb3cbcc5"
  },
  "findings": [
    {
      "id": "P1-1",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "P5 plan P1-1: ordinary review scope is not bound to the deliverable",
      "location": "docs/supporting/deliverables-claude/plan.md (Design 2); claude/scripts/amc_codex_review.py:347",
      "requirement": "P5 and C1: a nested deliverable's reviews are recorded in its own ledger through the shared validation.",
      "trigger": "Recording the first ordinary, non-split review lap of a nested deliverable.",
      "impact": "The shared validator refuses it with 'Review scope must bind its deliverable', so no review of a second deliverable can be recorded.",
      "evidence": "common/scripts/amc_check.py:657 requires scope['deliverable'] == context.id for a nested layout; admit() builds the scope with subject, lap, limit and authorizations only.",
      "reason": "Nested reviews are required behaviour of P5; a path change alone leaves them unusable.",
      "recovery": "Fixed in the plan: Design 2 binds the scope before the dispatch is sealed; step 2 checks it through the recording wrapper."
    },
    {
      "id": "P1-2",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "P5 plan P1-2: withdrawal could replace a completed review result with a new call for the same lap",
      "location": "docs/supporting/deliverables-claude/plan.md (Design 1); claude/scripts/amc_codex_review.py:926",
      "requirement": "RC2: an attempt is replaced only after it is shown unable to run or to supply a usable result; a completed result is imported or recovered, never re-run.",
      "trigger": "Withdrawing a reviewer attempt that is validated, has a persisted final completion, or is recovery-needed, then dispatching that subject and lap again.",
      "impact": "A finished review would be discarded and a second model call made for the same lap, against RC2's admission guarantee and its existing test.",
      "evidence": "inspect() returns import for a validated result, imports a persisted final completion and stops for recovery-needed; claude/tests/test_codex_review.py:901 asserts it. The first plan listed only recorded, failed, stopped and replaceable as final.",
      "reason": "It would have regressed required RC2 behaviour once implemented; no code has changed yet.",
      "recovery": "Fixed in the plan: results are their own kind, not withdrawable; withdrawal applies only to attempts shown dead and without a result; step 1 adds the three result cases."
    }
  ]
}
```
