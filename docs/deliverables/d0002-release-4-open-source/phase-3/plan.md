---
type: plan
summary: Phase 3 (leak-check-rework) - bash tools/leak-check.sh with one test file replaces tools/leak_check.py and its tests in checks and CI, adds B117's two-word and joined forms, an AGENTS.md line (C6), the Codex sandbox fact (C4), and repo-relative hand-in paths (C18); 6 briefs in 3 waves.
phase: 3
status: approved
ui: no
---

# Phase 3 plan: leak-check-rework

## Approach

Delivers spec → `## Phases`, leak-check-rework, under spec → `## Constraints` (phase
leak-check-rework) and `## Decisions`. Shorthand: `D/` = `docs/deliverables/d0002-release-4-open-source/`.
Plan base: `5f13c276` on `amc/d0002/phase-3`.

### Facts looked up (2026-12-03)

- F1. `git grep -P` takes several `-f` patterns with lookarounds (git 2.43.0, linked to
  libpcre2-8 by `ldd /usr/bin/git`; run on a scratch file with `--no-index`), `(?i:…)` and
  `\Q…\E` too. GNU grep 3.11's `-P` refuses a second pattern ("the -P option only supports a
  single pattern").
- F2. In a child `bash`, as the test runs the script, `grep` is GNU grep 3.11, `find` GNU
  findutils 4.9.0, `awk` mawk 1.3.4 (`bash -c 'command -v grep find awk; grep --version'`). In
  the Claude Code Bash tool `grep` and `find` are shell functions running ugrep and bfs (C22).
- F3. The new forms below, run in memory over `git ls-files` at the plan base (names never
  printed): joined form 1 line, a short name joined by `_` in
  `D/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md` line 66; two-word
  form 0 lines (split at `-`, `_` and case changes; any whitespace); 0 tracked paths. Line 66
  quotes `test_a_<short name>_writer_...`; `git grep -n test_a_writer_pair_of_four_points`
  gives `claude/tests/test_usage.py:456`, `test_a_writer_pair_of_four_points_no_longer_refuses_26`.
  Compared in Python, lengths only printed: the record's name (cut at `...`) and line 456 at
  `8efa662d^` are that name with an other project's 3-letter short name and `_` after `test_a_`.
- F4. A 36-pattern `git grep -P` over the 3451 tracked files took 0.07 s; an awk pass pairing
  each line with the next over all of them took 1.9 s (the Python check: 7 s, risk report →
  `## 2. Live content and sandbox limits`).
