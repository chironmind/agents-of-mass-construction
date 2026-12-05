---
type: known-issues
summary: Local implementation limitations disclosed for the later integration review; no individual owner acceptance is inferred.
---

# Local implementation limitations

These observations are separate from required Claude adoption and review gates.
The orchestrator has classified them as nonblocking defensive limitations for
this local preparation. They are not independently reviewed or owner-accepted.

- LOCAL-1 — Interrupted abandonment can need manual reconciliation. Trigger:
  the process stops after committing the preserved archive but before saving the
  updated private journal. Impact: recovery may refuse an unexpected HEAD.
  Evidence: `amc_context.Lifecycle._abandon` commits the archive before saving its
  new receipt. The original and current bytes remain in the committed archive;
  no automatic rollback/discard occurs. Recovery: inspect archive, decision and
  journal, then reconcile the receipt; this exact interruption interval has not
  been qualified. Origin: new recovery functionality. Fix only if scheduled or
  integration evidence makes automatic recovery in this interval a release blocker.
- LOCAL-2 — Portable-design dependency checks are conservative static checks,
  not execution of arbitrary JavaScript. Trigger: computed URLs, dynamic imports
  or runtime-dependent assets outside the declared export. Impact: a design may
  need re-export to work offline. Evidence: `amc_sites.save_design` checks explicit
  files, common HTML/CSS references and obvious network dependencies. Selection
  still requires an actual inspection record and a decision binding exact bytes.
  Recovery: inspect the exported entry locally and include/rebuild missing assets;
  skip remains available. Origin: new optional export functionality. Broader
  application-build/runtime validation is not claimed by this static snapshot tool.
- LOCAL-3 — Fresh replacement review packets retain complete content and total
  wire-byte admission, but the continuity manifest removes per-input display-byte
  counts. Impact: overflow contributor attribution can group retained source bytes
  under instructions/diff rather than their individual files. Evidence:
  `amc_review_session.Session.packet` strips `visible_bytes`; total serialization
  is still measured by the admission gate. Origin: existing continuity behavior,
  now also used for foreign/legacy baselines. No claim that this improves capacity;
  optional diagnostic refinement can be scheduled separately.

Required integration blockers are listed in `claude-handover.md`. They are not
deferred under this nonblocking classification and must not be hidden by it.
