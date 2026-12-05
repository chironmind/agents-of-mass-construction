---
type: plan
summary: Phase 2 (charter) removes the two rule-citation tests, then has a builder draft the lean charter and Claude addendum, numbered from 1, which the owner approves word for word at the stop after wave 2; Codex re-keys and cleans its side from handoff 1; wave 3 removes every rule citation from common/, claude/ and the backlog and fixes both plugin glossaries. 12 briefs in 3 waves; by the owner's answers at this stop, wave 1 stops the Touches check and B17 closes at this phase's merge.
phase: 2
status: approved
ui: no
---

# Phase 2 plan: charter

## Approach

Scope: `spec.md` → `## Phases`, `charter`, under `## Decisions` → "Lean charter", "Rule ids", "Demo
logic removed" and the decisions those name. Facts are at 6412db28 (`main` and this branch); a
citation gives its section and words, line numbers only a hint, rechecked at d0b3612c. Counts:
`git grep -oE 'RULE-[0-9]+'` per path. Pinning tests were found by simulation in a git-ignored copy
(`git archive HEAD` under `docs/supporting/temp/`, removed after), each suite with `TMPDIR` there:
(1) every id removed from `common/` and `claude/` outside the two charter files; (2) both charter
files replaced by a 30-rule stub; (3) at 1edc1968, in `~/Projects/amc-probes/`, brief 1 done, then
each of briefs 6 to 10 alone (its files' ids and lists removed, brief 8's test edits made): the
common, Claude and Codex suites passed all five. Ignored baseline failure (needs a git checkout):
`StatusCommand.test_revision_tracks_head_independently_of_working_tree`. Results: each row below.

