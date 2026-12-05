---
type: brief
summary: Takes the token tables off the progress page so it shows only the three usage window meters, and fixes the host file's "Usage" text and the page test to match.
phase: 6
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [claude/templates/progress.html, claude/reference/host-claude.md, claude/tests/test_host_layer.py]
test: "P=$HOME/Projects/amc-probes/show-only-the-window-meters-on-the-progress-page; mkdir -p $P && TMPDIR=$P python3 -m unittest discover -s common/tests && TMPDIR=$P python3 -m unittest discover -s claude/tests && TMPDIR=$P python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && ! git grep -n -E 'renderClaude|renderCodex|claude-use|codex-use|[Tt]oken|r[.]deliverable|l[.]deliverable|ROLES|stageKey|byKey|roleKey|numCell|compact[(]|^[.]sum |const sum ' -- claude/templates/progress.html && test $(git grep -n -E 'renderClaude|renderCodex|claude-use|codex-use|[Tt]oken use|u[.]tokens|r[.]deliverable|l[.]deliverable' -- claude/reference/host-claude.md | cut -d: -f2) = 46; s=$?; rm -rf $P; exit $s"
status: merged
---

# Show only the window meters on the progress page

## Task

Make the progress page show the three window meters and no token use: drop the two token tables and
everything only they use from `claude/templates/progress.html`, and make `claude/reference/host-claude.md` →
"Usage" and the page test in `claude/tests/test_host_layer.py` say the same. Delete code the change leaves
without a caller (rule: prefer removing).

## Context

Why: status stops computing the token report on every call; `usage` (the command) stays and runs only when the
user asks. The page keeps the meters and shows no token use. Another brief of this wave (not a dependency) makes
`usage_status` return `{"windows": …}` only, so `usage.tokens` is gone from the data the page reads; the meters
read `usage.windows`, which both forms give. Edit only the three files in `files`. No design folder exists; this
is the page's description. Line numbers are at `33b02e1d`, found with `grep -n`; recheck them.

The page is rendered by `claude/templates/progress.html` from `status`'s JSON, published as
`claude/reference/host-claude.md` → "Progress page" says. Layout top to bottom, unchanged but for the usage
section: header, the "now" strip, awaiting you, the line, deliverables, briefs beside Codex reviews and risks,
**usage windows**, proposals, known issues, footer. Interactions: none added or removed; the meters still
refresh every 30 s (`tick`, `:620-623`).

**Usage windows** (today "Token use"):
- Section `:207-214`: the heading `<h2 id="h-use">` reads "Usage windows"; the section holds only
  `<div class="meters" id="meters">`. The `<div class="grid even">` with `#claude-use` and `#codex-use` (their
  tables "Claude, by stage and role" and "Codex, by review lap") goes.
