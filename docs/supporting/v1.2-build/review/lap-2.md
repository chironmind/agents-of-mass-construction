---
type: review
summary: Codex lap 2 on the v1.2 plan: all 10 lap-1 findings resolved; 2 new blocking findings, both fixed.
lap: 2
verdict: not ready
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, skills/*/SKILL.md, agents/*.md, reference/*.md, templates/*, scripts/amc_check.py, tests/test_amc_check.py, IDEAS.md. Do not look anywhere else, and change nothing.

What this plan must do: turn the maintainer's feedback after demo run 1 (quoted word for word in its "Interview record") and the decisions recorded there into concrete, buildable steps for plugin v1.2, including the charter amendments the maintainer approved, plus a restart of the demo repository. The "Facts" section was checked against Claude Code 2.1.316 documentation on 2026-11-02; treat those facts as given unless the plan contradicts itself about them.

This is lap 2. The plan has changed since lap 1. Lap 1's findings, numbered:
1. budget compared current usage with ceilings only; a batch below the ceiling could still exhaust quota (fix: admission check reserving estimated batch cost plus save reserve).
2. running every spec check before build needs code that does not exist yet (fix: a document-specific check).
3. open findings = blocking + not_resolved counts unresolved minors and forces extra laps (fix: preserve severity, stop laps when no blockers remain, then fix minors).
4. usage selection by project path mixes runs and cannot attribute Codex laps (fix: run selection and recorded Codex session ids per lap).
5. resume checks only the main checkout, not brief worktrees (fix: inspect every resumed worktree and ask keep-or-stash).
6. Codex quota snapshots never expire after a reset (fix: treat past resets_at as expired/unknown).
7. test-footprint census at brief time conflicts with files matching the approved plan row (fix: census at plan time, brief writer verifies).
8. stop sequence commits before writing the handoff (fix: write handoff first, commit together, verify clean).
9. glossary entries (finding, lap, orchestrator, send-back...) would contradict Draft 5 (fix: rewrite them in step 1).
10. dropping the questions file's model leaves questions_for without a source (fix: define it from release metadata).

In `resolved`, give each of those 10 numbers with RESOLVED or NOT RESOLVED and one sentence of evidence from the plan as it now stands. Then report only new problems the changes introduced, at most 5, using the same rules: a finding is BLOCKING only if it would change how the plugin or an agent behaves; anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Suggest no speculative edge cases. Each finding has its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:362–375 defines admission using current usage, estimated batch cost and a save reserve, with a below-ceiling rejection test.
2. **RESOLVED** — <plan>:319–323 introduces document-specific doc_checks and keeps full checks at build and merge.
3. **RESOLVED** — <plan>:130–134 and 324–326 preserve earlier findings' severity, stop laps when no blockers remain and require minor fixes before approval.
4. **RESOLVED** — <plan>:350–357 defines a selectable run window and attributes Codex laps through recorded session IDs.
5. **RESOLVED** — <plan>:278–283 checks the main checkout and every marked brief worktree before dispatch, asking keep-or-stash for each dirty checkout.
6. **RESOLVED** — <plan>:364–366 treats a snapshot whose resets_at has passed as expired and unknown.
7. **RESOLVED** — <plan>:299–301 assigns the census to the plan writer before wave assignment and makes the brief writer verify it.
8. **RESOLVED** — <plan>:270–274 writes the handoff before committing it with work in progress and requires a clean-status check.
9. **RESOLVED** — <plan>:193–201 explicitly rewrites the glossary entries that conflict with Draft 5.
10. **RESOLVED** — <plan>:338–344 derives questions_for from the questions file's release metadata and updates its consumers together.

### Findings

1. **BLOCKING** — `<plan>:324` — The new --previous severity lookup does not define how unresolved findings survive beyond the immediately preceding lap: scripts/amc_check.py:207–214 records earlier resolutions without severity and numbers each lap's new findings from 1. At lap 3, an unresolved lap-1 finding can therefore lose its severity or collide with a new lap-2 finding, producing an incorrect approval or fix list. **Fix:** Persist and pass forward a cumulative list of open findings with stable numbers and original severities, and test a finding that remains unresolved through three laps.
2. **BLOCKING** — `<plan>:281` — The new keep action sends every dirty checkout, including the main checkout, to a fresh builder. Retained spec or plan edits cannot be resumed that way because amc-builder requires an approved brief, forbids touching the main checkout and forbids editing the spec or plan. **Fix:** Route retained main-checkout edits to the appropriate stage agent and writer, reserving amc-builder for retained brief-worktree edits.

**Verdict:** not ready