### Where the ids are (live areas)
| Area | Ids / files | Of those outside a `(RULE-…)` list | Brief |
|---|---|---|---|
| `common/` less `CHARTER.md`, `GLOSSARY.md` | 458 / 30 (tests: `test_amc_check.py` 17 lines, `common/tests/fixture_host/scripts/amc_host.py`'s module docstring) | 47 in 12 files | 1 (the test class), 6, 7 |
| `claude/` less `CHARTER.md`, `GLOSSARY.md`, `AGENTS.md` | 221 / 24 (tests: `test_host_layer.py` 12 lines, `test_usage.py` 7, `test_amc_statusline.py` 2, `test_takeover.py` 1) | 13 in 3 files | 1, 8 to 10 |
| `common/GLOSSARY.md`, `claude/GLOSSARY.md` | 79 + 8 | 84 | 11 |
| `AGENTS.md`, `CLAUDE.md`, `claude/AGENTS.md` | 22 + 4 + 16 | 2 | 3 |
| `docs/BACKLOG.md` | 65: open entries 55 (Touches 28, prose 26, B30's title 1), done or closed 10 | — | 12; Touches stay (the Touches decision) |
| `docs/GLOSSARY.md`, `docs/PROPOSALS.md` | 2 (summary, "Codex handoff" row), 1 (summary) | — | 12 |
| `tools/test_backlog.py` | 8, in `SectionKeys.test_markdown_top_title_and_rule_list` (203) and `test_charter_rules_and_lines_outside_them` (214-218): test data of the section-key parser's own fake charter | — | none: they name no rule of the real charter; the `tools` suite passed on stub (2); they go with the parser in phase `backlog-and-records` |
| `docs/KNOWN-ISSUES.md` | 1, in the "Readiness records L4-1" line: "this has not happened (RULE-20)" (108) | — | none: release 2 reads the file; phase `backlog-and-records` fixes or puts every line |
| `codex/`, `.codex/config.toml` | 295 / 50, 1 (its first comment, "# Repository ownership boundary (RULE-37, vendor-split Q5).") | — | Codex, handoff 1 |
| `common/CHARTER.md`, `claude/CHARTER.md` | 77, 16 | — | 5 replaces both |

Records (`docs/supporting/`, `docs/deliverables/`, `docs/deliverables.md`) keep their ids.

### What each simulation broke
- (1) ids removed: common `CharterCitations` (2 tests); claude `CharterCitations` (3), the helper
  `ReviewLap.section` (`claude/tests/test_host_layer.py`, 199-202; `text.index(f"\n## {name} (")`,
  2 errors), the checker string in `AgentReplies.test_the_checker_tags_each_note_under_the_one_policy`
  (183; pins `claude/agents/amc-checker.md` → `## Both`, the bullet "Tag each note (RULE-11,
  RULE-12), under `release-readiness-v1`:", 52) and `\n## Scratch (RULE-22)\n` in
  `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp` (256). Tools: none. Codex
  suite: 299 tests OK, so waves 1 and 3 need nothing from Codex.
- (2) 30-rule charter: common `CharterCitations.test_plugin_files_cite_existing_rules`; claude
  `CharterCitations` (2) and `ReviewLap.test_the_addendum_carries_the_approved_wording` (the
  constant `ADDENDUM`, 187-192; the test, 224-227). Codex:
  `References.test_shared_named_actions_and_host_rules_are_defined`
  (`codex/tests/test_host_layer.py`, its loop over `CHARTER.md` and the plugin texts, 54-58; Codex
  files citing RULE-31 to 37) fails, the one failure in 299. `backlog.py check` (patched in memory
  to read the stub): 4 Touches items not found (B9 RULE-36, B13 RULE-32, B17 RULE-32, RULE-37);
  the other 23 charter items passed though their ids then name other rules.
- Section keys strip a heading's `(RULE-…)` list (`tools/backlog.py` `_heading`, 85-86; `headings`
  in `common/tests/test_common_layer.py`, 37-39, and `claude/tests/test_host_layer.py`, 27-29), so
  removing those lists renames no Touches key and breaks no `` `file` → "section" `` reference.

### The lean charter (brief 5)
- States (`spec.md` → "Lean charter"): purpose with the owner's barrier sentence (Q1); the test
  for what stays; minors always fixed (Q2) and the lap rule (Q18); "The plugin starts small" about
  what gets built, and that an idea needs no incident to be a backlog entry (Q26); the reviewer
  (Q4); one layout (Q27) and a one-commit start (Q10); progress keeps the window meters and shows
  no token use on every call (Q11). Names no demo tool, demo project or demo run.
- Form: `# AMC charter`; about 30 rules in 165 to 190 lines; numbered from 1 as
  `- **RULE-<n> <Name>.**` bullets, the form `tools/backlog.py` `_md_keys` (93-120) keys; no
  sentence asking texts to cite ids or keeping ids from reuse (Q17). The addendum keys its
  entries by the lean ids and states this edition's reviewer: a fresh read-only Codex session
  each lap, no fallback, no continued session (Decisions → Reviewer); Codex's continuation and
  fallback are its own addendum's (exploration `## 4.`).
- Leaves it: `## Not in v1`, `## v1 is done when`, RULE-26, RULE-18's "After the demo project"
  clause; the deferral sentences of RULE-11, 12, 13, 36; the fallback sentences of
  `## Why this exists`, RULE-3 and RULE-32; RULE-22's legacy tree and its legacy and byte rules;
  token use in RULE-28 and RULE-32 and the addendum's transcripts; the addendum's host transfer.
- Moves, each checked:
  | Release 2 text | Lives in | How checked |
  |---|---|---|
  | RULE-22's indexed tree (`common/CHARTER.md` → `## Where records live`, the RULE-22 bullet "The layout shows the order of the work.", the code block after "New records resolve below fixed indexed roots:", 231-249) | `common/reference/session.md` → `## Setup`, added by brief 5 | three separate searches (no alternation, so no table-cell escape) over `common/reference`, `claude/reference`: `git grep -n "wave-1/"`, `git grep -nF "<brief>.md"`, `git grep -nE "^  spec\.md$"` (the legacy tree's own line; the indexed tree has no such line); each no hit. The project/deliverable split is already `session.md` → `## Setup`, the paragraph "The spec, intake, design, risks, phase records, reviews, gates and decisions belong to this deliverable." (29-36) |
  | RULE-13's list | `session.md` → "Asking the user", the bullet "One plain question per call (`<host>` → "Ask"), only: …" (118-121) | read |
  | RULE-19's caps, RULE-29's values | `common/defaults.json`, the `caps` key (5); `settings.md` → "The questions", the bullets "**Document caps** (RULE-19)" (44) and "**Risk check** (RULE-29)" (46); `stage-common.md` → "Risk check", "Run it after a spec's or a plan's draft passes the pre-review gate" (222) | `git grep` |
  | RULE-31's models; RULE-34's host details | `claude/CHARTER.md` (RULE-31, RULE-34); `host-claude.md` → "Models", "Design" | read |
  | RULE-30 | `claude/AGENTS.md` → "At each new Claude Code or Codex release" | read |
  | RULE-25 | `AGENTS.md` → "How changes are made", all but "Each release is tried on other projects", which brief 3 adds | `grep "tried on"` over the guides: no hit |
