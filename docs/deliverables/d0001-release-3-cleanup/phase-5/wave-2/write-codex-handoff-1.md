---
type: brief
summary: Write phase 5's Codex handoff 1, the file that tells Codex which shared deliverables calls to stop before waves 3 to 6 remove them, with counts re-measured over codex/.
phase: 5
wave: 2
model: opus
effort: medium
depends_on: [wave-1/make-the-deliverable-start-one-commit, wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout]
files: [docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md]
test: "T=~/Projects/amc-probes/write-codex-handoff-1; F=docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md; m() { printf '%s in %s files' \"$(git grep -n $1 \"$2\" -- ${3:-codex} | wc -l)\" \"$(git grep -l $1 \"$2\" -- ${3:-codex} | wc -l)\"; }; mkdir -p \"$T\" && export TMPDIR=\"$T\" && test \"$(sed -n 2p $F)\" = \"type: log\" && grep -qF \"C1: $(m -E \"Lifecycle|_Core\\(\\)|require_current_context|'--boundary'|\\.index_hash\\b|\\.pin\\b|\\.layout\\b\")\" $F && grep -qF \"C2: $(m -E \"deliverable_boundary|resolve_deliverable_boundary|host_boundary|def transition|manage\\.transition|'transition'\")\" $F && grep -qF \"C3: $(m \"-i -E\" \"index hash|deliverable-recover|deliverable-resolve\")\" $F && grep -qF \"C4: $(m -E 'docs/(spec\\.md|risks\\.md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|amc/phase-|amc/brief/phase|amc-runs/phase|\"amc-runs\" / f\"phase' 'codex/scripts codex/tests')\" $F && grep -qF \"recover(: $(m -E '\\.recover\\(')\" $F && grep -qF \"index hash lines: $(git grep -n -i 'index hash' -- codex | wc -l)\" $F && test -z \"$(git status --porcelain | grep -v codex-handoff-1.md)\" && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; s=$?; rm -rf \"$T\"; exit $s"
status: merged
---

# Write Codex handoff 1

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md`, a `type: log` file
Codex reads to plan and build its matching change for phase 5 on `amc/d0001/phase-5`. Write
only that file. Never write under `codex/`.

## Context

D = `docs/deliverables/d0001-release-3-cleanup`, P = `D/phase-5/plan.md`. Read P in full, and
`D/spec.md` → `## Constraints` ("Codex's matching change", "Shared code Codex calls"). Take
the file's shape (frontmatter keys, section headings, tone) from `D/phase-4/codex-handoff-1.md`;
read that file for shape and for its `## 5. What stays` only. It is written for Codex, so it
names each fact by path and states it in full; it cites P by heading, never by line numbers.
`git grep -n` gives every count and line number: re-measure at this base, not copied from P.
Waves 1 and 2's code is in common as this base has it. Check each claim below against
`common/scripts/amc_check.py` (CHK), `common/scripts/amc_context.py` (CTX) and `codex/`
before you write it.

The file's frontmatter: `type: log`, `summary` (one line), `phase: 5`. It holds these sections:

1. **Start condition.** Codex starts only when waves 1 and 2 have merged to `amc/d0001/phase-5`,
   no Claude brief is building and `git status` is clean. Commands, from P → `## Approach` →
   "Codex in step": `grep -L '^status: merged' D/phase-5/wave-1/*.md D/phase-5/wave-2/*.md`
   prints nothing; `git worktree list` shows only the main checkout; `git branch --list
   'amc/d0001/brief/*'` is empty; `git status --porcelain` is empty. Codex runs them before it
   writes, and if one fails it does not start and says so. It records `git rev-parse HEAD` as
   its start. It writes only in `codex/` and its own `docs/supporting/<work>/` folders.
2. **End.** One checkable end: C1 and C3 return nothing; C2 and C4 return only lines Codex's plan
   names; the Codex suite (`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s
   codex/tests`) passes at Codex's commit on `amc/d0001/phase-5`; `git status --porcelain` is
   empty; `git diff --stat <start>..HEAD -- common claude tools` is empty. Wave 3 starts only
   then (P → `## Waves` → "Wave 3").