- F5. C4 on Codex CLI 0.172.0: `codex sandbox -c 'sandbox_mode="read-only"' -- bash -c …`
  (a command in Codex's sandbox, no model call) listed `~/Projects`, read
  `~/.config/amc/leak-check-private.txt`; `test -w` was false for `~/.config`,
  `~/.config/amc` and `~/Projects` (true outside it); `/` is mounted `ro`
  (`/proc/self/mountinfo`). Not re-probed inside a `codex exec -s read-only` lap.
- F6. This writer, a subagent of the session on Claude Code 2.1.334, started with the project
  root as its working directory, and its Bash returns there each call; a Read of a
  repo-relative path worked, though Read's own description asks for an absolute path.
  `git rev-parse --git-common-dir` at the root prints `.git`, so `<worktree-root>`
  (`common/reference/session.md` → `## Setup`) is already `.git/amc-worktrees/<id>`.
- F7. Tests (`git grep` over `common/tests`, `claude/tests`, `tools`): none pins an
  "absolute path" text or `## Hand-in`. `claude/tests/test_host_layer.py:156-192` pins phrases
  in the agent files (`AgentReplies`), `:265-274` their `/tmp` line, `:112-123` the record path
  form in the agent files and `claude/reference/host-claude-intake.md`.
  `common/tests/test_common_layer.py:17-53` keeps `common/reference/` host-neutral: it must
  pass unchanged.
- F8. `tools/leak_check.py:207-214` reads every tracked file as text (`errors='replace'`),
  binary ones included; the prototype's `git grep -I` skips them.
- F9. Risk report → `## 6. Tool facts`, fact (a): `claude plugin validate claude` on Claude Code
  2.1.334, with phase 2's root `README.md` committed, exits 0 ("Validation passed with
  warnings": no author, no icon) and says README.md and LICENSE were taken from the repo root.

### The grep script (brief 1)

Command `bash tools/leak-check.sh [PATH ...]`, from the repo root: no PATH, every tracked file;
with PATHs, the tracked files at or under each, as literal paths (`tools/leak_check.py:182`).
`LEAK_CHECK_PROJECTS` (default `~/Projects`) and `LEAK_CHECK_PRIVATE` (default
`~/.config/amc/leak-check-private.txt`) set the folders root and the private list. It begins
with `#!/bin/bash`, keeps the name list in a pipe or process substitution, writes no file, and
stays near the prototype's size. Rules, as `tools/leak_check.py` has them, plus B117:
1. Committed patterns, always (`tools/leak_check.py:43-54`):
   - home path: `/home/` or `/Users/`, then one or more of `[A-Za-z0-9._-]`, unless exactly
     `user` or `private`;
   - transcript folder: `-home-` or `-Users-` not after `[A-Za-z0-9_]`, then one of
     `[A-Za-z0-9_.]`, unless `user-` or `private-` follows;
   - email: `[A-Za-z0-9._%+-]+@`, then labels of `[A-Za-z0-9-]` joined by `.`, the last
     `[A-Za-z]{2,}`; unless the domain is exactly `users.noreply.github.com`, `example.com`,
     `example.net`, `example.org`, `example.invalid` or `example.inval`, case as written.
2. Run-time names, only when the private list exists (`tools/leak_check.py:99-123`): the user
   name (`id -un`); each folder, not file, directly in the folders root and not starting with
   `.`, except `amc`, `amc-release`, `amc-probes` and the never-flag words; each always-flag
   name; never `ChironMind`, in any case. Matched ignoring case, with on each side a character
   that is not a letter or digit, the line's edge, or a join (rule 5).
3. Never-flag words, ignoring case, only as a path segment: directly after `/` and not before
   `[A-Za-z0-9_]`, or not after `[A-Za-z0-9_]` and directly before `/`
   (`tools/leak_check.py:142-144`).
4. Two-word form (B117). A name's words: the name split at `-`, `_`, and between a lowercase
   letter or digit and an uppercase letter, as written. A name of two or more words is flagged
   with spaces or tabs between its words, or one line break with spaces or tabs around it,
   ignoring case, with a character not a letter or digit, or the line's edge, on each side. A
   hit across a line break is the first word's line.
5. Joined form (B117), the plan's boundary, an exception to rule 2's whole word: a `_` on
   either side; before the name, a lowercase letter or digit with the name's first letter
   uppercase as written; after it, its last letter lowercase and an uppercase letter next, or
   its last letter uppercase and an uppercase then a lowercase letter next. Flagged:
   `EXFReport`, `report_EXF`; not: `EXFIL`, `exfil`, `example-forged`.
- Paths: each listed path is checked by rules 1-5 (no line break in a path). A hit prints
  `git ls-files:<n>`, n its line in `git ls-files [-- PATH ...]`, never the path.
- Text: every listed file gets rules 1 to 5, binary ones as text (`git grep --text`, F8). One
  `git grep -P` with several patterns (F1) runs rule 1's three patterns, rules 2 and 5's names
  as `\Q…\E` patterns, rule 3's never-flag words with their `/` lookarounds and rule 4's
  same-line form (the words joined by `[ \t]+`); ignoring case by `(?i:…)` where a rule says
  so. Rule 4's line-break form is one awk pass over line pairs (F4).
- Output: one line per hit, sorted and unique, never the matched text: `<path>:<line>`, or
  `git ls-files:<n>:<line>` when that file's path has a hit (`tools/leak_check.py:205-214`
  withholds it in both); then
  `leak check: <h> hits; run-time names: read`, `…: skipped, no private list` or
  `…: skipped, folders root unreadable` (the folders root cannot be listed: rules 2 to 5 are
  skipped; `tools/leak_check.py:105-109` stopped with exit 2). Exit 0 with no hit, 1 with hits.
