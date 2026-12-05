---
type: plan
summary: Phase 1 (personal-data) - the leak check tools/leak_check.py with a rewrite mode, then the rewrite of every tracked file it flags (records by folder, the backlog, four Claude edition lines, the never-flag word in this deliverable's records), ending with the check passing on the whole repo; 9 briefs in 5 waves.
phase: 1
status: approved
ui: no
---

# Phase 1 plan: personal-data

## Approach

Delivers spec → `## Phases`, personal-data: the leak check with its tests, the rewrite of every
tracked file it flags, and the check passing on the whole repo. No brief lists a file under `codex/`
(spec → `## Decisions`). Nothing goes to GitHub; nothing is deleted. Every path below is repo-relative.

### Facts checked for this plan

At `24b996a7` (main, this branch's start), from the repo root, with `git grep` (tracked files only:
the ignored stale copy `codex/.package/` is never scanned) unless another command is named.

- 3308 tracked files, 70 MB, all readable as UTF-8 (`git ls-files`, Python `open().read()`). One
  Python `re` alternation of 34 names over all of them took 2.1 s.
- The user name occurs only as `/home/<user name>/` (3913 hits) and `-home-<user name>-` (33 hits
  in 19 files: Claude's transcript folder names); 424 files (`git grep -o`, `sort | uniq -c`).
- Other `/home/` text: the placeholder `/home/private/command` (`codex/tests/test_sites.py:51-52`,
  12 copies under `docs/supporting/codex-usage-feedback/`) and `/home/` with no name after it
  (`codex/tests/test_host_layer.py:112`, regexes quoted in 6 records). No `/Users/<name>` path.
- Email-like text (`[A-Za-z0-9._%+-]+@…\.[A-Za-z]{2,}`), by domain (`git grep -o`, `uniq -c`), only:
  90 at `example.invalid` (`common/tests/test_deliverables.py:35`, `codex/tests/test_runtime.py:36`,
  `codex/tests/test_review_migration.py:54,315`, the rest in records), 6 cut to `example.inval` in
  `docs/supporting/claude-reviewer-continuity/` records, the owner's GitHub noreply in one record.
- The projects folder holds 37 visible folders and 4 dot-folders (`ls -A`, `test -d`). Less `amc`,
  `amc-release`, `amc-probes` and `ChironMind`: 33 run-time names, one of them the never-flag word.
  Three dot-folders are tool folders that tracked files name as such: `.claude` in 305 files,
  `.codex` in 285, `.agents` in 50 (`git grep -lw -F`).
- Files holding the user name or a project name, counting the one always-flag short name the
  private-list decision record names: 568 (spec time: 567). By area, in "Cleanup briefs" below.
- One tracked path holds a project name: `docs/supporting/v1.2-build/run1-<project>-proposals.md`
  (`git ls-files | grep -E`). One file names it, twice: `docs/supporting/demo-restart/plan.md`
  (`git grep -n -F` of the basename).
- Markdown links holding the home path: 12, all absolute links `](/home/<user name>/Projects/amc/…)`
  into this repo; 6 reach an existing file, the rest carry a `:<line>` suffix (`git grep -E '\]\(…'`).
- The never-flag word under `docs/deliverables/d0002-release-4-open-source/` at `ca185cf0` (`git grep
  -o -w`, counts only): 15 times in 3 files of `supporting/`, each about it as a folder name: the
  decision records `decisions/20261201T232058Z-spec-leak-check-private-list.md` (6, prose) and
  `decisions/20261201T233339Z-spec-candidate-c1-path-form.md` (2 prose, and the repo's only 4
  path-segment uses), and `gates/spec/risks.md` (3; its lower-case form on 4 lines). No other tracked
  line with it says `folder`, `project` or `private` (quotes of RULE-24 and the proposals lists aside).
- `codex/` holds no user name, project name or transcript folder name (`git grep -- codex`); its
  `/home/private` and `example.invalid` fixtures are above.
- No test reads the real records, `docs/BACKLOG.md`, the `amc_host.py` comment or the
  `claude/AGENTS.md` bullet (`git grep -n -e docs/supporting -e docs/deliverables -e BACKLOG -e
  AGENTS.md -e amc_host.py -- common/tests claude/tests tools`): in `claude/tests/test_host_layer.py`,
  `ReviewLap::test_the_layout_names_the_host_script_and_its_commands` reads `claude/AGENTS.md` →
  `## Layout` only, and `ReviewLap::test_the_removed_route_is_named_nowhere` bans words the rewrite
  never writes. No tracked file under `common/`, `claude/` or `tools/` names `leak`. So no test
  pins rows 4-7 or 9; row 8's two test files are its own; rows 2 and 3 hold `tools/test_leak_check.py`
  (row 1), row 3 `tools/test_leak_rewrite.py` (row 2).
- The `BudgetCommand` test whose name holds the short name (lower case) is named only at
  `claude/tests/test_usage.py:456`; `SmallItems.test_each_phase_line_shows_its_plan_summary` keeps its name.
- `~/.config/amc/` does not exist on this machine (`ls ~/.config/amc`, again on 2026-12-02).
- 149 of d0001's 161 files holding the user name are gate records under
  `docs/deliverables/d0001-release-3-cleanup/supporting/gates/`, most as `read: /home/<user name>/…`
  lines: what a run quotes is committed (the incident behind "Output" below).
- At `291b3a80`, no home path or user name under `docs/deliverables/d0002-release-4-open-source/`,
  gate records included. Codex lap prompts give repo-relative paths (`supporting/reviews/spec/lap-1.md`
  → `## Prompt`); the session asks every writer, checker, scout and builder for paths repo-relative or from `~/`.
- Of `docs/BACKLOG.md`'s 157 dated quotes under "Your words", 2 hold a hit (B78, B87), citing
  `docs/supporting/claude-usage-feedback/interview.md` and `docs/supporting/release-3-feedback/feedback.md`,
  both brief 7's (Python over `tools/backlog.py`'s `parse` and `Entry.words`). No home path in it.
- Codex laps run `codex exec -s read-only` (the plugin's `claude/reference/host-claude.md` →
  `## Review lap`). Under `codex sandbox -c sandbox_mode="read-only"`, Python lists `~/Projects`,
  reads `~/.config` and cannot write there. No Claude Code settings file (user, project) has a
  `sandbox` key: builders' Bash is not sandboxed.

### The leak check, `tools/leak_check.py` (brief 1)

- `python3 tools/leak_check.py [PATH ...]` from the repo root. No PATH: every tracked file
  (`git ls-files`). With PATHs: the tracked files at or under each (a file or a folder). It scans
  each file's text and its path.
- Committed patterns, always on:
  - `home-path`: `/home/<seg>` or `/Users/<seg>`, `<seg>` one or more of `[A-Za-z0-9._-]`, except
    `<seg>` `user` or `private`;
  - `transcript-folder`: `-home-` or `-Users-` not preceded by `[A-Za-z0-9_]` and followed by one of
    `[A-Za-z0-9_.]`, except when the text after it starts `user-` or `private-`;
  - `email`: `<local>@<domain>` with a final label of 2 or more letters, except a domain that is
    exactly one of `users.noreply.github.com`, `example.com`, `example.net`, `example.org` (reserved,
    RFC 2606), `example.invalid` (the fixtures) or `example.inval` (their 6 cut copies; facts above).
- Run-time names, read only when the private list exists:
  - `user-name`: `getpass.getuser()`;
  - `project-name`: each folder of the projects folder (`os.scandir`, `is_dir()`; files beside them
    are not read) whose name does not start with `.`, other than `amc`, `amc-release`, `amc-probes`,
    `ChironMind` and the never-flag words; plus each always-flag name;
  - `path-segment`: a never-flag word directly after or directly before a `/`;
  - each name matched ignoring case, as a whole word: not preceded or followed by
    `[A-Za-z0-9_]`; one alternation, longest name first. `ChironMind` is never flagged.
- Private list: `~/.config/amc/leak-check-private.txt`, or `--private-list FILE`; projects folder
  `~/Projects`, or `--projects DIR`. UTF-8, one entry per line: `never <word>`, `always <name>` or
  `always <name> <folder>` (the folder of the project the short name stands for, used for its
  label in brief 3); blank lines and lines starting `#` ignored; any other line is exit 2 naming its line number.
  `--private-list FILE` given and FILE does not exist or cannot be read: a setup error, exit 2, printing `cannot read the
  private list`, naming no path, nothing scanned. The default absent (a hidden `~/.config` included): committed patterns
  only, the summary says so: CI's mode, by design (spec → `## Constraints`, "CI runs the committed patterns only").
- Private list present, projects folder not listable: exit 2, "cannot list the projects folder".
  The spec-level risk report (`docs/deliverables/d0002-release-4-open-source/risks.md`
  → `## 2. Live content and sandbox limits`) proposes "run-time names not checked" here; not
  taken: a cleanup test or `checks` would pass over a name; Codex's sandbox blocks neither read (facts above).
- Output: one line per hit, `<path>:<line>: <class>`; a hit in a file's own path is `<path>:0:
  <class> (path)`, each flagged path segment shown as `<withheld>`. Never the matched text, the home
  path, the user name or a project name; the private list's path is printed in `~/…` form. Last line:
  `leak check: <n> files, <m> hits; run-time names: read` or `…; run-time names: not checked (no
  private list)`. Exit 0 with no hit, 1 with hits, 2 on a setup error. Incident: the d0001 gate
  records above, where quoted paths were committed.
- Tests, `tools/test_leak_check.py`, on synthetic folders and private lists in a temp folder:
  - every acceptance example of spec → `## Constraints` (synthetic `Lantern`, `example-forge`,
    `EXF`), word for word, flagged or not as listed there; a project name in lower case flagged;
  - each committed class flagged, and each exception above not flagged; an address at a domain
    that holds a listed one but is not it (`example.` before another domain, one more label) flagged;
  - a dot-folder, `amc`, `amc-release`, `amc-probes` and `ChironMind` never flagged; a file beside the folders not read;
  - default private list absent: committed patterns still flag, run-time names not, summary says so;
  - `--private-list` naming a missing file: exit 2, `cannot read the private list`, no hit lines;
  - both `always` forms read; malformed private list, unlistable projects folder: exit 2;
  - output holds no synthetic name, user name or home path (asserted on stdout);
  - a hit in a file name reported withheld.
