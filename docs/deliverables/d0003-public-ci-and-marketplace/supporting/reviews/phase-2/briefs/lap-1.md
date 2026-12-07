---
type: review
summary: Phase 2 brief set, lap 1: the Codex brief's leftover check forbids the strings its own required negative tests assert
phase: 2
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a24fe2-4aa9-73f3-afa7-d726411cd4ec
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the brief set for phase 2 of the project in
this repository. Read only: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, every brief under docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-*/, the phase's Codex brief docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md (Codex's matching change in its own area, outside the plan's table as the plan's `### Codex brief` says; Codex builds it itself once the phase merges, and its frontmatter names a Codex model by the user's decision),
the frontmatter of docs/deliverables/d0003-public-ci-and-marketplace/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set.

Report missing necessary context instead of guessing.

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status.

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave.
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md:82` — New completion-check conflict, not a confirmed regression: lines 98–101 require negative assertions for `claude_reviewer` and `roles.reviewer`, but this leftover check forbids both strings throughout `codex/`, including tests. Normal literal assertions therefore produce forbidden hits even when the implementation is correct, making the handoff check reject its own required coverage. MINOR because this concerns the acceptance instructions; no runtime defect is established. **Fix:** Explicitly allow these literals in the required negative tests while retaining the zero-hit requirement for production files.

**Verdict:** ready with edits

## Open findings

1. **L1-1** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md:82` — New completion-check conflict, not a confirmed regression: lines 98–101 require negative assertions for `claude_reviewer` and `roles.reviewer`, but this leftover check forbids both strings throughout `codex/`, including tests. Normal literal assertions therefore produce forbidden hits even when the implementation is correct, making the handoff check reject its own required coverage. MINOR because this concerns the acceptance instructions; no runtime defect is established. **Fix:** Explicitly allow these literals in the required negative tests while retaining the zero-hit requirement for production files.

## Outcome

2026-12-07. Minor fix after lap 1: a fresh writer per brief took its lap 1 finding and its gate's open minor notes; each fix passed its gate as a recheck. Checker-verified, not yet reviewed: lap 2 reviews them.

- L1-1: the Codex brief's leftover check keeps zero hits in codex/ production files, allows only the negative-assertion lines in codex/tests/test_host_layer.py, and anchors `roles\.reviewer` (db0f8ca, gate 2 on phase-2/brief/codex-brief).
- Gate minor notes fixed and resolved in each gate's round 2: codex-brief G1-1 to G1-5 (db0f8ca); reviewer-settings G1-1 (70ebe79); claude-lap-metadata G1-1 to G1-4 (36083df); reviewer-agent G1-1 to G1-6 (17a6903); review-lap-fallback G1-1 to G1-4 (856934b). reviewer-wording had none.
- Still open: none.
- Laps: 1 of 5 used, 4 left. Reviewed: 7bf6061. Fixed: db0f8ca to 856934b (milestone 640243b).
- follow-up review: due (lap 2).
