---
type: plan
summary: Phase 6 (scripts) - one reader per record in the common checks with the page's known-issue `when` fix (B22), the Claude host without usage by deliverable and status without the token report (B26, intake Q11), the page down to the window meters, a smaller compact status and stage marker, compact without the usage hook (B10), the Claude host's lap reader on the shared lap pattern, no Git-read cache by the re-measure; one Codex handoff last; 5 briefs over 3 waves.
phase: 6
status: approved
ui: yes
---

# Phase 6 plan: scripts

## Approach
D = `docs/deliverables/d0001-release-3-cleanup`; CHK = `common/scripts/amc_check.py`, HOST = `claude/scripts/amc_host.py`,
LINE = `claude/scripts/amc_statusline.py`, PAGE = `claude/templates/progress.html`, TC = `common/tests/test_amc_check.py`,
TD = `common/tests/test_deliverables.py`, TU = `claude/tests/test_usage.py`, TH = `claude/tests/test_host_layer.py`.
Line numbers are at `33b02e1d`, this branch's base and HEAD (`git merge-base main HEAD`), found with `git grep -n`, `sed -n`
and `ast` function ranges; a brief rechecks them.

- **The phase line's items at HEAD** (spec → `## Phases`, `scripts`; intake → "Step 4 · One reader per record"):
  - S22, one `committed`: done before this phase, `committed` (CHK `:921-927`) is the only "committed and unchanged" check.
  - S25, one decision-record reader: done, `parse_index` is the one fenced-JSON reader (`git grep -n '```' -- common/scripts`:
    `amc_context.py:35, 46` only); `issue_provenance` (CHK `:503-504`) is the one reader of a decision record's answer.
  - S23-S24, S26, S27, S29-S31 (CHK): row 1; HOST `_lap_sessions`' own `lap-(\d+)\.md` (`:362`) moves onto row 1's
    `LAP_FILE` in row 4 (risks → `## Further findings`). S28 (`_epoch` in HOST `:77-91` and LINE `:30-44`) and S29's
    `_main_root_time` (HOST `:372-376`, `subprocess` direct): row 2.
  - S26's page bug: `_known_issues` splits at most five ways (CHK `:1135`), so `when` keeps " — decision: <path>": all
    64 lines of `docs/KNOWN-ISSUES.md` have six parts (counted with Python's `split(" — ")`), and PAGE `:577` shows
    "fix when: <when>". Row 1 splits once, six ways, for `issue_provenance` (CHK `:480-483`) and `_known_issues`.
  - B26 (S34, intake Q11 "The split by deliverable goes"): HOST `STAGE_MARK` (`:131-133`), `_session_deliverable`
    (`:160-186`), the deliverable tracking in `read_claude_messages` (`:235-256`), the `deliverable` keys in
    `usage_report` (`:387-412`), `format_usage` (`:424-442`), `usage_status` (`:599-600`), `cmd_budget`'s ledger record
    (`:570-573`): row 2; `cmd_stage`'s "deliverable <id>" (CHK `:1349-1351`), which only `STAGE_MARK` reads: row 4.
  - Token report on demand (spec → `## Decisions`, "Token report on demand"): `usage_status` (HOST `:592-602`) runs
    `usage_report` on every status; row 2 keeps only its `windows`; row 3 takes the token tables off the page.
  - B10 (spec → "Backlog entries in release 3"): its revision's S33 symlink check went in phase 5 (`Source._path`, CHK
    `:710-715`); S36's `_reviews` copy went before (CHK `:983-994` gives `laps` and `verdict` only); S7's `("scope",)`
    (CHK `:1209`), the compact trim, compact without the usage hook: row 4; S29: row 1. Row 4 builds B10's approved
    plan (`docs/supporting/status-and-bookkeeping/plan.md`, `docs/BACKLOG.md` → `## B10`; "The compact form" below).