- Its functions take the home, the user name, the projects folder and the private list as
  arguments, defaulting to this machine's; the tests pass synthetic ones.
- The source and tests hold no hit: synthetic home paths and emails are built at run time
  (`"/" + "home/"`, `"@".join(…)`). Brief 9's whole-repo run scans these files too.

### Rewrite mode (briefs 2 and 3)

Brief 2: text rules, rename; brief 3: labels-file writes, link check
(`docs/deliverables/d0002-release-4-open-source/phase-1/risks.md` → `## 5. Size and time`).
- `python3 tools/leak_check.py --rewrite PATH ...`: PATH required; needs the private list, else
  exit 2. It rewrites, in place, each tracked file the scan of those PATHs flags.
- Labels file: `~/.config/amc/leak-check-labels.txt`, or `--labels FILE`; one `<name> <label>` per
  line, `<label>` of `[A-Za-z0-9][A-Za-z0-9._-]*`; blank and `#` lines ignored; never written by
  hand. Brief 2 only reads it: a run-time name with no label is exit 2, giving the count and the
  file's `~/…` path, nothing written. Brief 3 replaces that: first, the rewrite adds each run-time
  name (folder, never-flag word, always-flag name) the file lacks, labelled in the form below; a
  label never changes. Temp file beside it, then `os.link` (absent) or `os.replace` under an
  `fcntl` lock, so wave 4's parallel runs keep one file. Prints `labels: <n> names, <k> added`.
