---
type: log
summary: Final retained-host cross-check found and restored D9/D10 writer batching and D18 grant-labelled approval/merge bodies.
---

# Retained-host audit

After implementation lap 1, re-read the original Codex intake/finishing/approval/merge
procedures and the approved vendor-split interview. D9 says the checkpoint writer updates
the bounded handoff; D10 explicitly leaves each host's record-writing mechanism unchanged.
Those mechanics were implicit after deleting Codex's stage copies. They are now explicit
in host Subagent/Clear: one writer saves each answer and handoff together, at most 80 lines,
no second handoff worker, exact pending question via follow-up, named stray paths, and
shared stage-end commit timing. The stopping checkpoint uses the same writer rule.

The old no-stop approval and local merge bodies cited the one-shot grant. Restored that
binding in host Approval with current-grant validation and the exact existing body text;
no new approval, PR permission or execution scope is inferred. These are preservation of
D9/D10/D18, not new common policy. No common or Claude file changed.

Implementation lap 3 reviewed this host-only diff, raised four minor findings, and lap 4
resolved all four with READY. The dispositions below record the final behavior.

## Lap 3 dispositions

1. The handoff explicitly shares intake's uncommitted-answer exception and resumes with
   the intake record unchanged, with no writer/gate on kept audit records.
2. Pending question text is finalized and recorded before the blocking question call.
   Every writing follow-up gets a writer usage check plus fresh snapshot/stray checks.
3. At a normal end, if no checkpoint writer exists, one is dispatched after its usage
   gate. At a usage stop we retain common's existing factual Stopping action and dispatch
   no new worker. We do not adopt the suggestion to start an ungated writer after a stop:
   common RULE-32 explicitly forbids a batch that does not fit. Common Stopping already
   instructs the orchestrator to save the handoff at that point; the host references that
   action, preserving a writer-authored index when available, not a new product draft.
4. Read-only `amc_manage.py grant-check --phase N` validates scope and returns the existing
   record path, without taking the controller lock. It works inside a live controller,
   verified by a subprocess test, and expires on changed spec. On failure host Approval
   reloads raw stops and asks at configured stops. Grant text is appended to B; exactly
   one --body-file carries the existing proposal/decision text and grant label.

No shared or Claude source changed. This small CLI addition and the host instructions
are the scope of implementation lap 4; prior runtime fixes remain READY from lap 2.
