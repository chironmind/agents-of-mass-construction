---
type: supporting
summary: Verbatim canonical carried-finding extract for R1 lap 3, with stable IDs and numeric resolution order.
---

Source: `docs/supporting/codex-usage-feedback/reviews/r1-lap-2/review.md`, committed at `64635e56`; lines 8215–8219. SHA-256 of full source: `3530d5b149e994ceb6b957bc305f750587d0c794df6a9e9f70b8ccd209c5190d`. Reviewed code: `f6ffd227`.

## Open findings

1. **L1-1** **BLOCKING** — `codex/scripts/amc_questions.py:76` — Scope construction hashes only fixed legacy paths and phase-document globs; it cannot bind other subjects referenced by a question, such as design documents or supporting review records. Changing one of those subjects while an approval waits still produces scope_valid:true and an authorizing selection. **Fix:** Pass the actual subject and relevant input paths into scope construction and hash them both before asking and before consuming the answer.
2. **L2-1** **BLOCKING** — `codex/scripts/amc_questions.py:84` — L1-1 remains for native and legacy routes: implicit scope scans docs plus fixed legacy paths, so an actual subject such as design/selection.md or a product source file remains unbound. Changing that subject while an approval waits can still return scope_valid:true and an authorizing selection. **Fix:** Extend the conservative scope for routes without explicit inputs to cover project subjects outside docs, preserving record-only exclusions, and add native and legacy subject-mutation regressions.
3. **L2-2** **BLOCKING** — `codex/scripts/amc_manage.py:222` — A null setup selection is recorded and immediately followed by another execution-mode question. Consequently, a conditional response such as 'Approve one shot after changing X' never reaches a flow that resolves X before asking for authority again, contrary to codex/reference/host-codex.md:51-52. **Fix:** After recording a null setup selection, pause and surface the raw change request for resolution before offering another mode question, with a conditional-answer regression.