- A PATH with no tracked file at or under it (C19): before any scan, print
  `leak check: argument <k> is not tracked`, exit 2.
- Private list format kept from phase 1: `never <word>`, `always <name>` or
  `always <name> <folder>`; `#` lines and blank lines skipped; the folder field is unused now.
  Other lines are ignored: `tools/leak_check.py:94` refused them with exit 2; no incident
  asks for that guard.

The test file `tools/test_leak_grep.py` (spec → `## Constraints`; found by
`python3 -m unittest discover -s tools`): each case builds a throwaway git repo and made-up
folders under `tempfile` (`Lantern`, `example-forge`, `amc`, `amc-release`, `amc-probes`,
`ChironMind`, `.toolbox`, and a file `Orchard` beside them), a private list `never Lantern` and
`always EXF`, runs `bash <repo>/tools/leak-check.sh` with the two variables, and asserts the
exact output lines and exit code. Home paths, emails and the user name are built at run time,
so the file holds no hit. Cases:
1. the spec's acceptance examples: the four that stay, the five flagged;
2. B117: `example forge`, `example` and `forge` across a line break, `EXFReport` and
   `report_EXF` flagged; `EXFIL` not;
3. run-time names: `Orchard`, `toolbox`, `amc-release`, `ChironMind` not flagged; the user
   name (`getpass.getuser()`) flagged;
4. committed patterns: one hit per class, and each exception not flagged;
5. a name in a tracked path: `git ls-files:<n>`, and no output line holds the name;
6. the private list absent: committed hits only, `skipped, no private list`;
7. a folders root that does not exist: `skipped, folders root unreadable`, a committed hit
   still flagged;
8. a PATH git does not track: exit 2 and the line above;
9. a name in a file's path and text, as `tools/test_leak_check.py:247-254`
   (`docs/example-forge-notes.md` holding `the EXF report`, beside `Lantern/plan.md`):
   `git ls-files:1`, `git ls-files:2`, `git ls-files:2:1`, then the summary.

Brief 1 also rewrites the one joined name of F3, with no read of the labels file: on that
line, the backticked name matching `test_a_[A-Za-z0-9]+_writer_\.\.\.` (the short name never
printed) gives way to the name `git grep -n test_a_writer_pair_of_four_points
claude/tests/test_usage.py` gives, the line then reading, inside the quotes: "the name is
`test_a_writer_pair_of_four_points_no_longer_refuses_26` (then with an other project's short
name after `test_a_`), so". It removes `## B117` from `docs/BACKLOG.md`: B117 is done
(`AGENTS.md` → `## Backlog`, "A done or closed entry is removed"). Brief 1's `## Context` cites
this section by heading for the rules, output and cases, not copying them, to stay within 150 lines.

### Removing the Python check (brief 2)

Delete `tools/leak_check.py`, `tools/test_leak_check.py`, `tools/test_leak_rewrite.py`; the
CI step "Leak check" runs `bash tools/leak-check.sh` (`.github/workflows/ci.yml:44-46`);
remove the four 2026-12-02 lines of `docs/KNOWN-ISSUES.md` naming `tools/leak_check.py` (C11 to
C14): rewrite mode leaves with it. Brief 2's leak run takes only the files that still exist.

### C18: the hand-in's path form (briefs 3, 4, 5)

The form the plan settles (spec → `## Constraints`, C18):
- A file in the project: its path from the project root; a brief's worktree as
  `<worktree-root>/phase-<N>-<S>` (F6), a file in it as `<worktree>/<path>`.