- Brief 5's builder reports each release-2 rule as: lean rule `<n>`, moved (path → heading), or
  dropped (the decision). Its inputs: the decisions above; intake Q1, Q2, Q4, Q10-Q12, Q15-Q18,
  Q26, Q27; `supporting/exploration/charter.md` `## 1.` to `## 4.` and `## 7.`.

### The owner's approval of the wording (intake Q15)
- This plan's stop approves what the charter states, its form and the table above; its words do
  not exist yet, and no session drafts them: brief 5's builder does.
- Wave 2 is brief 5 alone. It is gated and reviewed like any change and merges into
  `amc/d0001/phase-2` only; `main` gets it only at the phase merge, after the merge stop.
- The stop after wave 2 is the approval. `amc.json` holds `stops: [plan, wave, merge]` (at
  6412db28). It asks the owner to approve both files word for word, their full text in the question
  or on the progress page, never only a path (`session.md` → "Asking the user"), with brief 5's
  report and the Codex failure above, until Codex's commit. The answer goes in a decision record.
- A change the owner asks for is a RULE-16 change (`stage-common.md` → `## Changes to approved
  documents (RULE-16)`): a new brief rewords the files, built and reviewed as brief 5, and the stop
  is asked again. If `wave` has left `stops` by then, the session asks the same question as a
  RULE-16 question after wave 2. Nothing later starts before the owner approves.

