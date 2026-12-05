---
type: plan
summary: Phase 1 (unused-code) removes the unused script code of B20, builds all of B21 (S10-S12, S22's one committed check, S35's merge of `amc_readiness.py` into `amc_check.py`), closes the bypass in `review` (B23) and removes the demo tools with their tests and every line naming them, in 7 briefs over 5 waves with one Codex handoff after wave 1 and a leftover check in each brief that removes code.
phase: 1
status: approved
ui: no
---

# Phase 1 plan: unused-code

## Approach

Scope: `spec.md` → `## Phases`, `unused-code`. The items are the S ids in the titles of
`docs/BACKLOG.md` entries B20 (S1-S3, S6-S9, S13, S15), B21 (S10, S11, S12, S22, S35) and B23
(S4), as `docs/supporting/consistency-audit/pass-2-scripts.md` (the audit, B20's and B21's
Source) defines them, plus the demo tools (`spec.md` → `## Decisions`, "Demo logic removed").
Line numbers are at 33a2c68c and hold at 7e0ca8de and 0a946aa7 (`git diff --stat` of each from
33a2c68c over `common claude tools codex AGENTS.md` is empty); the audit's own numbers are older.
They were read with `ast` function spans, `sed` and `git grep` over `common/`, `claude/`,
`codex/`, `tools/`, the guides and `docs/`, and checked against
`supporting/exploration/core-check-scripts.md` → `## 2. The outside plan, checked at HEAD` and
`supporting/exploration/host-and-context-scripts.md` → `## 2. The outside plan, for these files`.
Each Codex fact below is a `git grep` over `codex/scripts` and `codex/tests`, read at its lines.

Not in this phase:
- S7's `("scope",)` line (`amc_check.py:1443`): B20's `### What is known` gives it to B10 (phase `scripts`).
- B23's known-issues line (Readiness records L4-1) and the status changes to B20, B21 and B23,
  which come with "this intake's entry changes": phase `backlog-and-records` (`spec.md` →
  `## Decisions`, "Known issues"; `## Phases`).
- The rest of the demo logic (Change 4: phases `charter`, `procedures`, `backlog-and-records`,
  Codex in step), and `common/demo/rough-idea.md`, the demo project's idea, in no phase's line,
  which the Codex package ships (`supporting/exploration/demo-and-backlog-tools.md` → `## 1. Demo tools`).

