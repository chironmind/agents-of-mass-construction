---
type: brief
summary: Adds the leak-check command and the keep-personal-data-out line to AGENTS.md (Commands, tools/ row), removes the C6 known-issues line, and adds the Codex sandbox fact block to claude/AGENTS.md.
phase: 3
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/add-the-grep-leak-check, wave-2/remove-the-python-leak-check]
files: [AGENTS.md, docs/KNOWN-ISSUES.md, claude/AGENTS.md]
test: "set -e\nP=\"$HOME/Projects/amc-probes/d0002-p3-brief6\"\nmkdir -p \"$P\"\nTMPDIR=\"$P\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools -p 'test_leak_grep.py'\nout=$(bash tools/leak-check.sh AGENTS.md claude/AGENTS.md docs/KNOWN-ISSUES.md)\ntest \"$(printf '%s\\n' \"$out\" | tail -n 1)\" = 'leak check: 0 hits; run-time names: read'\npython3 -I - <<'PY'\nimport re\ndef norm(s): return re.sub(r'\\s+', ' ', s)\na = open('AGENTS.md').read()\ni = a.index('\\n## Commands\\n'); j = a.index('\\n## ', i + 5)\nc = a[i:j]; f1 = c.index('```'); f2 = c.index('```', f1 + 3)\nassert re.search(r'^bash tools/leak-check\\.sh', c[f1:f2], re.M), 'command not in the Commands block'\nbody = (\"paths and personal data out of everything you write: a file in the repo by its repo-relative path, \"\n        \"one outside it as `~/\u2026`, or from the repo root (`../\u2026`) when outside the home folder; never an \"\n        \"absolute home path, the user name, an email other than a GitHub noreply address, or another project's name, \"\n        \"in prose too; the leak check passes an ordinary-word folder name in prose, so this line is what keeps it out.\")\nassert re.search('[Kk]eep ' + re.escape(body), norm(c[f2 + 3:])), 'the line after the block'\nrow = [l for l in a.splitlines() if l.startswith('| `tools/`')][0]\nassert 'the leak check (`leak-check.sh`) and its test' in row, 'tools row'\nassert 'the backlog check (`backlog.py`)' in row, 'tools row keeps the backlog check'\nb = open('claude/AGENTS.md').read()\nk = b.index('\\n## Verified tool facts'); e = b.index('\\n## ', k + 5); v = b[k:e]\nh = 'Checked 2026-12-03 with Codex CLI 0.172.0 (d0002 phase 3 plan)'\nassert h in v, 'heading line'\nassert v.index(h) > v.index('Checked 2026-11-19'), 'block after the 2026-11-19 block'\nassert v[v.index(h):].startswith(h + \":\\n\\n- **Codex's sandbox.**\"), 'heading, colon, bullet'\ns = norm(v[v.index(h):])\nfor piece in [\"`codex sandbox -c 'sandbox_mode=\\\"read-only\\\"' -- bash -c\",\n              \"(a command in Codex's sandbox, no model call) listed `~/Projects`, read `~/.config/amc/leak-check-private.txt`;\",\n              \"`test -w` was false for `~/.config`, `~/.config/amc` and `~/Projects` (true outside it);\",\n              \"`/` is mounted `ro` (`/proc/self/mountinfo`).\",\n              \"Not re-probed inside a `codex exec -s read-only` lap\",\n              \"irst probed while planning d0002 phase 1\"]:\n    assert piece in s, piece\nk = open('docs/KNOWN-ISSUES.md').read()\nassert '20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md' not in k, 'C6 decision still cited'\nassert 'names your ordinary-word project folder' not in k, 'C6 line still there'\nassert len(re.findall(r'^- 20', k, re.M)) == 6, 'entry count'\nassert 'SECURITY.md and the code of conduct' in k and 'B38: The user status line' in k\nPY\n"
status: merged
---

# add-the-agents-line-and-the-sandbox-fact

## Task

