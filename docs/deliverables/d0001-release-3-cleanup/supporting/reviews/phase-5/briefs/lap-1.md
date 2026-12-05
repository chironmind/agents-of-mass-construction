---
type: review
summary: Codex lap 1 on phase 5's brief set
phase: 5
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a21202-0f60-7191-8570-782af3049ed0
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of the brief set for phase 5 of the project in
this repository. Read only: docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, every brief under docs/deliverables/d0001-release-3-cleanup/phase-5/wave-*/,
the frontmatter of docs/deliverables/d0001-release-3-cleanup/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set (RULE-8).

When the host identifies this as a continued reviewer session, use the verified retained
baseline together with every supplied delta. Check the stated lap scope; continuation
does not change it. Report missing necessary context instead of guessing. Do not request
another lap solely to remain active or to consume an allowance (RULE-3, RULE-12).

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status (RULE-8).

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave (RULE-9).
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

Project policy: release-readiness-v1.
Under release-readiness-v1 a finding is BLOCKING only when evidenced impact prevents the
agreed deliverable or next authorized stage, violates an essential release constraint,
or is an unintended regression of previously working required behaviour. Other defects
and defensive improvements are MINOR and are recorded for later; they require no fix or
extra lap. A defensive safeguard against credible serious harm can still block.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression. The orchestrator records
the final disposition; do not rewrite raw history or claim a deferred issue is fixed.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready". Under release-readiness-v1 use
"ready" when no release-blocking edit is required, even with disclosed MINOR findings;
recording and orchestrator triage still precede the effective gate. Required checks must pass.

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md:10` — The final sweep exempts new tests only when a matching line contains assertNotIn(, hasattr( or SystemExit; ordinary implementations of row 1’s required filesystem assertions and multiline deliverable-recover test therefore fail the gate, despite satisfying their brief. Synthetic replay confirmed these permitted test lines return failure; this is a new gate defect, not an established implementation regression, and blocks completion because the final brief cannot edit common/tests/test_deliverables.py. **Fix:** Replace the assertion-string exemption with file-scoped exemptions covering the required removal tests, including their filesystem assertions and multiline CLI calls, and verify those examples pass the sweep.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md:10` — The final sweep exempts new tests only when a matching line contains assertNotIn(, hasattr( or SystemExit; ordinary implementations of row 1’s required filesystem assertions and multiline deliverable-recover test therefore fail the gate, despite satisfying their brief. Synthetic replay confirmed these permitted test lines return failure; this is a new gate defect, not an established implementation regression, and blocks completion because the final brief cannot edit common/tests/test_deliverables.py. **Fix:** Replace the assertion-string exemption with file-scoped exemptions covering the required removal tests, including their filesystem assertions and multiline CLI calls, and verify those examples pass the sweep.

## Outcome (2026-11-25)

- Raw verdict: ready with edits, unchanged. Effective readiness: not yet ready; the gate completes only once a follow-up lap reviews the fix (`readiness`: `gate_complete` false, L1-1 open as blocking).
- Laps: 1 used of 5, 4 left. No extra lap was asked for.
- Reviewed revision: the brief set as committed before b10c29ae (the commit that added this lap file). Fixed revision: f9bfd31c.
- L1-1 (BLOCKING): fixed by a fresh writer of `remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase` (gate round 3, f9bfd31c). The sweep's `NEW` assertion-string exemption is replaced by `X`, which lets through every hit line in `common/tests/test_deliverables.py` and only `assertNotIn(` lines in `claude/tests/test_host_layer.py`; no other file and not `codex/` is exempt. The writer replayed the filter on sample lines (row 1's `exists` assertions for `.git/amc-deliverable-starts` and `legacy-d0001-handoff.md`, a two-line `run('deliverable-recover', …)` call, `assertNotIn` lines, a row-7-style `layout` line): all passed, and a real leftover `pending_starts = []` in `common/scripts/amc_check.py` failed. The round's checker confirmed rows 1, 3, 4 and 5 each end with a leftover step over `common/tests/test_deliverables.py`. Reported as not re-reviewed until lap 2.
- Triage: `docs/deliverables/d0001-release-3-cleanup/supporting/reviews/phase-5/briefs/triage.md`. No finding is deferred or accepted.
- Follow-up: due, lap 2 on the fixed set, to review the blocking fix and the affected brief.
