---
type: plan
summary: Phase 8 (backlog-and-records) - tools/backlog.py down to check and list; finished entries (B28 too), Touches, Approved at and Commits out of docs/BACKLOG.md; the four practice entries, G7's and the station name's; B44, B48, B53 rewritten; 3 record-code files out (Codex's 222 by Codex); 40 known-issues lines out (28 stale, 1 fixed, 11 by the owner's answers), Codex's 20 fixed by Codex, the owner's 4 kept; render_lap's no-metadata path out after Codex (C37); 10 briefs over 5 waves, one Codex handoff.
phase: 8
status: approved
ui: no
---

# Phase 8 plan: backlog-and-records

## Approach
D = `docs/deliverables/d0001-release-3-cleanup`; BL `docs/BACKLOG.md`; KI `docs/KNOWN-ISSUES.md`; BT `tools/backlog.py`; TB
`tools/test_backlog.py`; AC `common/scripts/amc_check.py`; TA `common/tests/test_amc_check.py`; R2 `~/Projects/amc-release`
(release 2, read-only). Lines are at `ba08956c` (the branch's base; its commits up to this plan's approval change only this plan, the stage's records and `docs/supporting/amc-notes.md`, none cited by line), by `grep -n`, `git grep -n`, `wc -l`, and
locate code or text a row edits (a brief rechecks them at its base); other documents are cited by heading, an entry's
facts by heading or function. Today: BL 2043 lines, 64 entries, `check` 0 errors; tools suite 32 tests OK.

- **The phase line's items** (spec → `## Phases`, `backlog-and-records`, and the Decisions it draws on): BT, rows 1, 3;
  finished entries and tracking fields, row 4; new and re-checked entries, row 5; record code, row 2 and Codex; known
  issues, row 7; C37 (`D/supporting/issue-candidates.md` → `## C37`; decision `D/supporting/decisions/
  20261129T143935Z-plan-phase-7-lap-metadata-removal-goes-to-last-phase.md`), rows 6, 8. Memory: no row.
- **Finished entries** (row 4 removes them whole; git history keeps them, intake Q25). Done or closed today (`backlog.py
  list --all`): B1-B8, B18, B37, B38. Built in release 3, by the phase that built each (spec → `## Phases`; `main`'s
  merges `6412db28` to `ba08956c`): B20, B21, B23 (`unused-code`), B24, B25 (`deliverables`), B10, B22, B26 (`scripts`;
  B10's Git-read cache not built: the owner approved phase 6's plan with "no cache", 0.57 s measured, `git show -s
  20809efd`), B27, B29, B32 (`procedures`; B27's T10, T27-T29 moot and the rest built, `D/phase-7/plan.md` → "The phase
  line's items"). Closed by the spec: B9, B17 (phase `charter` merged, `1ed9fae8`), B34 (intake Q8, Q28); by the owner,
  B28 (O1). 26 entries, 875 lines (heading to next heading); B8's "demo-run test" goes with it (Decisions → "Demo logic
  removed"). C15 (B3's, B4's Touches name the gone `amc_readiness.py`): settled by row 4, which removes both.
- **The tool** (Decisions → "Backlog tool"). BT keeps `check` (ids, the six fields, sources, Plan at `planned` to
  `done`, three subsections, quotes word for word, a Known gap's KI line) and `list [--all]`. Out: `show`, `overlaps`,
  `commits`, `drift`, `touched`, git helpers and section keys (`:40-187`), `Entry.touches`/`declared`/`is_open`, the
  Approved at and Commits checks (`:357-367`), both from `FIELDS`, `'Touches'` from `SUBSECTIONS`. Statuses and
  priorities stay (the spec names only tracking). A line not in `FIELDS` is ignored (`:219-221`) and an extra `###`
  section unchecked, so `check` passes on today's BL before row 4.
- **New entries** (row 5; BT's `holds_entries` and `_collapse`: `D/supporting/intake.md` holds no entry, B63 and B64
  cite it today). Ids B65 on, in this order; Status open, Priority Later (as B63, B64: the plan's choice, told at the
  stop), Plan none, Date 2026-11-22; Your words `2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/
  intake.md · option you chose` with the quote:
  | Id | Title | Source (intake.md) | Quote, word for word | Area |
  |---|---|---|---|---|
  | B65 | A choice says what happens now, what is suggested and what is recommended | Q22 | `Now, suggested, recommended` | common |
  | B66 | Things are said to the user in words, never ids | Q22 | `Words, not ids` | common |
  | B67 | Only the user's words are theirs | Q22 | `Only the user's words are theirs` | common |
  | B68 | Close against the ask | Q22 (label `typed answer`) | `Close against the ask was a good idea but executed poorly it will need to be revisited and improved on` (also `D/spec.md` → "Practices to the backlog") | common |
  | B69 | Every `## User decision` links a decision record | Q20; "G7 · Every user decision has a decision record" | `Sentences now, scripts later (Recommended)` | common |
  Then B70 · Progress page: a station name sits a few pixels off (O7): Area claude, Later, open, Plan none, Date
  2026-11-30 (the owner's first word on it; KI 112 was a policy deferral); Source `D/supporting/decisions/20261130T103705Z-
  plan-phase-8-station-name-later-backlog-entry.md (plan stop Q7)`, D written out; Your words `2026-11-30 · <that path> ·
  option you chose`, quote `A Later backlog entry (Recommended)`: the option's label as B63, B64 give it, not typed words.
  What is known (`D/supporting/exploration/practices-and-guides.md` → `## 5`, re-checked): B65, `stage-common.md` →
  "Asking the user" 3 asks the recommended option first, nothing more; `CLAUDE.md`'s AskUserQuestion item says it for
  findings. B66, no text says it; `claude/templates/project-agents.md` → "Built with AMC" asks for "a few words on each
  blocking finding" (row 9). B67, `common/reference/session.md` → "Asking the user" records answers word for word; none
  covers summaries or hand-ins. B68, `common/templates/closeout.md`, `stages/merge.md` → "Approval" compare nothing with
  the intake's rough idea; the owner's note. B69, the gaps text word for word (`intake.md` → "G7 · …"); AC reads
  `## User decision` only in a lap file (`_owner_answer`). B70, KI 112's facts: `.st` (`claude/templates/progress.html:96`);
  no suite renders the page, `claude/tests/test_host_layer.py:128, 142, 258` read its text. Still missing: B65-B67 the
  sentence and where; B68 the redesign; B69 nothing; B70 the cause, untested by KI 112's own words.
- **B44, B48, B53, re-checked after `minors-fixed`** (`docs/supporting/backlog/amc-notes-triage.md` → E6, E10, E15). Each
  "Now:" line cites what that phase removed; each "still missing" holds today:
  - B44: `readiness.md:80` and `amc_readiness.py:172` are gone (moot). Live: `stage-common.md` → "Known issues" says
    a record "names" its issue and place; `common/templates/known-issues.md` gives the line's shape and says nothing about the record; AC's `issue_provenance` (`mentions`)
    wants each word for word; no text covers rewording a line or an issue the user raises unprompted.
  - B48: "minor notes are deferred and not handed to builders" is reversed: they go to the next subagent that revises
    the work (`stage-common.md` → "Pre-review gate"), a builder who never edits the brief. Live: a change's checker reads
    the brief (`claude/agents/amc-checker.md` → "full"); a recheck diffs from the previous round's commit (same section).
  - B53: "lines are recorded at each gate" is moot: only a user's decision adds one (`stage-common.md` → "Known
    issues"). Live: the brief that fixes a line lists KI (same section), so two fixes cannot share a wave.
- **B28** (`docs/supporting/codex-work-review/findings.md` → "Order of the work" 8, D5). Step 8 at HEAD: piece 1 F4
  (a repo with no commits: `lock take`, `settings` exit 0, probed), F5 (C35), F6 (`REVIEW_ROOT`, `SPLIT_ROOT` gone; T20);
  piece 2 F8 (old template lines, Q27), F11, piece 3 F13 (readiness, reviewer route, `audit.py` gone); piece 4 F6-F8
  (`git grep` of "Draft 9", "deliverable identity", "attempt index", "pending intent", "host sidecar", "execution
  grant" over `common claude`: none); R3 L2-1, L2-3, piece 5 F8: row 7. D5's three: RI/Codex L1-1 stale (row 7),
  RC-integration/claude L1-1 not in KI (`grep -n 'RC integration' docs/KNOWN-ISSUES.md`: Codex only), R7 L1-1 in O5.
- **Known issues** (Decisions → "Known issues"; 64 lines, `grep -c '^- 20'`). Row 7 removes 40: 28 stale or resolved,
  1 fixed, by the owner's answers the 10 on what a kept record says (O5) and KI 112 (O7); of Codex's 20, each its
  handback reports fixed or gone (O4); the owner's 4 stay (O6); 28 + 1 + 10 + 1 + 20 + 4 = 64. Each line was read against
  its own text (the record its `decision:` links): one on what a kept record says went to the owner (O5, Decisions →
  "Records"); one on the product is stale when today's files show its own trigger gone. Stale, by KI line, with evidence:
  | KI lines | Issue ids | Evidence at HEAD |
  |---|---|---|
  | 12, 14, 15, 19, 21-23 | L1-3, L1-5, L1-6, A1, Impl L1-3 to L1-5 | readiness and split reviews removed: `common/scripts/amc_readiness.py` gone; `git grep -c -i 'triage' -- common/scripts claude/scripts` none, nor `settlement` or `partition` there or in `common/reference` (Impl L1-5's split receipts); A1: no "polic" in `common/reference`, `claude/agents`, `common/templates` (no policy passed to any worker); L1-3: charter RULE-13 "Known issues are the user's decisions", the policy the old wording stated, and "release blocker" in no `common`/`claude` file; L1-5 (a lap-3 prompt pasting only blocking findings): `review-document.md`, `review-briefs.md`, `review-change.md` paste the previous `## Open findings` "verbatim", the list `open_after_lap` numbers; L1-6: `AGENTS.md` → "Backlog" names KI |
  | 18, 24, 20 | L1-9, Impl L1-7, A3 | `review.schema.json:32` (T6); `codex/agents/amc-checker.md` → "full" has the weakened-test line; `claude/templates/project-agents.md` → "Built with AMC" "the user decided to leave open", older projects go (Q27) |
  | 28, 30, 32, 34, 36, 38, 40 | R3 L1-3 ×2, L1-5 ×2, L2-1, L2-2, L2-3 | `amc_readiness.py` gone, no `receipt` or `acceptance` in `common/scripts claude/scripts`; L1-5: common's only deliverable command is `deliverable-start` (AC `:1447`), no start or withdrawal record is read (`git grep -i fenced -- common/scripts claude/scripts`: none); L2-1: no `legacy` in `common/scripts claude/scripts`; the no-commit probe above; the glossaries name no `docs/spec.md`, `docs/phase` or "legacy" (C20: stale, row 7 removes it) |
  | 52, 70 | R4 L1-4 ×2 | no host transition or boundary: `codex/scripts/amc_host.py` (92 lines) registers `dirty`, `review`, `verify-lap`, `status` only, `amc_manage.py` `init`, `guided`, `authorize`, `grant-check`; `git grep -i -e withdraw -e deliverable-resolve -- common/scripts codex/scripts`: none |
  | 74-84 | RI/Claude L1-1 to L1-4, RI/Codex L1-1, L1-2 | no host transition (row above); L1-1: a start is one commit (AC `start_deliverable`), no `start_blockers` or `deliverable-recover` in `common/scripts codex/scripts`, `journal` only the archive index's (`amc_git.py`, `host-codex.md`); L1-2, Codex L1-1: a validated result blocks a second Codex dispatch (`amc_review.py:682-694`) and records into the deliverable its `--out` names (`amc_review_records.py:39-54`, AC `review_admission`), after a later start too; L1-3: `AMC:DELIVERABLE` in no `common claude codex` file; L1-4, Codex L1-2: no takeover to test, `claude/tests/test_takeover.py` gone |
  | 106, 108, 118 | Readiness records L1-6, L4-1, Codex adaptation L1-5 | readiness gone; AC `cmd_review`, `review_location` refuse an `--out` outside the ledger (B23); L1-5: `codex/scripts/amc_policy_adoption.py` gone, no policy adoption check in either edition (`git grep -i adopt` over `common/reference claude/reference codex/reference codex/scripts`: archive baselines and visual assets only) |
  Fixed, KI 25 (Impl L1-8, `implementation-triage.md`: "blocker" read as a blocking finding, each one a question). "The
  user is asked once about the blockers left" (`common/CHARTER.md` RULE-12, glossary "lap") keeps the glossary's sense, a
  problem the orchestrator cannot resolve and asks the user about: at the lap limit, the blocking findings left are that.
  "Each blocker it found" after any lap (the project template, copied in `AGENTS.md`) is not: rows 9, 3 write "each
  blocking finding". Other uses (`git grep -n -i -w 'blockers\?'` over A, `codex/` too) ask the user: no handoff item.
- **Release 2's checks on a removed or changed line** (R2's `common/scripts/amc_check.py`): `issues --base main`
  (`:448-509`) skips each line also in `main`'s KI (`line in prior`): a removed line is never read; a reworded one is new
  content, needing six parts and a `decision:` to a committed record in a decisions folder that names its issue and place
  and holds `**Answer:**`; `summary:` and the title are exempt, other new lines fail. So row 7 only removes lines and
  rewrites the summary; a kept line stays byte for byte. `status` (`_known_issues`, `:1342-1365`) parses what remains
  without failing; R2's scripts read no BL (`grep -n -i backlog` over `common/scripts claude/scripts`: none). `caps`
  (`:333-343`) reads `<deliverable-root>` only (R2's `stage-common.md` → "Pre-review gate"). `diff` (`:353-364`) matches
  `files` by `fnmatchcase` (`_allowed`, `:367-370`), whose `*` crosses `/`: row 2's glob covers its 3 deletions.
- **Record code** (Decisions → "Records"; O3). `git ls-files 'docs/supporting/*.py'`: 225 files, 55,797 lines
  (`| xargs -0 cat | wc -l`); no other code type (by extension), none under `docs/deliverables/`; no live file names one
  (`git grep -nE 'supporting/[^ )`]*\.py'` over `common claude tools codex`, the guides, BL, KI: none). Per folder, by
  `git ls-files 'docs/supporting/<folder>/*.py'` and the same line count: Codex's five hold 222 (55,693 lines), the
  spec's three `codex-usage-feedback/` 115 (34,130), `codex-plugin/` 24 (1,776), `vendor-split-codex/` 4 (264), and by
  O3 `claude-reviewer-continuity/` 77 (19,421), `review-readiness/` 2 (102); `codex-d0001-phase-*/` none. Row 2's:
  `v1.2-build/run1-usage/` 3 (104 lines: `claude_usage.py`, `codex_usage.py`, `orch_tools.py`). No other folder holds
  any. No Claude brief lists a file in Codex's five (spec → `## Constraints`; Decisions → "Records" put the two to O3).
- **render_lap** (C37; `git grep -n render_lap -- common claude codex tools`): AC `:662` `meta=None`, `:663` docstring,
  `:664` `"codex"` default, `:668-670` `if meta:`; callers AC `:723`, `codex/tests/test_runtime.py:115` and
  `test_review_sessions.py:472` pass it; TA `:815` and `test_review_sessions.py:491, 513, 570` do not (`:513` is
  `quota_after_historical_lap`, called with `False` at `:556, 562`). Codex's legacy-lap reading
  (`codex/scripts/amc_review.py:321`) is Codex's to judge (Q27).
- **The owner's answers at the plan stop, 2026-11-30** (spec → `## Constraints`), word for word in `D/supporting/gates/
  phase-8/plan.md` → `## User decision`; each record below is in `D/supporting/decisions/`:
  - O1, close B28 (the old review's tidy list, your acceptance D5; each item done or moot, above)? "Close it
    (Recommended)", `20261130T102224Z-plan-phase-8-tidy-list-entry-closed.md`: row 4 removes B28.
  - O2, B44, B48, B53, whose "Now:" lines name removed rules and files while each "still missing" holds? "Rewrite, keep
    all three (Recommended)", `20261130T102339Z-plan-phase-8-three-entries-rewritten-kept-open.md`: row 5 rewrites the
    three "Now:" lines with the facts above; all three stay open.
  - O3, who deletes the 82 record-code files in the three folders no input gives a vendor? "Split by who wrote them
    (Recommended)", `20261130T102616Z-plan-phase-8-record-code-split-by-who-wrote-it.md` (every commit to `v1.2-build/`
    carries Claude's co-author line, none to the other two does): row 2 removes the 3 in `v1.2-build/`; Codex removes
    the 79 in `claude-reviewer-continuity/` and `review-readiness/`, its record folders for this phase (row 6).
  - O4, Codex's 20 live minor findings, policy-deferred with no owner decision (KI 8, 42-46, 48, 50, 54-64, 66, 68, 72,
    86-94: usage report RC3-LOCAL-2; Sites export R6 L1-3 to L1-5 ×2, L2-1 to L2-3; controller R4 L1-1 ×2, L1-3 ×2,
    L2-1; review continuation RC integration L1-4 ×2, L2-1 to L2-3; 6 "carried at lap 2" copies), their code still there
    (`amc_usage.py:190, 306`, `amc_sites.py`, `amc_run.py:328`, `amc_review_session.py`; R4 L1-3: a Stop at the routing
    question keeps state `running`, `amc_run.py:197, 768-770`, so the next run asks the recovery question, `:368-372`,
    its withdrawal half gone; R4 L2-1: a controller run before a first intake has no pin; left active, the next start
    refuses it, `:671-682`, its old chain and `deliverable-resolve` gone)? "Codex fixes them in step (Recommended)",
    `20261130T102928Z-plan-phase-8-codex-minor-findings-fixed-in-step.md`: row 6 lists the 20; row 7 removes each line
    Codex's handback reports fixed or gone, with its carried copy; one reported unfixed stays and goes to the merge
    question. No backlog entry. Their `decision:` records (`grep -o 'decision: .*$'` per KI line), in `docs/supporting/
    codex-usage-feedback/`: KI 8 `reviewer-continuity/rc3/offline-triage.md`; in `reviews/`, each `triage.md`: 42-46
    `r6-lap-1/`, 48, 50 `r4-lap-1/`, 54-64 `r6-lap-2/`, 66, 68, 72 `r4-lap-2/`, 86, 88-94 `rc-integration/codex-lap-{1,2}/`.
  - O5, the ten lines on what a kept record says (KI 10, 11, 13, 16, 17 on release 2's review-readiness `proposal.md`
    and `charter-amendment.diff`; KI 96-104, R7 L1-1 to L1-5, on Codex's frozen `codex-usage-feedback/resumption-
    2026-11-16/final-handoff.md`; R7 L1-4's release condition is met by B37's line)? "Remove them (Recommended)",
    `20261130T103252Z-plan-phase-8-record-wording-lines-removed.md`: row 7 removes them; the records stay as written.
  - O6, your own four (KI 26 phone, 110 progress-page prompt, 114 Codex's unqualified review continuation, 116 status
    line), each linking your record and still true (`host-claude.md` → "Clear", "Approval", "Progress page", "Project
    files"; `amc_statusline.py:91-97`; `amc_review_session.py`, B13 open)? "Keep them as they are (Recommended)",
    `20261130T103403Z-plan-phase-8-own-four-lines-kept.md`: row 7 leaves them byte for byte.
  - O7, KI 112, a progress-page station name a few pixels off? "A Later backlog entry (Recommended)",
    `20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md`: row 5 adds B70, row 7 removes the line.
  - Told: practice and G7 entries Later; statuses and priorities kept; intake gets an entry copied to a file (row 3);
    B11's "Shared with" item, B58's and B60's tracking sentences (row 4); B62 open (no Decision names it); B31, B33, B35
    as they are; `docs/GLOSSARY.md` "compact status" "(B10)" → "(d0001 intake Q14)" (row 3); known-issues line 25
    ("blocker" read as one question per blocking finding) is fixed in one sentence of the project `AGENTS.md` template and
    its copy; the charter and glossary keep "the blockers left": at the lap limit you are asked about those.
- **No brief changes** `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`, KI but
  row 7 (Decisions → "Known issues"), or D but row 6's handoff and the stage records: release 2 reads them (spec →
  `## Constraints`). BL changes by rows 4, 5 only; `docs/PROPOSALS.md` by row 4; `docs/supporting/amc-notes.md` by none;
  no brief lists a file in Codex's five record folders (Record code; O3).
- **Codex in step** (spec → `## Constraints`). Rows 1-5 and 9 change nothing Codex reads or calls (`git grep -n -E
  'backlog|BACKLOG|plan-summary|claude/templates'`, removed entry ids and KI ids over `codex/`: none). One handoff, row
  6, after waves 1 to 3; then Codex; then wave 4, whose row 8 removes what Codex stops calling and runs the Codex suite:
  | Codex now | Codex's part | Claude row after |
  |---|---|---|
  | `test_review_sessions.py:491, 513, 570` call `render_lap` with no `meta` (4 tests) | pass a lap's metadata, or remove a test that exists only for the no-metadata lap with that path (Q27) | 8 |
  | 222 `.py` files in its five record folders (Record code) | one scripted `git rm` | none |
  | O4's 20 KI lines | each fixed, or gone with evidence, or in `unsettled:` | 7 |
  Codex starts when waves 1 to 3 have merged (`grep -L '^status: merged' D/phase-8/wave-{1,2,3}/*.md` prints nothing),
  `git branch --list 'amc/d0001/brief/*'` is empty, `git worktree list` shows only the main checkout and `git status
  --porcelain` is empty. Wave 4 starts when Codex's change is committed on the branch and `git status` is clean.
- **Tests that pin what a row changes** (`grep -rn` over `{common,claude,codex}/tests tools`, each removed command, field,
  path and `render_lap`): row 1, TB (`SectionKeys`, `Overlaps`, `Commits`, `Drift`, `Touched`, `Show`, `:141-155`, `:161`,
  `entry()` `:20-48`); row 8, TA `:815` (Codex's: its part); row 9, its next line (row 9). None reads the guides, BL, KI,
  `docs/{GLOSSARY.md,PROPOSALS.md,templates/}` (fixtures: `test_deliverables.py:221`, `codex/tests/test_iteration.py`).
- **Leftover check** (as `docs/GLOSSARY.md` defines it). Each brief's last step, after its suites: its searches return
  only the lines below; a hit outside its files goes in `unsettled:`. A = `common claude tools codex AGENTS.md CLAUDE.md
  docs/templates docs/GLOSSARY.md` (`codex`: S1, S2 and S5 find nothing there today).
  - S1 (rows 1, 3, 4), `overlaps|\bdrift\b|backlog\.py (commits|show|touched)|Approved at|Touches|show B<n>|Shared with`
    over A and BL: 32 lines in A outside `tools/`, 40 in `tools/`, 147 in BL; after, `AGENTS.md`'s "drift between the
    editions", `docs/GLOSSARY.md` "in step", "section tracking", "Touches check", and in BL B58's, B60's and B61's text.
  - S2 (rows 3, 4), `\bB(1|2|3|4|5|6|7|8|9|10|17|18|20|21|22|23|24|25|26|27|28|29|32|34|37|38)\b` over A, KI and
    `docs/PROPOSALS.md`, `tools/` left out: 5; after, KI's B37 and B38 lines (KI 114, 116, kept by O6).
  - S3 (row 2), `git ls-files 'docs/supporting/*.py'`: 225; after row 2, 222, all in Codex's five folders; after Codex, 0.
  - S4 (row 8), `meta=None, reviewed|before lap metadata existed` over A: 2 (AC); after, none (TA's `review` helper stays).
  - S5 (rows 3, 9), `each blocker` over A: 2 (`AGENTS.md`, the project template); after each row, none in its file.
- **Checks.** Each brief runs the spec's `checks` with `TMPDIR` in `~/Projects/amc-probes/<its kebab-case title>/`,
  outside the worktree; its `test` is bash joined with `&&`, ending with its leftover check, not the folder's removal
  (refused in phase 7: `D/phase-7/closeout.md` → "Facts to know"). Row 8 also runs `PYTHONDONTWRITEBYTECODE=1 python3
  -m unittest discover -s codex/tests`. No row adds a guard, recovery path or fallback.
- **Size.** One area per brief (spec → `## Constraints`); rows 4 and 5 are scripted text edits, row 2 one `git rm` and one README line.

## Waves
### Wave 1
Rows 1, 2, 3 and 9 in parallel, sharing no file: the tool and its tests, a record folder, the guides, a template.
1. **Cut the backlog tool to check and list** (Decisions → "Backlog tool"):
   - BT as "The tool" says; docstring: the two commands and `AGENTS.md` → "Backlog"; imports `ast`, `subprocess` and
     the constants only the removed code uses (`NONE`, `EMPTY_TREE`, `HUNK`) go.
   - TB: the six classes and `Check.test_a_touches_item…` go; `entry()` loses `approved`, `commits`, `touches` and their
     lines; `test_missing_field…` removes the `Plan` line and expects "Plan missing"; the status test keeps only "B1: plan
     required"; the error-cases test loses the commit-spec case.
   - Test: tools suite OK; `check` on the real BL prints "64 entries, 0 errors"; `show`, `overlaps`, `commits`,
     `drift`, `touched` each exit 2; `list` prints Now, Next, Later; S1 finds nothing in `tools/`.
2. **Delete the record code outside Codex's folders** (O3; Decisions → "Records"; `v1.2-build/` is no Codex folder):
   - Build: `git ls-files -z -- 'docs/supporting/v1.2-build/*.py' | xargs -0 git rm -q --`; then, by the owner's answer
     of 2026-11-30 on checker note G1-1 (`20261130T124126Z-build-phase-8-readme-line-for-the-deleted-scripts.md`), add
     to `docs/supporting/v1.2-build/run1-usage/README.md`, as its last line after one blank line,
     `The three scripts were removed in release 3; git history holds them.`; then commit.
   - Test: 3 paths deleted, that README modified and no other path added or changed (`git diff --name-status
     <base>..HEAD`); the README holds the sentence as a whole line and loses no line; S3 gives 222, every one under
     Codex's five folders (Record code); `backlog.py check` passes.
3. **Point the guides at the cut backlog tool**:
   - `AGENTS.md`: `:3` summary "the backlog of open work" (no overlap rule); `:59-61` the entry's text is copied from BL
     into a file outside the repo, then `/amc:intake <that file>`; Commands `:135, 137-139` go; "Backlog": Contents "the
     area and the plan"; Statuses `approved` "its plan, made by hand, is approved", `built` "a review or adaptation is
     pending", and "A done or closed entry is removed from the file; git history is its record (d0001 intake Q25).";
     "Touches are section keys" `:177-184` goes; "An entry as a deliverable" without `overlaps`, "Shared with", Approved
     at, Commits and `commits` (`:187-195`), and `:198` "`approved` and `built` are for plans made by hand."; "Overlapping
     entries" `:200-216` goes (B60 holds it); "Built with AMC": "each blocker it found" → "each blocking finding" (KI 25).
   - `CLAUDE.md:13-15` "Open work is BL (`python3 tools/backlog.py list`). Take it by priority. Run `check` after any
     backlog edit."; `:24` "(known gap B38)" goes, the sentence holding the fact. `docs/GLOSSARY.md:16` as "Told".
     `claude/AGENTS.md` names no backlog command (`grep -n -i backlog`: `:40`, `:71` only), so it does not change.
   - Test: S1, S2, S5 over its files give only the kept lines; `grep -ci overlap AGENTS.md` 0; each new sentence present.
9. **Say "blocking finding" where a review lap's findings are meant** (Decisions → "Known issues"; KI 25):
   - `claude/templates/project-agents.md:35` → "Built with AMC": only "each blocker it found" → "each blocking finding";
     `:36` stays: `claude/tests/test_host_layer.py:276-280` pins its `"lap 2 prompt ready" is not worth saying` before the
     reviewer line, not the changed words; it passes untouched.
   - Test: Claude suite passes; S5 finds nothing in the file; "a few words on each blocking finding" present.

### Wave 2
Row 4 alone, after row 1: without row 1, `check` fails on an entry with no Approved at, Commits or Touches.
4. **Remove finished entries and the tracking fields from the backlog** (Decisions → "Finished entries", "Backlog tool"):
   - One stdlib script, its file in the probe folder: removes the 26 entries of "Finished entries" (B28 among them) from
     heading to the line before the next; in every other entry, the `- Approved at:` and `- Commits:` lines and the
     `### Touches` section with its blank line; B11's "Shared with" item (`:473`, its entries all done, names `drift`).
     By hand: B58 `:1836`'s last sentence → "Touches and the overlap checks stayed this repo's own tooling
     until release 3 removed them (d0001 intake Q13)."; B60 `:1911` → "- Overlap tracking, here until release 3 removed
     it (d0001 intake Q13): each entry declared the file sections it touched, and tools/backlog.py showed where open
     entries met (`overlaps`), what changed under an approved plan (`drift`) and what a build touched against what it
     declared (`commits`)."; BL `:3` summary without "and the file sections it touches", `:13` (`overlaps`) goes, `:16`
     adds "A done or closed entry is removed; git history keeps it. A number with no entry in this file names a removed one."
     (the second by the owner's answer on checker note G1-1, `D/supporting/decisions/20261130T141342Z-build-phase-8-one-
     sentence-for-removed-entry-numbers.md`); kept lines naming a removed entry stay byte for byte.
   - `docs/templates/backlog-entry.md`: the Touches and "Never touches" rules (`:11-16`), `:29-30`, the "Shared with"
     line `:39`, `### Touches` `:44-50`, and "the file sections it touches" in its summary go. `docs/templates/
     plan-summary.md`: "overlaps, " in its summary, `:24` "at most 8 lines, then "and N more in the plan"", `:31-32`.
     `docs/PROPOSALS.md:10`: "B10's trim" → "d0001 phase 6's trim", "B10's approved design" → "that design".
   - Test: `check` "38 entries, 0 errors"; the ids are today's 64 less those 26; `grep -c -E
     '^### Touches|^- (Approved at|Commits):'` is 0; every kept entry's text equals today's but the edits above; S1, S2.

### Wave 3
Rows 5 and 6 in parallel, after wave 2: row 5 shares BL with row 4; row 6 writes one new file.
5. **Add the new backlog entries and rewrite the re-checked ones** (Decisions → "Practices to the backlog", "Barriers"
   G7, "Entries the intake did not name"):
   - B65 to B70 as "New entries" says, in the template's form after row 4.
   - B44's, B48's and B53's "Now:" lines rewritten with the facts in "B44, B48, B53" above (O2).
   - Test: `check` "44 entries, 0 errors"; `list` names B65 to B70; each quote is found (whitespace collapsed) in
     the file it cites; each rewritten entry cites no `readiness.md` or `amc_readiness.py`, any other equals row 4's.
6. **Write Codex handoff 1** (`D/phase-8/codex-handoff-1.md`, `type: log`, phase 7's handoff's shape), re-measured:
   the start condition and its commands (one failing: Codex does not start, and says so); the end at Codex's commit:
   Codex suite passes (`PYTHONDONTWRITEBYTECODE=1`, `TMPDIR` under `~/Projects/amc-probes`), porcelain empty, `git diff
   --stat <start>..HEAD -- common claude tools` empty, S3 0; row 8's change (`meta` required); Codex's parts as the
   table says, each call by line and test, O4's 20 by KI line, id and the record its `decision:` names; Codex writes
   only in `codex/`, its five record folders and `docs/supporting/codex-d0001-phase-8/`; it asks for Codex's handback
   as the committed file `docs/supporting/codex-d0001-phase-8/handback.md`, one line for each of O4's 20 KI lines:
   fixed, gone or unfixed; `unsettled:` (a call kept, a line not fixed, a failure needing a change
   outside `codex/`: a blocker for the owner). Test: the handoff names `:491`, `:513`, `:570`, the five folders, each
   with its count, and 222, the 20 KI lines with their ids, the handback's path, and the start and end commands; its counts equal a re-run of
   S3 and `git grep -n 'render_lap(' -- codex/tests`.

### Wave 4
Rows 7 and 8 in parallel, after Codex's commit: row 7 is KI, row 8 common's script and its test.
7. **Sweep the known issues list** (Decisions → "Known issues"; C20):
   - KI: 40 lines go for certain: the table's 28 stale, KI 25 (fixed by rows 3, 9), O5's ten (KI 10, 11, 13, 16, 17,
     96-104), KI 112 (O7); up to 20 more: each O4 line Codex's handback reports fixed or gone, with its carried copy (one
     reported unfixed stays); KI 26, 110, 114, 116 stay (O6). Runs of blank lines collapse to one; `:3` → `summary: AMC's
     known issues: limitations the user decided to leave open, not fixed until the user moves one into work.`
   - Test: each remaining `- ` line is byte for byte in `git show main:docs/KNOWN-ISSUES.md`; their count is 4 plus the
     O4 lines the handback reports unfixed (4 to 24), KI 26, 110, 114, 116 among them; none of the 40, nor a line reported
     fixed or gone, remains; `python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/
     claude issues --base main` passes; S2 over KI.
8. **Require lap metadata when writing a lap file** (C37; Decisions → "No compatibility with earlier releases"):
   - AC: `def render_lap(reply, prompt, summary, lap, phase, open_findings, meta, reviewed=None)`; docstring "The lap
     file, with the reviewer's provider, session, model and effort from `meta`."; `reviewer = meta["provider"]`; the
     reviewer lines unconditional. TA `:815` passes `ReviewCommand.META` (`:345`; the class's docstring `:798-799`
     asks for "plain metadata").
   - Test: common, Claude and Codex suites pass; `inspect.signature(render_lap).parameters['meta'].default` is
     `inspect.Parameter.empty`; every `render_lap(` call in `common/tests` and `codex/tests` passes a metadata
     argument (an `ast` walk: seven positional arguments or `meta=`); S4 none.

## Briefs
| Wave | Title | Files |
|---|---|---|
| 1 | Cut the backlog tool to check and list | tools/backlog.py, tools/test_backlog.py |
| 1 | Delete the record code outside Codex's folders | docs/supporting/v1.2-build/*.py, docs/supporting/v1.2-build/run1-usage/README.md |
| 1 | Point the guides at the cut backlog tool | AGENTS.md, CLAUDE.md, docs/GLOSSARY.md |
| 1 | Say "blocking finding" where a review lap's findings are meant | claude/templates/project-agents.md |
| 2 | Remove finished entries and the tracking fields from the backlog | docs/BACKLOG.md, docs/templates/backlog-entry.md, docs/templates/plan-summary.md, docs/PROPOSALS.md |
| 3 | Add the new backlog entries and rewrite the re-checked ones | docs/BACKLOG.md |
| 3 | Write Codex handoff 1 | docs/deliverables/d0001-release-3-cleanup/phase-8/codex-handoff-1.md |
| 4 | Sweep the known issues list | docs/KNOWN-ISSUES.md |
| 4 | Require lap metadata when writing a lap file | common/scripts/amc_check.py, common/tests/test_amc_check.py |
| 5 | Reword the release condition on backlog entries | AGENTS.md |
