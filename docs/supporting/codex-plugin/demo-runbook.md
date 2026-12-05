---
type: log
summary: How the project-t demo is run, reset and measured, as the Claude edition's run 4 actually did it (2026-11-04/05), so the Codex edition's demo (plan step 5) can be run the same way and compared.
---

# Running the project-t demo

Plan step 5 (`plan.md`) runs the project-t demo once on each edition and compares them. This
is what the Claude edition's run 4 did, with the commands as run. Findings: `../v1.5-build/run4-report.md`.

## 1. Reset the demo repository

Between runs, `demo/restart.py` archives the finished run and starts `main` fresh (RULE-26).
Run 4's reset, from `~/Projects/amc`:

```
python3 demo/restart.py --repo ~/Projects/project-t --run 4 --amc v1.4 \
  --discard .venv/ --discard .pytest_cache/ --discard .ruff_cache/ --discard .mypy_cache/ \
  --discard '*__pycache__/' \
  --add ~/Projects/amc/docs/supporting/v1.5-build/run4-report.md:maintainer-report.md \
  --usage-from 2026-11-04T19:00:00+00:00 --usage-to 2026-11-05T03:10:00+00:00
```

1. Dry run (the command above). Every leftover must be an `--output` or match a `--discard`;
   the maintainer decides any new one (run 3's raw feeds in `state/` were discarded).
2. `--usage-to` covers the run's last response (03:02:56), not only its last commit (02:50:31).
3. The same command with `--apply`: tag `run-4/amc-v1.4` at the old `main`, `amc/*` branches
   renamed `run-4/amc-*`, transcripts kept in `~/.local/share/amc/runs/project-t/run-4/`, new
   `main` with `archive/amc-v1.4/` (`RUN.md`, `usage.json`, `audit.json`, the report).
4. Move the app's data aside: `~/.local/share/project-t` became `~/.local/share/project-t.run-4`.
5. Push the tag, then `git push --force-with-lease=main:<old origin main> origin main` (the
   maintainer's choice after runs 2-4). Phase branches stay local.
6. `--clean` only after the maintainer confirms: it deletes the leftovers, and this machine
   has no backups.

State now: project-t `main` is `a520e04` (archives of runs 1-4), clean, local and `origin` equal.

## 2. Start the run

- Claude edition: `cd ~/Projects/project-t && claude --plugin-dir ~/Projects/amc/claude`, then
  `/amc:intake ~/Projects/amc/common/demo/rough-idea.md`; then `/amc:spec`; then `/amc:pbbm`
  per phase.
- Codex edition: install and start as `../../../codex/README.md` says (`$amc:intake`, or
  `amc_run.py`), with the same rough idea, `common/demo/rough-idea.md` (bundled in the
  installed package as `common/demo/rough-idea.md`; the vendor split's SB-L1-2).
- Settings were the defaults (`amc.json`): stops `plan` and `merge`, `review_laps` 5,
  `risk_check` `spec-and-plans`, `design` `ask`.

## 3. Answers, for a comparable run

Run 4's intake asked 18 questions plus the design offer; every question, its options and the
answer are in `git -C ~/Projects/project-t show run-4/amc-v1.4:docs/supporting/intake.md`.
In order: Relevance, Social, Sources, Schedule, Run trigger, Window, Language, Checks, Doc
checks, Model, Phases, Merge, Fallback, Design (offer), Grouping, Extras, Failures, Design
(done). Where the Codex edition asks the same question, give the same answer; record any that
differ, so the two apps can be compared.

## 4. What the run asked, and when

- 28 questions: intake 18; spec 2 (headers "Off-topic", "Spec"); the three plan approvals and
  three merge approvals; a usage stop at briefs 1; a checker rerun at build 2.
- 13 stage ends, each with plan mode's approval: 10 answered in the terminal with
  `Yes, clear context …`, which started the next stage by itself; 3 answered through Remote
  Control, which lacks that option, so the maintainer typed `/clear` and the next command.
- 4 typed messages. Wall time 19:11 to 03:03 (7 h 52 min), with the maintainer's pauses.

## 5. Watching it

- The newest `.jsonl` in `~/.claude/projects/-home-user-Projects-project-t/` and its
  `subagents/`; `git -C ~/Projects/project-t --no-optional-locks log`; the progress page is a
  claude.ai artifact Codex cannot open.
- The observer starts outside the repo (here `~/Projects/amc`), read-only. AMC counts Codex
  sessions started inside the repo as the run's usage; run 4 had none unattributed.

## 6. After the run

1. The spec's checks on `main`: `uv run pytest`, `uv run ruff check`,
   `uv run ruff format --check`, `uv run mypy --strict src` (run 4: 230 tests, all pass).
2. AMC's records: `amc_check.py frontmatter <the docs>`, `caps`, `status` (stage `done`, lock
   free).
3. Tokens: `python3 demo/audit.py --root ~/Projects/project-t --from <start> --to <after the
   last response>`; Codex laps: `amc_check.py usage --root … --from … --to …`.
4. A row per risk report in `../risk-check-data.md` (`AGENTS.md` → "After a run on a project").
5. Read the run's `docs/supporting/amc-notes.md`; write the maintainer's report; then reset (1).

## 7. Run 4's numbers

| | Run 4 (Claude edition) |
|---|---|
| Versions | AMC v1.4 `a66aa4df`, Claude Code 2.1.318, Codex CLI 0.166.0 |
| Window | 2026-11-04T19:00Z to 2026-11-05T03:10Z |
| Result | phases 1-3 merged, 18 briefs (9, 6, 3), 230 tests |
| Context tokens | 124,745,709: intake 9.7M, spec 8.5M, phases 45.1M, 33.5M, 22.7M, outside stages 5.1M |
| Usage split | input 3,666; cache write 5,800,338; cache read 118,941,705; output 1,189,640 |
| Codex | 37 review laps; weekly window 19% to 22% |
| Questions | 28, plus 13 stage-end approvals |

Records: project-t `archive/amc-v1.4/`; transcripts `~/.local/share/amc/runs/project-t/run-4/`.

## 8. Differences the Codex edition must handle

- The reset's `.claude/settings.json` denies Read and Edit of `archive/**` for Claude Code
  only. A Codex-orchestrated run can read earlier runs' answers, specs and code in `archive/`;
  nothing in `codex/reference/` or `codex/scripts/` mentions it.
- `restart.py`'s usage and audit were written for Claude-orchestrated runs (Codex sessions are
  matched to review laps by the lap files' `codex_session`). Check what they report for a
  Codex-orchestrated run before relying on them; the edition's own report is
  `codex/scripts/amc_usage.py report`.
- Plan mode's clear is a Claude Code feature; the Codex edition starts a fresh thread per stage.
- The app writes outside the repo (`~/.local/share/project-t`); move it aside after each run.
