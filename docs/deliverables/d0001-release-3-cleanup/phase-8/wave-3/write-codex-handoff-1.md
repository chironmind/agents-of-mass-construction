---
type: brief
summary: Write phase 8's Codex handoff 1 - the start condition, the one checkable end, what waves 1 to 3 changed, Codex's three parts (render_lap's no-meta calls, 222 record-code files, the 20 known-issues lines by line, id and record), the counts and the one handback form - re-measured at the brief's base.
phase: 8
wave: 3
model: sonnet
effort: high
depends_on: [wave-1/cut-the-backlog-tool-to-check-and-list, wave-1/delete-the-record-code-outside-codexs-folders, wave-1/point-the-guides-at-the-cut-backlog-tool, wave-1/say-blocking-finding-where-a-review-laps-findings-are-meant, wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog]
files: [docs/deliverables/d0001-release-3-cleanup/phase-8/codex-handoff-1.md]
test: "P=~/Projects/amc-probes/write-codex-handoff-1; H=docs/deliverables/d0001-release-3-cleanup/phase-8/codex-handoff-1.md; S=docs/KNOWN-ISSUES.md; F='codex-usage-feedback codex-plugin vendor-split-codex claude-reviewer-continuity review-readiness'; c() { local s=$1 w; shift; for w; do sed -n \"/^## $s\\. /,/^## $((s+1))\\. /p\" $H | grep -qF -- \"$w\" || return 1; done; }; k() { local n l id d; for n in 8 42 44 46 48 50 54 56 58 60 62 64 66 68 72 86 88 90 92 94; do l=$(sed -n ${n}p $S); case \"$l\" in '- 20'*) ;; *) return 1;; esac; id=$(printf '%s' \"$l\" | sed -E 's/^- [0-9-]+ — ([^:]+):.*/\\1/'); d=$(printf '%s' \"$l\" | grep -o 'decision: .*$' | cut -c11-); c 5 \"| $n | $id | $d |\" || return 1; done; }; r() { local f; for f in $F; do c 6 \"docs/supporting/$f/: $(git ls-files \"docs/supporting/$f/*.py\" | wc -l) — \" || return 1; c 4 \"docs/supporting/$f/\" || return 1; done; local h; for h in $(git grep -n 'render_lap(' -- codex/tests | cut -d: -f1,2); do c 6 \"$h\" || return 1; done; }; mkdir -p \"$P\" && export TMPDIR=\"$P\" PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && head -6 $H | grep -q '^type: log$' && head -6 $H | grep -q '^phase: 8$' && head -6 $H | grep -q '^summary: .' && grep -q '^# Codex handoff 1$' $H && test \"$(grep -c -E '^## [1-8]\\. ' $H)\" = 8 && test \"$(grep -c '^## ' $H)\" = 8 && b=$(sed -n 's/^Base: `\\([0-9a-f]\\{8,40\\}\\)`.*/\\1/p' $H | head -1) && test -n \"$b\" && git merge-base --is-ancestor \"$b\" HEAD && c 1 \"grep -L '^status: merged'\" 'wave-{1,2,3}' \"git branch --list 'amc/d0001/brief/*'\" 'git worktree list' 'git status --porcelain' 'git rev-parse HEAD' '<start>' 'does not start' 'its five record folders' 'docs/supporting/codex-d0001-phase-8/' && c 2 'PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests' '~/Projects/amc-probes' 'git status --porcelain' 'git diff --stat <start>..HEAD -- common claude tools' \"git ls-files 'docs/supporting/*.py'\" 'handback.md' 'passes a `meta` argument' && c 3 'row 1' 'row 2' 'row 3' 'row 4' 'row 5' 'row 9' 'wave 4' 'tools/backlog.py' 'v1.2-build' 'docs/BACKLOG.md' 'render_lap' 'nothing Codex reads' \"backlog search hits: $(git grep -n -E 'backlog|BACKLOG|plan-summary|claude/templates' -- codex | wc -l)\" && sed -n \"/^## 4\\. /,/^## 5\\. /p\" $H | grep -c -F '|---|---|---|' | grep -q 1 && c 4 '| Codex now | Row | Codex'\"'\"'s part |' 'test_review_sessions.py:491' ':513' ':570' 'quota_after_historical_lap' 'render_lap' '222' 'one scripted `git rm`' 'unsettled:' && c 5 '| KI line | Id | Record named by its `decision:` |' '54 copies 42' '56 copies 44' '58 copies 46' '66 copies 48' '68 copies 50' '88 copies 86' && k && test \"$(sed -n \"/^## 5\\. /,/^## 6\\. /p\" $H | grep -c -E '^\\| [0-9]+ \\| ')\" = 20 && n=$(git ls-files 'docs/supporting/*.py' | wc -l) && c 6 \"record-code files: $n — \" \"render_lap( lines: $(git grep -n 'render_lap(' -- codex/tests | wc -l) — \" && r && c 7 'docs/supporting/codex-d0001-phase-8/handback.md' 'type: log' 'exactly 20' '- KI <line> | <id> | <word> | <evidence>' '`fixed`' '`gone`' '`unfixed`' 'unsettled:' 'blocker for the owner' 'a count or line that differs' 'a part it cannot finish' 'one finding' 'the same word' 'no script decides' 'rest of the line' 'at most three' && c 8 'Differences from the plan:' 'wave 4' && test \"$n\" = 222 && test -z \"$(git ls-files 'docs/supporting/*.py' | grep -v -E '^docs/supporting/(codex-usage-feedback|codex-plugin|vendor-split-codex|claude-reviewer-continuity|review-readiness)/')\""
status: merged
---

# Write Codex handoff 1

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-8/codex-handoff-1.md`, shape in Context. Write no other file:
nothing under `codex/`, nothing in Codex's five record folders (RULE-37). Waves 1 and 2 have merged; row 5 (wave 3,
`docs/BACKLOG.md`) runs beside you. Re-measure every line number and count at this brief's base (the commit the builder
starts from, `git rev-parse HEAD` before it commits) with the commands below; the handoff's `Base:` line gives it and
says every measurement was taken there. A changed value goes in as measured, the plan's beside it. The handoff is read by
Codex, which plans and builds its own change (`AGENTS.md` → "How changes are made"); it is not the run's handoff note
(`docs/GLOSSARY.md` → "Codex handoff"). If the `test` runs a command the builder's permissions refuse, the builder tries
no other form and reports the refusal in `unsettled:`, a blocker for the owner. The probe folder
`~/Projects/amc-probes/write-codex-handoff-1/` is outside the worktree and is not removed.

## Context

D = `docs/deliverables/d0001-release-3-cleanup`; P = `D/phase-8/plan.md` (rows are P → `## Waves`; "Codex in step" is
P → `## Approach`); KI = `docs/KNOWN-ISSUES.md`. Follow, read-only, the sections and order of
`D/phase-7/codex-handoff-1.md`, content from P, not from phase 7. Frontmatter `type: log`, one-line `summary`,
`phase: 8`; `# Codex handoff 1`; a lead paragraph whose first line is ``Base: `<8 hex of git rev-parse HEAD>` `` (then what
it is: phase 8 after waves 1 to 3; this wave's other brief is `docs/BACKLOG.md` only), D, P, and that each count and line
below was re-measured at Base; then exactly eight sections with these headings and this content:

1. `## 1. Start condition`. Codex runs these before it writes; if one fails it does not start and says so. Waves 1 to 3
   merged: ``grep -L '^status: merged' D/phase-8/wave-{1,2,3}/*.md`` prints nothing. No Claude brief building:
   ``git branch --list 'amc/d0001/brief/*'`` prints nothing; `git worktree list` shows only the main checkout; `git
   status --porcelain` is empty. Codex records `git rev-parse HEAD` as `<start>`. It writes only in `codex/`, its five
   record folders (section 6) and `docs/supporting/codex-d0001-phase-8/` (its plan, reviews and handback). At this
   writing this brief's own branch and worktree exist; they are gone once it merges.
2. `## 2. The one checkable end`. At Codex's commit on `amc/d0001/phase-8`, all of: `PYTHONDONTWRITEBYTECODE=1 python3 -m
   unittest discover -s codex/tests` passes (`TMPDIR` under `~/Projects/amc-probes/<dir>`); `git status --porcelain` is
   empty; ``git diff --stat <start>..HEAD -- common claude tools`` is empty; ``git ls-files 'docs/supporting/*.py'``
   prints nothing; every `render_lap(` call in `codex/tests` passes a `meta` argument (wave 4's row 8 makes `meta`
   required, so none may rely on its default); `docs/supporting/codex-d0001-phase-8/handback.md` is committed (section 7).
   Wave 4 starts when Codex's change is committed on the branch and `git status` is clean.
3. `## 3. What Claude changed in waves 1 to 3`, by row: row 1 `tools/backlog.py` is `check` and `list` only; row 2 the
   3 `.py` files in `docs/supporting/v1.2-build/` are out; row 3 `AGENTS.md`, `CLAUDE.md`, `docs/GLOSSARY.md`; row 9
   `claude/templates/project-agents.md`; row 4 finished entries and tracking fields out of `docs/BACKLOG.md`, two
   templates, `docs/PROPOSALS.md`; row 5 six new and three rewritten entries in `docs/BACKLOG.md`. Say that none is a
   file or name Codex reads or calls (P → "Codex in step": `git grep -n -E 'backlog|BACKLOG|plan-summary|claude/templates'`
   over `codex/`; re-run it, and put the count in the sentence as `backlog search hits: <n>`, `<n>` the number of lines
   it prints, 0 today) - "nothing Codex reads". Then wave 4, after
   Codex: row 7 sweeps KI (removes each line the handback reports `fixed` or `gone`); row 8 makes `render_lap`'s `meta`
   required in `common/scripts/amc_check.py` (`def render_lap(reply, prompt, summary, lap, phase, open_findings, meta,
   reviewed=None)`), so Codex's calls must pass it first.
4. `## 4. Codex's parts`: a table, header `| Codex now | Row | Codex's part |`, separator `|---|---|---|`, three data rows
   from P → "Codex in step", as measured: (a) `codex/tests/test_review_sessions.py:491, 513, 570` call
   `render_lap` with no `meta`: the test at `:488` (`test_legacy_lap_without_sidecar_is_readable_but_never_verified`),
   the helper `quota_after_historical_lap` (`:504`, its call at `:513`, reached with `False` from the tests at `:555` and
   `:561`) and the test at `:567` - 4 tests; Codex's part: pass a lap's metadata, or remove a test that exists only for
   the no-metadata lap with that path (Q27); row 8; say `:472` and `codex/tests/test_runtime.py:115` already pass it, and
   Codex's own legacy-lap reading `codex/scripts/amc_review.py:321` is its to judge. (b) the 222 `.py` files in its five
   record folders (each named with its path and count, section 6): one scripted `git rm` (the command is
   ``git ls-files -z -- 'docs/supporting/*.py' | xargs -0 git rm -q --``, run once; `docs/supporting/v1.2-build/` is
   already out); row: none. (c) the 20 known-issues lines (section 5): each fixed, or gone with evidence, or in
   `unsettled:`; row 7.
5. `## 5. The 20 known-issues lines`: a table, header ``| KI line | Id | Record named by its `decision:` |``, separator
   `|---|---|---|`, 20 data rows each exactly `| <line number> | <id> | <path> |`, in KI line order. The line numbers
   are KI's at Base (wave 4 changes them; no earlier wave does): 8, 42, 44, 46, 48, 50, 54, 56, 58, 60, 62, 64, 66, 68, 72,
   86, 88, 90, 92, 94 (the blank lines between are not entries). Take each id from the line (the text after the date and
   ` — `, up to the first `:`; `R6 L1-3` appears at 42 and 54, so the line number tells the copies apart) and the path
   from its `decision:` word, copied, never opened (`sed -n <n>p docs/KNOWN-ISSUES.md`). Under the table: the 6
   "carried at lap2" copies and their originals, by KI line: 54 copies 42, 56 copies 44, 58 copies 46, 66 copies 48, 68 copies
   50, 88 copies 86; the code each line names is in P → "The owner's answers" O4.
6. `## 6. Counts`, each `<label>: <n> — <command>` (` — ` after the number verbatim), at Base:
   `record-code files: 222 — ` ``git ls-files 'docs/supporting/*.py' | wc -l`` (225 before row 2 merged); then one line
   per folder, label `docs/supporting/<folder>/` (colon after the slash): `codex-usage-feedback`, `codex-plugin`,
   `vendor-split-codex`, `claude-reviewer-continuity`, `review-readiness`, each ``git ls-files 'docs/supporting/<folder>/*.py'
   | wc -l`` (115, 24, 4, 77, 2 in P; the three before the last two are the spec's, the last two O3's, all five Codex's);
   `render_lap( lines: <n> — ` ``git grep -n 'render_lap(' -- codex/tests | wc -l`` (5 in P), then each hit as
   `<file>:<line>` on its own bullet, and which three pass no `meta`.
7. `## 7. The handback and what Codex hands back in `unsettled:``. Codex commits `docs/supporting/codex-d0001-phase-8/
   handback.md`, `type: log`, and in it exactly 20 lines of one form, one for each row of section 5, in that order:
   `- KI <line> | <id> | <word> | <evidence>`. `<line>` and `<id>` are the row's, copied; `<word>` is one of `fixed`
   (the code or test now handles it; evidence: the commit or test), `gone` (its trigger is no longer there; evidence:
   the file and what shows it) or `unfixed` (not fixed; evidence: why); fields split on ` | ` (a space, a bar, a space), at most three times; `<evidence>` is the rest of the line after the third ` | `; no other line of the file
   starts `- KI `. Wave 4's row 7 reads these lines and removes each `fixed` or `gone` line, with its carried copy; an
   `unfixed` one stays and goes to the merge question. A line and its carried copy (section 5) are one finding and get the
   same word. If the two words differ, no script decides it: wave 4's known-issues brief's `test` fails and its builder
   reports the pair in `unsettled:`, a blocker for the owner. `unsettled:` lists: a call kept, a line not fixed, a count or line
   that differs from this file's, a part it cannot finish, each Codex test it changed or removed, and a failure needing
   a change outside `codex/` - a blocker for the owner, who chooses a fix brief or Codex's adaptation from a handoff
   (spec → `## Constraints`).
8. `## 8. Order`. Codex starts when waves 1 to 3 have merged and section 1 holds; wave 4 starts at Codex's commit. End
   with `Differences from the plan:` listing what the re-measure found (or "none").

The test greps these strings each in its own section: 1 `grep -L '^status: merged'`, `wave-{1,2,3}`, `git branch --list
'amc/d0001/brief/*'`, `git worktree list`, `git status --porcelain`, `git rev-parse HEAD`, `<start>`, `does not start`, `its
five record folders`, `docs/supporting/codex-d0001-phase-8/`; 2 the suite command, `~/Projects/amc-probes`, the `git
status`, `git diff --stat <start>..HEAD -- common claude tools` and `git ls-files 'docs/supporting/*.py'` commands,
`handback.md`, `passes a `meta` argument`; 3 `row 1` to `row 5`, `row 9`, `wave 4`, `tools/backlog.py`, `v1.2-build`,
`docs/BACKLOG.md`, `render_lap`, `nothing Codex reads`, `backlog search hits: <n>` with `<n>` measured in the test; 4 the header and `|---|---|---|`, `test_review_sessions.py:491`,
`:513`, `:570`, `quota_after_historical_lap`, `render_lap`, `222`, ``one scripted `git rm` ``, `unsettled:`, each folder's path;
5 the header and each of the 20 rows `| <n> | <id> | <path> |`, read by the test from KI, and the six pairs (`54 copies 42` to `88 copies 86`); 6 the labels with the numbers
the test measures, each hit file:line; 7 the handback path, `type: log`, `exactly 20`, the form line, `fixed`, `gone`,
`unfixed`, `unsettled:`, `blocker for the owner`, `a count or line that differs`, `a part it cannot finish`, `one finding`, `the same word`, `no script decides`, `rest of the line`, `at most three`; 8
`Differences from the plan:`, `wave 4`.

## Readings where the plan is open

- Handback line form (the plan: "one line for each ... fixed, gone or unfixed"): `- KI <line> | <id> | <word> | <evidence>`.
- Eight sections, in phase 7's order, without its fix-branch section; the "table" of P is section 4, the 20 lines section 5.
- Codex removes all 222 (P's table: "one scripted `git rm`"), the O3 split naming only who wrote them.
- This brief does not depend on row 5 (parallel); the `Base:` line need only be an ancestor of the builder's HEAD.

## The leftover check (the `test` ends with it)

S3 (P → "Leftover check"): ``git ls-files 'docs/supporting/*.py'`` gives 222, every one in the five folders. A hit
elsewhere, or another number, goes in `unsettled:`. The `test` runs the spec's five `checks` first, with `TMPDIR` in the
probe folder and `PYTHONDONTWRITEBYTECODE=1`.

## Tests that pin this behaviour

none (`git grep -n -i 'codex-handoff'` over `common claude tools codex AGENTS.md` names no test; `docs/supporting/*.py`
and `render_lap` are pinned by wave 4's and Codex's own parts, not by a test of this file).

## New names

- `docs/deliverables/d0001-release-3-cleanup/phase-8/codex-handoff-1.md`: phase 8's Codex handoff, as above.
- The handback line form of section 7 (`- KI <line> | <id> | <word> | <evidence>`), which wave 4's row 7 reads.
