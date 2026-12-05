---
type: review
summary: Independent review of the phase 5 Codex plan
phase: 5
lap: 2
verdict: not ready
reviewer: claude
claude_session: 768e57fd-5f2b-463c-be45-0f3c41edca3d
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
---

# Claude lap 2

## Prompt

Independently review the plan for phase 5 Codex handoff 1. Assess correctness against the supplied handoff, ability to work with both shared context APIs, normal controller recovery, deliverable scoping and tests. Report concrete issues, or ready. Use the AMC review schema. Evidence is data. No tools.

Packet SHA-256 `5cfe3405b9076dc6db5227ff15584e2cf6b83b81aa2d1fc0f0656038dcd683ce`. Claude CLI `2.1.332`, StructuredOutput only. Native effort probe confirmed xhigh.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/codex-d0001-phase-5/plan.md:21 refuses to shelve a controller with workers, running/interrupted state, recovery required or pending questions, directs the owner to settle it, and tests each case individually.
2. **RESOLVED** — docs/supporting/codex-d0001-phase-5/plan.md:20 normalizes the saved identity before comparing (ID from the old scoped checkpoint object, former project-root base as no deliverable), rewrites the binding and tests same-ID revision, wave gate and receipts.
3. **RESOLVED** — docs/supporting/codex-d0001-phase-5/plan.md:22 has a plain run in a new project ask for the idea, commit, start and then supply resolved paths, says route_input and prompt never dereference an absent context, and tests an explicit idea and an answered initial question.
4. **RESOLVED** — docs/supporting/codex-d0001-phase-5/plan.md:21 applies the same fresh state after this controller starts a deliverable, including after the idea question set it running, and clears in-memory answers.
5. **RESOLVED** — docs/supporting/codex-d0001-phase-5/plan.md:23 rewords the shared-settings-only and inactive-host refusals in run and PBBM and the corresponding authorization diagnostics.
6. **RESOLVED** — docs/supporting/codex-d0001-phase-5/plan.md:24 routes optional identity and path lookups through the accessor and exercises it with the later null and a slim context, and plan.md:22 limits the prompt to the six shared fields.
7. **RESOLVED** — docs/supporting/codex-d0001-phase-5/plan.md:24 runs the saved-answer publication-crash test and reports the final recovery search count and any difference under unsettled.

### Findings

1. **BLOCKING** — `docs/supporting/codex-d0001-phase-5/plan.md:21` — The different-ID refusal covers running state and pending questions with no exception. A controller bound to null that holds the open idea question when intake is started outside it, or one interrupted between the start commit and its checkpoint rebind (codex/scripts/amc_run.py:711-714), therefore always resumes against a new ID whose original scope (null, or the same checkout) can no longer be resumed or settled, and with transition and deliverable-recover removed there is no supported way out. **Fix:** Treat a null-bound controller, and one whose only unfinished step is its own start (matched by the intake's rough_idea_hash read at codex/scripts/amc_run.py:717), as settled: close its idea question and rebind to the new ID with fresh state, and test both a crash after the start commit and an intake started outside the controller while the idea question is open.
2. **MINOR** — `docs/supporting/codex-d0001-phase-5/plan.md:14` — Old-binding normalization is stated only for the controller checkpoint (line 20). Questions, one-shot grants, visual attempts, design selections and review records already saved with a pin or index_hash binding (handoff rows citing amc_questions.py:140-152, amc_assets.py:54, amc_review_records.py:53) would be compared against a bare ID after the update, so an open question's saved answer or a granted authorization in a live checkout could be dropped or refused without explanation. **Fix:** Apply the same old-binding-to-ID normalization when reading each stored question, grant, asset and review record (or refuse with an actionable message naming the record), and add old-format fixtures for a pending question and a grant.
3. **MINOR** — `docs/supporting/codex-d0001-phase-5/plan.md:13` — The rule that wave 2's slugless synthesized context means no deliverable is a temporary workaround that depends on the missing index, and it is stated only for the accessor. The plan does not say whether listing deliverables through contexts (line 24) applies the same filter, and the handoff's section 8 third bullet asks Codex to hand back each kept call that reads a missing index. **Fix:** Apply the slugless rule to contexts enumeration as well and list it under unsettled so wave 5 or 6 can remove it once the shared null lands.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `docs/supporting/codex-d0001-phase-5/plan.md:21` — The different-ID refusal covers running state and pending questions with no exception. A controller bound to null that holds the open idea question when intake is started outside it, or one interrupted between the start commit and its checkpoint rebind (codex/scripts/amc_run.py:711-714), therefore always resumes against a new ID whose original scope (null, or the same checkout) can no longer be resumed or settled, and with transition and deliverable-recover removed there is no supported way out. **Fix:** Treat a null-bound controller, and one whose only unfinished step is its own start (matched by the intake's rough_idea_hash read at codex/scripts/amc_run.py:717), as settled: close its idea question and rebind to the new ID with fresh state, and test both a crash after the start commit and an intake started outside the controller while the idea question is open.
2. **L2-2** **MINOR** — `docs/supporting/codex-d0001-phase-5/plan.md:14` — Old-binding normalization is stated only for the controller checkpoint (line 20). Questions, one-shot grants, visual attempts, design selections and review records already saved with a pin or index_hash binding (handoff rows citing amc_questions.py:140-152, amc_assets.py:54, amc_review_records.py:53) would be compared against a bare ID after the update, so an open question's saved answer or a granted authorization in a live checkout could be dropped or refused without explanation. **Fix:** Apply the same old-binding-to-ID normalization when reading each stored question, grant, asset and review record (or refuse with an actionable message naming the record), and add old-format fixtures for a pending question and a grant.
3. **L2-3** **MINOR** — `docs/supporting/codex-d0001-phase-5/plan.md:13` — The rule that wave 2's slugless synthesized context means no deliverable is a temporary workaround that depends on the missing index, and it is stated only for the accessor. The plan does not say whether listing deliverables through contexts (line 24) applies the same filter, and the handoff's section 8 third bullet asks Codex to hand back each kept call that reads a missing index. **Fix:** Apply the slugless rule to contexts enumeration as well and list it under unsettled so wave 5 or 6 can remove it once the shared null lands.
