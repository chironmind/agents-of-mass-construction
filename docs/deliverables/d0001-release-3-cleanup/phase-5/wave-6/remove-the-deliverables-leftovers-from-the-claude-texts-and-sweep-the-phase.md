---
type: brief
summary: Phase 5 row 8 - take the removed deliverables code (interrupted start, index hash, boundary hook, legacy layout) out of the Claude texts, the progress page and their test, then run the phase's leftover sweep over the whole tree and codex/.
phase: 5
wave: 6
model: sonnet
effort: medium
depends_on: [wave-1/make-the-deliverable-start-one-commit, wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout, wave-2/write-codex-handoff-1, wave-3/remove-the-host-takeover-and-the-lifecycle-class, wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides, wave-4/remove-the-index-guards, wave-5/remove-the-index-hash-and-the-legacy-layout]
files: [claude/reference/host-claude.md, claude/templates/progress.html, claude/templates/project-agents.md, claude/agents/amc-builder.md, claude/AGENTS.md, claude/tests/test_host_layer.py]
test: 'P=$HOME/Projects/amc-probes/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase && mkdir -p $P && export TMPDIR=$P && A="common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md" && S1="amc-deliverable-starts|deliverable-recover|AMC-Deliverable-Transaction|amc-deliverable-recovery|start-recovery|start_blockers|pending_starts|legacy-d0001-handoff|AMC:DELIVERABLE|reserved_id|_abandon|interrupted start|start transaction|the transaction|start journal|\.recover\(|\.pending\(\)" && S2="deliverable_boundary|resolve_boundary|deliverable-resolve|--boundary|brief-recovery|amc-deliverable-withdrawal|pending intent|takeover|host transition|withdraw|state: recorded" && S3="validate_deliverable_history|require_current_context|_unique|Committed deliverable path is a symlink|Indexed intake is missing|Deliverable context changed|historical deliverable is not complete|inactive deliverable|IDs, layouts and slugs are immutable" && S4="index_hash|index hash|\.pin\b|\.layout\b|''layout''|\"layout\"|\blegacy\b|unindexed|dv\.indexed|''indexed''|Lifecycle|_Core\(\)" && S5="docs/(spec\.md|risks\.md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|amc/phase-|amc/brief/phase|amc-runs/phase|\"amc-runs\" / f\"phase" && C1="Lifecycle|_Core\(\)|require_current_context|''--boundary''|\.index_hash\b|\.pin\b|\.layout\b" && C2="deliverable_boundary|resolve_deliverable_boundary|host_boundary|def transition|manage\.transition|''transition''" && X="^(common/tests/test_deliverables\.py:|claude/tests/test_host_layer\.py:[0-9]+:.*assertNotIn\()" && only(){ n=$1; shift; ! git grep -n "$@" | grep -v -F "$n" | grep -v -E "$X" | grep -q .; } && { python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests && only "$(printf "docs/GLOSSARY.md:10:\ndocs/GLOSSARY.md:33")" -i -E "$S1" -- $A && only "docs/GLOSSARY.md:21" -i -E "$S2" -- $A && only "@@none@@" -i -E "$S3" -- $A && only "$(printf "module.core = _Core()\nUnder legacy\nassertNotIn(\"legacy\", text)\ndocs/GLOSSARY.md:26:\ndocs/GLOSSARY.md:27")" -i -E "$S4" -- $A && only "docs/GLOSSARY.md:27" -E "$S5" -- $A && only "@@none@@" -E "$C1" -- codex && only "@@none@@" -i -E "index hash|deliverable-recover|deliverable-resolve" -- codex && { git grep -n -E "$C2" -- codex; git grep -n -E "$S5" -- codex/scripts codex/tests; git grep -n -E "[''\"](layout|index_hash)[''\"]" -- codex; git grep -n -F "context [--boundary]" -- codex/README.md; true; }; }; s=$?; rm -rf $P; test $s -eq 0'
status: merged
---

# Remove the deliverables leftovers from the Claude texts and sweep the phase

## Task

Take what rows 1 to 7 removed out of the Claude edition's texts, the progress page and its test, headings
unchanged, then run the phase's leftover sweep (S1 to S5 over `A`, C1 to C4 over `codex/`) and report each hit
outside your files in `unsettled:`. No row adds a guard, recovery path or fallback.

## Context

Line numbers are at `2d72a935`; rows 4 and 5 moved some, so recheck with `git grep -n`. By then `start_deliverable`
is the one-commit start; `context` prints `null` before the first deliverable; a context has only `id`, `title`,
`slug`, `base`, `paths`, `run_root`; there is no `index_hash`, `layout`, `indexed`, `start_blockers`, `--boundary`,
`deliverable-resolve`, `deliverable_boundary` or legacy layout (plan → `## Approach`, "What goes", "No deliverable yet").