- A file outside the project under the home folder, such as the plugin's charter and
  glossaries: `~/…`, the home folder written `~`.
- A file outside both the project and the home folder, such as a plugin loaded from there
  (C21): its path from the project root (`../…`), never absolute; it holds no home path, so
  the leak check passes it.
- A subagent starts at the project root (F6): Bash takes these paths as they are; a file tool
  that asks for an absolute path gets `pwd`'s output, or the home folder for `~`, joined in
  that call only. Nothing it writes holds an absolute path: document, record, report, final
  message, commit message, the checker's `read:` line; it quotes each path as its task gives it.
- The session's `read:` check still matches: `Must read:` gives each path in this form, a
  changed file as `<worktree>/<path>`.

Brief 3, `common/`: `common/reference/stage-common.md` → `## Subagents`, the Documents bullet
("absolute paths" goes); `## Hand-in` (the form above, and that the task tells the subagent to
keep paths out of what it writes); `## Pre-review gate`, step 2 (the `Must read:` form); and
`common/reference/stages/build.md` → `## Waves`, step 2 (B's and the worktree's paths, not
absolute). Text stays host-neutral (F7). `common/reference/session.md`'s `<plugin-root>` and
`<common-root>` stay (spec).
Brief 4, `claude/agents/`: one sentence with the form and the rule in each of the five files;
"absolute" goes from the task lines of `amc-writer.md`, `amc-checker.md`, `amc-scout.md`,
`amc-designer.md` (and `## save`'s output folder) and `amc-builder.md` (and step 1's file
tools: paths under the worktree, joined as above); `amc-checker.md`'s `read:` line gives each
path as the task gave it. The phrases F7 names stay.
Brief 5, `claude/reference/host-claude-intake.md`: the designer's `create` task gives the
intake record's path; `save` gives the output folder `<deliverable-root>/design/`, not
`<project root>/…`. The plan-mode lines of `claude/reference/host-claude.md` and
`claude/reference/host-claude-stops.md` stay (spec).

### The AGENTS.md line, C6 and C4 (brief 6)

- `AGENTS.md` → `## Commands`: `bash tools/leak-check.sh` joins the block; after it, the line:
  keep paths and personal data out of everything you write: a file in the repo by its
  repo-relative path, one outside it as `~/…`, or from the repo root (`../…`) when outside
  the home folder; never an absolute home path, the user name, an
  email other than a GitHub noreply address, or another project's name, in prose too; the leak
  check passes an ordinary-word folder name in prose, so this line is what keeps it out.
  `## Areas and who edits them`, the `tools/` row: the leak check (`leak-check.sh`) and its
  test beside the backlog check.
- `docs/KNOWN-ISSUES.md`: the C6 line (decision
  `20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md`) goes (spec → `## Decisions`).
- `claude/AGENTS.md` → `## Verified tool facts`: a block "Checked 2026-12-03 with Codex CLI
  0.172.0 (d0002 phase 3 plan)" with F5 as one bullet, the method and the not re-probed lap
  included; first probed while planning d0002 phase 1.

### Each brief's test

Each runs `bash tools/leak-check.sh <the files it changes and keeps>`: exit 0, ending
`leak check: 0 hits; run-time names: read`. A builder or checker trying a pattern by hand runs
it under `bash -c` or `/usr/bin/grep`, so the result matches the script's (F2, C22). Beyond that:
- 1: the test file passes; the first line is `#!/bin/bash`; a run with `TMPDIR` set to an
  empty folder leaves it empty and `git status --porcelain` unchanged; the whole repo passes;
  no `## B117` in `docs/BACKLOG.md`; `python3 tools/backlog.py check` passes.
- 2: the three files gone; `ci.yml` has `bash tools/leak-check.sh` and no `leak_check`;
  `docs/KNOWN-ISSUES.md` has 6 entries; the leftover search below.