3. **What common is after wave 1, and what waves 3 to 6 remove.** By name and behaviour, from P →
   `## Approach` → "What goes", "What stays", "No deliverable yet", and waves 1, 3, 4, 5:
   `check.start_deliverable(root, title, slug, idea)` is the start (one commit, no journal, no
   hook call from wave 4); a start calls no host hook; a context has only `id`, `title`, `slug`,
   and `as_dict()` gives those plus `base`, `paths`, `run_root`; `review_admission` always has
   `deliverable`; `deliverable_context(root, ref, deliverable)` stays.
4. **Calls to stop.** The table in P → "Codex in step" (calls, handoff, removing brief), each
   row re-found with `git grep -n` over `codex/` and given as `file:line`; plus C1 to C4 as
   below. Say that `_Core()` stays in common for `set_host` and that only its three `Lifecycle`
   calls stop.
5. **Counts.** The line formats are fixed, since the brief's `test` greps them. At this base the
   values are C1 43 in 12 files, C2 43 in 7, C3 18 in 17, C4 106 in 13, `.recover(` 22 in 5,
   "index hash" 16 lines; write what you measure, not these. Write each patterned line as
   `- C1: <n> in <m> files` (likewise `C2`, `C3`, `C4`), then `- recover(: <n> in <m> files` and
   `- index hash lines: <n>`. Patterns, copied from P → "Leftover check" (C1 to C4), each in
   a code span beside its line; C3 is case-insensitive, C4 is over `codex/scripts codex/tests`.
   For C3 list the "index hash" lines by file as P's wave 2 row says (`codex/GLOSSARY.md`, four
   agents, ten skills, `codex/templates/handoff.md`) and `codex/README.md:235-237`.
6. **What Codex drops.** Its side of the host takeover (its hooks, `transition`, `amc_host.py`'s
   `deliverable_boundary` and `resolve_deliverable_boundary`, `amc_manage.py`'s `host_boundary`);
   and, in `Controller.recover` (`amc_run.py`), only the host transition's
   `require_transition_finished` and `amc_state.py`'s reader of `amc-transition.json`. Say what
   stays: run recovery (checkpoint, expired questions, workers, stale lock, dirty work), its
   call at `amc_run.py` and saved-answer replay, with the `.recover(` count and the pin
   `codex/tests/test_questions.py:320-329` (recheck its lines). Codex's plan
   judges the rest (P: "as its plan judges").
7. **Pins and fixtures.** The Codex tests that pin a stopped call (P's table: `test_deliverables.py`
   lines for `deliverable_boundary` and 'Deliverable context changed', `test_iteration.py`) and
   the fixtures of the legacy `d0001` (a deliverable with no index) in `codex/tests`, found with
   `git grep`. Codex moves them to one layout: `docs/deliverables/<id>-<slug>/` with an index.
8. **What Codex hands back in `unsettled:`.** A count or line that differs from the file's;
   a part Codex cannot finish; each Codex call it keeps that reads an entry's `layout` key or
   a missing index (a C4 line it keeps).
9. **Order.** Row 4 deletes `Lifecycle`; rows 6 and 7 delete the guards, the hash and the legacy
   layout. Codex tests against common as wave 2 leaves it (wave 1's code), and if rows 6 or 7 later fail its
   suite, the spec's Constraints apply (a blocker; the owner chooses a fix brief or a Codex
   handoff 2). Wave 1 already deleted `claude/tests/test_takeover.py`, which ran Codex's `transition`.

No other behaviour is stated: where P and the code differ, write the code's fact and flag the
difference in the file's last line, `Differences from the plan:`.

## Tests that pin this behaviour

none. No test reads the handoff. The brief's `test` re-measures C1 to C4, the `.recover(` and
"index hash" counts, so a stale count fails.

## New names

`docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md`: Codex's handoff for phase 5.
