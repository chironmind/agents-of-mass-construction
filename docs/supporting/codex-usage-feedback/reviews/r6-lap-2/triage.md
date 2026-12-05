---
type: log
summary: R6 lap2 independently resolves both blockers; six minor limitations are policy-deferred.
---

# R6 lap 2 closeout triage

Claude returned ready on product068d66b7, resolving L1-1's ordinary SVG blocker and L1-2's nested visual-record scope failure. The original three minor findings remain deferred; three newly identified limitations are also MINOR and are recorded for later. No further fix or review lap is required for R6 on this candidate. No individual owner acceptance is inferred.

All564 tests and the copied96-file package checks passed at this candidate. The later R4 chain correction belongs to R4 and its follow-up, not this verdict. RC3/RI/current-source native qualification and final acceptance remain separate. Hosting is disabled and the declined native self-test was not run.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/r6-lap-2/review.md",
    "sha256": "90deda5e0de34cb4b2ee8ce4e786b6a2784c979a7c3979d77fa2b713b8494775"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L1-3: A renderer update can collide with an unchanged local export directory (carried at lap2)",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "C4 optional local export should recover from rendering changes.",
      "trigger": "Export unchanged committed records after a template or renderer update.",
      "impact": "The immutable output check refuses changed HTML in the existing projection-hash directory; native progress remains available.",
      "evidence": "The directory is keyed by projection digest and publish refuses different existing bytes; source-path inference, not an executed upgrade probe. Lap2 carries this deferral without changed release impact.",
      "reason": "Recoverable optional presentation limitation with no data loss or core workflow blockage; policy-deferred.",
      "recovery": "Use native progress or regenerate only the ignored export directory after checking its contents; reopen when scheduled or if core progress becomes affected."
    },
    {
      "id": "L1-4",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L1-4: Projection redaction misses absolute paths outside three prefixes (carried at lap2)",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "C4 forbids private paths in hosted projections.",
      "trigger": "A projected question contains an absolute path such as /srv/acme/docs/spec.md.",
      "impact": "A directory prefix can remain in the local export; hosted publication is disabled and no upload is authorized.",
      "evidence": "safe_text covers /home, /Users and /tmp but not all absolute path roots; source-path inference. Lap2 carries this deferral without changed release impact.",
      "reason": "Defensive pre-hosting gap; current native/local-only release exposes no hosted projection. Must be reassessed before enabling hosting.",
      "recovery": "Keep hosting disabled; inspect exports before any future authorized sharing, and expand redaction before a hosted release."
    },
    {
      "id": "L1-5",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L1-5: Sites relay and nested design paths lack some focused coverage (carried at lap2)",
      "location": "codex/tests/test_sites.py",
      "requirement": "P6 test inventory includes fallback, relay framing and nested portable export.",
      "trigger": "A future change affects absent presentation tools, relay-result framing or nested save_design.",
      "impact": "Existing tests may miss those regressions; the coverage gap itself is not an observed failing runtime workflow.",
      "evidence": "The current tests focus on legacy fixtures and a presentation method that raises. The concrete SVG and visual-path defects are separately owned by L1-1/L1-2. Lap2 carries this deferral without changed release impact.",
      "reason": "Defer the remaining test expansion; only regression tests needed to prove the two required corrections are in this repair.",
      "recovery": "Reopen with owner scheduling or a demonstrated workflow failure; retain the precise remaining coverage limits."
    },
    {
      "id": "L2-1",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L2-1: Conservative export scan still refuses other namespace or inert URL text",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "C4 portable local design selection.",
      "trigger": "An otherwise portable design contains non-default namespaces, a DOCTYPE URL, an external link or inert JavaScript URL text.",
      "impact": "Selection refuses without changing source bytes; the operator can simplify the export or skip.",
      "evidence": "The narrow namespace fix intentionally exempts only the standard default SVG declaration. Raw lap2 resolves the ordinary SVG blocker and classifies the remaining refusal as MINOR.",
      "reason": "A disclosed format/ergonomic limitation of optional local design; standard standalone SVG now works, and the refusal loses no data.",
      "recovery": "Use the supported default SVG namespace and an explicit complete local file allowlist; remove unused declarations/links or skip. Do not rewrite meaningful content without inspection. Reopen when broader export formats are scheduled or required."
    },
    {
      "id": "L2-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L2-2: Local progress export does not include saved pending decisions",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "P6 progress display includes pending decision information where available.",
      "trigger": "Run the local export CLI while the controller holds a stage or wave question.",
      "impact": "The optional page omits the pending decision; the owning chat still presents it and retains all authority.",
      "evidence": "CLI calls export with pending=None, while the pending-aware caller requires currently disabled hosted presentation. Source-path inference; no runtime reproduction claimed.",
      "reason": "Optional display gap with the native question flow intact; defer.",
      "recovery": "Use the owning chat/controller for pending decisions. Do not infer that there is no pending question from the local export alone; reopen when scheduled."
    },
    {
      "id": "L2-3",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "R6 L2-3: Portable export checks do not recognize every asset-reference syntax",
      "location": "codex/scripts/amc_sites.py",
      "requirement": "C4 complete portable source and explicit asset allowlist.",
      "trigger": "An incomplete --file list omits an asset referenced through srcset, import strings, unquoted/uppercase attributes or object/poster forms.",
      "impact": "The snapshot can lack a referenced local asset and render differently; a corrected snapshot needs a new source-bound selection decision.",
      "evidence": "The current regex checks quoted lowercase src/href and url() only. Lap2 identifies an existing P6 validation limit; the namespace repair did not change this extraction.",
      "reason": "Requires an incomplete explicit file list; retain as a disclosed validation coverage limit, not a regression from this repair.",
      "recovery": "Inspect the explicit file allowlist and portable output for all asset dependencies. Use supported reference forms where practical; save corrected source only with a fresh matching decision. Reopen on owner scheduling or required export failure."
    }
  ]
}
```