- 3, 4, 5: none of the removed "absolute" phrases left in their files; the new form's words
  present in each; the common suite (3) or the Claude suite (4, 5) passes.
- 6: the line, the `tools/` row and the bullet present; no line cites the C6 decision in
  `docs/KNOWN-ISSUES.md` (5 entries).

### Records written during the phase

As spec → `## Constraints` (phase leak-check-rework, the phase's own records): each record
committed in this phase's runs is leak-checked before its commit by whoever commits it:
`python3 tools/leak_check.py <record>` until brief 1 merges into `amc/d0002/phase-3`,
`bash tools/leak-check.sh <record>` from then; a home path is written from `~/…`, the edit noted.

### Leftovers and Codex files that stay

After brief 2, `git grep -n -e leak_check.py -e test_leak_check -e test_leak_rewrite
-e leak-check-labels` lists only `docs/GLOSSARY.md` (the `labels file`, `leak check` and
`rewrite mode` entries, which say what this phase removes) and records under
`docs/deliverables/`. No file under `codex/` names a removed thing (`git grep -l leak_check`).
Codex texts matching C18 stay, Codex's own change (spec → `## Constraints`):
`codex/agents/amc-builder.md` (task line, step 1), `codex/agents/amc-checker.md`,
`codex/agents/amc-scout.md`, `codex/agents/amc-writer.md` (task lines),
`codex/reference/host-codex.md` ("Quote absolute paths", the builder's worktree line). Brief 3
changes `common/`: the Codex suite runs on the phase branch before the merge question (spec →
`## Checks`; `AGENTS.md` → `## Areas and who edits them`).

### Spec and glossary changes

`D/supporting/phase-3-spec-change.md`, approved with this plan: the spec's `checks` and
`## Checks` take `bash tools/leak-check.sh` for `python3 tools/leak_check.py`; the glossary's
`hand-in` entry takes the settled outside-project form and `leak check` the command. New
terms: `two-word form`, `joined form` (`docs/GLOSSARY.md`).

## Waves

### Wave 1

Brief 1 alone: the spec wants the script and its test file first, so the new command in
`checks` runs in every later brief's worktree.

### Wave 2

Briefs 2, 3 and 4 in parallel: no shared file. Brief 2 removes the Python check after the
script exists. Brief 3 is `common/` only; brief 4 the agent files and
`claude/tests/test_host_layer.py`.

### Wave 3

Briefs 5 and 6 in parallel: no shared file. Brief 5 lists `claude/tests/test_host_layer.py`,
as brief 4 does; brief 6 edits `docs/KNOWN-ISSUES.md`, as brief 2 does: hence wave 3.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | add-the-grep-leak-check | `tools/leak-check.sh` (new), `tools/test_leak_grep.py` (new), `docs/BACKLOG.md`, `docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md` |
| 2 | remove-the-python-leak-check | `tools/leak_check.py`, `tools/test_leak_check.py`, `tools/test_leak_rewrite.py`, `.github/workflows/ci.yml`, `docs/KNOWN-ISSUES.md` |
| 2 | give-repo-relative-paths-in-the-common-procedures | `common/reference/stage-common.md`, `common/reference/stages/build.md` |
| 2 | give-repo-relative-paths-in-the-agent-files | `claude/agents/amc-builder.md`, `claude/agents/amc-checker.md`, `claude/agents/amc-designer.md`, `claude/agents/amc-scout.md`, `claude/agents/amc-writer.md`, `claude/tests/test_host_layer.py` |
| 3 | give-repo-relative-paths-in-the-intake-host-file | `claude/reference/host-claude-intake.md`, `claude/tests/test_host_layer.py` |
| 3 | add-the-agents-line-and-the-sandbox-fact | `AGENTS.md`, `docs/KNOWN-ISSUES.md`, `claude/AGENTS.md` |
