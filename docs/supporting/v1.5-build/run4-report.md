---
type: log
summary: Demo run 4 (AMC v1.4 on project-t, 2026-11-04/05) - all three phases merged; what the maintainer raised and the run's 5 maintainer notes, with evidence, as measured for the v1.5 plan.
---

# Demo run 4: findings for v1.5

Run 4 ran AMC v1.4 (`a66aa4df`; the `codex-plugin` branch's Claude plugin is identical) on
project-t from 2026-11-04 19:11 UTC to 2026-11-05 03:03: intake, spec and phases 1-3 (core,
social, search), all merged (`d4708ee merge phase 3: approved by user`). It is the first run
since run 1 to finish every phase. Codex watched read-only from `~/Projects/amc` to learn how
to test its own edition (`codex-plugin/plan.md` step 5).

Checks on `main` after the run: `uv run pytest` (230 passed), `ruff check`,
`ruff format --check` and `mypy --strict src` pass; `amc_check.py frontmatter` and `caps`
pass; stage `done`, run lock free. The app ran once after the merge
(`~/.local/share/project-t/digest-2026-11-05-030312.html`).

Sessions (`~/.claude/projects/-home-user-Projects-project-t/`): `3c1f5995…` intake,
`6ccf2e31…` spec; plan, briefs, build and merge of phase 1 `87cf7c3f…`, `64f1d238…`,
`d0cf2a2f…`, `78c5fb6e…`; phase 2 `035f0fb4…`, `4d15f685…`, `8df4f0ff…`, `abdc201e…`;
phase 3 `7dd9059e…`, `48ed85f9…`, `36e1c025…`, `18c5623b…`. Maintainer notes: project-t
`docs/supporting/amc-notes.md`.

## Tokens

`demo/audit.py --from 2026-11-04T19:00Z --to 2026-11-05T03:10Z`: 124,745,709 context tokens
(session 101.7M, writers 13.1M, checkers 4.8M, builders 3.4M, designer 1.2M, scout 0.6M).
Unresolved is at most 4.7% per stage and role, except build phase 3's session (5.7%).

| Part | Context tokens |
|---|---|
| intake | 9,728,998 |
| spec | 8,517,130 |
| phase 1 (9 briefs) | 45,132,005 |
| phase 2 (6 briefs) | 33,527,903 |
| phase 3 (3 briefs) | 22,705,771 |
| session outside stage markers | 5,133,902 |

Run 3: 153,667,659 for intake, spec and two phases; run 2: 124M for phase 1 alone. Codex: 37
review laps, no unattributed Codex session (the observer was not counted), weekly window 19%
to 22%.

## Clearing context at each stage (RULE-27)

- Of 13 stage changes, 10 began with plan mode's `Yes, clear context …` ("Implement the
  following plan", from `d0cf2a2f…` at 21:58 on), and each carried on by itself. The first
  started at 34,210 tokens of context against 44,802 for `/clear` and `/amc:pbbm`
  (`64f1d238…`), loaded the `amc:amc-*` agents and never read the old transcript.
- 3 (intake to spec 19:55, spec to plan 1 20:24, plan 1 to briefs 21:01) were approved through
  Remote Control: the session got a plain approval and asked for `/clear` and the next
  command, which worked. Maintainer: "it's not in the phone, but yes it's visible in the
  cli". The setting was committed at 19:19 (`85559ac`), before all three.
- When the option is picked, the old session's transcript ends at plan mode; the answer never
  reaches it (`64f1d238…` ends at EnterPlanMode, 21:44).

## Two questions at each stop

Maintainer: "Also when we approve a plan in pbbm we still get asked to clear right afterwards
shouldnt that all be one command". Six stops asked the approval question, then opened plan
mode for the clear: the spec, plans 1-3 and merges 1-2 (merge 3 ended the run). Plan 1:
question 20:48, answered 20:56; plan mode 20:57, approved 21:01. The v1.4 option the
maintainer chose ("approve = clear") read "that click approves, clears and carries on"
(`v1.4-build/plan.md` → Later decisions); step 2 kept "stop questions are asked as before"
after Codex laps 3-4 (`v1.4-build/review/impl-lap-3.md`, `impl-lap-4.md`).

## Build-stage checkers skim

`agents/amc-checker.md` `full` says "Read the whole draft, or for a change all of
`git -C <worktree> diff <phase branch>...HEAD` and the files it touches"; the inputs, charter
and glossaries appear only under "Your task gives". Full rounds, from the checker transcripts:

| Rounds | Count | ≤3 tool calls | Of those, pass | Read the charter | Read a glossary |
|---|---|---|---|---|---|
| run 4, changes | 11 | 10 | 8 | 1 | 4 |
| run 3, changes | 21 | 14 | 10 | 0 | 4 |
| run 4, documents | 22 | 0 | - | 6 | 19 |

Gate 1 on `phase-2/wave-1/feed-helpers` (`8df4f0ff…`, 00:37): two calls of one command (the
diff and the brief) and "pass" in about 7 s. The maintainer chose a rerun; round 2 found G2-1
[blocking], a test fake that does not copy `urlopen`'s signature (RULE-8), visible in the
diff. It recurred at `social-source-list`, with the task saying every input must be read
(note 5).

## The demo's archive deny rule

`demo/restart.py` writes `Read(archive/**)` and `Edit(archive/**)` denies. Bash commands naming
`archive` were refused, even one using `--exclude-dir=archive` (run 3), and the refusal does
not name the rule. Run 4: 5 refusals (intake 2, spec 1, a plan 1 subagent 2). At intake the
Codex preflight shared a command with `ls -la .claude archive`, so the session stopped to ask;
run alone it passed. Run 3: intake and two writers searching for tests.

## Maintainer notes (5)

1. `stages/intake.md` "Design" step 6: the saved boards load `./support.js` from the Design
   editor, which the save leaves out, so they do not render outside it.
2. `stage-common.md` "Usage gate" / "Stopping": no step for the user going past a usage-gate
   `stop:` (briefs phase 1, `budget --role writer --count 9`); the session asked a blocker
   question and recorded the override in an empty commit.
3. `agents/amc-builder.md`: feed-helpers' builder's first final message was "placeholder";
   continued once, it reported (run 3: about 15% of Sonnet builders did this).
4. and 5. The skimming checkers above.

## Found while checking

- The "apply risk mitigations" commits are empty again (runs 3 and 4); the change lands in the
  gate commit before it (`risk-check-data.md`).
- Shared resources (Q7) was medium for the first time (plan 2, Reddit's rate limit).
- The app keeps its data (runs and shown items) in `~/.local/share/project-t`, outside the
  repo. At the restart the maintainer chose to move it aside, so the next run starts without
  run 4's state.