- **The re-measure** (spec → `## Non-goals`, the Git-read cache). This repo at `33b02e1d`, branch `amc/d0001/phase-6`,
  three runs each, `PYTHONDONTWRITEBYTECODE=1`, `TMPDIR` under `docs/supporting/temp/`; wall time by `date +%s.%N`,
  Git calls as `trace: built-in: git` lines of `GIT_TRACE=<file>`:

  | `python3 common/scripts/amc_check.py …` | wall | Git calls | output |
  |---|---|---|---|
  | `--host claude status --root .` | 5.97-6.04 s | 488 | 99,248 B |
  | `--host claude status --root . --compact` | 5.95-5.99 s | 488 | 2,544 B |
  | `status --root .` (no host: no `usage_status`) | 0.57-0.58 s | 487 | 58,393 B |
  | `status --root . --compact` (no host) | 0.58 s | 487 | 2,543 B |

  So the token report is about 5.4 s of 6.0 s. `cProfile` of `project_status` (no host): 0.63 s, of it 0.51 s in 487
  `_git_run` calls (219 `cat-file -e`, 241 `show`, 10 `ls-tree`); `amc_context.contexts` ran 100 times, 99 from
  `Source.context`, mostly `review_root(src)` once per listed path in `_reviews` and `_subject_laps`. With `review_root`
  read once per `Source` (patched in-process, read-only): 311 Git calls, 0.52 → 0.33 s. Row 1's lap lister does that.
  Decided by it: no Git-read cache is built. The cache comes only if this re-measure shows the need (spec →
  `## Non-goals`; `## Decisions` → "Backlog entries in release 3"; intake → `## Q14`, the ticked option). After rows 1
  and 2 status takes about 0.4 s. The spec sets no threshold, so "no need" is this plan's judgement (see the stop).
