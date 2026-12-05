---
type: log
summary: One orchestrator triage of the actual N1 qualification failure and its bounded fixture correction.
---

# N1 fixture correction

The six Q1 cases remain baseline, prose, code, hex, Unicode and structured. The non-baseline cases now need controlled additions to the same baseline. This changes the experiment inputs, not the admission rules or the cross-case growth predicate. No arbitrary padding, omitted case, relaxed threshold or additional plan review is authorized. The original failed receipt and private evidence remain retained. All five implementation-review slots remain unused.

```amc-issue-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "source": {
    "path": "docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/qualification-authoring/author-result.md",
    "sha256": "881db96572ae679edb6c8701ca62808ff5f6b6c56c3cb81968d1b8da2508a498"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "N1-F1",
      "original_severity": "UNCLASSIFIED",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "N1-F1: Qualification compares replacement payloads as additive growth",
      "location": "claude/scripts/amc_codex_review.py:fixtures",
      "requirement": "Approved RC2 plan section 6.9 Q1 native input growth proof and N1 qualification",
      "trigger": "The hex case replaces the code-heavy baseline, with different token density and JSON escaping.",
      "impact": "A valid native route fails qualification, preventing the required N2-N7 checks and independent implementation review.",
      "evidence": "Attempt 1 retained seven native threads. All per-turn input, context, identity and isolation checks passed; hex input growth 2101 exceeded request-byte difference 1200.",
      "reason": "This is an observed required-gate failure. Fix the experimental fixture design, preserving the growth predicate, model, reserves, limits and negative tests.",
      "recovery": "Claude adds the identical baseline file before each typed Q1 payload, keeps baseline and Q2 unchanged, tests the correction, and reruns all N1-N7 on the signed new source.",
      "quote": "`FAIL hex: native input growth 2,101 exceeds serialized byte growth`"
    }
  ]
}
```
