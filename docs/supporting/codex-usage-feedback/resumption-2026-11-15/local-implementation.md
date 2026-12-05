---
type: log
summary: Signed Codex/shared implementation, measured local checks and explicit Claude integration blockers.
status: local-prepared-integration-blocked
---

# Delivered in this implementation turn

Signed source commit: **ea4325b60579e1750f238939cab0da35eed8e7b7**.
Source: approved `../plan.md` P3/P4/P6/P7, RC3 local compatibility, and the owner's
Codex-first instruction. This is local preparation, not a passed combined release.

- Repeated deliverables: separate intake/spec/design/reviews/phase histories,
  legacy preservation, explicit new-intake routing, recoverable signed starts and
  reserved IDs, scoped pending decisions/grants/controllers, and read-only status.
- Codex adoption: fresh PBBM threads through delivery B and two build waves,
  deliverable-bound markers, usage/evidence attribution, historical known-issue
  provenance, and both-host boundary checks before transfer.
- Reviewer compatibility: foreign Claude-host dispatch inputs and legacy records
  can seed a fresh complete review without resetting lap counts. Foreign plugin
  inputs have their own explicit identity. New submission validation stays strict.
- Optional presentation: deterministic static progress export, non-authoritative
  relay receipts and immutable inspected design snapshots. Hosted Sites settings
  remain disabled; no hosting, upload, access change or Site creation occurred.
- Shared procedures, Codex skills/roles, templates and documentation use resolved
  scope paths. Applied only the exact approved common/Codex charter wording.

No new Claude author/reviewer session or model call was launched. No implementation
review was commissioned; deferred reviews and live qualification remain in the
handover. The Claude source tree is byte-identical to the prior checkpoint.

## Validation

`local-validation.json` binds every changed product/test file to its SHA-256,
the signed source commit, suite outcomes and retained private log hashes.

| Check | Outcome |
|---|---|
| Common suite, separate process | 142 / 142 passed |
| Claude offline suite, separate process | 105 / 105 passed |
| Codex suite, separate process | 271 / 275 passed; four takeover failures below |
| Focused delivery / Sites / continuity tests | 40 / 40 passed |
| Portable package build | 96 runtime files; hash below |
| Copied-package smoke, source reads denied | Two deliveries, preserved history, static export, clean fixture passed |
| Diff whitespace and exact approved protected patch | Passed |
| Source commit GPG signature | Good |

Package hash: `b2adc5568802838bf96f9c0336798d2f40d2216e39c80f9a3d5963aa382462e3`.
No package was installed. `package-smoke.py` can be rerun against a copied bundle;
its Python audit hook denies reads/listing inside the original source checkout.

The four real integration tests still fail because the current Claude host lacks
`deliverable_boundary`. They are release/integration blockers, not deferred minor
findings, and are deliberately retained rather than skipped or converted to mocks:

- `test_runtime.ReviewFixes.test_legacy_origin_requires_transition_and_restores_claude_defaults`
- `test_runtime.Takeover.test_both_directions_keep_history_and_owner_guidance`
- `test_runtime.Takeover.test_existing_claude_guidance_is_preserved`
- `test_shared_runtime.Bundle.test_cache_layout_is_self_contained_and_transition_uses_explicit_target`

The separate new synthetic clear-hook test proves Codex's transfer contract and
identity preservation, not Claude's pending-intent detection. Claude must implement
its hooks and rerun the real cases. The synthetic rejecting-target fixture now
answers boundary inspection successfully before exercising its original later
settings-rejection/recovery behavior; it still tests that failure path.

## Corrections found during local validation

Required-behavior defects were fixed and covered before the final checks:

- Preserve a stale question's actual answer without granting authority even when
  the new index cannot resolve; migrate the fixture writer to the resolved intake.
- Read nested review status and the scoped handoff; isolate pending native attempts
  and reviewer session records by deliverable rather than subject name alone.
- Accept valid foreign/legacy previous records at canonical follow-up import while
  keeping new host submissions strict; retain foreign plugin inputs distinctly.
- Reject committed historical ID/layout/slug retargeting, inspect both hosts before
  transfer and retain source/target pending state on refusal.
- Test fixtures now explicitly opt into design `ask` for selection, and avoid
  redundant unchanged Git commits. These were fixture setup corrections.

An intermediate qualification test saw a changed package binding while source files
were still being edited. The final full run used stable product bytes and passed
that test. Its earlier failure is not claimed as successful evidence.
Three remaining nonblocking limitations are recorded in `known-issues.md`; none is
silently treated as individual owner acceptance or an instruction to fix everything.

## Next hand-in

Give **`claude-handover.md` in this directory** to the owner's later Claude session.
It contains the concrete interfaces, approved ownership boundary, four failing
cases, remaining adapter work and review/qualification gates. No new decision is
needed to prepare this handover; it does not authorize merge, installation, release,
hosted qualification or live-project trials.