- **The compact form** (spec → "Backlog entries in release 3": "B10's compact trim with its small tidy-ups"). Row 4
  builds B10's plan → `## The design` item 2: `deliverable` `{id, title}`, `deliverables` one `{id, title, complete}`
  each, the handoff path from the status passed in, every other key unchanged, the full status whole. Tidy-ups:
  `("scope",)` (S7) and the `if k in status` guards (`project_status` always sets the three keys, CHK `:1185, 1188`).
  Readers of the trimmed keys: the orchestrator, whose context is the compact status (stage-common.md → "Subagents"),
  and Codex's `status` skill (`codex/skills/status/SKILL.md` → "AMC status"); paths come from `<check> context`
  (session.md → "Setup"). Size with an active wave, read-only: a clone under `docs/supporting/temp/` with only
  `amc/d0001/phase-5` at `c450c40c` (phase 5's wave 3, one of two briefs merged) and `main` at `2d72a935`; HEAD's CHK
  `status --compact` (no host) over it, the trim applied to its JSON, `json.dumps(indent=1)`: 3,147 → 1,468 bytes, 53%
  smaller (`deliverable` 905, `deliverables` 971; `current_wave` 622, kept; `run` null, as markers are not cloned).
  Intake → `## Q14` said "about 40% smaller"; B10 (`## What was measured, 2026-11-19`) expected 2,366 → about 1,400 on
  project-a; this state carries one deliverable's nine paths twice. Not built, as B10 keeps every other key: a trim to the
  keys a text names (792 bytes; `docs/PROPOSALS.md`). Row 4 also builds B10's item 3, "Compact skips the usage hook"
  (compact never carried `usage`). Re-measured: compact 5.95-5.99 s with the Claude host, 0.58 s without; after row 2
  the hook reads only the windows, so item 3 then saves that read (not measured).
- **For the owner at the plan stop.** The spec puts no owner question here. Settled, not asked: the compact keys
  (above); a five-part known-issues line is not parsed (spec → "No compatibility with earlier releases": "old record
  shapes ... all go"; intake → `## Q27`; intake → "Step 4 · One reader per record", S26: "splits into six parts"; all 64
  lines have six, and `issue_provenance`, CHK `:480-482`, requires six), so it shows as today's fallback. Told: C30
  (HOST's unread `WINDOWS`) goes in row 2 by the owner's standing answer; by the same answer the Claude host's lap
  reader moves onto row 1's shared lap pattern in row 4 (risks → `## Further findings`); row 4 builds B10's item 3,
  compact `status` without the usage hook (B10's approved design). To confirm: now, no Git-read cache (the judgement
  above); instead, B10's cache (its plan → `## The design` item 1) as a brief after row 1; changes, one more brief and
  wave, and fewer Git calls than row 1's 311.
- **No brief changes** `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`,
  `docs/KNOWN-ISSUES.md`, `docs/BACKLOG.md` or D but `D/phase-6/codex-handoff-1.md` (row 5) and the stage records: release
  2 reads them (spec → `## Constraints`). B10, B22 and B26 leave the backlog in phase `backlog-and-records`.
- **Codex in step** (spec → `## Constraints`). No row removes or renames a name Codex calls; each keeps its signature
  (row 4 only adds `project_status`'s keyword `usage=True`), return shape and messages. Codex's matching change comes
  from one handoff, after every Claude brief (row 5):

  | Codex call now (`git grep -n` over `codex/`) | Row that changes it inside | Kept |
  |---|---|---|
  | `check.issue_provenance(root)`: `codex/tests/test_iteration.py:242-262` | 1 | name, problems |
  | `core.read_open_findings`, `core.APPENDIX`: `codex/scripts/amc_review_records.py:27, 28, 36` | 1 | names, results |
  | `core.review_location`, `check.review_admission`: `amc_review.py:197, 241, 371, 679`; `amc_review_records.py:49`; `amc_review_session.py:243, 584, 597`; `test_review_policy.py:242`; `test_review_sessions.py:176` | 1 | as now |
  | `check._reviews(src, prefix)`: `amc_sites.py:113` | 1 | `{subject: {laps, verdict}}` |
  | `check.start_deliverable`: `amc_run.py:751`; `test_deliverables.py:20`; `test_runtime.py:48` | 1 | refusal texts (CHK `:810-835`) |
  | `check._git_run`, `check._git`, `check._git_ok`: `test_iteration.py:43-44`; `test_shared_runtime.py:69, 71` | 1 | all three |
  | `check.project_status(root)`'s `stage`, `active_phase`, `reviews`, `phases`, `usage` (Codex's own hook): `amc_run.py:709, 817, 884, 922`, `test_runtime.py:334`; all 21 calls pass `root` alone | 1, 4 | unchanged; the default `usage=True` keeps `usage` |
  | `core.cmd_status(args)`: `amc_host.py:84` (Codex's `status`) | 4 | output; compact calls no `usage_status` (`amc_host.py:56`, a ledger read, `amc_usage.py:318-326`) |
  | `status --compact` in texts: `codex/skills/status/SKILL.md` → "AMC status"; `codex/reference/host-codex.md` → "Progress page"; `codex/templates/project-agents.md` → "Built with AMC"; `codex/README.md` → "Records and checks", "Repeated deliverables" | 4 | every key; `deliverable` `{id, title}`, `deliverables` rows `{id, title, complete}` |

  Codex calls no `cmd_stage` and reads no `STAGE_MARK` (`git grep -n -E "check> stage|STAGE_MARK" -- codex`: none;
  `codex/scripts/amc_run.py:295` writes its own label); it calls `cmd_status` only as above, and neither `_lap_sessions`
  nor a lap-file pattern (`git grep -n -E 'project_status\(|cmd_status|_lap_sessions|LAP_FILE|lap-\(\\d' -- codex`), so
  it has nothing to do for row 4's additions. Rows 1 and 4 run the Codex suite. Codex starts on handoff 1 only when
  waves 1 to 3 have merged to `amc/d0001/phase-6`, no Claude brief is building and `git status` is clean:
  merged = `grep -L '^status: merged' D/phase-6/wave-{1,2,3}/*.md` prints nothing; none building = `git worktree list`
  shows only the main checkout and `git branch --list 'amc/d0001/brief/*'` is empty (release 2's `stages/build.md` →
  `## Waves`, step 6). No Claude brief follows Codex's change; the phase merges once it is committed and every suite
  passes (spec → `## Constraints`; risks → `## 7. Shared resources`).
- **Tests that pin what a row changes** (`grep -rlE` over `common/tests claude/tests tools codex/tests` for each name,
  key and message; results by row): row 1, TC and TD (`_known_issues`, `issue_provenance`, `_owner_answer`,
  `read_open_findings`, `_subject_laps`, `_reviews`, `review_location`, run lock, `start_deliverable`, `decision`,
  `temp`); row 2, TU (`usage_status`, `usage_report`, `format_usage`, `_lap_sessions`, `budget`, stage markers); row 3,
  TH (the page, `host-claude.md` → "Usage"); row 4, TC and TD (`compact_status`, `--compact`, `stage`, the usage hook:
  TC `:726`, `HostHooks` `:1130-1180`) and TU (`_lap_sessions` through its lap files, `:179`, `:595-607`; no test names
  it, `git grep -n _lap_sessions -- common/tests claude/tests tools codex/tests`: none). Read and kept passing: TU
  `StatusUsage` (`:69-77`, `project_status(dir, "testing")`, as row 2 leaves it), `common/tests/test_common_layer.py:79`
  (the known-issues template, unchanged), `tools/test_backlog.py`'s own known-issues reader (phase
  `backlog-and-records`), LINE's `claude/tests/test_amc_statusline.py` (LINE unchanged), TH `:48` (host-claude.md keeps
  "## Usage") and both editions' `test_host_layer.py` heading resolvers (no row changes a `##` heading), and the Codex
  tests in the table.
- **Leftover check.** Each brief's last step, after its suites: its searches over its own files return only the lines
  below, plus its new test lines that name a removed thing to show it gone; a hit outside its files goes in
  `unsettled:`. Row 5 runs S1 to S5 over A as commands in its `test`, dropping by file the earlier rows' new test lines
  (phase 5's L1-1): S1's in TU (row 2), S2's in TH (row 3), S3's in TD and TC (row 1). A = `common claude tools
  AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`; all `git grep -n -E`; counts at `33b02e1d`.
  - S1 (row 2), `_session_deliverable|STAGE_MARK|deliverable d[0-9]`: 8 in 3; after, TD `:192` (the start's commit
    subject) and TU's new lines (row 2's test transcript line).
  - S2 (rows 2, 3), `\.tokens\b|"tokens"|renderClaude|renderCodex|claude-use|codex-use|[Tt]oken use|r\.deliverable|
    l\.deliverable`: 27 in 10; after, the stage-marker and charter lines on token use for `usage` on demand:
    `claude/reference/host-claude.md:46` (→ "Subagent"), HOST `:10`, `common/CHARTER.md:175, 185`,
    `common/GLOSSARY.md:42`, `common/reference/session.md:185`, `common/reference/stage-common.md:47`,
    `common/reference/stages/intake.md:5`; and TH's new lines (row 3's absence checks).
  - S3 (row 1), `split\(" — ", 4\)|amc-run\.lock|%Y%m%dT%H%M%SZ`: 8 in 2 (CHK `:435, 524, 793, 794, 1135, 1356`; TD `:66,
    186`); after, one CHK line each for the lock's name and the stamp, TD's two, and TD's and TC's new lines (row 1's).
  - S4 (row 4), `\("scope",\)|next_deliverable.\) if k in status|deliverable \{context\.id\}`: 3 in 1 (CHK `:1209,
    1210, 1350`); none after.
  - S5 (rows 1, 4), `lap-\(\\d\+\)`: 2 in 2 (CHK `:987`, HOST `:362`; `codex/` none); none after, and no new test
    line matches it. Row 1's last step shows CHK's gone, row 4's HOST's.
- **Checks.** Every brief runs the spec's `checks` with `TMPDIR` in `~/Projects/amc-probes/<its title's kebab-case
  name>/`, removed after (`AGENTS.md` → `## Commands`); its `test` states the folder is outside the worktree, is valid
  bash joined with `&&`, and removes the folder last keeping the exit status. Rows 1 and 4 also run
  `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` (spec → `## Checks`). No row adds a guard,
  recovery path or fallback.
- **Size.** One area per brief (risks → `## 6. Size and time`): the common checks (rows 1, 4; row 4 also puts HOST's
  lap reader on row 1's `LAP_FILE`, one line and one test, as risks → `## Further findings` says), the Claude host script
  (row 2), the Claude page and host text (row 3), the Codex handoff (row 5). Row 1, the largest, changes about 80 lines
  of CHK and adds about eight tests; row 2 removes about 60 lines of HOST and TU's `DeliverableAttribution` (`:518-611`).

## User interface

No `D/design/` folder. One screen, the progress page: rendered by PAGE from `status`'s JSON (CHK `project_status`;
`usage` from HOST `usage_status`, `known_issues` from CHK `_known_issues`), published as host-claude.md → "Progress page"
says. Row 3 changes it; rows 1 and 2 change the data it reads.
- **Layout**, top to bottom, otherwise unchanged: header, the "now" strip, awaiting you, the line, deliverables, briefs
  beside Codex reviews and risks, **usage windows**, proposals, known issues, footer.
- **Usage windows** (today "Token use", PAGE `:207-214`): heading "Usage windows"; only the three meters, as today
  (PAGE `:455-474`): Claude 5-hour, Claude weekly, Codex weekly, each with its label, the percent or "unknown", the bar
  (90% and up red, 75% and up orange) and "Resets in …" or "No reading yet". The tables "Claude, by stage and role" and
  "Codex, by review lap" go; with them the page shows no token use (`common/CHARTER.md` → RULE-28).
- **Known issues**, as today (PAGE `:569-582`): the date, the issue, then "where · not now: … · fix when: …", where "fix
  when" now ends at the fifth part, without " — decision: <path>". The decision path is not shown.
- **Interactions**: none added or removed; the meters still refresh every 30 s (`tick`, PAGE `:620-623`).

## Waves
### Wave 1
Rows 1, 2 and 3 in parallel; they share no file. Row 1 is the common checks and their tests, row 2 the Claude host and
TU, row 3 the page, TH and `claude/reference/host-claude.md`. Row 2's status block and row 3's page each stand alone: the
page draws the meters from `usage.windows`, which both forms of `usage_status` give. None removes a name Codex calls.
1. **Merge the duplicated readers in the common checks** (CHK; names Codex calls keep their signatures and messages):
   - S26: `_issue_parts(text)` returns `{date, issue, where, why, when, decision}` when `text.split(" — ")` has six
     non-empty parts, the first a date and the last `decision: <path>` (`decision` the path, backticks stripped), else
     `None`. `issue_provenance` uses it, its problem texts unchanged; `_known_issues` returns it, or today's fallback with
     `decision: ""`. `_known_issues` and `_proposals` read their files through one `_list_items(root, name)`: frontmatter
     stripped, `- ` items with their indented continuation lines, `[]` on any error (CHK `:1095-1140`).
   - S23-S24: `_lap_parts(text)` splits a lap at its last `## Open findings` section into that section's lines and the
     appendix after; `_open_findings_text` and `_owner_answer` (CHK `:575-590, 943-953`) use it. One `LAP_FILE`,
     `lap-([1-9][0-9]*)\.md`, for `review_location`, `_subject_laps` and `_reviews` (CHK `:882, 933, 987`); `_reviews`
     and `_subject_laps` list through one `_lap_paths(src, prefix)` that reads `review_root(src)` once. `_reviews` still
     counts laps by file name and reads only the last lap's `verdict`, with no frontmatter check; `_subject_laps` still
     refuses a lap whose `lap` or `verdict` differs (CHK `:936-938`). With `LAP_FILE`, `_reviews` stops counting
     `lap-0.md` and `lap-01.md`: today's `lap-(\d+)` counts them, and the other two already ignore them.
   - S27: one `_take_run_lock(root, what)`: `O_CREAT | O_EXCL` on `<common dir>/amc-run.lock` (one constant), writing
     `{"time", "what"[, "deliverable"]}`; `cmd_lock take` prints `held <text>` as now, `_run_lock` raises today's
     `ContextError` (CHK `:798`). S27's one atomic write is not built: of three, the start journal's is gone; `cmd_mark`
     (CHK `:1324-1331`) is common's only one (`git grep -n -E 'os\.replace|mkstemp' -- common claude tools`: CHK `:1324,
     1328`, LINE `:27`); LINE's `write_atomic` (`:23-27`) stays, as the status line imports nothing from AMC
     (exploration `host-and-context-scripts.md` → `## 2. The outside plan, for these files`, S27) and common cannot
     import from `claude/`.
   - S29: `start_deliverable`'s local `git` (CHK `:817-821`) goes: it calls `_git`, a `CheckError` raised as
     `ContextError` with its text (`git <args>: <stderr>`); the refusal texts stay. S30-S31: `LABEL` (`:420, 517`),
     `_stamp()` (`:435, 524`), `DATE` (`:482, 1108`, and `_issue_parts`), `KNOWN_ISSUES` for `_known_issues`' path
     (`:1120`), `_prefix()` for `COMMAND_PREFIX` (`:1067, 1188`).
   - Tests, expected values written out: (a) TC `:771-783`'s first line gains ` — decision:
     docs/supporting/decisions/x.md` and gives `when == "an OAuth key is available"`, `decision ==
     "docs/supporting/decisions/x.md"`; its second line stays the fallback case, with `decision: ""`; (b) with
     `amc_context.index` wrapped to count calls, over a committed ledger of three laps, `_reviews` and `_subject_laps`
     each call it once (today 3 and 4: replayed at `33b02e1d` in a scratch repository); (c) a new TD test beside
     `:64-71`: with `amc._git_run` wrapped to keep the JSON of `.git/amc-run.lock` the first time it exists, a start on
     the fixture (no deliverable yet) leaves keys `{"time", "what"}`, `what == "deliverable start"`, and no lock after;
     it fails at `33b02e1d` (`{"what", "pid"}`). TC `LockCommand` (`:1238-1250`) and TD `:64-71` pass unchanged; (d)
     `amc.LABEL.pattern == r"[A-Za-z0-9][A-Za-z0-9._-]*"` (no such name at `33b02e1d`), and, a guard only, `temp --label
     ../x` (TC `:604-605`) and `decision --body-file <a valid body> --label ../x` each exit 1 and write no record.
2. **Take usage by deliverable and the token report out of the Claude host's status**:
   - HOST: B26's parts above go; `_lap_sessions` still reads every deliverable's ledger and gives `(subject, lap)`;
     `usage_report` groups by stage, role and model, laps sorted by subject and lap; `format_usage` has no id column;
     `cmd_budget` records no `deliverable` and calls no `deliverable_context` (old ledger lines keep theirs; `_read_log`
     ignores them). `usage_status(root, paths=None)` returns `{"windows": …}` only and reads no transcript; `usage` keeps
     its report. HOST's `_epoch` goes: it loads LINE's `_epoch` by path with `importlib.util` (LINE stays standalone and
     unchanged). `_main_root_time` calls `core._git_run`. Docstring `:18`: "the three usage windows for `status`".
     `WINDOWS` (`:47`) goes (C30): `git grep -n -E '\bWINDOWS\b' -- common claude codex tools` gives only it and PAGE
     `:226, 473`, the page's own JavaScript constant; the same search over `common/tests claude/tests codex/tests tools`
     finds no test.
   - Tests: TU `StatusUsage` (`:69-77`) expects `usage == {"windows": {"claude_five_hour": None, "claude_weekly": None,
     "codex_weekly": None}}`; `DeliverableAttribution` goes. New, expected values written out: (a) with
     `amc.read_claude_messages`, `amc.read_codex_sessions` and `amc.usage_report` patched to raise `AssertionError`,
     `core.project_status(dir)` gives those windows; (b) a stage call whose result prints `stage build deliverable d0002
     phase 1` gives rows whose keys are exactly `calls`, `stage`, `role`, `model`, the four token kinds and `total`, stage
     `build phase 1`, and `usage`'s header starts `f"{'stage':<16}{'role':<10}{'model':<24}"`; (c) TU `:588-610`'s fixture,
     rebuilt under `UsageCommand`: its two ledgers give laps `[("spec", 1, "T1"), ("spec", 1, "T2")]` with no
     `deliverable` key, and budget's last log line has none; (d) `amc._epoch(1794000000) == 1794000000.0`, `amc._epoch("2026-11-02T15:00:00+00:00") == 1793631600.0`,
     `amc._epoch(True)` and `amc._epoch("soon")` are `None`, and `"def _epoch"` is not in HOST.
3. **Show only the window meters on the progress page** (User interface):
   - PAGE: the section reads "Usage windows" with `#meters` only; `#claude-use`, `#codex-use`, `renderClaude`,
     `renderCodex` and each constant, helper and CSS rule only they use (check each with `grep -n`: `ROLES`, `stageKey`,
     `byKey`, `roleKey`, `numCell`, `compact`, `.sum`) go; `renderUsage` and the first render (`:552, 625`) draw the
     meters only; the layout comment (`:11-13`) says "then the usage windows".
   - `claude/reference/host-claude.md` → "Usage" (`:136-137`), heading kept: "`<check> budget` reads the status-line
     snapshot, its own ledger and Codex's session files under `~/.codex/sessions/`. `<check> usage [--from T] [--to T]`,
     the token report, runs only when the user asks; it also reads the session transcripts under `~/.claude/projects/`."
     (HOST `cmd_budget` `:532-589` reads only `read_windows` and `_read_log`.)
   - TH `:121-131`: `"r.deliverable"` and `"l.deliverable"` leave the needed list; it asserts `"u.tokens"`,
     `"renderClaude"`, `"renderCodex"`, `"Token use"` are not in the page, and `'id="meters"'`, `"Claude 5-hour"`,
     `"Claude weekly"`, `"Codex weekly"` and `"Usage windows"` are.

### Wave 2
Row 4 alone, after wave 1: it shares CHK, TC and TD with row 1 and HOST and TU with row 2, and uses row 1's `LAP_FILE`.
4. **Trim the compact status and the stage marker, and share the lap-file pattern**:
   - CHK `compact_status` (Approach → "The compact form"): `deliverable` is `{id, title}` or `None`, `deliverables`
     one `{id, title, complete}` per entry, and `handoff`, when the file exists, comes from
     `status["deliverable"]["paths"]["handoff"]` (no second `deliverable_context`). `("scope",)` and the `if k in status`
     guards go; every other key stays. The `--compact` help (`:1439`): "the current stage, wave, deliverable ids and
     titles, and handoff path only". `cmd_stage` prints `stage <name>[ phase <N>]` and names no deliverable.
   - CHK, B10's item 3: `project_status(root, activity="", usage=True)`; with `usage` false the `usage_status` hook
     (`:1193-1197`) is not called and `usage` is `None`, as with no hook; `cmd_status` (`:1220-1224`) passes
     `usage=not args.compact`.
   - HOST `_lap_sessions` (risks → `## Further findings`): a lap file counts when `re.fullmatch(core.LAP_FILE,
     path.name)` matches (`# noqa: F821`; `re.fullmatch` takes row 1's pattern as a string or compiled), the lap from
     its group, in place of its own `lap-(\d+)\.md`; cite the function, as row 2 moves its lines.
   - Tests: TC `:711-723`: before an index, `s["deliverable"] is None` and `s["deliverables"] == []`; after
     `write_index` and the handoff, `s["deliverable"] == {"id": "d0001", "title": "Fixture"}`, `s["deliverables"] ==
     [{"id": "d0001", "title": "Fixture", "complete": False}]` and `s["handoff"] == f"{D1}/supporting/handoff.md"`. TD
     `:136-147` gains (B10's T3): its compact form's `deliverable == {"id": "d0002", "title": "Second"}` and `deliverables
     == [{"id": "d0001", "title": "First", "complete": True}, {"id": "d0002", "title": "Second", "complete": False}]`,
     while `current["deliverable"]["paths"]["handoff"] == b.paths["handoff"]` (the full form whole). TC `StageCommand`
     (`:1182-1194`) gains: after `write_index(self)`, `run("stage", "build", "--phase", "2", "--root", self.dir) == (0,
     "stage build phase 2\n")`. TC `HostHooks` (`:1130-1180`, B10's T4): its host script gains `USAGE = []` and `def
     usage_status(root): USAGE.append(str(root)); return {"windows": {}}`; `status --root <dir> --compact` leaves
     `amc.HOST_MODULE.USAGE == []`, then `status --root <dir>` prints `usage == {"windows": {}}` with
     `len(amc.HOST_MODULE.USAGE) == 1`. TU, beside row 2's rebuilt `:588-610` test under `UsageCommand`, its fixture:
     the d0002 ledger gains `spec/lap-0.md` and `spec/lap-01.md`, `codex_session` `T5` and `T6`; then
     `amc._lap_sessions(self.root) == {"T1": ("spec", 1), "T2": ("spec", 1)}`. TD `:147`, TC `:726` (no hook: `usage`
     `None`) and TC `:1171-1172` (`next`) pass unchanged.

### Wave 3
Row 5 alone, after waves 1 and 2: the handoff describes common as they leave it; then Codex ("Codex in step").
5. **Write Codex handoff 1 and sweep the phase** (`D/phase-6/codex-handoff-1.md`, `type: log`, phase 5's shape), counts
   re-measured at its base:
   - the start condition with its commands; Codex runs them before it writes and, if one fails, does not start and says
     so; it writes only in `codex/` and its own `docs/supporting/<work>/` folders;
   - one checkable end: the Codex suite (Approach → "Checks") passes at Codex's commit on `amc/d0001/phase-6`, `git status
     --porcelain` is empty, `git diff --stat <HEAD before Codex writes>..HEAD -- common claude tools` is empty; Codex
     lists by name, in `unsettled:`, each Codex test it changed and each that fails against `common` as rows 1 and 4
     leave it. A failure that needs a change in `common/`, `claude/` or `tools/` is a blocker for the owner, who chooses
     a fix brief (RULE-16) or Codex's adaptation from a handoff (spec → `## Constraints`); the plan has no wave for a
     fix brief after Codex (risks → `## 7. Shared resources`);
   - by name and behaviour, what rows 1 and 4 changed: the table's names kept; `known_issues` items gain `decision` and
     `when` ends at the fifth part; the start's lock record is `{"time", "what"[, "deliverable"]}`; the compact form's
     `deliverable` `{id, title}` and `deliverables` rows `{id, title, complete}`, its other keys kept; compact `status`
     calls no `usage_status` hook, and `project_status` gains `usage=True`; `stage` names no deliverable;
   - Codex's matching parts, for its own plan to judge (spec → "Token report on demand", "Codex in step"): its status
     usage block (`codex/scripts/amc_host.py:56-58` → `amc_usage.summary`, `amc_usage.py:322-331`, token totals on each
     status; pin `codex/tests/test_runtime.py:329-335`); its split by deliverable (`amc_usage.py:70, 75, 241`); its own
     repeated readers and run-lock writes (`amc_manage.py:142-145`, `amc_run.py:467, 510`); its compact readers (table);
   - a count or line that differs, and a part Codex cannot finish, go in `unsettled` when it hands back.
   - Its `test` also runs S1 to S5 over A (Approach → "Leftover check"), drops the earlier rows' new test lines by file
     as that bullet lists, and fails on any other line the plan does not keep.

## Briefs
| Wave | Title | Files |
|---|---|---|
| 1 | Merge the duplicated readers in the common checks | common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py |
| 1 | Take usage by deliverable and the token report out of the Claude host's status | claude/scripts/amc_host.py, claude/tests/test_usage.py |
| 1 | Show only the window meters on the progress page | claude/templates/progress.html, claude/reference/host-claude.md, claude/tests/test_host_layer.py |
| 2 | Trim the compact status and the stage marker, and share the lap-file pattern | common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py, claude/scripts/amc_host.py, claude/tests/test_usage.py |
| 3 | Write Codex handoff 1 and sweep the phase | docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md |
| 4 | Give a status test a Codex weekly reading | claude/tests/test_usage.py |
