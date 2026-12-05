---
type: log
summary: v1.5 build - steps 0-6 committed on branch v1.5-build (from codex-plugin), Codex implementation review ready (lap 2), not pushed; next is the PR when the maintainer asks.
---

# v1.5 handoff

Branch `v1.5-build`, from `codex-plugin` at `3968dcc8` (it holds run 4's report and risk
rows; PR #231). Not pushed; no PR yet (the maintainer asks). Its PR goes to `main` once #231
has merged.

## Done

- Step 0: `plan.md` (the interview and later decisions, word for word), Codex laps 1-4 on the
  plan in `review/` (lap 4 ready), `run4-report.md`.
- Step 1: one question at each stop. `reference/host-claude.md` → "Clear" has the clear and
  approve forms; `reference/session.md` → "An approval with the clear" records the approval
  in the fresh context or in the session that asked; the merge is done by the approval and the
  fresh context goes on to the next phase. Two departures from the plan's text: the section
  is "An approval with the clear", not "An approval from plan mode", because shared files may
  not name host-only steps (`tests/test_host_layer.py`); and a change request is a second
  dialog, `# Change request:`, because `No, keep planning` leaves the session in plan mode
  (`plan.md` → "Later decisions").
- Step 2: the Codex preflight alone; denied paths (`host-claude.md` → "Project files")
  named in every task (`stage-common.md` → "Hand-in").
- Step 3: `agents/amc-checker.md` `Must read:` and `read:`; incomplete rounds recorded, rerun
  once, never standing at resume; `GLOSSARY.md` → checker.
- Step 4: `default_spawn_pct` 0.75; the budget test moved.
- Step 5: the design save keeps the files its pages load.
- Step 6: Charter Draft 8 (RULE-11, RULE-27); `AGENTS.md` facts from run 4 and
  `v1.5-build/`; five lines in `codex/PROPOSALS.md`.

Codex on the implementation: `review/impl-lap-1.md` (2 blocking: a code check's touched files under `Must read:`; a fresh-context merge runs merge.md "Inputs" first; both fixed), `impl-lap-2.md` (ready).

Checks: 124 root tests and 116 Codex-edition tests pass; `claude plugin validate .` passes
with the usual directory warnings; `plugin details` loads 8 skills and 5 agents.

## Next

- The PR, when the maintainer asks.
- The next real run exercises step 1 first: an approval in the terminal, one through Remote
  Control, and a change request.
- The Codex edition's own demo (`codex-plugin/demo-runbook.md`).

## Later maintainer decision — 2026-11-05

The maintainer agreed that both editions should re-review minor fixes while review
laps remain. See the [Claude handoff](../codex-plugin/claude-handoff.md) for the exact
decision, reviewed Codex reference and port checks. This is follow-up work after the
demos; it was not part of the completed v1.5 steps above.
