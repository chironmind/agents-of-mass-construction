---
type: log
summary: Codex handoff 1 for phase 8 (record code) - the start condition, the one checkable end, what waves 1 to 3 changed, Codex's three parts (render_lap's no-meta calls, 222 record-code files, the 20 known-issues lines by line, id and record), the counts and the one handback form, re-measured at Base.
phase: 8
---

# Codex handoff 1

Base: `65a71717` (`git rev-parse HEAD` at this writing: phase 8 after waves 1 to 3; this wave's other brief is `docs/BACKLOG.md` only, and it runs beside this one).
D = `docs/deliverables/d0001-release-3-cleanup`, P = `D/phase-8/plan.md`, KI = `docs/KNOWN-ISSUES.md`. Each count and line
below was re-measured at Base with `git grep -n`, `git ls-files` and `sed -n <n>p`. Rows are P → `## Waves`. Codex plans and
builds its own change from this handoff (`AGENTS.md` → "How changes are made"); this file is not the run's handoff note.

## 1. Start condition

Codex runs these before it writes; if one fails it does not start and says so (P → `## Approach` → "Codex in step").

- Waves 1 to 3 have merged to `amc/d0001/phase-8`:
  `grep -L '^status: merged' D/phase-8/wave-{1,2,3}/*.md` prints nothing.
- No Claude brief is building: `git branch --list 'amc/d0001/brief/*'` prints nothing; `git worktree list` shows only
  the main checkout; `git status --porcelain` is empty. At this writing this brief's own branch and worktree exist;
  they are gone once it merges.
- Codex records `git rev-parse HEAD` as `<start>`.
- Codex writes only in `codex/`, its five record folders (section 6) and `docs/supporting/codex-d0001-phase-8/` (its
  plan, reviews and handback).

## 2. The one checkable end

All of, at Codex's commit on `amc/d0001/phase-8`:

- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes (`TMPDIR` under
  `~/Projects/amc-probes/<dir>`).
- `git status --porcelain` is empty.
- `git diff --stat <start>..HEAD -- common claude tools` is empty.
- `git ls-files 'docs/supporting/*.py'` prints nothing.
- Every `render_lap(` call in `codex/tests` passes a `meta` argument (wave 4's row 8 makes `meta` required, so none may
  rely on its default).
- `docs/supporting/codex-d0001-phase-8/handback.md` is committed (section 7).

Wave 4 starts when Codex's change is committed on the branch and `git status` is clean.

## 3. What Claude changed in waves 1 to 3

By plan row:

- row 1: `tools/backlog.py` is `check` and `list` only.
- row 2: the 3 `.py` files in `docs/supporting/v1.2-build/` are out.
- row 3: `AGENTS.md`, `CLAUDE.md` and `docs/GLOSSARY.md` point at the cut tool.
- row 9: `claude/templates/project-agents.md`.
- row 4: finished entries and tracking fields are out of `docs/BACKLOG.md`, two templates and `docs/PROPOSALS.md`.
- row 5: six new and three rewritten entries in `docs/BACKLOG.md`.

None is a file or name Codex reads or calls: nothing Codex reads (P → "Codex in step":
`git grep -n -E 'backlog|BACKLOG|plan-summary|claude/templates'` over `codex/`, re-run at Base; backlog search hits: 0).

Then wave 4, after Codex: row 7 sweeps KI (removes each line the handback reports `fixed` or `gone`); row 8 makes
`render_lap`'s `meta` required in `common/scripts/amc_check.py` (`def render_lap(reply, prompt, summary, lap, phase,
open_findings, meta, reviewed=None)`), so Codex's calls must pass it first.

## 4. Codex's parts

P → "Codex in step", as measured at Base.

| Codex now | Row | Codex's part |
|---|---|---|
| `codex/tests/test_review_sessions.py:491`, `:513`, `:570` call `render_lap` with no `meta`: the test at `:488` (`test_legacy_lap_without_sidecar_is_readable_but_never_verified`), the helper `quota_after_historical_lap` (`:504`, its call at `:513`, reached with `False` from the tests at `:555` and `:561`) and the test at `:567` - 4 tests | 8 | pass a lap's metadata, or remove a test that exists only for the no-metadata lap with that path (Q27); `:472` and `codex/tests/test_runtime.py:115` already pass it; Codex's own legacy-lap reading `codex/scripts/amc_review.py:321` is its to judge |
| the 222 `.py` files in its five record folders: `docs/supporting/codex-usage-feedback/`, `docs/supporting/codex-plugin/`, `docs/supporting/vendor-split-codex/`, `docs/supporting/claude-reviewer-continuity/`, `docs/supporting/review-readiness/` (counts in section 6) | none | one scripted `git rm` (``git ls-files -z -- 'docs/supporting/*.py' | xargs -0 git rm -q --``, run once; `docs/supporting/v1.2-build/` is already out) |
| the 20 known-issues lines (section 5) | 7 | each fixed, or gone with evidence, or in `unsettled:` |

## 5. The 20 known-issues lines

KI line numbers are KI's at Base (wave 4 changes them; no earlier wave does); the blank lines between are not entries.
Each id is the line's text after the date and ` — `, up to the first `:`; `R6 L1-3` appears at 42 and 54, so the line number
tells the copies apart. Each path is the line's `decision:` word, copied, not opened.

| KI line | Id | Record named by its `decision:` |
|---|---|---|
| 8 | RC3-LOCAL-2 | docs/supporting/codex-usage-feedback/reviewer-continuity/rc3/offline-triage.md |
| 42 | R6 L1-3 | docs/supporting/codex-usage-feedback/reviews/r6-lap-1/triage.md |
| 44 | R6 L1-4 | docs/supporting/codex-usage-feedback/reviews/r6-lap-1/triage.md |
| 46 | R6 L1-5 | docs/supporting/codex-usage-feedback/reviews/r6-lap-1/triage.md |
| 48 | R4 L1-1 | docs/supporting/codex-usage-feedback/reviews/r4-lap-1/triage.md |
| 50 | R4 L1-3 | docs/supporting/codex-usage-feedback/reviews/r4-lap-1/triage.md |
| 54 | R6 L1-3 | docs/supporting/codex-usage-feedback/reviews/r6-lap-2/triage.md |
| 56 | R6 L1-4 | docs/supporting/codex-usage-feedback/reviews/r6-lap-2/triage.md |
| 58 | R6 L1-5 | docs/supporting/codex-usage-feedback/reviews/r6-lap-2/triage.md |
| 60 | R6 L2-1 | docs/supporting/codex-usage-feedback/reviews/r6-lap-2/triage.md |
| 62 | R6 L2-2 | docs/supporting/codex-usage-feedback/reviews/r6-lap-2/triage.md |
| 64 | R6 L2-3 | docs/supporting/codex-usage-feedback/reviews/r6-lap-2/triage.md |
| 66 | R4 L1-1 | docs/supporting/codex-usage-feedback/reviews/r4-lap-2/triage.md |
| 68 | R4 L1-3 | docs/supporting/codex-usage-feedback/reviews/r4-lap-2/triage.md |
| 72 | R4 L2-1 | docs/supporting/codex-usage-feedback/reviews/r4-lap-2/triage.md |
| 86 | RC integration Codex L1-4 | docs/supporting/codex-usage-feedback/reviews/rc-integration/codex-lap-1/triage.md |
| 88 | RC integration Codex L1-4 | docs/supporting/codex-usage-feedback/reviews/rc-integration/codex-lap-2/triage.md |
| 90 | RC integration Codex L2-1 | docs/supporting/codex-usage-feedback/reviews/rc-integration/codex-lap-2/triage.md |
| 92 | RC integration Codex L2-2 | docs/supporting/codex-usage-feedback/reviews/rc-integration/codex-lap-2/triage.md |
| 94 | RC integration Codex L2-3 | docs/supporting/codex-usage-feedback/reviews/rc-integration/codex-lap-2/triage.md |

The 6 "carried at lap2" copies and their originals, by KI line: 54 copies 42, 56 copies 44, 58 copies 46, 66 copies 48,
68 copies 50, 88 copies 86. The code each line names is in P → "The owner's answers" O4.

## 6. Counts

At `65a71717`, each `<label>: <n> — <command>`:

- record-code files: 222 — `git ls-files 'docs/supporting/*.py' | wc -l` (225 before row 2 merged)
- docs/supporting/codex-usage-feedback/: 115 — `git ls-files 'docs/supporting/codex-usage-feedback/*.py' | wc -l` (P: 115)
- docs/supporting/codex-plugin/: 24 — `git ls-files 'docs/supporting/codex-plugin/*.py' | wc -l` (P: 24)
- docs/supporting/vendor-split-codex/: 4 — `git ls-files 'docs/supporting/vendor-split-codex/*.py' | wc -l` (P: 4)
- docs/supporting/claude-reviewer-continuity/: 77 — `git ls-files 'docs/supporting/claude-reviewer-continuity/*.py' | wc -l` (P: 77)
- docs/supporting/review-readiness/: 2 — `git ls-files 'docs/supporting/review-readiness/*.py' | wc -l` (P: 2)
- render_lap( lines: 5 — `git grep -n 'render_lap(' -- codex/tests | wc -l` (P: 5)

The first three folders are the spec's, the last two O3's; all five are Codex's. The 5 `render_lap(` hits:

- `codex/tests/test_review_sessions.py:472` (passes `meta`)
- `codex/tests/test_review_sessions.py:491` (no `meta`)
- `codex/tests/test_review_sessions.py:513` (no `meta`)
- `codex/tests/test_review_sessions.py:570` (no `meta`)
- `codex/tests/test_runtime.py:115` (passes `meta`)

The three that pass no `meta` are `:491`, `:513` and `:570` of `test_review_sessions.py`.

## 7. The handback and what Codex hands back in `unsettled:`

Codex commits `docs/supporting/codex-d0001-phase-8/handback.md`, `type: log`, and in it exactly 20 lines of one form, one
for each row of section 5, in that order:

`- KI <line> | <id> | <word> | <evidence>`

- `<line>` and `<id>` are the row's, copied.
- `<word>` is one of `fixed` (the code or test now handles it; evidence: the commit or test), `gone` (its trigger is no
  longer there; evidence: the file and what shows it) or `unfixed` (not fixed; evidence: why).
- Fields split on ` | ` (a space, a bar, a space), at most three times; `<evidence>` is the rest of the line after the
  third ` | `. No other line of the file starts `- KI `.
- Wave 4's row 7 reads these lines and removes each `fixed` or `gone` line, with its carried copy; an `unfixed` one stays
  and goes to the merge question.
- A line and its carried copy (section 5) are one finding and get the same word. If the two words differ,
  no script decides it: wave 4's known-issues brief's `test` fails and its builder reports the pair in `unsettled:`,
  a blocker for the owner.

`unsettled:` lists:

- a call kept, a line not fixed;
- a count or line that differs from this file's;
- a part it cannot finish;
- each Codex test it changed or removed;
- a failure needing a change outside `codex/`: a blocker for the owner, who chooses a fix brief or Codex's adaptation
  from a handoff (spec → `## Constraints`).

## 8. Order

Codex starts when waves 1 to 3 have merged and section 1 holds; wave 4 starts at Codex's commit.

Differences from the plan: one. Section 4 gives the two tests that reach `quota_after_historical_lap` with `False` by
their `def` lines, `:555` and `:561`; the plan gives their call lines, `:556, 562`. Both hold at Base: the calls are the
lines after the `def`s. Every other line number and count above is the plan's; the one earlier value is `record-code
files`, 225 before row 2 merged and 222 now, as the plan expects.