- `claude/reference/host-claude.md`:
  - `:89-91` (Progress page) reads "the page names the active deliverable and lists the finished ones, and says
    when the status it shows was generated (with its source revision, once `status` carries one)": no "In a project
    with a deliverable index", no interrupted start.
  - Clear forms `:172, 193`: `   Deliverable: <id, or none>`. `:181-182` reads "`Deliverable:` is the `id` from
    `<check> context` (`none` before the first deliverable): the scope this stage ran in." Keep the rest of that
    paragraph (the fresh context compares it with its own `context` after "Setup", "changes nothing and stops").
  - "Deliverable boundary" (`:277-297`, heading stays: `claude/skills/pbbm/SKILL.md` cites it) keeps only:
    this host saves nothing between runs outside its committed records (the approval asked in plan mode's dialog and
    the progress page's question are not saved; the stop handoff is a committed record); an interrupted review lap is
    run again ("Review lap"); the `next_deliverable` paragraph, unchanged. The `context --boundary` paragraph, the
    `brief-recovery` list and the "no withdrawal hook" paragraph go.
  - `:305`: drop "the legacy layout keeps `docs/design/`". `:374`: drop "and the deliverable boundary hook".
- `claude/templates/progress.html` `:585-606`, `renderDeliverables(s)`: `const dv = obj(s.deliverable)`; `scope`,
  the `deliverables-panel` and the rows show when `dv` is set (`hidden = !dv`), the rows from
  `arr(s.deliverables).map(obj).filter(Boolean)`; `more` unchanged. `indexed`, `blockers` and the loop over them go;
  fix the comment above it (no "interrupted start", no "deliverable index"). Keep the ids `scope`, `next-more`,
  `deliverables-panel` and the `fill("deliverables", rows)` call. No other `indexed` or `start_blockers` in the page.
- `claude/templates/project-agents.md:16-17` reads as root `AGENTS.md` → "Built with AMC" does after row 5: "`<deliverable-root>`
  below is its `base`, `docs/deliverables/<id>-<slug>`." (read the file; copy its wording).
- `claude/agents/amc-builder.md:40`: the example path is `docs/deliverables/d0001-news/phase-1/wave-2/fetch-feeds.md`.
  Rewrap lines; the section stays one sentence.
- `claude/AGENTS.md`: the `## Layout` line at `:35` loses ", and the deliverable boundary hook (root `AGENTS.md`)" (the row ends "…the `/amc:`
  prefix"); the `## Verified tool facts` lines at `:107-109` read "so brief branches are `amc/<id>/brief/phase-<N>/<slug>` beside `amc/<id>/phase-<N>`"
  and name only `amc/<id>/phase-1` as the branch git refuses brief branches under; no unnumbered `amc/phase-1` form.
- `claude/tests/test_host_layer.py` (`Deliverables`, `:94-140`; row 4 already removed the boundary test and loosened
  the docstring): `:111` counts `"   Deliverable: <id, or none>\n"` (2); `:116-123` asserts no line of those files
  matches `fixed` (drop the `legacy` allowance); `:134` drops `"s.start_blockers"` from the needed strings and the test
  adds `self.assertNotIn("start_blockers", page)` and `self.assertNotIn(".indexed", page)`. `:243`'s list in
  `test_host_specific_files_name_the_host_script_and_its_commands` drops `"the deliverable boundary hook"` (the plan's
  row misses it; it reads `host-claude.md` → "Host-specific files"). `:190` (`assertNotIn("legacy", text)`) stays.
  Keep `:137`, `names the active deliverable`.
- Sweep (plan → `## Approach`, "Leftover check"): the `test` runs S1 to S5 over `A` and C1 to C4 over `codex/`, stay
  lines filtered by file and fixed string, and `X` letting through the phase's new tests that name a removed thing to
  show it gone: every line of `common/tests/test_deliverables.py` (rows 1, 3, 4 and 7 write their new tests there: file
  checks, multiline `run(...)` calls, `hasattr`, `SystemExit`), and in `claude/tests/test_host_layer.py` (row 3's
  `"def deliverable_boundary"` test, this row's `start_blockers` and `.indexed`) only lines holding `assertNotIn(`.
  Nothing else is exempt, in `A` or `codex/`. Rows 1, 3, 4 and 7 each end with a leftover step over that test file, so
  what `X` lets through there was checked by them, row 7 last. S1 stays: `docs/GLOSSARY.md:10, 33`; S2: `:21`; S3: none; S4: `module.core = _Core()` (`set_host`),
  `test_common_layer.py` "Under legacy", `test_host_layer.py` `assertNotIn("legacy", text)`, `docs/GLOSSARY.md:26, 27`;
  S5: `docs/GLOSSARY.md:27` and the legacy tests of rows 1 and 7 (`common/tests/test_deliverables.py`); C1 and C3: nothing;
  C2 and C4 are printed, with the `codex/` key reads of `layout` and `index_hash` and the README's `context [--boundary]` line: only lines Codex's plan names remain, none an unindexed deliverable (a printed line you cannot
  place goes in `unsettled:`). A hit outside your files edits nothing; name it and its pattern in `unsettled:`. A line
  count that differs from the plan (S1 64, S2 73, S3 19, S4 79, S5 99 before the phase) is not a failure.
- `docs/GLOSSARY.md` and root `AGENTS.md` are not yours; Codex's files are never touched.
- Do not run the progress page's script by hand against real status; the test is static.
- Checks: `TMPDIR` is `~/Projects/amc-probes/<this title in kebab-case>/` (the `test` makes it, outside the worktree,
  and removes it last, keeping the exit status). Run the Codex suite with `PYTHONDONTWRITEBYTECODE=1`.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` (in `files`): the clear forms' `Deliverable:` line, the no-fixed-record-path
  scan over the host file, skills, agents and templates (`:116-123`), the progress page's needed strings (`:134`),
  `names the active deliverable` (`:137`), the "Host-specific files" names (`:243`), the project template's text
  (`:124-127`, `:273-277`).
- `claude/tests/test_usage.py:624-646` writes `"layout"` entries into status; row 7 changed it, not this row.
- `common/tests/test_deliverables.py:154-170` reads `claude/templates/project-agents.md` (row 1 removes it).
- `common/tests/test_common_layer.py` and `claude/tests/test_host_layer.py` resolve each `` `<file>.md` → "<heading>" ``:
  no `##` heading changes here.

## New names

none