### What each item removes
| Item | Change (all paths at 33a2c68c) | Pinned by, and how checked | Brief |
|---|---|---|---|
| S1 | Drop the `deliverables` subcommand: `amc_check.py:991-993`, its parser at 1636-1637 and its dispatch at 1742. Status keeps its `deliverables` key (1414). | `git grep`: no test, procedure or template calls it. `codex/README.md` → `## Repeated deliverables (implementation awaiting Claude integration)` lists it in its boundary commands, so it is in handoff 1. Handoff 1 search: `` git grep -nF '`deliverables`' -- codex `` (the quoted command name only: not the 6 other lines `git grep -nw deliverables -- codex` lists, the word in prose, a heading and paths, nor `deliverable-start` and the other commands that stay), now `codex/README.md:243`; after Codex's change, nothing. No brief runs it first: the first-step searches (`### Codex handoff 1`) are for names Codex calls, whose removal fails its suite; this line is no call and fails no Codex code or test, so only Codex's commit message must report it, as wave 2's start requires. | 4 |
| S2 | Drop `context --deliverable` (`amc_check.py:1635`) and `deliverable=args.deliverable` (984). `deliverable_context(deliverable=)` stays, for `_phase` and `test_deliverables.py:92, 204`. | No caller (`git grep`). Codex's `host_boundary` passes only `--boundary` (`codex/scripts/amc_manage.py:318-319`). | 4 |
| S3 | Drop `review --reviewer`, `--reviewer-session` and `--codex-session` (`amc_check.py:1679-1681`) and their checks (847-851). | `common/tests/test_amc_check.py:383-412` (ReviewCommand). No procedure passes them (`git grep`). Codex does not read them: `git grep -n "reviewer_session\|codex_session\|args.reviewer" -- codex/scripts` has no hit, so `record_lap` (reached from `codex/scripts/amc_host.py:66-68`) never reads them. Codex tests set the three to `None` in the `SimpleNamespace` they pass to `record_lap` (`codex/tests/test_deliverables.py:198`, `test_review_policy.py:167`, `test_review_sessions.py:168`); nothing reads them, so those tests pass unchanged. | 4 |
| S4 (B23) | `cmd_review` always resolves the ledger and runs `review_admission`: drop the condition at `amc_check.py:809` so that an `--out` outside a subject ledger is refused (`review_location`, 1032-1036). | ReviewCommand (`test_amc_check.py:297-470`) writes laps to a temp folder. It moves to `GitRepo` and `adopt()` (685-703), because admission refuses without the adopted policy (`amc_check.py:1153-1155`). Codex records laps only inside a ledger: every `out` its tests give is under `docs/supporting/reviews/` or `ctx.paths['reviews']` (`codex/tests/test_review_policy.py:164`, `test_deliverables.py:196`, `test_review_sessions.py:164`, `test_runtime.py:317`, `test_shared_runtime.py:82`). | 4 |
| S6 | Drop status's `review_policy` key (`amc_check.py:1423-1426`). | `common/tests/test_readiness.py:466, 507, 517`. The Codex controller reads the key at `codex/scripts/amc_run.py:813, 850`, so this goes after the handoff. Handoff 1 search: `git grep -n "[[(][\"']review_policy[\"']" -- codex`, now `codex/scripts/amc_run.py:813, 850`; after Codex's change, nothing. No text or page reads it (`git grep` over the references, templates and `progress.html`). | 5 |
| S7 | Drop `DECISIONS` (`amc_check.py:412`, no reader), `REVIEW_ROOT` (1024), `review_readiness`'s `ref` (516-518), `effective`'s `allowed_parent` (`amc_readiness.py:187, 216-217`), `index`'s `hasattr` fallback (`amc_context.py:138`) and the unused `import base64` in `Lifecycle.recover` (`amc_context.py:434`), which is B20's Touches `Lifecycle.recover`. | `REVIEW_ROOT` is used at `test_readiness.py:64, 72, 119, 212` and at `codex/tests/test_iteration.py:601`, so it goes after the handoff. Handoff 1 search: `git grep -nw REVIEW_ROOT -- codex`, now that line; after Codex's change, nothing. `git grep`: no common or Claude caller passes `ref` or `allowed_parent`; Codex calls `check.review_readiness(owner(root), data['record'])` with two arguments (`codex/scripts/amc_review_session.py:547`) and never `effective`. All callers of `index` pass a `Source`. `recover`'s body (433-469) uses no `base64`; `start`, `_resume` and `_abandon` import their own (293, 392, 472). Codex's `DECISIONS` (`codex/scripts/amc_policy_adoption.py:20`) is its own. | 5 |
| S8 | Drop `cli_version` from `codex_lap_meta` (`claude/scripts/amc_host.py:621-622, 627`). | `claude/tests/test_usage.py:481, 486` (CodexMeta). Codex never calls `codex_lap_meta` (`git grep`); its `cli_version` names are its own. | 3 |
| S9 | Drop the hidden path options (`amc_host.py:702-703, 709-711, 716`) and the `args` branch of `_usage_paths` (63-70). `budget --now` (712) is not a path option and stays. | `test_usage.py:143-145, 178-179, 194, 303, 476, 573`. They move to the `AMC_*` variables that `TempDir` already sets (38-40). Outside the tests only `claude/demo/restart.py:238-248` passes the options, so this comes after wave 1. Codex passes none (`git grep` for `claude-projects`, `codex-sessions`, `claude-usage`). | 3 |
| S13 | Reword the `readiness --review` help text (`amc_check.py:1688`) and `review_readiness`'s docstring (517), the audit's two "pre-v1 work-record" lines, and the same way `common/reference/readiness.md:103` ("add `--triage <path>` for a pre-v1 work record", in `## Committed triage records`), so the procedure text and the script describe the work-record path alike. The work-record path they name stays: it is live. B20's Touches `cmd_readiness` is this item: its parser is in `main` (1687-1690), and `cmd_readiness`'s body (519-531) has no S13 text and does not change. | `common/reference/readiness.md` → `## Committed triage records`; `test_readiness.py:175-185`. No test pins line 103's wording: `git grep -n "pre-v1\|work record\|work-record"` over `common/tests`, `claude/tests`, `tools` and `codex/tests` has no hit. Tests that read the file pass unchanged if the new words add none of what they check: `common/tests/test_common_layer.py:66-69` refuses "legacy" in it; the host-token, section-reference and rule-id scans of `common/reference` (`test_common_layer.py`, `claude/tests/test_host_layer.py`, `codex/tests/test_host_layer.py:49-58`). So the handoff needs nothing for it. | 4 |
| S15 | Drop Claude's `resolve_deliverable_boundary` (`amc_host.py:687-692`). `deliverable-resolve` through this host then refuses with "Host lacks resolve_deliverable_boundary" (`amc_context.py:516-517`). | Refusal pinned at `test_usage.py:541-545` (Boundary) and `claude/tests/test_takeover.py:182-184`. `claude/reference/host-claude.md` → `## Deliverable boundary` says "always refuses", pinned at `claude/tests/test_host_layer.py:106`. `claude/AGENTS.md` → `## Layout` names "the two deliverable boundary hooks". Codex's own hook (`codex/scripts/amc_host.py:152`) is not touched. | 3 |
| S10 | Drop the settlements reading (`amc_readiness.py:219-236`) and its skip (239). Drop `_saved_review_json` (`amc_check.py:1072-1079`), whose only caller is 223 (`git grep`). | `test_readiness.py:187-197, 415-449`. No Codex hit for `settlements` or `_saved_review_json`. | 5 |
| S11 | Drop the keys `authorizations`, `split` and `source_revision` from `validate_review_scope` (`amc_check.py:620, 626-627`), and `review_source` from `render_lap` (782-783). | `test_amc_check.py:868-876` (ReviewRecords). Codex's scripts write none of the keys (`git grep` over `codex/scripts/amc_review.py`, `amc_review_session.py`, `amc_host.py`: no hit; the audit's `review_limit` call is gone). But `codex/tests/test_review_policy.py:268-278` writes a saved sidecar with exactly these keys and calls `review.verify_lap` and `review.prior_lap`, which run it through `core.validate_review_scope` (`codex/scripts/amc_review.py:338-339`): it fails once they go, so it is in handoff 1 and brief 4 comes after it. Handoff 1 search: `git grep -n "authorizations=\|split=\|source_revision=\|'authorizations'\|'split'\|'source_revision'\|old scope fields" -- codex ':!codex/scripts/amc_sites.py' ':!codex/tests/test_sites.py'` (the two left out are Codex's sites, whose `'source_revision'` is its own; they hold no other form), now `test_review_policy.py:268, 271, 272`; after Codex's change, nothing but lines of a Codex test asserting such a sidecar is refused, each named in Codex's commit message. The spec's "S11 needs no Codex wait" holds for Codex's scripts, not this test. | 4 |
| S12 | Drop `OLDER` (`amc_readiness.py:15-17`) and its use at 138. `reason` stays allowed, because 153 reads it. In the same brief, `common/reference/readiness.md` → `## Committed triage records` drops its promise (88-90, "A row saved with the earlier fields (…) stays valid: they are allowed and not checked"), so the procedure text and `triage` (137-141) agree: a row has only `id`, `severity`, `disposition`, `origin`, what its disposition's table row adds, `reason` when the severity differs and, in issue triage, `quote`; any other field is refused. The text then names no earlier field. | The 13-field rows of the `Records.triage` fixture (`test_readiness.py:38-58`) and the row at 162-164 change to the small row, as do the older fields its callers add (`'impact'` at 77 and 89, `'evidence'` at 100) and 103's `original_severity` assertion; `test_saved_13_field_row_still_validates_and_an_unknown_field_does_not` (262-271) pins the removed acceptance, so it then asserts the 13-field row is refused, as its `fix_commit` and `note` rows are; as `Records.triage` then builds small rows, that test adds the 13-field row's other fields itself (`original_severity`, `requirement`, `trigger`, `impact`, `evidence`, `recovery`, `reason`), through `triage`'s `changes` or a row of its own: the one place the older field names stay (brief 5's leftover row). No test pins 88-90's wording (`git grep -n "earlier fields\|stays valid\|not checked"` over `common/tests`, `claude/tests`, `tools` and `codex/tests`: no hit). The tests that read the file pass unchanged if the new words keep the line break in 93-94's "That legacy field name" and add no "legacy" (`test_common_layer.py:66-69`) and nothing S13's scans check. No other text makes the promise: `git grep` of `original_severity`, `earlier fields` and `row shrank` over `common`, `claude`, `codex`, `tools`, the guides and `docs/` less the records finds only 88-90, `OLDER`'s lines, these tests and Codex's row; `codex/scripts/amc_run.py:675` only points agents to the file. Saved records: none that a check or test here reads carries the older fields. `status` reads triage only beside the deliverable's own laps (`_reviews`, `amc_check.py:1174-1201`, called at 1251 and 1412), and d0001's one, `supporting/reviews/spec/triage.md`, has none; `issues` reads only the `docs/KNOWN-ISSUES.md` lines added since its base (448-509), and `git diff main -- docs/KNOWN-ISSUES.md` is empty; each test writes its own records (`git grep -n "triage\|KNOWN-ISSUES"` over the test folders and `tools`). The 27 committed triage records with older-field rows (`git grep -l` of the two block tags, each matched as a fenced block opener, three backticks then the tag, so prose naming a tag does not count, over `'docs/supporting/*.md'`, then `git grep -l original_severity`, less the laps' `prompt.md` and `review.md` copies; parsing each block shows a row in each that `triage` then refuses) are read by none of these. Once brief 5 lands, `triage` refuses any record holding such a row ("Invalid or duplicate attributed triage finding"), so this repository's own `issues` check reports a `docs/KNOWN-ISSUES.md` line absent from its base's file (new or edited; 471 skips the rest) whose decision is one of them (`issue_provenance` → `known_issue` → `triage`: `amc_check.py:496`, `amc_readiness.py:173-178`); 56 of the 64 lines name one, 15 records in all. That is the spec's decision (`spec.md` → `## Decisions`, "No compatibility with earlier releases": old record shapes go), so nothing is deferred. No brief adds or edits such a line: no brief's files in `## Briefs` list the file ("What release 2 reads"); the spec's `checks` are the suites, whose tests write their own records, plugin validation and `backlog.py check`, which imports no check script. The closeout's check is release 2's, whose `OLDER` still accepts them (`spec.md` → `## Constraints`). Phase `backlog-and-records`: "every remaining known-issues line fixed or put to the owner" (`spec.md` → `## Phases`). Codex's row at `codex/tests/test_review_readiness.py:30-34` carries `original_severity`, `requirement`, `trigger`, `impact`, `evidence` and `recovery`, which `triage` refuses once `OLDER` goes (`amc_readiness.py:137-141`), so it is in handoff 1. Handoff 1 search: `git grep -n "\(original_severity\|requirement\|trigger\|impact\|recovery\)=\|[\"']\(original_severity\|requirement\|trigger\|impact\|recovery\)[\"']:" -- codex`, and `git grep -n "evidence=\|[\"']evidence[\"']:"` over each file that `git grep -l "amc-review-triage\|amc-issue-triage" -- codex` lists (no file, no hit; now only `codex/tests/test_review_readiness.py`, Codex's other `evidence` being no triage row), now its lines 30, 32, 33 and 34, and 33; after Codex's change, nothing but lines of a Codex test asserting such a row is refused, each named in Codex's commit message. B21's "S12 waits on the branch merging" (`### What is known`) does not hold the phase: the closeout's `issues` check is release 2's own code, which no brief changes. | 5 |
| S22, S35 | S22: one committed check for four of the six sites. S35: `amc_readiness.py` merged into `amc_check.py` and deleted. Brief 2 first adds the two names Codex calls after the merge. | See "S22 and S35" below. S35's handoff 1 search: `git grep -nw readiness_policy -- codex`, now `codex/scripts/amc_policy_adoption.py:15, 38, 136` and `codex/tests/test_review_sessions.py:174`; after Codex's change, nothing. | 2 (names), 6 (S22), 7 (S35) |
| Demo | Delete `claude/demo/restart.py`, `claude/demo/audit.py`, `claude/tests/test_restart.py` and `claude/tests/test_audit.py`. Remove every line naming them; the full list is in brief 1's notes below. | `git grep` over `common/`, `claude/`, `codex/`, `tools/`, the guides and `docs/` (outside the records). No line in `codex/` names them. | 1 |

### S22 and S35
Both are built in this phase. The spec builds B21 (`spec.md` → `## Decisions`, "Backlog entries
in release 3") and does not say a later phase deletes `amc_readiness.py` whole: phase
`minors-fixed` removes "the deferral machinery" (`spec.md` → `## Phases`), and the `issues` check
calls the module's `known_issue` (`amc_check.py:496`). So phase `unused-code`'s "B21 … done" means
S10, S11, S12, S22 and S35 built here, and no part of this plan rests on what a later phase deletes.

The audit's text, for the writers of briefs 6 and 7: the audit → `## Duplication`, S22, and
`## Complexity without a recorded reason`, S35. S35's "Wait for group 4's review": group 4 is the
readiness-records code (`amc_readiness.py`'s `triage` and `effective`), "under Codex review" then,
which S10-S12, S22 and S35 touch (the audit → `## Inventory`, the `amc_readiness` line;
`## Counts, …`, "Overlaps"). That work is B3, "Readiness records (map group 4): Codex adapts,
then its lap 4"; B21 says "After B3's lap 4" (`### What is known`) and "B3 done"
(`### What is still missing`). Met at HEAD: `python3 tools/backlog.py show B3` gives `Status: done`
and Codex's lap 4 ready at cef1396e; `git merge-base --is-ancestor cef1396e HEAD` succeeds;
`git ls-files` lists `docs/supporting/readiness-records/review/implementation-lap-4.md`.

The six S22 sites at HEAD, and where each goes:
- `_saved_review_json` (`amc_check.py:1072-1079`): S10 removes it, brief 5.
- `_bound_review_record` (1113-1114): its only caller is `amc_readiness.py:129` (`triage`).
- `amc_readiness._saved` (21-25) and `_review` (54-63); `issue_provenance` (`amc_check.py:489-493`).
- `Lifecycle.decision` (`amc_context.py:420-423`, not `_committed` as B21's Touches says; the
  audit's `amc_context.py` numbers hold, as `recover`'s `import base64` at 434 shows). Its only
  callers are `recover` (446) and `resolve_boundary` (515).

`_Core` stays: `set_host` (124), `Lifecycle` (985, 998, 1008, 1017, 1386) and Codex
(`codex/scripts/amc_run.py:748`, `codex/tests/test_deliverables.py:13`, `test_iteration.py:549`).

Brief 6, S22, with no behaviour change. It removes and renames no function, so no Touches item
changes and `tools/backlog.py check` passes after it.
- One `committed(src, path) -> bytes` in `amc_check.py`: the bytes `_review_bytes` returns, and,
  with `src.ref is None`, a `CheckError` unless they equal HEAD's (a lap missing at HEAD keeps
  `_review_bytes`'s "Missing committed review evidence", pinned at `test_amc_check.py:832`).
  `issue_provenance`, `_bound_review_record`, `_saved` and `Lifecycle.decision` (through
  `self.core`, still raising `ContextError`) call it, each keeping its error text: tests match
  "committed and unchanged" at `test_amc_check.py:837, 1040` and `test_readiness.py:203, 478,
  505`. `_review` compares reviewer-part hashes, which ignore an owner appendix, so a byte check
  there would refuse what passes now: it keeps its check. `effective` (212) builds a ref from the
  hash `_review` then checks against itself (the audit's "hashes the lap twice"): it passes the
  path only, and `_review` checks the identity only for a triage's ref.
- Tests that pin what it changes, all in its row: `test_amc_check.py`, `test_readiness.py` (above;
  "hash changed" at 173), `common/tests/test_deliverables.py` (`Lifecycle(amc._Core(), …)` at 37;
  `recover` through `decision` at 58-63, 237-274; `issue_provenance` at 186) and
  `claude/tests/test_takeover.py`, whose `deliverable-resolve` (115) reaches `decision` with a
  committed record and passes unchanged, as `codex/tests/test_deliverables.py:124` does; no test
  pins `decision`'s refusal (`git grep` for its error texts over the three test folders).

Brief 7, S35, with no behaviour change:
- The audit's first option: `amc_readiness.py` moves into `amc_check.py` and is deleted; its
  functions drop `core` and call the names directly. `policy`, `triage`, `effective` and
  `known_issue` become `readiness_adoption`, `readiness_triage`, `readiness_effective` and
  `readiness_known_issue` (`amc_check.py` has a local `effective` at 1196, and `readiness_policy`
  is the module's alias at 66 until this brief); the private helpers take the prefix `_readiness_`;
  the constants keep their names, `KNOWN_ISSUES` once (`amc_check.py:413`), and the import at 66
  goes. Brief 2's forwards `readiness_adoption` and `POLICY_PATH` keep their names and get the moved
  code; `claude/tests/test_host_layer.py:169-177` reads `ORIGINS` from `amc_check` instead.
- `readiness_known_issue` keeps `issue_provenance`'s call (496) and its three outcomes: `False` for a decision
  record with no triage block, `True` for a matching deferred or accepted row, a `CheckError` otherwise
  (`amc_readiness.py:173-184`). Pinned at `test_readiness.py:142, 158, 345` and `test_amc_check.py:1026-1060`.
- Tests that pin what it changes, all in its row: `test_readiness.py` (the moved code),
  `test_amc_check.py` (above), `test_deliverables.py:182-186` (`review_readiness`,
  `issue_provenance`) and `test_host_layer.py`. `git grep -n "readiness_policy\|amc_readiness"`
  over `common/tests`, `claude/tests` and `tools` finds only `test_host_layer.py:169, 177`.
- `docs/BACKLOG.md`: `check` reads every entry's Touches, a done entry's files also at the parent of its first
  commit (`tools/backlog.py:338-380, 412-441`). Simulated with `backlog.sections_of` over
  `git show <parent>:common/scripts/amc_readiness.py`: open B20, B21 and B22 name the file and fail once it
  goes; done B3 fails on `_answered`, `_in_history` and `_line_in` (absent at cd4f0a9b); done B4's items are
  all there. So brief 7, which deletes the file, re-points B20's, B21's and B22's `amc_readiness.py` lines and
  those three B3 items to their new names in `common/scripts/amc_check.py`, as Change 1 allows; B4's line and
  the rest of B3's stay. B44's prose cites `amc_readiness.py:172`: not a Touches line; B44 is re-checked after
  phase `minors-fixed` (`spec.md` → `## Decisions`, "Entries the intake did not name").
- `docs/GLOSSARY.md` → "deferral machinery": Change 3, applied at the plan's approval, not by brief 7.
- `docs/KNOWN-ISSUES.md`:22, 28, 32 give `common/scripts/amc_readiness.py` as their location. No
  brief changes them: release 2's `issues` check reads only added lines, and `readiness_known_issue`
  compares the location as a string (`amc_readiness.py:180-181`). Phase `backlog-and-records` fixes
  or puts to the owner every remaining line (`spec.md` → `## Decisions`, "Known issues").

### Leftover checks
| Brief | Names searched | What stays |
|---|---|---|
| 1 | With `-wF`, so Codex's `amc_audit.py` and `test_restart_…` do not match: `restart.py`, `audit.py`, `test_restart.py`, `test_audit.py`, `claude/demo`, `demo tools`; and `'"demo"'` over `claude`. | The `docs/GLOSSARY.md` "demo tools" row, with its two paths only under Change 2's option (b). |
| 3 | `resolve_deliverable_boundary`, `--claude-projects`, `--codex-sessions`, `--claude-usage`, `_usage_paths(args`, `two deliverable boundary hooks`; `cli_version` over `claude` and `common` only, Codex's being its own. | The common call (`common/scripts/amc_context.py:516-517`), the common test host's hook (`common/tests/fixture_host/scripts/amc_host.py:7`), Codex's hook (`codex/scripts/amc_host.py:152`), root `AGENTS.md` → `## Deliverable boundary hooks`, and the session fixture at `test_usage.py:481`, which then pins that the meta drops `cli_version`. `--claude-projects`, `--codex-sessions` and `--claude-usage` stay in `claude/tests/test_usage.py` only in the lines of `test_hidden_path_options_are_refused`, a test brief 3 adds to `CodexMeta` to assert each is refused (S9's pin), and `resolve_deliverable_boundary` in `claude/tests/test_takeover.py` only in the line of `test_an_unfinished_brief_refuses_in_either_direction` at 182-184, today's withdraw refusal, whose asserted message brief 3 changes to "Host lacks resolve_deliverable_boundary" (S15's pin). Found now in brief 3's files, so removed: `amc_host.py`'s docstring (22-23), `test_usage.py:516`, and "the two deliverable boundary hooks" at `claude/AGENTS.md:35`, `claude/reference/host-claude.md:375` and `test_host_layer.py:236`. |
| 4 | `cmd_deliverables`, `add_parser('deliverables')`, `add_argument('--deliverable')`, `args.deliverable`, `"--reviewer`, `"--codex-session"`, `args.reviewer`, `args.codex_session`, `pre-v1`, `authorizations`, `source_revision`, `review_source`, and `supporting/reviews/', output` (S4's condition). | No `pre-v1` (brief 4 rewords `readiness.md:103` too). `authorizations` and `source_revision` stay in common only in the lines of `common/tests/test_amc_check.py`'s `ReviewRecords` test that assert a saved scope carrying them is refused (S11's pin). B3's done Touches item `_split_source_revision` (`docs/BACKLOG.md:127`, which `-F` matches; `check` reads a done entry's names at its parent commit); in `codex/`, its own `amc-authorizations.json`, its sites' `source_revision` (`amc_sites.py`, `test_sites.py`, `reference/sites.md`), `reference/host-codex.md:166` and the lines of a Codex test asserting such a sidecar is refused that Codex's handoff-1 commit message names (S11's row). |
| 5 | With `-wF`: `REVIEW_ROOT`, `allowed_parent`, `settlements`, `_saved_review_json`, `OLDER`, `DECISIONS`, `original_severity`; with `-F`: `['review_policy']`, `earlier fields`, `requirement=`, `trigger=`, `impact=`, `evidence=`, `recovery=`, `'impact': '`, `'evidence': '`; over `common/scripts/amc_context.py`: `hasattr`, `import base64`. | Codex's own `DECISIONS` (`codex/scripts/amc_policy_adoption.py:20, 88, 92`; `codex/tests/test_review_readiness.py:124, 183, 339`); the `import base64` of `start`, `_resume` and `_abandon`. `review_readiness` has no `ref`. No `earlier fields`, and none of the field names in `common/scripts` or `common/reference`. `original_severity`, `requirement=`, `trigger=`, `impact=`, `evidence=`, `recovery=`, `'impact': '` and `'evidence': '` stay in common only in the row that `common/tests/test_readiness.py`'s `test_saved_13_field_row_still_validates_and_an_unknown_field_does_not` asserts is refused (S12), in whichever of these forms it gives them; none in `Records.triage`, in `test_issue_candidate_quote_and_deferred_provenance`'s row or in any other row meant to validate. In `codex/`: Codex's row at `codex/tests/test_review_readiness.py:30-34` is meant to validate (a deferred row with its known-issues line at 40), which handoff 1's S12 item ("Notes for the brief writers", brief 2) has Codex change, its form Codex's own plan (`spec.md` → `## Constraints`); its suite passes with the row until `OLDER` goes, so a hit in that or another validating row is a blocker, and one in a Codex test asserting such a row is refused, named in Codex's handoff-1 commit message (S12's row), stays. Beyond these, only what is no triage row: Codex's own `evidence=` (`codex/scripts/amc_pbbm.py:208, 223, 229`; `codex/tests/test_iteration.py:128`, `test_review_budget.py:165`, `test_review_policy.py:112`) and the `'evidence': '` of a reviewer reply's `resolved` entries (`common/tests/test_readiness.py:111-112, 124-125, 218, 338`; `test_amc_check.py:725, 737, 799`; `codex/tests/test_review_sessions.py:245`). |
| 6 | With `-F` over `common/scripts` only, not the folders below: `Source(src.root, 'HEAD')`, `Source(root, 'HEAD')`, `HEAD:{record}`, `read_bytes() != raw` (the five sites left after brief 5: `amc_check.py:1113`, 489; `amc_readiness.py:23`, 61; `amc_context.py:422`) and `'sha256': core._review_hash` (`effective`'s second hash, `amc_readiness.py:212`). Codex's own `check.Source(root, 'HEAD')` (`codex/scripts/amc_policy_adoption.py:121, 131, 180`) reads the intake and policy records of its adoption flow, is not an S22 site and stays. | `committed`'s own HEAD read and `_review`'s hash check (`amc_readiness.py:61`). |
| 7 | `amc_readiness`, `readiness_policy`; over `common/scripts/amc_check.py`: `_Core()`, `\bcore\.`. | `docs/KNOWN-ISSUES.md`'s three location lines (Implementation L1-4, the two R3 L1-3), B3's and B4's Touches lines, B44's `### What is known` "Now:" line, the "deferral machinery" row only if Change 3 is refused, and `_Core()` in `set_host` and the five `Lifecycle(_Core(), …)` calls. Also, no `def` or top-level constant name occurs twice in `amc_check.py` (`grep -oE` of `^def [A-Za-z_]+` and of `^[A-Z_]+ =` over it, each through `sort` and `uniq -d`, prints nothing), so no forward, helper or constant is left twice. |

Each brief that removes or renames code ends with this leftover check, its builder's last step
after the suites: `git grep -n` of its names over `common`, `claude`, `codex`, `tools`, `AGENTS.md`,
`CLAUDE.md` and `docs/` less the records (`docs/supporting`, `docs/deliverables`, `docs/deliverables.md`)
returns only what the table keeps; another hit in the brief's files is removed, and any other,
`codex/` included, is a blocker in the builder's report, never edited. Brief 2 removes nothing.

### Notes for the brief writers
- Brief 1, the lines naming the demo tools. `claude/AGENTS.md`: `## Layout`, the `claude/demo/`
  part of the `common/demo/rough-idea.md` row (the rough-idea part stays); `## Commands`, the
  `restart.py` and `audit.py` lines; `## Verified tool facts`, in the block "Checked 2026-11-03 on
  runs 1 and 2's transcripts", "for `demo/audit.py`" in its opening line, the `restart.py` clause
  of "Cleanup" and the "Audit check" bullet; `## At each new Claude Code or Codex release`, step 4.
  `AGENTS.md`: "demo tools" in the `claude/` row of `## Areas and who edits them` and in the last
  line of `## Commands`. `claude/tests/test_host_layer.py:215`: `"demo"` in the folder scan.
  `docs/GLOSSARY.md` → "demo tools" is not brief 1's: Change 2 sets it at the plan's approval. The
  record folder `demo-restart/` named in `claude/AGENTS.md` → `## How changes are made` stays.
- Brief 1, the backlog check: `python3 tools/backlog.py check` runs on every brief and errors when
  an entry's Touches names a missing file or section (`tools/backlog.py:412-441`; it passes now
  with "61 entries, 0 errors"). As Change 1 allows, brief 1 drops this phase's four such items from
  their entries' `### Touches` before any later brief deletes the code: B20's `cmd_deliverables`
  and `resolve_deliverable_boundary`, B21's `_saved_review_json`, B24's `claude/tests/test_restart.py`.
  No other Touches item names code this phase deletes (`git grep` of the Touches lines for each
  deleted name; constants are not Touches sections); brief 7 re-points as above.
- Brief 2, the two names, in `common/scripts/amc_check.py`: `POLICY_PATH =
  readiness_policy.POLICY_PATH` and `readiness_adoption(src)`, returning
  `readiness_policy.policy(_Core(), src)`; the module's own `readiness_policy.policy(_Core(), …)`
  calls (531, 1153, 1184, 1424) call `readiness_adoption`. `common/tests/test_readiness.py` gets a
  test of both names. Brief 2 removes nothing, and brief 7 fills both with the moved code. It also repairs `StageCommand.test_prints_the_marker_and_validates` (`common/tests/test_amc_check.py`) so it no longer reads the repository the suite runs from, with no change to the `stage` command.
- Brief 2, Codex handoff 1 (its path in `### Codex handoff 1`; `type: log`). It states:
  - what waves 2 to 5 remove: the table's rows for briefs 3 to 7 and "S22 and S35", Codex facts included;
  - what Codex changes before wave 2 starts: the Codex lines the table gives for S6 (read instead
    through `check.readiness_adoption`, not `check.readiness_policy`, which brief 7 removes), S7,
    S11 (the saved-sidecar part, "An historical sidecar can still carry the old scope fields",
    which exists only for the three keys) and S12 (the older-field triage row); and S35's
    `check.readiness_policy.policy(check._Core(), …)`, which becomes `check.readiness_adoption(…)`,
    and `check.readiness_policy.POLICY_PATH`, which becomes `check.POLICY_PATH`
    (`codex/scripts/amc_policy_adoption.py:15, 38, 136`; `codex/tests/test_review_sessions.py:174`),
    both added by brief 2; `check._Core` stays; each with its row's handoff 1 search and what it
    must return after Codex's change, whose commit message gives each search and its result;
  - what needs no Codex change, as checked: S1-S4, S7's `ref` and `allowed_parent`, S8-S10, S13,
    S15, and S22 and the rest of S35, whose names and behaviour Codex keeps:
    `check.review_readiness` (`codex/scripts/amc_review_session.py:547`), `check.issue_provenance`
    (`codex/tests/test_iteration.py:242-262`), `check._review_hash` (`test_review_readiness.py:37`),
    `check.project_status` (`codex/scripts/amc_run.py:12`), `Lifecycle(check._Core(), …)` and
    `resolve_boundary` through `decision` (`codex/tests/test_deliverables.py:13, 124`);
  - Codex's matching removals in `codex/`: the `deliverables` subcommand where `codex/README.md`
    → `## Repeated deliverables (implementation awaiting Claude integration)` lists it, with S1's handoff
    1 search, reported as above; if Codex wants, the three unread review attributes its tests set (S3);
  - the order rule of `### Codex handoff 1`, with its conditions for starting wave 2.
- Every brief and the handoff name `TMPDIR=~/Projects/amc-probes/<dir>` for the suites
  (`risks.md` → `## 4. Sandbox limits`). No brief weakens, skips or deletes a test except one
  that exists only for removed code (`spec.md` → `## Constraints`).

### What release 2 reads (no brief changes them beyond the spec's stated edits)
- `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md` and
  `docs/KNOWN-ISSUES.md`: no brief lists them (its lines naming `amc_readiness.py`: "S22 and S35").
- `docs/deliverables/d0001-release-3-cleanup/`: only brief 2 changes it, adding Codex handoff 1,
  the handoff `spec.md` → `## Constraints` says the phase writes; `supporting/phase-1-spec-change.md`
  is written with this plan and applied at its approval.
- Release 2's `issues` check (release 2 `common/scripts/amc_check.py:448-488`) reads only the lines added
  since its base; on this branch it prints `ok`. The closeout gate (`spec.md` → `## Constraints`) runs
  `python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude issues --base main`.
- No brief lists a file under `codex/` or in Codex's record folders.

### Decisions for the owner at this plan's stop
Not among them, S22 and S35: the owner's answers ("I don't understand the issue of just proceeding as
planned"; "Are you sure it gets deleted, …") leave the spec as it is; briefs 6 and 7 build both (above).
- The spec-change proposal, one answer: approving this plan applies Changes 1 to 4 in its approval commit
  (`~/Projects/amc-release/common/reference/stage-common.md` → `## Changes to approved documents (RULE-16)`,
  "Spec-change proposal"), each true from then to the merge. To refuse one, the owner asks in their own
  words; the documents are revised and the question is asked again.
  - Change 1, `spec.md` → "Rule ids": brief 1 drops the four items, brief 7 re-points the `amc_readiness.py`
    ones. Refused: the briefs deleting `cmd_deliverables` and `amc_readiness.py` fail `check`, unfixable outside
    Touches, so the phase goes back to the spec stage to bring the Touches removal forward (a phases change).
  - Change 2, the "demo tools" row: the phase line uses the term, so it stays defined (RULE-14),
    as every other thing release 3 removes. Options: (a, recommended) Change 2, the row without
    its two paths: once brief 1 merges, no line outside the records names the two files (`git grep`
    of `restart.py`, `audit.py` and their tests over the guides, `common`, `claude`, `tools` and
    `docs/`'s non-record files: only brief 1's lines and that row); (b) Change 2 withdrawn: the
    row, unchanged, is the one such line: the term's definition. Without it the term is undefined.
  - Change 3, the "deferral machinery" row, names no file, so it holds before and after brief 7.
    Refused: from brief 7's merge the row names `amc_readiness.py`, which no longer exists.
  - Change 4, `spec.md` → "Demo logic removed" (now "Demo tools removed") and "Lean charter": the owner's word:
    all demo logic goes and the notes citing a past demo run stay, each part placed by phase in the proposal
    except `claude/reference/host-claude.md`'s example "(the demo's `archive/**`)", in no `## Phases` line:
    phase `procedures`' rewrite of that file (B29) removes it. Phase 1's briefs are unchanged (its line: only
    the two tools). Waiting, in no phase's line, not needed by phase 1: `common/demo/rough-idea.md` and its part
    of the `claude/AGENTS.md` → "Layout" row, until the owner gives them a phase (a change to a phase's wording)
    with `amc:spec <the change>` between phases. Refused: release 3 removes only the two tools and their lines.
- The pause after wave 1 for the handoff, decided: option (a), the owner's recorded answer of
  2026-11-22, "For codex let's do a stop after every wave". Release 2 stops after a wave only with
  `wave` in `stops` (`~/Projects/amc-release/common/reference/stages/build.md` → `## Waves`). On that
  answer `wave` was added to `amc.json`, the owner's settings file (`stops: [plan, wave, merge]`, commit
  732f2db1 by `git log -1 -- amc.json`), so the build stops after every wave of this phase: after wave 1
  the session asks the owner to continue, who does so only once the handoff's conditions, unchanged,
  hold. As (a) is worded, the owner gives the word to remove `wave` at the phase's merge. It was
  recommended as the build stops by itself; the alternative, (b), a stop by hand, could be missed and
  run brief 4 before Codex's change, breaking `codex/tests/test_review_policy.py:268-278`.

## Waves

### Wave 1
Briefs 1 and 2 run in parallel: they share no file (`## Briefs`); neither removes code Codex calls.

### Codex handoff 1
`docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md`, by the sequential-handoff
rule (`spec.md` → `## Constraints`):
- Codex starts once briefs 1 and 2 have merged to `amc/d0001/phase-1`, no brief is building and
  `git status` is clean.
- Wave 2 does not start until Codex's change is committed there with a message giving each handoff 1
  search a result its row allows, `git status` is clean and the Codex suite passes there, run with
  `TMPDIR` in a new folder under `~/Projects/amc-probes/`, removed after (`AGENTS.md` → `## Commands`).
- Briefs 4, 5 and 7 first run, before any change and read-only on `codex/` (no file there in their
  files), their items' handoff 1 searches (4: S11; 5: S6, S7, S12; 7: S35): a hit their rows do not
  allow means the brief builds nothing, and its builder reports a blocker naming the item.

One handoff is enough. Every name Codex stops calling (S6, S7, S11, S12, S35) goes only in waves 2 to 5;
the two it calls instead (`check.readiness_adoption`, `check.POLICY_PATH`) exist from brief 2 on and
keep their names through brief 7. So the Codex suite passes when Codex starts (wave 1 removed nothing it
calls), once its change is committed, and after each later wave; it passes too until brief 4, 5 or 7 if
Codex missed an item, so the searches catch a miss: first in Codex's commit, the earliest point, while
this handoff can still fix it, then before the brief removing the name changes anything, whatever that
message says. Without brief 2's names, Codex could not stop calling `check.readiness_policy` (the module
until brief 7) before brief 7, which may not remove it first (`spec.md` → `## Constraints`): brief 7
would need its own handoff. None is needed between briefs 6 and 7. Over `codex/scripts` and
`codex/tests`, `git grep -ohE "\b(check|core)\.[A-Za-z_]+"` and the `from amc_core import` lines list
every common name Codex uses (`codex/scripts/amc_core.py` binds `check` to `amc_check.py`). Brief 6
changes none: Codex reaches its sites only through the calls the handoff lists as needing no change, and
no Codex test matches their error texts. Of brief 7's names only `check.readiness_policy` appears, in
handoff 1's four S35 lines; `git grep amc_readiness -- codex` finds nothing.

### Wave 2
Briefs 3 and 4 run in parallel, sharing no file (brief 3's are in `claude/`, brief 4's in `common/`).
Brief 3 follows brief 1 (`claude/AGENTS.md`, `test_host_layer.py`; S9 needs `restart.py` gone), brief 4
the handoff (S11 breaks `codex/tests/test_review_policy.py:268-278` until Codex changes it).

### Wave 3
Brief 5 runs alone: `amc_check.py`, `test_amc_check.py` and `readiness.md` after brief 4 (wave 2),
`test_readiness.py` after brief 2. It removes S6, S7 and S12, which handoff 1 stops Codex using.

### Wave 4
Brief 6 (S22) runs alone: it changes `amc_check.py`, `amc_readiness.py`, `amc_context.py`,
`test_readiness.py` and `test_amc_check.py` after brief 5, and `test_takeover.py` after brief 3.

### Wave 5
Brief 7 (S35) runs alone: its five common files after brief 6, `test_host_layer.py` after brief 3
and `docs/BACKLOG.md` after brief 1. It removes `readiness_policy`, which handoff 1 stops Codex calling.

## Briefs

Briefs 1 to 7, in table order.

| Wave | Title | Files |
|---|---|---|
| 1 | Remove the demo tools | `claude/demo/restart.py`, `claude/demo/audit.py`, `claude/tests/test_restart.py`, `claude/tests/test_audit.py`, `claude/AGENTS.md`, `AGENTS.md`, `claude/tests/test_host_layer.py`, `docs/BACKLOG.md` |
| 1 | Write Codex handoff 1 and add the readiness names it gives Codex | `docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md`, `common/scripts/amc_check.py`, `common/tests/test_readiness.py`, `common/tests/test_amc_check.py` |
| 2 | Remove unused host code | `claude/scripts/amc_host.py`, `claude/tests/test_usage.py`, `claude/tests/test_takeover.py`, `claude/tests/test_host_layer.py`, `claude/reference/host-claude.md`, `claude/AGENTS.md` |
| 2 | Close the review bypass and drop unused options | `common/scripts/amc_check.py`, `common/tests/test_amc_check.py`, `common/reference/readiness.md` |
| 3 | Remove readiness and status leftovers | `common/scripts/amc_check.py`, `common/scripts/amc_readiness.py`, `common/scripts/amc_context.py`, `common/tests/test_readiness.py`, `common/tests/test_amc_check.py`, `common/reference/readiness.md` |
| 4 | Merge the committed checks into one | `common/scripts/amc_check.py`, `common/scripts/amc_readiness.py`, `common/scripts/amc_context.py`, `common/tests/test_readiness.py`, `common/tests/test_amc_check.py`, `common/tests/test_deliverables.py`, `claude/tests/test_takeover.py` |
| 5 | Merge the readiness module into the check script | `common/scripts/amc_check.py`, `common/scripts/amc_readiness.py`, `common/tests/test_readiness.py`, `common/tests/test_amc_check.py`, `common/tests/test_deliverables.py`, `claude/tests/test_host_layer.py`, `docs/BACKLOG.md` |