- The three meters stay as they are (`:455-474`, `meter`, `renderMeters`, `WINDOWS`): Claude 5-hour, Claude
  weekly, Codex weekly, each with its label, the percent or "unknown", the bar (90% and up red, 75% and up
  orange) and "Resets in …" or "No reading yet". Keep `WINDOWS` (the page's own JavaScript constant).
- Go: `renderClaude`, `renderCodex` (`:488-549`), `stageKey`, `byKey`, `roleKey` (`:476-486`), `ROLES` (`:225`),
  `compact` and `numCell` (`:255-261`), and the `.sum` CSS rule (`:149`). Before removing each helper, constant
  and CSS rule, `grep -n` that only the removed code uses it. Known at this base: `STAGES` (`:224`) stays
  (`:370-371` use it); `num` (`:256`, `:358`) stays; `table.data` and the `.data` rules are used by the reviews
  table (`:410`), so remove only the `.data` rules whose class nothing else uses (`.num`, `.sm`, `.role`,
  `.subj`, `tr.grp`: check each); `.grid.even` (`:112`, `:166`) and `h3.minor` (`:36`) are used only by the
  token block: check, then remove. `.tablewrap` stays (reviews, `:203`).
- `renderUsage` and the first render (`:552`, `:625`) draw the meters only: `renderUsage(s)` sets `usage` and
  calls `renderMeters(usage)`; the first render calls `renderMeters(null)` with no `renderClaude(null)` or
  `renderCodex(null)`. `norm`'s `s.usage = obj(s.usage)` (`:271`) stays.
- The CSS section comment `/* Token use */` (`:137`) and the layout comment (`:11-13`, "then token use, the
  proposals list") say "usage windows": the layout comment reads "then the usage windows, the proposals list and
  the known issues". With them the page shows no token use (`common/CHARTER.md` → the progress rule; the token
  report is on demand).

**Host file** `claude/reference/host-claude.md` → "## Usage" (the bullet at `:136-137`), heading kept (TH `:48`
pins it): replace the bullet with: "`<check> budget` reads the status-line snapshot, its own ledger and Codex's
session files under `~/.codex/sessions/`. `<check> usage [--from T] [--to T]`, the token report, runs only when
the user asks; it also reads the session transcripts under `~/.claude/projects/`." (`cmd_budget`,
`claude/scripts/amc_host.py` `:532-589`, reads only `read_windows` and `_read_log`.) Change no other line: the
"Token use is attributed by `<start>`" sentence at `:46` (→ "Subagent") stays, and no `##` heading changes.

**Test** `claude/tests/test_host_layer.py`, `test_the_progress_page_reads_the_deliverable_fields` (`:121-131`):
- `"r.deliverable"` and `"l.deliverable"` leave the `for needed in (…)` tuple (`:126-127`); the other entries stay.
- Add: the page does not contain `"u.tokens"`, `"renderClaude"`, `"renderCodex"` or `"Token use"` (`assertNotIn`);
  it contains `'id="meters"'`, `"Claude 5-hour"`, `"Claude weekly"`, `"Codex weekly"` and `"Usage windows"`
  (`assertIn`). Expected values are these literal strings, not read from the page.
- Update the test's docstring only if it names token tables (it does not at this base).

**Checks.** The `test` above runs the spec's five checks with `TMPDIR` in a folder under
`~/Projects/amc-probes/` (outside the worktree), then the leftover check, then removes the folder keeping the
exit status. Do not run the Codex suite: this row changes nothing Codex calls (Codex has its own
`codex/templates/progress.html`, untouched). No guard, recovery path or fallback is added.

**Leftover check** (last step, after the suites). Over your own files:
`git grep -n -E 'renderClaude|renderCodex|claude-use|codex-use|[Tt]oken use|u[.]tokens|r[.]deliverable|l[.]deliverable' -- claude/templates/progress.html claude/reference/host-claude.md claude/tests/test_host_layer.py`
returns only `claude/reference/host-claude.md:46` and the new absence-check lines in
`claude/tests/test_host_layer.py`. Also `git grep -n -E 'ROLES|stageKey|byKey|roleKey|numCell|compact[(]|^[.]sum |const sum '`
over `claude/templates/progress.html` returns nothing. A hit in any other file is not yours to change: report it
as `unsettled:` with its path and line.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` `test_the_progress_page_reads_the_deliverable_fields` (`:121-131`): pins
  `r.deliverable` and `l.deliverable` in the page; changed above.
- `claude/tests/test_host_layer.py` `HostFile` (`:44-52`, `:48`): the host file keeps "## Usage"; passes unchanged.
- `claude/tests/test_host_layer.py` `:134-139` and `:248-255` read the page for the verdict text and
  `renderLines`; they name nothing removed and pass unchanged.
- No test under `common/tests`, `tools` or `codex/tests` names the page's token block
  (`git grep -n -E 'claude-use|codex-use|Token use|u[.]tokens|renderClaude|by stage and role' -- common/tests
  claude/tests tools codex/tests` finds only the line above).

## New names

none