Make three text edits, nothing else: `AGENTS.md` (the leak-check command, the line after the
Commands block, the `tools/` row), `docs/KNOWN-ISSUES.md` (remove the C6 line),
`claude/AGENTS.md` (the Codex sandbox fact block). Do not touch the Codex edition's files.

## Context

The plan is `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md` → `### The AGENTS.md line, C6 and C4 (brief 6)`;
the fact is its `### Facts looked up (2026-12-03)`, F5. Brief 1 (wave 1) has added
`tools/leak-check.sh` and `tools/test_leak_grep.py`; brief 2 (wave 2) has removed four
`docs/KNOWN-ISSUES.md` lines naming `tools/leak_check.py`, leaving 7 entries.

1. `AGENTS.md` → `## Commands`: add `bash tools/leak-check.sh` to the code block (after the
   `python3 tools/backlog.py check` line, with a short `#` comment as the others have). After the
   block's closing fence, add this paragraph, word for word (a line break may fall between words;
   only the first word's capital is yours): "Keep paths and personal data out of everything you
   write: a file in the repo by its repo-relative path, one outside it as `~/…`, or from the repo
   root (`../…`) when outside the home folder; never an absolute home path, the user name, an
   email other than a GitHub noreply address, or another project's name, in prose too; the leak
   check passes an ordinary-word folder name in prose, so this line is what keeps it out."
   Write the paragraph as it stands: it names no path of the owner's.
2. `AGENTS.md` → `## Areas and who edits them`, the `tools/` row: it now reads "the backlog check
   (`backlog.py`) and its tests". Keep that and add "the leak check (`leak-check.sh`) and its
   test" beside it (for example "…and its tests, and the leak check (`leak-check.sh`) and its
   test"). The `python3 -m unittest discover -s tools` line's comment (`# the backlog check`) is
   not in the plan: leave it.
3. `docs/KNOWN-ISSUES.md`: remove the one 2026-12-02 entry whose decision is
   `20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md` (it starts "a new record that names
   your ordinary-word project folder in plain prose"; spec → `## Decisions`: the `AGENTS.md` line
   covers C6). Its blank-line separator goes with it. The file ends with 6 entries; the
   two 2026-12-03 entries (the SECURITY.md one and the newline-path one) and the four 2026-11 entries stay.
4. `claude/AGENTS.md` → `## Verified tool facts`: after the last block (the one headed
   "Checked 2026-11-19 …", before `## After a run on a project`) add a block headed exactly
   `Checked 2026-12-03 with Codex CLI 0.172.0 (d0002 phase 3 plan)` followed by `:`, then one
   bullet with F5's content, in this wording (wrap as the file does):
   "- **Codex's sandbox.** `codex sandbox -c 'sandbox_mode="read-only"' -- bash -c …` (a command
   in Codex's sandbox, no model call) listed `~/Projects`, read `~/.config/amc/leak-check-private.txt`;
   `test -w` was false for `~/.config`, `~/.config/amc` and `~/Projects` (true outside it); `/` is
   mounted `ro` (`/proc/self/mountinfo`). Not re-probed inside a `codex exec -s read-only` lap.
   First probed while planning d0002 phase 1."
5. Run the result through `bash tools/leak-check.sh AGENTS.md claude/AGENTS.md docs/KNOWN-ISSUES.md`:
   exit 0, last line `leak check: 0 hits; run-time names: read`. Try a pattern by hand only under
   `bash -c` or `/usr/bin/grep`.
6. The test makes `$HOME/Projects/amc-probes/d0002-p3-brief6` for the unittest `TMPDIR`; remove
   that folder by hand when it passes.

## Tests that pin this behaviour

none that this brief edits. Unchanged and must keep passing:
`claude/tests/test_host_layer.py:223-232` (words `claude/AGENTS.md` must not hold: the new block holds none)
and `:244-249` (the Layout section). `tools/backlog.py` reads `docs/KNOWN-ISSUES.md` for backlog ids
(`python3 tools/backlog.py check`): the C6 line names none.

## New names

none
