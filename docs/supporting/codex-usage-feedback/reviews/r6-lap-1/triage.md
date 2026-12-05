---
type: log
summary: R6 lap1 triage confirms two release blockers and defers three minor limitations.
---

# R6 lap 1 triage

Claude returned not ready on product9ff7fe2a. Codex independently confirmed the two reported code-path failures: ordinary SVG namespace rejection and mismatched nested visual-record scope. Both require narrow corrections and independent follow-up under the original five-lap allowance. The first is new P6 behavior; the second is an incomplete original path migration. Neither was introduced by the R3 repairs.

L1-3 through L1-5 are policy-deferred and recorded in docs/KNOWN-ISSUES.md. No individual owner acceptance is inferred. Hosting and the declined native self-test remain disabled/unrun; component review does not certify the separate integration or release gates. The pre-repair entry estimate is committed at91a8f02d. Raw findings and IDs remain unchanged.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/r6-lap-1/review.md",
    "sha256": "ebc3b0cd4475181b51e05a4ec4200c8dd9fadcce1432f61af2f48ae8a29de106"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "R6 L1-1: Portable SVG designs are rejected by the network scan",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "C4 portable local design selection includes SVG entry documents and assets.",
      "trigger": "Save an ordinary standalone SVG with its standard SVG namespace.",
      "impact": "A supported portable design cannot be selected despite having no network dependency.",
      "evidence": "The full-text https? scan matches the namespace URI before the local reference checks. The existing test omits the namespace.",
      "reason": "Confirmed release blocker in new P6 behavior; it is not evidence of a regression caused by an earlier repair.",
      "recovery": "Correct standard namespace handling, preserve real network-resource refusal, and prove namespaced entry and asset cases before follow-up review."
    },
    {
      "id": "L1-2",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "confirmed regression",
      "issue": "R6 L1-2: Nested visual briefs declare the wrong public record directory",
      "location": "codex/reference/visuals.md",
      "requirement": "C1 scoped paths and RULE-9 declared file scope must agree with actual visual outputs.",
      "trigger": "Build a visual brief for a nested deliverable following the documented project-wide visuals record prefix.",
      "impact": "assets.finish writes outside the brief prefixes, so the required diff check rejects the normal new-deliverable workflow.",
      "evidence": "finish uses context(root).base/supporting/visuals while visuals.md still prescribes docs/supporting/visuals; the existing regression test covers only legacy layout.",
      "reason": "Confirmed incomplete nested-path adoption in the original P4/P6 change, not a new defect introduced by the current repairs. R6 owns this finding and the narrow correction; R4 receives interaction disclosure.",
      "recovery": "Correct the documented record prefix and verify a nested visual import against the actual declared-prefix diff check."
    },
    {
      "id": "L1-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L1-3: A renderer update can collide with an unchanged local export directory",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "C4 optional local export should recover from rendering changes.",
      "trigger": "Export unchanged committed records after a template or renderer update.",
      "impact": "The immutable output check refuses changed HTML in the existing projection-hash directory; native progress remains available.",
      "evidence": "The directory is keyed by projection digest and publish refuses different existing bytes; source-path inference, not an executed upgrade probe.",
      "reason": "Recoverable optional presentation limitation with no data loss or core workflow blockage; policy-deferred.",
      "recovery": "Use native progress or regenerate only the ignored export directory after checking its contents; reopen when scheduled or if core progress becomes affected."
    },
    {
      "id": "L1-4",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L1-4: Projection redaction misses absolute paths outside three prefixes",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "C4 forbids private paths in hosted projections.",
      "trigger": "A projected question contains an absolute path such as /srv/acme/docs/spec.md.",
      "impact": "A directory prefix can remain in the local export; hosted publication is disabled and no upload is authorized.",
      "evidence": "safe_text covers /home, /Users and /tmp but not all absolute path roots; source-path inference.",
      "reason": "Defensive pre-hosting gap; current native/local-only release exposes no hosted projection. Must be reassessed before enabling hosting.",
      "recovery": "Keep hosting disabled; inspect exports before any future authorized sharing, and expand redaction before a hosted release."
    },
    {
      "id": "L1-5",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L1-5: Sites relay and nested design paths lack some focused coverage",
      "location": "codex/tests/test_sites.py",
      "requirement": "P6 test inventory includes fallback, relay framing and nested portable export.",
      "trigger": "A future change affects absent presentation tools, relay-result framing or nested save_design.",
      "impact": "Existing tests may miss those regressions; the coverage gap itself is not an observed failing runtime workflow.",
      "evidence": "The current tests focus on legacy fixtures and a presentation method that raises. The concrete SVG and visual-path defects are separately owned by L1-1/L1-2.",
      "reason": "Defer the remaining test expansion; only regression tests needed to prove the two required corrections are in this repair.",
      "recovery": "Reopen with owner scheduling or a demonstrated workflow failure; retain the precise remaining coverage limits."
    }
  ]
}
```
