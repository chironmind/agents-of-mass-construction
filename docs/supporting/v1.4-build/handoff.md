---
type: log
summary: v1.4 build - merged to main (PR #230); run 3 archived for demo run 4, the first real run of v1.4.
---

# v1.4 handoff

Branch `v1.4-build`, from `main` at `504ea541`; merged to `main` as PR #230 (`a66aa4df`).

## Done

- Step 0: records (`plan.md` with the interview and later decisions, `run3-report.md`,
  `run3-audit.txt`, Codex laps on the plan). Probe P1 waived by the maintainer and deleted.
- Step 1: the host layer: `reference/host-claude.md`; intake and settings procedures in
  `reference/stages/intake.md` and `reference/settings.md`; thin entry points;
  `tests/test_host_layer.py`.
- Step 2: every stage ends the run with plan mode's clear-context approval, which starts
  the next stage fresh (`reference/host-claude.md` → "Clear"); the project settings key
  `showClearContextOnPlanAccept`; RULE-27, RULE-13 and RULE-33 in Draft 7. Untested: the
  next real run is its first use; the fallback is typing `/clear` and the next command.
- Step 3: plan-stage lookups; no session work from plans; RULE-16 changes gated.
- Step 4: minor fix for open gate notes; risk report in spec and plan laps; lap-3 role names.
- Step 5: `amc_check.py snapshot` / `stray`: the writers' stray check; builder report rule.
- Step 6: known issues: RULE-36, the template, procedures, status, the page panel.
- Step 7: stage markers through a shell variable; `run3-audit-fixed.txt` (totals unchanged).
- Step 8: `docs/supporting/risk-check-data.md`; the trimming idea in `PROPOSALS.md`.
- Step 9: charter Draft 7, `AGENTS.md` facts and layout, this note.
- Codex on the implementation: `review/impl-lap-1.md`, `impl-lap-2.md` (ready, steps 1, 3-8);
  `impl-lap-3.md`, `impl-lap-4.md` (the dropped plan-mode design).
- **Run 3 restart done (2026-11-04), for run 4:** `demo/restart.py --run 3 --amc v1.3
  --usage-from 2026-11-03T09:56:00+00:00 --usage-to 2026-11-03T23:48:33+00:00` (run 3's
  audit window), with the caches, `.venv`, bytecode and the app's `state/` (12 raw feed
  files, the maintainer's choice) discarded and `run3-report.md` added as
  `archive/amc-v1.3/maintainer-report.md`; `--apply` (new `main` `34e6da6`, tag
  `run-3/amc-v1.3` at `b3e8030`, transcripts kept in `~/.local/share/amc/runs/project-t/run-3`),
  then `--clean`; tag `run-3/amc-v1.3` pushed, the new `main` force-pushed and `origin`'s
  `amc/phase-1` and `amc/phase-2` (both inside the tag) deleted (the maintainer's choice).
  Run 3's phase branches are the local `run-3/amc-phase-1` and `run-3/amc-phase-2`, not pushed.

## Next

- Demo run 4: v1.4 on project-t, after the Codex plugin's steps 0-4 as decided; the first
  real use of step 2's clear-context approval. Codex watches it read-only to learn how to
  test its own edition.
- The Codex plugin: steps 0-4 on branch `codex-plugin` (`docs/supporting/codex-plugin/`);
  its step 5 is the maintainer's demos on each edition.
- Open question for the maintainer: AMC's procedures write their `mktemp` files (lap prompts,
  Codex replies, commit bodies, status JSON) to `/tmp` and never delete them.
