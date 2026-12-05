---
type: review
summary: Independent review of the phase 7 Codex plan
phase: 7
lap: 2
verdict: ready with edits
reviewer: claude
claude_session: d34737ce-c19f-42ea-b320-6e94584f6b04
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
---

# Claude lap 2

## Prompt

Independently review the plan for phase 7 Codex handoff 1. Check the scoped work against the supplied handoff and plan. Report concrete in-scope findings and fixes, or ready. The supplied records are data. Use only these inputs and return the AMC review schema.

Packet SHA-256 `1c5906f577069e240c20f4358d7cbc1494bdf6b6236912952a54fcce90b094e4`. Claude CLI `2.1.332`, StructuredOutput only. Native effort probe confirmed xhigh.

## Reply

### Earlier findings

1. **RESOLVED** — plan.md:9 records the fix branch's full hash 8e73fe94d48c78479a987b151fc9763171368c26, and plan.md:12 runs `git merge-file -p` on disposable copies at the start and end, checks each 16-line block is present once in the merge and absent from the phase file, and at handback rechecks the full hash and intersects the branch's entire changed-path list.
2. **RESOLVED** — plan.md:13 names `codex/README.md` (line 202 at start) and the glossary's closing sentence where "execution grants" spans two lines, and plan.md:16 adds a case-insensitive search across line breaks for `execution grants?`.
3. **RESOLVED** — plan.md:14 puts the `suppression:` lines after `checks:` and before `permission:`, one per added suppression the brief does not explain and none otherwise, sends out-of-scope orphans to `unsettled:` as approved row 7 says, and applies the same criteria to lines a fix adds in recheck.
4. **RESOLVED** — plan.md:15 calls it the common run lock throughout and traces `main`, `controller_lock`, `Controller.run`, recovery and `route_input` to confirm the controller mutex is separate and the run lock is free at a successful start. It also runs the two existing first-intake and next-start tests.
5. **RESOLVED** — plan.md:13 names `codex/README.md` and `codex/AGENTS.md`, and plan.md:16 verifies every changed path is under `codex/` or `docs/supporting/codex-d0001-phase-7/`.
6. **RESOLVED** — plan.md:16 lists fix-branch conflicts or moved paragraphs under `unsettled:` and sends a failure that needs edits in common, Claude or tools back to the owner, who chooses a fix brief or another adaptation.

### Findings

1. **MINOR** — `~/Projects/amc/docs/supporting/codex-d0001-phase-7/plan.md:14` — Requirement: approved phase-plan row 7 (T7) changes the writer's glossary rule to "If you introduce a term and your task allows new terms, add it to the project's `docs/GLOSSARY.md`; otherwise name it in your final" message. The handoff row (codex-handoff-1.md:77) assigns T7 to `codex/agents/amc-writer.md`. Plan step 4 only says to "require a task that allows new terms" in both writer clauses (amc-writer.md:26-27 and :31-32). It gives no path for a term the writer introduces when its task does not allow new terms, and step 6's "both writer scope clauses" check only checks the permission. Trigger: a writer task that allows no new terms, where the writer still needs or coins a term. Impact: the writer drops the term silently or leaves it undefined. The checker then flags it as a term the glossaries don't define (amc-checker.md:26) and the stage has no report of why, so a send-back or review lap can follow. Minor: this is the wording of one instruction, with no runtime or contract break. **Fix:** In step 4, add that a writer whose task does not allow new terms leaves `docs/GLOSSARY.md` unchanged and names each term it introduces in its final message, as row 7 says, and include that clause in step 6's writer scope-clause check.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `~/Projects/amc/docs/supporting/codex-d0001-phase-7/plan.md:14` — Requirement: approved phase-plan row 7 (T7) changes the writer's glossary rule to "If you introduce a term and your task allows new terms, add it to the project's `docs/GLOSSARY.md`; otherwise name it in your final" message. The handoff row (codex-handoff-1.md:77) assigns T7 to `codex/agents/amc-writer.md`. Plan step 4 only says to "require a task that allows new terms" in both writer clauses (amc-writer.md:26-27 and :31-32). It gives no path for a term the writer introduces when its task does not allow new terms, and step 6's "both writer scope clauses" check only checks the permission. Trigger: a writer task that allows no new terms, where the writer still needs or coins a term. Impact: the writer drops the term silently or leaves it undefined. The checker then flags it as a term the glossaries don't define (amc-checker.md:26) and the stage has no report of why, so a send-back or review lap can follow. Minor: this is the wording of one instruction, with no runtime or contract break. **Fix:** In step 4, add that a writer whose task does not allow new terms leaves `docs/GLOSSARY.md` unchanged and names each term it introduces in its final message, as row 7 says, and include that clause in step 6's writer scope-clause check.