- Per file, in this order (brief 2):
  1. a markdown link target `](<home>/Projects/amc/<path>…)` becomes the relative path from the
     file's folder to `<path>`, suffix kept, so the 6 working links keep working;
  2. `<home>` (`Path.home()`) becomes `~`;
  3. `-home-<user name>-` (the home path with `/` as `-`) becomes `-home-user-`;
  4. the user name, as a whole word, becomes `user`;
  5. each project name and always-flag name becomes its label; a never-flag word in path form
     becomes its label; the word in prose stays (but brief 9's step below);
  6. a tracked file whose name holds a name is renamed by the same rules, with `git mv`.
- Links (brief 3): it computes every new text and rename first. In each `.md` file it rewrites, each
  relative link target (`](t)`, `t` not starting with a scheme, `#`, `/`, `~` or `<`; `#…` dropped)
  is resolved against the file's folder before (old text, old tree) and after (new text, new tree).
  One that resolved before and not after is exit 1 with its file and line, and nothing is written.
  Prints `links: <a> resolved before, <b> after, <c> broken`.
- It then rescans the same PATHs and prints the scan's summary. Exit 0 only with no hit left and,
  from brief 3, no link broken. A hit it does not rewrite (another user's home path, an email)
  stays, reported: exit 1.
- Tests, `tools/test_leak_rewrite.py`, in a temp git repo with synthetic names, labels and home.
  Brief 2: each rule 1-6; a name with no label refused; idempotent; no synthetic name on stdout.
  Brief 3: a link kept; a broken link refused; the no-label case replaced by an absent labels file
  written in the form, a second run keeping it, a new folder's name appended with the next label,
  an `always <name> <folder>` name given its folder's label.
- `tools/test_leak_check.py` passes unedited in both: the scan's options, output and exit codes
  stay. Each one's test also runs `python3 tools/leak_check.py tools`: exit 0 and `run-time names:
  read`, so the private list exists and parses before wave 4 (no hit in `tools/`).
- After the phase it stays as the leak check's fix mode; no code loses a caller.

### Placeholders and labels: the user's decision at the plan stop

- The home path becomes `~` (spec → `## Constraints`). The user name becomes `user`: the spec
  leaves the placeholder open, and this plan proposes it.
- Label form, for the user to approve with the plan: `project-a` … `project-z`, `project-aa`, …,
  in `sorted()` order of the run-time names; `always <name> <folder>` takes its folder's label,
  `always <name>` its own. No committed file maps a label to its project.
- The plan stop asks no names: the short names and their projects are the user's knowledge, and
  an answer is committed word for word (the plugin's `common/reference/session.md` →
  `## Asking the user`), against the private-list record's "Nothing private is committed".
- The user writes `~/.config/amc/leak-check-private.txt` (each never-flag word; each always-flag
  short name, with its folder where it has one) at the plan stop, with its approval, so wave 2 is
  not held at its test; brief 1 needs none (`docs/deliverables/d0002-release-4-open-source/phase-1/risks.md`
  → `## 2. Live content and sandbox limits`).
  Without it brief 2's test fails and its builder reports: a blocker only the user can clear.

### Spec-change proposal

`docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md`:
- Change 1, spec → `## Constraints`: the committed patterns leave the placeholder users `user` and
  `private` and the email domains listed above alone. Without it the check flags `codex/` fixtures no
  brief may change, and the whole-repo run in brief 9 can never pass.
- Change 2, same section: run-time names skip folders starting with `.`. Without it `.claude`,
  `.codex` and `.agents` flag 420 files, 5 under `codex/`.
- Change 3, `docs/GLOSSARY.md` → **leak check**: the same, in the term.

This plan assumes all three. If one is refused, brief 1's patterns and brief 9's whole-repo pass
cannot both hold, and the plan comes back.

### Cleanup briefs (waves 4 and 5)

Each runs `python3 tools/leak_check.py --rewrite <its paths>` and edits by hand only what this
plan names. Commit hashes in records stay as written (spec → `## Constraints`). No brief lists a
file outside the repo; each cleanup brief says in its text that the rewrite's one write outside the
worktree, to the labels file, is expected and allowed (the plugin's `claude/agents/amc-builder.md`,
rules 1 and 3). Its builder reads the summary lines, hit lines only through `| head` (1239 in brief
4's area). Its test, where a `run-time names: not checked` summary fails even at exit 0:
1. the rewrite exits 0 and prints `links: … 0 broken`;
2. `python3 tools/leak_check.py <its paths>` exits 0 and prints `run-time names: read`;
3. the spec's `checks` pass (suites with `TMPDIR` as `AGENTS.md` → `## Commands` says).

A record folder per brief, sized by hits (files, lines with a hit, at `24b996a7`):

| Area | Files | Lines | Brief |
|---|---|---|---|
| `docs/supporting/codex-plugin/` | 110 | 1239 | 4 |
| `docs/deliverables/d0001-release-3-cleanup/` | 175 | 491 | 5 |
| `docs/supporting/codex-usage-feedback/`, `vendor-split-codex/`, `claude-reviewer-continuity/` | 152 | 449 | 6 |
| 28 other `docs/supporting/` folders, `docs/supporting/risk-check-data.md`, `docs/BACKLOG.md` | 123 | 724 | 7 |
| the four Claude edition files | 4 | 4 | 8 |
| this deliverable's `supporting/`, `docs/supporting/amc-notes.md` | 4 | 9 | 9 |

- Brief 7 also renames `run1-<project>-proposals.md` (rule 6) and rewrites its two mentions in
  `docs/supporting/demo-restart/plan.md` (rule 5); both are in its folders. Its test adds
  `python3 tools/backlog.py check`: the two backlog quotes with a hit cite files in its own
  folders (facts above), so its worktree holds each quote and its source rewritten alike.
- Brief 8 runs the rewrite on `claude/AGENTS.md`, `claude/scripts/amc_host.py`,
  `claude/tests/test_host_layer.py` and `claude/tests/test_usage.py` (spec → `## Constraints`, the
  four lines), then renames the test at `claude/tests/test_usage.py:456` by hand to
  `test_a_writer_pair_of_four_points_no_longer_refuses_26`: the rewrite misses the short name in
  its `def` line, `_` joining it to the rest (whole-word rule); the spec asks for name and docstring.
  Leftover check: `git grep` of the old test name returns nothing. Its test: the claude suite passes, renamed test included.
- Brief 9 runs the rewrite on its paths, then its never-flag step for the word where the prose says
  it names a project (3 files, facts above; rule 5 keeps it, and the scan's never-flag rule stays;
  spec → `## Goals`, every record rewritten in place): Python in the brief reads the never-flag
  words from the private list and their labels from the labels file and, under
  `docs/deliverables/d0002-release-4-open-source/supporting/`, replaces each whole word, case
  ignored (the gate record's lower-case quotes), with its label, printing counts only; a word with
  no label stops it, nothing written. Then `python3 tools/leak_check.py`, no PATH: exit 0 and
  `run-time names: read`, `not checked` failing as above: the whole-repo pass (spec → `## Phases`).
  Its test adds the step's match, read-only, over the deliverable's folder: a count of 0. Its paths
  hold every record of this deliverable (`supporting/`, `phase-1/`), the maintainer notes, and
  anything wave 4 left in `docs/supporting/`, d0001's records or the backlog (an always-flag short
  name this plan could not see). A hit outside its files: it stops and reports the path.

### Records written after brief 9 (candidate C2)

Brief 9's gate record, the wave 5 review laps and raw exchanges, and the closeout with its gate
record follow the whole-repo pass, in no brief. Rules for them:
- Paths repo-relative or from `~/`, no other project's name: the session's prompts already ask
  it, and this deliverable's records kept it at `291b3a80` (facts above). Nor the never-flag word:
  no prompt asks that yet, so the session adds it to each of these records' writers' prompts.
- The closeout adds `python3 tools/leak_check.py` to `checks` (spec → `## Checks`), so the merge
  stage's run (the plugin's `common/reference/stages/merge.md` → `## Checks on the phase branch`)
  scans every tracked file, these records included.
- A hit there is fixed by the brief that step appends in a new last wave on the user's "add"
  (RULE-10): "Clean the records written after brief 9", files this deliverable's `supporting/` and
  `phase-1/` and `docs/supporting/amc-notes.md`, done as brief 9 (labels-file sentence, never-flag
  step); test: `python3 tools/leak_check.py` exits 0 with `run-time names: read`, the step's count
  is 0, the checks pass. A hit elsewhere: its builder stops and reports.

## Waves

### Wave 1

Brief 1 alone: the leak check every later brief runs.

### Wave 2

Brief 2 alone: it shares both of brief 1's files and needs its scan.

### Wave 3

Brief 3 alone: it shares brief 2's files and extends its rewrite.

### Wave 4

Briefs 4 to 8 in parallel: each needs the whole rewrite mode; their files are disjoint folders and
files (`docs/supporting/codex-plugin/`; d0001's records; three named `docs/supporting/` folders;
the other 28 folders, one record file and the backlog; four `claude/` files). The private list
exists before this wave (briefs 2 and 3's tests); the first rewrite writes the labels file.

### Wave 5

Brief 9 alone: it reruns over folders wave 4 changed and needs every earlier brief merged for its
whole-repo pass.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | Build the leak check | `tools/leak_check.py`, `tools/test_leak_check.py` |
| 2 | Add the leak check's rewrite mode | `tools/leak_check.py`, `tools/test_leak_check.py`, `tools/test_leak_rewrite.py` |
| 3 | Add the rewrite's labels file and link check | `tools/leak_check.py`, `tools/test_leak_check.py`, `tools/test_leak_rewrite.py` |
| 4 | Clean the codex-plugin records | `docs/supporting/codex-plugin/` |
| 4 | Clean the d0001 records | `docs/deliverables/d0001-release-3-cleanup/` |
| 4 | Clean the codex review and feedback records | `docs/supporting/codex-usage-feedback/`, `docs/supporting/vendor-split-codex/`, `docs/supporting/claude-reviewer-continuity/` |
| 4 | Clean the other supporting records and the backlog | `docs/supporting/amc-builds-amc/`, `docs/supporting/away-from-desk/`, `docs/supporting/backlog/`, `docs/supporting/claude-usage-feedback/`, `docs/supporting/codex-d0001-phase-3/`, `docs/supporting/codex-d0001-phase-7/`, `docs/supporting/codex-work-review/`, `docs/supporting/consistency-audit/`, `docs/supporting/demo-restart/`, `docs/supporting/lap-past-limit/`, `docs/supporting/launches-and-usage/`, `docs/supporting/one-policy/`, `docs/supporting/orchestrator-context/`, `docs/supporting/readiness-records/`, `docs/supporting/release-1/`, `docs/supporting/release-3/`, `docs/supporting/release-3-feedback/`, `docs/supporting/reviewer-route-removal/`, `docs/supporting/review-readiness/`, `docs/supporting/small-claude-items/`, `docs/supporting/status-and-bookkeeping/`, `docs/supporting/v1-build/`, `docs/supporting/v1.1-build/`, `docs/supporting/v1.2-build/`, `docs/supporting/v1.3-build/`, `docs/supporting/v1.4-build/`, `docs/supporting/v1.5-build/`, `docs/supporting/vendor-split/`, `docs/supporting/risk-check-data.md`, `docs/BACKLOG.md` |
| 4 | Clean the four Claude edition lines | `claude/AGENTS.md`, `claude/scripts/amc_host.py`, `claude/tests/test_host_layer.py`, `claude/tests/test_usage.py` |
| 5 | Clean this deliverable's records and check the whole repo | `docs/deliverables/d0002-release-4-open-source/supporting/`, `docs/deliverables/d0002-release-4-open-source/phase-1/`, `docs/supporting/`, `docs/deliverables/d0001-release-3-cleanup/`, `docs/BACKLOG.md` |
