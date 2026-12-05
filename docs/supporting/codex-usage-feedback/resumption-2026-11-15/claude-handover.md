---
type: handoff
summary: Current handover after completed P5/H1/H2/H3 and Codex offline RC3 work; remaining native qualification and independent reviews, with explicit retained limitations.
status: native-and-review-work-pending
---

# Remaining Claude work — updated 2026-11-16

The owner clarified on 2026-11-16 that Codex may call Claude for review, but not
implementation. See `../resumption-2026-11-16/review-only-direction.md` for the exact
instruction. The blanket review prohibition below the old Codex-first decision is
superseded; independent reviews can run from here. Claude author sessions remain
excluded. This entry document replaces the earlier request to implement P5 or fix
four failing takeover tests: those tasks are complete.

## Reuse completed work

- P1 selectable questions, P2 admission, RF1 fallback and RC1 continuity retain
  their recorded reviews and source bindings. Do not restart their sizing reviews.
- RC2 adapter: `../../claude-reviewer-continuity/rc2-review-closeout.md`,
  `rc2-review-validation.json` and `rc3-handoff.md` in that same directory.
  Preserve raw verdicts alongside effective readiness and deferred minor findings.
- Claude P5: `../../deliverables-claude/plan.md` and `codex-handback.md`.
  Its implementation review is `../../deliverables-claude/review/implementation-lap-1.md`
  at `60b4c764`. Claude triaged I1-1 to Codex and deferred I1-2.
- H3 source-root correction: signed `bad2b294`. The two Claude acceptance tests
  remain unchanged from `9833bc63`.
- H1 revision field, H2 scoped spec-change path and portable-package smoke:
  signed `40d18221`, evidence in `h1-h2-validation.md`. The exact approved
  lifecycle/Sites wording has been applied by both editions; no new charter
  decision or patch application is pending.

## New Codex offline RC3 evidence

See `../reviewer-continuity/rc3/offline-validation.json`, `offline-triage.md` and
`offline_integration.py`. These execute production host wrappers with existing
scripted provider fixtures; they are not live/native qualification.

- Both host recording orders, carried findings and a fresh baseline after an
  intervening foreign lap are exercised against actual recorded sidecars.
- Shared dispatch/qualification locks are checked across processes in both
  directions. Codex recording previously bypassed that lock; the correction and
  regression test are in the same commit as these records. Completed results
  remain retryable without another provider invocation.
- Legacy records remain unchanged when followed through the real Claude wrapper.
- An isolated copied Codex package recovers and records a saved result with source
  checkout reads and model executable calls denied. The deliverable/export smoke
  has also been rebuilt and rerun.
- B1's retained-lap audit reconciles all 33 canonical Codex review records with
  their ledgers and retained native evidence. No activity was observed, but old
  server-request coverage is unknown. Do not turn that unknown into a blanket
  rerun or claim that offered tools were absent.
- RC3-LOCAL-2: Codex's per-project usage report omits foreign-host reviews. The
  originating Claude report counts the observed identity once. This is a documented
  reporting limitation, with the independent account-window admission gate unchanged.
  The full mixed-usage criterion is still unmet; the integration reviewer must see
  its nonblocking disposition. No individual owner acceptance is claimed.

The validation record binds the actual source/test hashes, package identity,
three-suite outcomes, offline probes and retained failed setup runs. Old validation
records remain historical and must not be relabelled as covering this source.

## Remaining execution order

1. Revalidate the exact current CLI/source/profile/package bindings before reusing
   native receipts. P5 changed the Claude reviewer source, so its former N1-N7
   receipt is historical. Its approved plan says to propose one current-source
   qualification run after R5, with the concrete cost, to the maintainer. Codex
   has not made that model call or inferred approval of a new live run.
2. Finish the finite live RC3 cases from `rc3-execution-map.md` and the settled
   RC2 `rc3-handoff.md`: supported fresh/provider-continuation routes, both host
   orders, interruption/recovery, current B1 declaration observation and the
   stated coverage gaps. Native Codex continuation remains unavailable.
3. Complete the applicable outstanding implementation/integration reviews under
   their existing subjects and counts: R3/R4/R6, RI and the separately declared
   `RC-integration/codex` and `RC-integration/claude`. Check the ledgers and the
   owner's instruction stopping additional rounds before commissioning anything.
   The new lock correction is Codex-authored and belongs with its applicable
   integration review; no independent approval is claimed for it here.
4. Measure complete actual packets before dispatch. `recording-lock-entry.json`
   is the pre-correction estimate, not an admission receipt for a future assembled
   packet. It preserves the unchanged 600,000-byte ceiling and 12,000-byte reserve,
   with growth risk explicit; no allocation or limit has been reset.
5. Preserve the passing local evidence unless new source changes warrant reruns.
   Any actual adaptation needed in `codex/` comes back to Codex; never edit it from
   Claude. Owner acceptance, installation, merge, push, release and hosted/live-
   project trials remain separate authority.

The orchestrator triages feedback under `docs/supporting/review-policy.md`:
fix release blockers and required-behaviour regressions; record nonblocking
findings in `docs/KNOWN-ISSUES.md`. Do not rebuild completed features, commission
repeat reviews of unchanged code, or infer individual owner acceptance from tests.
