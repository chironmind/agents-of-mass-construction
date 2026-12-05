---
type: review
summary: Codex lap 1 on the v1.5 plan: not ready, 7 blocking and 1 minor; 7 fixed, 1 not changed (RULE-20).
lap: 1
verdict: not ready
codex_session: 01a1a9d5-05ff-7af1-bacd-d0629825dbc9
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, everything under reference/, skills/ and agents/, templates/project-agents.md, templates/project-claude.md, scripts/amc_check.py, tests/, docs/supporting/v1.5-build/run4-report.md, the "Later decisions" section of docs/supporting/v1.4-build/plan.md, docs/supporting/v1.4-build/review/impl-lap-3.md and impl-lap-4.md, codex/PROPOSALS.md, and, read-only, ~/Projects/project-t/archive/amc-v1.4/docs/supporting/amc-notes.md. Do not look anywhere else, and change nothing.

What this plan must do: release v1.5 of the plugin from demo run 4. (a) At a stop that ends its stage, and at the merge stop, make Claude Code plan mode's approval dialog the stop's approval, so one answer approves, clears context and carries on; after an approved merge the fresh context goes on to the next phase's plan (Charter Draft 8, RULE-27); keep a working path when the approval comes through Remote Control, which has no clear option. (b) Run the Codex preflight alone, and keep the session and subagents away from paths the project's settings deny. (c) Make full checker rounds read their required inputs and show it, with one automatic redo; code rounds read the brief, its inputs and the project glossary (Charter Draft 8, RULE-11). (d) Lower default_spawn_pct to a measured value. (e) Save the design's support file. Changes are to the Claude edition only; the Codex edition gets proposals. The interview record at the end of the plan is the maintainer's words; do not review it.

Review as an adversary, but only for what matters:
1. The approve-and-clear stop: steps that could lose or misrecord the approval and its word-for-word answer, leave the run lock held or taken twice, skip the spec-change proposal, run a merge without approval, start the next stage before the approval is committed, or leave the run unable to continue; include the plain-approve (Remote Control) path, the change-request path and a fresh context that fails before recording.
2. The checker change: a gate that could pass without the required reading, loop, or misrecord rounds; contradictions with RULE-11's Draft 8 text.
3. Contradictions with the charter (including the Draft 8 text), the glossaries, AGENTS.md's verified facts, or the scripts and tests; gaps that leave the implementer unable to act.
4. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `<plan>:97` — The record substitutes three fixed options and an abbreviated answer, although Remote Control offers only approve/reject and the documented fresh-context message contains the prewritten plan, not the selected option's exact text. This misrecords the exchange required by RULE-1; the truncation acknowledged at line 168 does not amend that rule. Fix: Specify a verified source that carries the actual offered options and selected answer across the clear, and record that evidence verbatim instead of inferred labels.
2. **BLOCKING** — `<plan>:111` — Failure before recording does not necessarily leave the document unapproved: scripts/amc_check.py:733-745 writes and stages approved statuses before committing, while status reads working-tree statuses. An interruption between those operations can select the next stage without a committed approval, and rerunning approve rejects the document as already approved. Fix: Add recovery before status-based dispatch that checks committed approval evidence and completes or reobtains an interrupted approval before allowing the next stage.
3. **BLOCKING** — `<plan>:104` — The lock is released before opening plan mode, but reacquisition is specified only for a plain Yes. Change requests and the ordinary-question fallback therefore reach writers, gate commits or approval commits without holding the run lock; their existing procedures do not acquire it. Fix: Require every same-session change-request, rejection and fallback path to reacquire the lock exactly once before acting, then release it when that path finishes.
4. **BLOCKING** — `<plan>:132` — Discarding the first incomplete reply loses its checker notes and the durable record that the automatic retry was used, contrary to RULE-11. Recording the second incomplete reply without an explicit invalid state also lets an unchanged round ending in pass be reused by stage-common.md's existing resume rules. Fix: Preserve both attempts verbatim with an explicit incomplete state and retry count, and make resume require a complete full check before treating that round as passed.
5. **BLOCKING** — `<plan>:96` — A plain approval invokes the same handler in the old session, including stages/merge.md → Merge, before requesting /clear. Thus Remote Control merges in the merge-stage context, contradicting Draft 8's requirement that an approved merge execute at the start of the next stage's context. Fix: For plain merge approval, commit the answer as a pending merge decision, release the lock and request /clear, then consume that decision in the fresh context before starting the next phase's plan.
6. **BLOCKING** — `<plan>:137` — Changing only the default breaks tests/test_amc_check.py:922-927, which expects four initial writer spawns at 80% usage to stop with an 8% estimate. With 0.75, the actual budget command returns ok because 80 + 4 × 0.75 + 3 = 86, below 90. Fix: Update the budget boundary fixture and expected estimate for 0.75 while retaining assertions for both admission and rejection.
7. **BLOCKING** — `<plan>:112` — The promised /amc:pbbm recovery cannot resume an interrupted spec approval: an unapproved spec yields stage spec, which pbbm excludes, so session.md's loop stops before reaching the approval. Fix: Give recovery the interrupted stage's command, using /amc:spec for a pending spec approval and /amc:pbbm for phase-stage approvals.
8. **MINOR** — `<plan>:154` — Draft 8 narrows code-checker reading, but the plan leaves GLOSSARY.md:12 defining every first change check as reading against the charter and both glossaries. The released glossary would contradict the new checker procedure. Fix: Include an update to the root glossary's checker definition that distinguishes document checks from code checks under Draft 8.

**Verdict:** not ready
