---
type: review
summary: Codex lap 1 on the v1.2 plan: not ready, 10 blocking findings, all accepted and fixed.
lap: 1
verdict: not ready
---

# Codex lap 1

## Prompt

2>/dev/null | tail -c 20000
You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, skills/*/SKILL.md, agents/*.md, reference/*.md, templates/*, scripts/amc_check.py, tests/test_amc_check.py, IDEAS.md. Do not look anywhere else, and change nothing.

What this plan must do: turn the maintainer's feedback after demo run 1 (quoted word for word in its "Interview record") and the decisions recorded there into concrete, buildable steps for plugin v1.2, including the charter amendments the maintainer approved, plus a restart of the demo repository. The "Facts" section was checked against Claude Code 2.1.316 documentation on 2026-11-02; treat those facts as given unless the plan contradicts itself about them.

Review as an adversary, but only for what matters:
1. A decision in the interview record that the plan drops, contradicts or implements differently.
2. Contradictions within the plan, or between the plan and the parts of the charter, glossary, skills, agents, reference or scripts it does not change (something left behind that would conflict after the change).
3. Gaps that would leave the implementer or a later AMC stage unable to act, or a step that cannot work as written.
4. Anything likely to cause bloat, token waste or review loops that never end, since cutting token use is a main goal of this plan.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change how the plugin or an agent behaves; anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `<plan>:317` — The budget command compares current usage with ceilings, but RULE-32 promises to reject a batch that will not fit. A parallel batch launched just below a ceiling can exhaust the remaining quota before the save-work procedure runs, repeating run 1's failure. **Fix:** Define an admission check that reserves estimated batch or lap consumption plus saving capacity, and test a below-ceiling snapshot whose proposed batch exceeds the remaining allowance.
2. **BLOCKING** — `<plan>:293` — Running every spec check before the first build requires tests, code and tooling that the briefs have not created yet, especially after the planned clean restart. The plan provides no distinction between these expected failures and failures caused by documents. **Fix:** Run an available document-specific formatting check on the generated documents and retain the full project checks at build and merge.
3. **BLOCKING** — `<plan>:288` — The retained review procedure treats `blocking + not_resolved` as open findings, and `amc_check.py:231` counts unresolved findings without severity. A minor carried into lap 2 therefore triggers another review even when every blocker is resolved, contradicting the new no-extra-lap cleanup policy. **Fix:** Preserve each outstanding finding's severity and finish Codex review when no blockers remain, then fix all outstanding minors and rerun the gate.
4. **BLOCKING** — `<plan>:310` — Project-path selection includes both demo runs because the restart preserves the repository path and transcript history. Codex `cwd` also cannot distinguish individual review laps from other Codex invocations, so the promised run comparison and per-lap accounting lack a selection mechanism. **Fix:** Add explicit run/session selection, including a legacy run-1 selection, and record each review invocation's Codex session ID and subject/lap.
5. **BLOCKING** — `<plan>:260` — Resume checks only the main checkout for uncommitted work, although interrupted builders leave their work in separate brief worktrees. Continuing directly from those markers bypasses RULE-33's required user decision about that unfinished work. **Fix:** Inspect every resumed brief worktree as well as the main checkout and obtain the user's keep-or-stash decision before dispatching another agent into a dirty worktree.
6. **BLOCKING** — `<plan>:318` — Codex quota snapshots have no expiry treatment. After a usage stop, the newest recorded percentage can remain above the ceiling even after its reset time, preventing the next Codex invocation that would produce a fresh snapshot. **Fix:** Treat a Codex snapshot whose reset time has passed as expired and refresh it or use the documented unknown-data policy, with a reset-and-resume test.
7. **BLOCKING** — `<plan>:115` — The test-footprint census is added to briefs, but the retained briefs procedure requires `files` to match the approved plan row exactly (`skills/briefs/SKILL.md:28`). Discovering another affected test during brief drafting cannot satisfy both requirements, and a shared test can invalidate the planned parallel waves. **Fix:** Perform the census before assigning plan files and waves, then have brief drafting verify that the approved allocation includes those tests.
8. **BLOCKING** — `<plan>:253` — The stopping sequence commits first, writes the handoff afterward, then returns without committing it. The next stage agent is required to read only committed records, so the resume instructions are excluded and the stop itself leaves a dirty checkout. **Fix:** Write the handoff before the final stop commit and verify that it is committed before returning `usage-stop`.
9. **BLOCKING** — `<plan>:181` — The glossary amendments omit definitions that directly contradict Draft 5: `GLOSSARY.md:15` says minor findings remain unfixed, and line 22 limits reviews to two laps. Every agent receives this glossary, leaving conflicting behavioral instructions after implementation. **Fix:** Extend Step 1 to update the finding, lap, orchestrator and send-back definitions to the amended review limits and delegation rules.
10. **BLOCKING** — `<plan>:300` — Dropping the questions file's `model` leaves the report's required `questions_for` field without its defined source: the current template and scout procedure explicitly obtain it from that model field. Renaming the report type does not resolve this dependency. **Fix:** Define `questions_for` using the questions file's release and review metadata, and update the report template, scout handoff and corresponding tests together.

**Verdict:** not ready