### The Touches decision (owner, at this stop)
Owner: stop the Touches check now (`supporting/decisions/20261123T202646Z-plan-phase-2-touches-check.md`).
`check` keeps passing when a later phase renames a heading a Touches line names (`spec.md` → "Rule
ids"). `_check_touches` (`tools/backlog.py`, 412-441; called in `check`, 380) requires every Touches
item of a not-done entry to exist now (a done or built one: now or at its first commit's parent).
Not-done entries: 50; 46 have file items, 291 section items, by file: `amc_check.py` 70,
`stage-common.md` 43, `common/CHARTER.md` 23, `common/GLOSSARY.md` 21, `amc_context.py` 21,
`claude/scripts/amc_host.py` 14, `host-claude.md` 12, the rest 87 (`python3` over `backlog.load`).
Phase `procedures` splits `stage-common.md` and `host-claude.md` (B29); later ones remove or merge
code in `amc_check.py` and `amc_context.py`; this phase's renumbering breaks 10 Touches lines (26
ids). Phase `backlog-and-records` removes Touches and section tracking (Decisions → Backlog tool).
So brief 2 removes `_check_touches`, its call and `sections_of` (158-162), which only it calls, with
their tests. Touches stay as written, unchecked, until phase `backlog-and-records`; their ids keep
release 2's meaning, as this spec's do; no phase re-points them. `overlaps`, `drift`, `commits` and
`touched` still read them, perhaps stale.

### B17 (owner, at this stop)
Owner: B17 closes once this phase merges
(`supporting/decisions/20261123T202841Z-plan-phase-2-b17-one-charter-sitting.md`; `spec.md` →
"Entries the intake did not name"): the lean charter is its sitting, though it waited for the
wordings of B11 and B13-B15. No brief here changes its status: phase `backlog-and-records` makes the
entry changes. Brief 12 leaves B17's 14 prose ids, as done entries'; its 12 Touches ids stay.

### Spec-change proposal
`supporting/phase-2-spec-change.md` records both answers in the spec for later plans: Change 1
("Rule ids": the Touches check goes in this phase), Change 2 (B17 closes). Approving this plan
applies both; to refuse one, the owner says so in their own words.

### Leftover checks
| Brief | Names searched | What stays |
|---|---|---|
| 1 | `CharterCitations`, `cites no charter rule`, `cites unknown rules`, `_each_cited`, `key_existing_rules` | none (run at 5c9355d4: hits only in brief 1's files) |
| 2 | `_check_touches`, `sections_of`, `"Touches" has no item`, `touch file` | none (run at 5c9355d4 with this plan's `docs/GLOSSARY.md` → "Touches check" row, which names no function: hits only in brief 2's files) |
| 3 | `RULE-[0-9]+` (`-E`), `cites the charter rule`, `RULE id`, over the guides | none |
| 5 | `-iwE 'demos?'` (whole words; `-i demo` adds only "demonstrat…" words), `v1`, `legacy`, `never reused`, over the two charter files; `-iwE 'demos?'` over the live areas | none in the charter files; elsewhere the lines `spec.md` → "Demo logic removed" keeps or gives phase `procedures`, and the "demo project" row until brief 11, listed below as run at 5c9355d4 |
| 6, 7, 9, 10 | `RULE-[0-9]+` over the brief's files (`## Briefs`) | none |
| 8 | `RULE-[0-9]+` over the brief's files (`## Briefs`) | in `claude/tests/test_host_layer.py`: `ADDENDUM`, which stays brief 5's re-pin, with its lean ids, and `"**RULE-3 The reviewer** is Codex, run read-only"`, the old wording `ReviewLap.test_the_addendum_carries_the_approved_wording`'s `assertNotIn` keeps |
| 11 | `RULE-[0-9]+`, `demo project`, over both glossaries | none |
| 12 | `RULE-[0-9]+` over `docs/BACKLOG.md`, `docs/GLOSSARY.md`, `docs/PROPOSALS.md` | `docs/BACKLOG.md` only: Touches lines, entries done or closed, B17's prose (it closes) |

Brief 5's whole-word hits outside the charter files that stay, with Codex's lines until handoff 1:
- `claude/AGENTS.md` → `## Layout`, the row "`common/demo/rough-idea.md` | The demo project's
  rough idea" (37); `## How changes are made`, "`demo-restart/`" in the list of existing record
  folders (77); `## Verified tool facts`, "demo run 2 showed it hid the work and cut nothing" (125) and
  "Checked 2026-11-05 on demo run 4's transcripts" (209).
- `claude/reference/host-claude.md` → `## Project files`, "(the demo's `archive/**`)" (354).
- `common/reference/stages/intake.md` → `## The interview`, "(run 6's scope drifted from an earlier
  demo's that way)" (51).
- `docs/BACKLOG.md` → B8's `### What is known`, "the tests stay as each edition's demo-run test"
  (343); B31's `### Your words`, "deferred by the maintainer before the demo" (1085).
- `docs/GLOSSARY.md`: the "demo logic" and "demo tools" rows (18-19).
- `common/GLOSSARY.md` → the "demo project" row (21), until brief 11 (wave 3); gone at closeout.

Each brief that removes ends with its leftover check after its suites, `git grep -n` returning only
what stays: 1 to 5 over their row's scope, else `common`, `claude`, `codex`, `tools`, `AGENTS.md`,
`CLAUDE.md` and `docs/` less the records (the live areas); 6 to 12 over their own files, a worktree
lacking its siblings' edits (`build.md` → "Waves", step 1). A hit in its files is removed; any other
is a blocker in its report, never edited, unless its row keeps it or it is in a wave-3 sibling's
files. These checks cover the tree: at dbb69fd6, `git grep -lE 'RULE-[0-9]+'` less `codex/` and the
records lists 67 files, 62 in `## Briefs` under brief 3 or 6 to 12, which search `RULE-[0-9]+` over
their files; the rest are the charter files (brief 5, lean ids), `tools/test_backlog.py`,
`docs/KNOWN-ISSUES.md` (stay, table above) and `.codex/config.toml` (Codex's, as is `codex/`). The
rows' searches over the live areas after the last merge only confirm this: the closeout's writer reads
this plan (`merge.md` → "Closeout"), lists them among its commands, its checker's too, and names any
hit beyond what stays.

### Notes for the brief writers
- Brief 1: delete `class CharterCitations` in `common/tests/test_amc_check.py` (1410-1428) and in
  `claude/tests/test_host_layer.py` (273-301), whole. The spec removes them (Decisions → Rule ids).
- Brief 2: in `tools/backlog.py` delete the function `_check_touches` (412-441), its call in
  `check` (380) and the function `sections_of` (158-162); keep `'Touches'` in `SUBSECTIONS` and
  the parser (`Entry.touches`, `Entry.declared`) `overlaps`, `drift`, `commits`, `touched` use. In
  `tools/test_backlog.py` delete `Check.test_touch_sections_must_exist_unless_new` (141-148) and
  `Check.test_a_built_entry_may_name_a_section_its_commits_deleted` (150-157), and the three Touches
  cases of `Check.test_every_check_error_names_its_entry_and_problem` ("touch line …", "touch
  file …", `'"Touches" has no item'`; 178-180); add a test that an entry whose Touches names a
  missing section passes `check`, expected from the decision, not the code.
- Brief 3: in the three guides, ids and `(RULE-…)` heading lists go; where a line means a rule it
  says so in words. Remove "Every rule in the plugin cites the charter rule it serves" from the
  intro under each top heading, `# AGENTS.md — AMC (agents-of-mass-construction)` (`AGENTS.md`, 16)
  and `# AGENTS.md — AMC, the Claude edition` (`claude/AGENTS.md`, 11), and the bullet of
  `claude/AGENTS.md` → `## Conventions` "A file in `claude/skills/`, … cites at least one existing
  RULE id of `common/CHARTER.md`; tests enforce this." (98-100); its sentence "The addendum,
  `claude/CHARTER.md`, adds no rule." stays if true. Add RULE-25's "Each release is tried on other
  projects" to `AGENTS.md` → "How changes are made". The 7 ids inside `AGENTS.md`'s `<!-- AMC:START
  -->` to `<!-- AMC:END -->` block go too, markers kept; the `AMC:DELIVERABLE` block is not touched.
- Brief 5: as `### The lean charter`; its builder writes the rule-by-rule table into its report,
  which the gate's checker reads with the two charter files. Re-pin `ADDENDUM` and its test to the
  addendum's new reviewer entry, same meaning; keep `assertNotIn` of the old wording. Add the tree
  to `session.md` → `## Setup`, less the legacy tree; nothing else there changes.
- Briefs 6 to 10: ids go, inline mentions into words, comments, docstrings and help included; no
  test pins them but brief 8's (simulations 1, 3). 6: `common/reference`, `common/PROPOSALS.md`.
  7: `common/schemas`, `scripts`, `templates`, `tests`, with `amc_check.py` `cmd_decision`'s record
  summary ("the user's answer, word for word (RULE-1, RULE-18)", 436). 9: the other four agents, the
  skills, `claude/PROPOSALS.md`, `claude/templates`. 10: `claude/scripts`, its three tests. 8 holds
  each pinned string with its test in `test_host_layer.py`: `ReviewLap.section` (199-202) finds a
  heading with no list; `AgentReplies.test_the_checker_tags_each_note_under_the_one_policy` (183)
  and `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp` (256) pin the new
  "Tag each note …" bullet of `amc-checker.md` → `## Both` and `host-claude.md`'s `## Scratch`.
- Brief 11: both glossaries lose their ids and the intro sentence promising them; the "demo project"
  row goes; rows that contradict the approved charter are reworded to match it, no term renamed or
  removed otherwise: the deferral rows (candidate issue, checker note, finding, follow-up lap, known
  issue, known issues list, readiness policy, triage), reviewer and reviewer session, the legacy
  paths of closeout, decision record (C3), gate record, design artifact, progress's token use, and
  `## Deliverable context`. Only `ReviewLap.test_the_removed_route_is_named_nowhere`
  (`claude/tests/test_host_layer.py`, 212-222) reads a glossary (words it forbids).
- Brief 12: open entries' ids in prose and B30's title go into words; Touches stay as written; done
  or closed entries stay (phase `backlog-and-records` removes them). `docs/GLOSSARY.md` (summary,
  "Codex handoff" row), `docs/PROPOSALS.md` (summary) lose theirs; quotes unchanged; `check` passes.
- Every brief: `TMPDIR=~/Projects/amc-probes/<dir>` for the suites, removed after (`AGENTS.md` →
  `## Commands`); no test weakened, skipped or deleted beyond the ones named here.

### What release 2 reads (no brief changes them beyond the spec's stated edits)
- `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`,
  `docs/KNOWN-ISSUES.md`: no brief lists them.
- `docs/deliverables/d0001-release-3-cleanup/`: only brief 4 adds `phase-2/codex-handoff-1.md`;
  `supporting/phase-2-spec-change.md` is written with this plan, applied at its approval.
- The closeout gate runs `python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude issues --base main`.
- No brief lists a file under `codex/`, in `.codex/` or in Codex's record folders.

## Waves

### Wave 1
Briefs 1 to 4 run in parallel: no shared file (`## Briefs`). None changes what Codex's suite reads.

### Wave 2
Brief 5 runs alone, after brief 1 (its new charter fails both `CharterCitations` classes;
`test_host_layer.py`) and brief 2 (else `check` reports 4 Touches items); its stop is the approval.

### Codex handoff 1
`docs/deliverables/d0001-release-3-cleanup/phase-2/codex-handoff-1.md`, written by brief 4
(`type: log`), by the sequential-handoff rule (`spec.md` → `## Constraints`). Each item gives its
search, its hits now and the result allowed after; Codex's commit message gives each result.
- Codex's citations and its citation test: `git grep -cE 'RULE-[0-9]+' -- codex .codex` now 295 in
  50 files and `.codex/config.toml`'s first comment, "# Repository ownership boundary (RULE-37,
  vendor-split Q5)."; `References.test_shared_named_actions_and_host_rules_are_defined`
  (`codex/tests/test_host_layer.py`, 54-58), failing from brief 5's merge. After: none, except ids
  Codex's addendum keys by the lean charter.
- `codex/CHARTER.md` re-keyed to the approved charter, with its reviewer continuation and
  fallback; `codex/GLOSSARY.md` fixed to match.
- The demo profile: `codex/demo/permissions.toml`; `'demo/permissions.toml'` in the constant
  `HOST_FILES` (`codex/scripts/amc_package.py`, 10-12); `codex/README.md` → `# AMC for Codex`, the
  paragraphs "For demos, `demo/permissions.toml` is an opt-in project profile …" (33-37) and "Before
  loading the deny profile or running `init` under it, …" (38-42); `codex/reference/host-codex.md` →
  "Project files", the paragraph "For a demo with denied historical solutions, the owner may set
  `exclude_archives: true` …" (546-551); `exclude_archives` is Codex's to judge (`spec.md` → "Demo
  logic removed"). Search `git grep -n -i demo -- codex`; after, only:
  - `'demo/rough-idea.md'` in the constant `SHARED_FILES` (`amc_package.py`, 14);
  - the demo-run-5 notes: `host-codex.md` → "Subagent", "not a session UUID (demo run 5)" (132),
    and "Review lap", "alone do not prove connectivity (demo run 5)" (215); `test_evidence.py`'s
    module docstring, "Regression cases from interrupted demo run 5" (1);
  - the owner-acceptance lines: `README.md` → "Qualification and later work", "The maintainer
    accepted the run-6 demo" and "This refactor does not run or reset a live demo." (185-186), and
    "Native images and visual checks", "your demo acceptance are separate." (204); `visuals.md` →
    "Generate or edit", "Owner aesthetic/demo acceptance remains separate." (88), and "Browser and
    screenshot checks", "Owner reports of a completed browser demo" (110).
- Needs nothing from Codex: waves 1 and 3 (simulations 1, 3).

Codex starts once briefs 1 to 5 have merged to `amc/d0001/phase-2`, the owner has approved the
wording at wave 2's stop, no brief is building and `git status` is clean. Wave 3 starts once
Codex's change is committed there, `git status` is clean, and the Codex suite (`TMPDIR` under
`~/Projects/amc-probes/`) and `backlog.py check` pass there.

### Wave 3
Briefs 6 to 12 run in parallel, no shared file, tests included (`## Briefs`): 6 and 7 split
`common/`, 8 to 10 `claude/`, less charters, glossaries and `claude/AGENTS.md`; 11 both glossaries,
12 `docs/`; each of 6 to 10 alone passes every suite (simulation 3). All follow the approval (11 and
12 read the approved charter), 6 brief 5 (`session.md`), 7 brief 1 (`test_amc_check.py`), 8 briefs 1
and 5 (`test_host_layer.py`).

## Briefs

Briefs 1 to 12, in table order.

| Wave | Title | Files |
|---|---|---|
| 1 | Remove the rule-citation tests | `common/tests/test_amc_check.py`, `claude/tests/test_host_layer.py` |
| 1 | Stop the backlog check reading Touches | `tools/backlog.py`, `tools/test_backlog.py` |
| 1 | Remove rule citations from the guides | `AGENTS.md`, `CLAUDE.md`, `claude/AGENTS.md` |
| 1 | Write Codex handoff 1 | `docs/deliverables/d0001-release-3-cleanup/phase-2/codex-handoff-1.md` |
| 2 | Write the lean charter and its Claude addendum | `common/CHARTER.md`, `claude/CHARTER.md`, `common/reference/session.md`, `claude/tests/test_host_layer.py` |
| 3 | Remove rule citations from common's reference texts | `common/reference/readiness.md`, `common/reference/risk-questions.md`, `common/reference/session.md`, `common/reference/settings.md`, `common/reference/stage-common.md`, `common/reference/stages/briefs.md`, `common/reference/stages/build.md`, `common/reference/stages/intake.md`, `common/reference/stages/merge.md`, `common/reference/stages/plan.md`, `common/reference/stages/spec.md`, `common/PROPOSALS.md` |
| 3 | Remove rule citations from common's scripts, templates and tests | `common/schemas/review.schema.json`, `common/scripts/amc_check.py`, `common/scripts/amc_context.py`, `common/scripts/amc_review_policy.py`, `common/templates/brief.md`, `common/templates/closeout.md`, `common/templates/glossary.md`, `common/templates/intake.md`, `common/templates/known-issues.md`, `common/templates/plan.md`, `common/templates/proposals.md`, `common/templates/review-briefs.md`, `common/templates/review-change.md`, `common/templates/review-document.md`, `common/templates/risks.md`, `common/templates/spec.md`, `common/tests/fixture_host/scripts/amc_host.py`, `common/tests/test_amc_check.py` |
| 3 | Remove rule citations from the checker, the host file and their test | `claude/agents/amc-checker.md`, `claude/reference/host-claude.md`, `claude/tests/test_host_layer.py` |
| 3 | Remove rule citations from Claude's other agents, skills and templates | `claude/agents/amc-builder.md`, `claude/agents/amc-designer.md`, `claude/agents/amc-scout.md`, `claude/agents/amc-writer.md`, `claude/PROPOSALS.md`, `claude/skills/briefs/SKILL.md`, `claude/skills/build/SKILL.md`, `claude/skills/intake/SKILL.md`, `claude/skills/merge/SKILL.md`, `claude/skills/pbbm/SKILL.md`, `claude/skills/plan/SKILL.md`, `claude/skills/settings/SKILL.md`, `claude/skills/spec/SKILL.md`, `claude/templates/progress.html`, `claude/templates/project-agents.md`, `claude/templates/project-claude.md` |
| 3 | Remove rule citations from Claude's scripts and their tests | `claude/scripts/amc_host.py`, `claude/scripts/amc_statusline.py`, `claude/tests/test_usage.py`, `claude/tests/test_amc_statusline.py`, `claude/tests/test_takeover.py` |
| 3 | Fix the plugin glossaries to match the lean charter | `common/GLOSSARY.md`, `claude/GLOSSARY.md` |
| 3 | Remove rule ids from the backlog | `docs/BACKLOG.md`, `docs/GLOSSARY.md`, `docs/PROPOSALS.md` |
