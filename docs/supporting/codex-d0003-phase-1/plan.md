---
type: plan
summary: Implement d0003 phase 1's Codex agent rules and host hand-in under a reviewed by-hand plan.
---

# d0003 phase 1 Codex agent rules on main

Authority: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md`
→ `## Task`, `## Context`, `## New names`. This is Codex's by-hand companion build after
phase 1 merged, not another AMC stage. Verified before drafting: `main` is
`564652a87499d2c7b04aee13d2a984f9f2de3750`; `docs/deliverables.md` SHA256 is
`dc30e826e610aa04f642061c526934168e563a8ef7a01f5d79f8d168f7631b83`.

Shared behavior already landed: `common/reference/stage-common.md` → `## Run boundary`,
`common/reference/stages/build.md` → `## Waves`, and
`common/reference/stages/merge.md` → `## Issue route`. Match these and the project guides.
Only the brief's five Codex files change; evidence stays in this folder. Keep `common/`,
`claude/`, all charters, the reviewer route, usage gate and host raw-evidence routing unchanged.

1. Have Claude independently review this plan before implementation, following
   `codex/AGENTS.md`; record the verdict and any corrections here. Recheck the baseline and
   index pin before editing. Introduce `AgentRules` before `if __name__` in
   `codex/tests/test_host_layer.py:116-117`, using its existing `REPO`, `COMMON`, `HOST`,
   `re` and unittest conventions. Collapse whitespace and anchor each assertion to the
   exact section the brief names. Use a separate `self.subTest` for every expected string
   or check, including each report line and order relation, so one failure cannot hide
   another. Assert every listed string, builder report order,
   writer poor-pattern destination, identical outside-project sentence, Ask's 400-character
   verbatim proximity and Subagent's 500-character reference proximity. Assertions use the
   brief's expected words, not values extracted from the changed files. Check the scout's
   outside-project sentence only between `- Inspect; never change anything` and
   `- Answer every question`. Classify expectations before running: the writer's existing
   `- YYYY-MM-DD — idea — why it is not planned` format and the builder's existing
   `commits:`, `test:`, `checks:`, `suppression:`, `permission:`, `unsettled:` and
   `candidate issue:` lines and their relative order are preservation checks, expected
   to pass before and after. New behavior includes `proposal:` presence and its position
   between `unsettled:` and `candidate issue:`; check those independently of preservation.
   Make missing anchors or proximity subjects fail their own subtests without aborting
   later expectations. Run before product edits from the repo root:
   `TMPDIR="$(python3 common/scripts/amc_check.py --host codex temp --label agent-rules-before)" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest codex.tests.test_host_layer.AgentRules`.
   Step 5's environment boundary applies to every run in this plan. Save the baseline
   revision, actual command including environment, and each new-behavior subtest's failure;
   record preservation checks as baseline passes. Correct assertion defects against the
   brief before proceeding; a preservation pass is not a defect. Never weaken expectations
   to fit the implementation.
2. Update `codex/agents/amc-builder.md` → numbered steps 1 and 3, report block and closing
   prose. Step 1 uses the supplied test temp folder, made by
   `<check> temp --root <worktree> --label brief-test`, and sets `TMPDIR` for every command
   that writes temporary files, compilers included; nothing under `/tmp`, including host
   scratch. Preserve the raw-attempts evidence exception. Step 3 follows the spec, guide
   files, linters, formatters and checks: existing code is something to fit with, not a
   model to copy. Report each poor pattern without copying or fixing it as
   `proposal: <path:line> — <the pattern> — <what the conventions say instead>`.
   Insert that optional line between `unsettled:` and `candidate issue:`, preserving all
   other report order and adding the one-per-pattern closing sentence.
3. Give builder, writer and scout the brief's identical outside-project sentence.
   `codex/agents/amc-writer.md` uses the same conventions rule and sends each poor pattern
   to `docs/PROPOSALS.md` in its existing dated-line format.
   Put the scout's identical outside-project sentence inside its Inspect bullet.
   `codex/agents/amc-scout.md` → Inspect bullet permits machine-tool inspection, never
   other projects' files, runs no suite or build or other temporary-file-writing command,
   and answers question 5 from briefs and records.
4. In `codex/reference/host-codex.md` → `## Ask`, add only the missing pick rule: one question
   numbering only the notes, explicitly offering file none, all, or some by native selection
   or named choice; some supplies typed note number(s) in that same question. Tell the terminal
   user that bare numbers select notes and named all/none are available. Retain typed numbers
   verbatim as the pick, not an authorization answer. Read them from the raw verbatim answer,
   independently of numbered-menu matching or the selected option ID: raw `2` picks note 2.
   Retain native none/all/some selections and ordinary authorization questions' existing
   behavior. In `## Subagent`, extend the existing
   worktree hand-in paragraph with creation of the builder's test temp folder, its path in
   the task and `TMPDIR`, citing the shared Run boundary. Leave `## Project files` alone.
5. Run the approved brief's exact `test` command, including its independent text check,
   then run `python3 -m unittest discover -s codex/tests` once. Every suite/check uses a
   repository-local `<check> temp` folder as `TMPDIR`; set `PYTHONDONTWRITEBYTECODE=1`.
   Here `<check>` is `python3 common/scripts/amc_check.py --host codex`; use an appropriate
   label for each check, never `/tmp`. Record commands, results and actual limitations here.
   Run the brief's leftover search for `amc_statusline`, `amc-usage.json` and
   `AMC_CLAUDE_USAGE` under `codex`; expect no hits and report any. Remove only newly
   uncalled material within the five files; report any outside that scope.
6. Have Claude independently review the complete implementation, exact-brief result,
   before/after evidence and full Codex result. Resolve findings within scope, retaining
   review laps and correction evidence here; rerun affected checks after corrections.
   Check the final diff's allowed paths, whitespace and repository leak rules, with
   repository-local `TMPDIR` for checks. Commit the reviewed implementation and records
   locally on `main` using existing signing and archive-exclusion settings; verify the
   signature and resulting working-tree state. No push, release, installation or handover
   document is part of this work.
