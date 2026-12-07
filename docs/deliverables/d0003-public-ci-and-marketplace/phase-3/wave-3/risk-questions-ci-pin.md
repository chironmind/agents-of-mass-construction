---
type: brief
summary: Release re-check part 1 - risk-questions.md frontmatter set to Claude Code 2.1.337, Codex 0.174.0 and the build date, its questions re-read; CI's CLI install pinned to the same two versions.
phase: 3
wave: 3
model: sonnet
effort: high
depends_on: [wave-1/plugin-manifest-readme, wave-2/install-route-texts]
files: [common/reference/risk-questions.md, .github/workflows/ci.yml]
test: "f=common/reference/risk-questions.md; c=.github/workflows/ci.yml; grep -qx 'claude_code: 2.1.337' $f && grep -qx 'codex: 0.174.0' $f && grep -Eqx 'reviewed: (2026-12-(0[7-9]|[12][0-9]|3[01])|20(2[7-9]|[3-9][0-9])-[01][0-9]-[0-3][0-9])' $f && ! grep -Eq '2\\.1\\.317|0\\.166\\.0' $f && grep -Fqx '        run: npm install -g @anthropic-ai/claude-code@2.1.337 @openai/codex@0.174.0' $c && ! grep -Eq '2\\.1\\.333|0\\.172\\.0' $c && python3 -m unittest discover -s common/tests -k test_shipped_template_and_questions_are_well_formed"
status: approved
---

# risk-questions-ci-pin

## Task

Do row 5 of the phase 3 plan (release re-check, wave 3): set the risk questions' frontmatter and
CI's CLI pins to the versions the plan fixes, and re-read each question for problems newly known
or fixed. No new test (the plan says row 5 gets none).

## Context

- Versions the plan fixes: Claude Code 2.1.337, Codex CLI 0.174.0 (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133122Z-plan-phase-3-candidate-c8-ci-codex-pin.md`
  gives the Codex pin; the plan → `### The release re-check` row 5 and `### Decisions (the owner, 2026-12-07)` item 5).
  Before editing run `claude --version` and `codex --version`. If either is not 2.1.337 or
  `codex-cli 0.174.0`, stop and report the versions seen; edit nothing.
- `common/reference/risk-questions.md` lines 1-7 frontmatter: `claude_code: 2.1.317` (line 4),
  `codex: 0.166.0` (line 5), `reviewed: 2026-11-03` (line 6). Set them to `2.1.337`, `0.174.0`
  and the build date (`date +%F`, the day you edit). Keep `type`, `summary` and the key set.
  Line 13's "written for the Claude Code and Codex releases in the frontmatter" stays true.
- The six questions are lines 15-35. Read each against Claude Code 2.1.337 and Codex 0.174.0 for a
  problem newly known (add a question) or fixed by the releases (drop or reword one). Change a
  question only with a reason you can state; if nothing is newly known or fixed, change none and say
  so. Known newly relevant facts, from the plan's lookups: question 4 already asks whether this
  machine's tool versions match CI's pins; question 6 compares `checked_with` and `questions_for`.
  Do not name project paths or the owner in the questions.
- `.github/workflows/ci.yml` line 26, step "Install the CLIs":
  `run: npm install -g @anthropic-ai/claude-code@2.1.333 @openai/codex@0.172.0`. Replace only the
  two versions: `@anthropic-ai/claude-code@2.1.337 @openai/codex@0.174.0`. Touch nothing else in
  the file (lines 1-25 and 27-47 stay).
- Check both pins with `git grep -n -E "claude-code@|codex@" -- .github` after the edit: one hit,
  line 26, with the new versions.
- Not this brief's: `claude/AGENTS.md` and its "Verified tool facts" (`tool-facts-recheck`),
  `docs/PROPOSALS.md`, `docs/GLOSSARY.md` ("release re-check" mentions 2.1.317 and 0.166.0 as the
  state at d0003's start; leave it), `codex/` (never edit). Name any other file holding the old
  versions in your final message.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py` → `test_shipped_template_and_questions_are_well_formed` (about
  lines 182-188): asserts `claude_code`, `codex`, `reviewed` are keys of the frontmatter and no
  `model` key. Pins keys only, not values; passes unchanged and is in the `test` command.
- No test reads `.github/workflows/ci.yml` or the pins; no `codex/tests` file reads
  `risk-questions.md` (`git grep`, 2026-12-07; plan → `### Lookups` 5). No file added to `files`.

## New names

none
