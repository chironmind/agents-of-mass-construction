---
type: log
summary: Exploration for d0001's intake - amc_context.py, amc_host.py and amc_statusline.py: who calls what, the outside review checked, cost by premise, floors.
---

> Written during intake on 2026-11-22, before the owner's answers. Where it differs from `../intake.md`, the intake record decides.

# Host and context scripts: what is there, who calls it, what it costs

Scope: `common/scripts/amc_context.py` (518), `claude/scripts/amc_host.py` (717), `claude/scripts/amc_statusline.py` (136); five test files (1,673 lines). Read-only. **V** = verified (code read or search run), **I** = inferred. Ran nothing but `grep`, `git log/show`, `du`, and a Python replay of `_estimate`'s formula over the two real ledgers (the ledgers read, not `budget` run).

Facts since the 2026-11-20 audit (V): today's first real `deliverable-start` (39b859f0) ran `Lifecycle.start` → `locked` → `boundary` → `_write` → `_committed` (false) → `_resume` once, and left one journal in `state: complete` (`.git/amc-deliverable-starts/abb289a4….json`). `recover`, `_abandon`, `decision`, `resolve_boundary` have still never run. No project has ever switched hosts: project-p and project-v got `amc-codex.json` at init (`git log -- amc-codex.json` shows only "settings: initialize Codex edition"); project-a has none.

## 1. Feature tables

### amc_context.py
| Feature | Lines | Called by | Verdict |
|---|---|---|---|
| `safe_path` | 22-29 | `Source._path` (amc_check 882) on every read; start, `_resume`, `_abandon` | guard, no incident (c) |
| `_unique`, `parse_index` | 32-78 | `index()`; `render_index` re-parses its own output (84) | parse needed (a); ~26 lines are guards (c) |
| `render_index` | 81-85 | `start` | needed (a) |
| `Context` base/paths/phase/pin/`as_dict` | 88-111, 126-132 | status, approve, mark, review, readiness, `context`, clear pin (host-claude.md:181), Codex | needed |
| `Context.branch(brief=)` | 118-120 | Codex `amc_run.py:69` | only Codex calls it |
| `run_root` | 122-124 | `cmd_mark`, `_run_state` | needed (a) |
| `index` hasattr fallback | 138 | every caller passes a `Source` | dead (S7) |
| `contexts` intake-missing check | 147-149 | each context resolve | guard (c), no incident |
| `resolve(deliverable=)` | 153-160 | `Source.context`; `_phase` passes the id | needed; `context --deliverable` has no caller |
| `context_for_path` | 163-168 | amc_readiness:224, `review_location` (amc_check 1039) | needed only with 2+ deliverables (a) |
| `Lifecycle` init, `git` | 171-186 | start, recover | (b) |
| `_write` (fsync file and dir) | 188-202 | `_resume`, `_abandon` | (b): durability for the journal |
| `save`/`records`/`pending` | 204-225 | start; `project_status` every status (amc_check 1386); demo restart.py:143 | (b); never seen `open` |
| `locked` | 227-248 | start, recover, `resolve_boundary`; `controller=True` only from Codex | (b); flock part only Codex |
| `boundary` | 250-267 | start:316, recover:464, `context --boundary` | (d); ran once (today's start) |
| `_clean_main` | 269-277 | start | needed in some form |
| `_next_id` | 279-290 | start | id (a); journal ids and reserved-ID scan 281-289 (b) |
| `start` | 292-373 | intake.md step 4; Codex calls it directly (amc_run.py:748) | needed (ran once); contains journal 362-371 (b), legacy handling 307-312, 319, 327-337, AGENTS.md block 342-361 |
| `_committed`, `_resume` | 375-414 | start, recover | ~7 commit lines needed; rest (b) |
| `decision`, `recover`, `_abandon` | 416-510 | `deliverable-recover` (intake.md:28; page start_blockers progress.html:598) | (b), never ran |
| `resolve_boundary` | 512-518 | `deliverable-resolve`: Claude hook always refuses; Codex's withdraws | does something only for Codex |

### amc_host.py
| Feature | Lines | Called by | Verdict |
|---|---|---|---|
| Header, core bindings, `COMMAND_PREFIX` | 1-44 | amc_check `set_host` | needed |
| Constants | 46-60 | — | `WINDOWS` (52) unused |
| `_usage_paths` | 63-70 | all commands | needed; `args` branch serves hidden options (S9) |
| `_parse_time`, `_epoch`, `_iso`, `_json_lines`, `_line_time` | 73-121 | gate and report; audit.py | needed; `_epoch` duplicated (S28) |
| Claude transcript readers: `claude_slug`, `CHECK_CALL`/`STAGE_CALL`/`LOCK_TAKE`/`STAGE_MARK`, `_session_stage`, `_session_deliverable`, `claude_transcripts`, `read_claude_messages` | 124-278 | `usage_report` (from `usage`, and `usage_status` on every status); audit.py | reporting only; by-deliverable part S34 |
| Codex weekly limit: `_weekly_limit`, `_read_codex`, `_codex_files`, `latest_codex_weekly` | 281-312, 346-353 | `read_windows` (gate), report | needed for the gate |
| Codex session selection | 315-343 | `usage_report`, audit.py | reporting only |
| `_lap_sessions`, `_main_root_time` | 356-381 | `usage_report`; audit.py | reporting only (Codex lap usage) |
| `usage_report`, `format_usage`, `cmd_usage` | 384-466 | `usage`: no procedure step; demo restart.py:238-243; `usage_status` | reporting (maintainer, page) |
| `read_windows` | 469-507 | budget, `usage_status` | needed |
| `_read_log`, `_estimate`, `cmd_budget` | 510-594 | host-claude.md:65, 129-130, 309; stage-common.md:102, 138, 279, 359, 489 | needed (the gate) |
| `usage_status` | 597-607 | amc_check `project_status` 1427 on every status → progress.html 481, 498, 535 | windows needed for the page's meters; tokens and laps are reporting that RULE-32's text requires |
| `codex_lap_meta`, `cmd_codex_meta` | 610-639 | host-claude.md:71, every lap | needed (RULE-31); `cli_version` unused |
| `_boundary`, `deliverable_boundary` | 642-684 | Lifecycle start/recover/`context --boundary`; Codex `amc_manage.py:319` (transition) | (d); ran once via today's start |
| `resolve_deliverable_boundary` | 687-692 | `deliverable-resolve` through Claude: tests only | dead (S15) |
| `register` | 695-717 | amc_check `main` | needed; hidden options 702-703, 709-712, 716 |

### amc_statusline.py
| Feature | Lines | Called by | Verdict |
|---|---|---|---|
| `write_atomic` | 23-27 | save, install | needed (duplicate, S27) |
| `_epoch` | 30-44 | `merge_windows` | int path needed; ISO branch 39-43 serves an unseen case |
| `merge_windows` | 47-61 | save | needed: run 2's intermittent `unknown` (docs/supporting/v1.3-build/plan.md:54-56) |
| `save` | 64-73 | main | needed; `context_window` (73) has no reader |
| `install` | 76-100 | host-claude.md:120 at every setup | needed; "updated" 94-97 is the vendor-split fix and the cause of B38 |
| `pct`, `main` | 103-136 | Claude Code's `statusLine` | needed |

## 2. The outside plan, for these files
| Claim | Verdict | Evidence |
|---|---|---|
| Sizes 518 / 717 / 136; amc_host 577 at f035770 | correct | `wc -l`, `git show` (V) |
| S7: `index`'s hasattr fallback, amc_context.py:138 | correct | all 9 callers pass a `Source` (V; Codex `amc_sites.py:127` I) |
| S8: `cli_version` at amc_host.py:621-627, never validated, rendered or committed | correct, lines partly | 3 lines: 621-622, 627. `validate_meta` (amc_check 734) and `render_lap` (766) never read it; meta goes to temp. Pinned by test_usage.py:481, 486 (V) |
| S9: hidden path options are tests only; `AMC_*` do the same job | partly | `usage --claude-projects/--codex-sessions` are passed by claude/demo/restart.py:238-241. Those of `budget` and `codex-meta` are tests only. The variables do the same job (amc_host.py:65-70) (V) |
| S15: `resolve_deliverable_boundary` (687) only refuses; `resolve_boundary` would refuse anyway | correct | 687-692; amc_context.py:516-517 raises "Host lacks …". Its message is asserted at test_takeover.py:184 and test_usage.py:543; host-claude.md:286 and test_host_layer.py:106 name "always refuses" (V) |
| S27: run lock written 2 ways, atomic writes 3 ways | correct, partly mergeable | lock: amc_check 1597-1609 and amc_context.py:238-247 (Codex writes a 3rd, amc_manage.py:337-340). Writes: amc_check 1565-1572, amc_context.py:188-202, statusline 23-27. The status line runs standalone and imports nothing from AMC, and amc_host cannot be imported alone (36 needs an injected `core`), so sharing costs import plumbing. `_write`'s fsyncs exist for the journal and go with S32 (V) |
| S28: one `_epoch` for amc_host.py:82 and statusline:30 | correct, partly | Same behaviour. Same import obstacle. The real `resets_at` is an int (`~/.claude/amc-usage.json`), so the status line needs only its numeric path (V) |
| S32: drop journal, recover, abandon, `deliverable-recover`, reserved-ID scan, "from line 180", ~170 lines | count correct, place loose, evidence dated | `Lifecycle` starts at 171; the journal code is 204-225, 279-290, 362-371, 375-510: ~167 lines, plus ~20 in amc_check. "No `.git/amc-deliverable-starts` here" is no longer true: one complete journal since 39b859f0. Recover and abandon still never ran (V) |
| S33: history walked on decision, approve, mark, lock, start | correct | amc_check 429, 1485, 1559, 1601 via `require_current_context` 938; start amc_context.py:303; also `review` in an indexed project (811) (V) |
| S33: `require_current_context` runs on each call | wrong | it does not run on status, context, stage or budget (V) |
| S33: parse_index guards; render_index the only writer | correct | 32-38, 56-75; it also re-parses its own output (84) (V) |
| S33: symlink check "on every read" | partly | only for reads at a ref (amc_check 885-890) (V) |
| S34: "the deliverable is always None in this edition" | wrong since today | this repo is indexed; the ledger's last record has `"deliverable": "d0001"` (2026-11-22T14:59:27). Only ever one value. ~60 lines, not 55 (V) |
| Takeover: `_boundary`, `deliverable_boundary`, `context --boundary`, ~45 lines, tests only | partly | amc_host.py:642-692 is 51 lines. With amc_context.py:250-267 and 512-518 and amc_check's parts it is ~95. Not tests only: `start` calls the hook (amc_context.py:316) and refuses without it (254); it ran once today. Codex's transition calls Claude's `context --boundary` (amc_manage.py:314-330), so removing it breaks Codex↔Claude transition until Codex adapts (V) |
| Touches test_restart.py:268-278 | correct | the test is at 267-279 (V) |

## 3. What the audit missed
| Item | Where | Lines | Purpose | Incident? | If removed |
|---|---|---|---|---|---|
| `WINDOWS` constant | amc_host.py:52 | 1 | none | — | nothing (V) |
| `context_window` saved in the snapshot | statusline:73 | 1 | "the page can show" (docstring 6) | no reader anywhere (grep) | test_amc_statusline.py:37 edits (V) |
| Old-snapshot `time` fallback | amc_host.py:485-487 | 2 | snapshots from before per-window `observed` (2026-11-03) | none. Such a snapshot is older than 600 s, so stale anyway | nothing (V logic) |
| ISO branch of the status line's `_epoch` | statusline:39-43 | 5 | `resets_at` as text | Claude Code writes ints (real snapshot) | nothing seen (I) |
| Unreadable-index fallback in `_lap_sessions` | amc_host.py:362-363 | 2 | keep `usage` running on a broken index | no named incident | usage fails with the index error (V) |
| `parentAgentId` chain | amc_host.py:213-222 | ~8 | stage of a subagent spawned by a subagent (v1.2 stage agents) | 1 of 974 meta files on this machine has it; no `amc:amc-stage` left | a nested subagent counts as "session" (V) |
| The hook's reply re-validated | amc_context.py:260-266 | 7 | checks the shape our own hook returns; Codex re-checks it too (amc_manage.py:326-329) | none | nothing (V) |
| Torn-marker refusal in `_boundary` | amc_host.py:666-667 | 2 | refuse on unreadable `amc-runs` marker | `cmd_mark` writes atomically (amc_check 1565-1572) | a torn marker would read as pending, not as an error (V) |
| Claude `_boundary` duplicates Codex's `boundary()` | amc_host.py:660-678 vs codex amc_manage.py:289-294 | ~19 | same two checks: unmerged markers, brief worktrees | none | Codex's transition keeps its own check (V) |
| `_clean_main` Git-state loop | amc_context.py:274-277 | 4 | merge, rebase, cherry-pick in progress | none. A rebase leaves HEAD detached (fails the `main` check); a staged merge or pick shows in `status --porcelain` | a clean, unstaged merge state would slip through (I) |
| Start's legacy guards and legacy hand-over | amc_context.py:308-312, 319, 327-337 | ~18 | a legacy project (project-a, project-p) starting deliverable 2; snapshot of the old handoff | never happened. Today's start was a fresh nested d0001 | legacy projects cannot start a second deliverable without a move (V) |
| AGENTS.md block and its marker guards | amc_context.py:342-361 | 20 (guards 5) | write the active deliverable into the project's AGENTS.md | ran once today. Origin 9ff7fe2a, a review fix, no field incident | `context` and the pointer file still give the paths (I) |
| Overwrite guard | amc_context.py:366-367 | 2 | refuse if a new deliverable's files exist | none | a reused slug path would be overwritten (I) |
| `usage_status` on every `status` | amc_check 1427 → amc_host.py:597-607 | — | page token tables | B10 measured 2.45 s of project-a's 3.4 s status; compact drops it (B10 approved, not built) | page loses token tables (V) |
| Procedure forbids a shell variable for `<check> stage` (session.md:218-219), while `CHECK_CALL` parses variables (amc_host.py:128-133, run 3) | both | — | two defences for one case | run 3 named | either alone suffices (I) |
| Deliverable change made `status` git-heavy | `Source._path` + per-ref index lookups | — | — | B10 plan: project-a `status` 348 Git calls before the deliverable change, 1,053 at review, 932 now, on a project with no index | (V, from the record) |

## 4. Cost by premise (approximate lines)
| Premise | Code | Tests | Where |
|---|---|---|---|
| (a) Several deliverables: index, ids, nested paths, resolver | ~100 amc_context, ~5 amc_host | ~195 | parse/render/index/contexts/resolve/`context_for_path`, nested branches of `Context`, start's id, index and nested writes, AGENTS.md block; test_deliverables a-tests, test_host_layer `Deliverables` minus one |
| (b) Start transaction: journal, recover, abandon, reserved ids | ~205 (167 journal proper + `locked` and `_write`), plus ~20 in amc_check | ~70 | amc_context.py:188-248, 279-290, 362-371, 375-510; test_deliverables 58-74, 237-276; test_restart 267-279 |
| (c) Index guards and history validation | ~55 amc_context (plus ~37 in amc_check) | ~64 | `safe_path`, `_unique`, parse guards, intake-missing, start's guards; tests 118-137, 206-224, 278-305 |
| (d) Host takeover: boundary, pending intent, withdrawal, `context --boundary` | ~95 (51 amc_host, ~30 amc_context, ~13 amc_check) | ~355 | test_takeover 280, test_usage `Boundary` 56, test_deliverables 226-235, test_host_layer 99-107 |
| (e1) Usage gate (ok / fits / stop) | ~210 amc_host + the status line | ~220 + 129 | `read_windows`, `_estimate`, `cmd_budget`, Codex weekly reader, time helpers; `BudgetCommand` 157 + fixture share |
| (e2) Usage reporting (by stage, role, model, deliverable; Codex laps) | ~300 amc_host (by deliverable ~60) | ~280 | 124-278, 315-343, 356-466, most of 597-607; `UsageCommand` 151, `DeliverableAttribution` 94, `StatusUsage` 10. Outside: `cmd_stage`, stage-marker steps in session.md:216-220 and intake.md:4-6, demo audit.py |
| (f) Status line | 136 (all feeds the gate) | 129 | 1 unread field, 5 ISO lines, 7 "updated" lines (B38) |
| (g) `codex-meta` | ~34 | 32 | `cli_version` 3 lines |
| (h) Other | ~10 | — | `WINDOWS`, hidden options ~8, `controller` flag (Codex) |

About 300 of amc_host's 717 lines parse transcripts and session files: Claude ~165, Codex ~85, `codex-meta`'s reader 23 (V, by function ranges). The gate reads no Claude transcript at all: `cmd_budget` uses only the status-line snapshot, the ledger and Codex's newest rate limit (V, amc_host.py:537-594).

## 5. Floors
(i) **Successive deliverables in `docs/deliverables/<id>-<slug>/`, a start is one commit, no journal, recover, abandon, guards, boundary or takeover.** amc_context.py ≈ **130-150 lines** (from 518): constants ~15, minimal parse and render ~17, `Context` ~40 (the implicit legacy layout stays, since project-a, project-p and project-v have no index), index/contexts/resolve/`context_for_path` ~20, a `start` function ~45-65 (clean main, prior complete, next id, writes index, intake, pointer and handoff, one commit; +20 with the AGENTS.md block, +12 with the legacy hand-over). Tests: test_deliverables ≈ **140** (from 308), test_takeover **0** (from 280), test_usage `Boundary` 0. It rests on: the run lock covering the start (no lock of its own); Codex calling the function instead of `Lifecycle.start`; no check for unfinished briefs at start, or ~8 lines that read the markers directly (I).

(ii) **Usage keeps only what the gate needs.** amc_host.py ≈ **300** (≈ 350 if the boundary hook stays), from 717: header ~30, time and JSON helpers ~45, Codex weekly reader ~30, `read_windows` ~37, `_read_log` + `_estimate` ~23, `cmd_budget` ~56, `codex-meta` ~34, `usage_status` cut to the windows ~6, `register` ~15, blank lines. amc_statusline.py ≈ **120**. Tests: test_usage ≈ **290** (from 652: `BudgetCommand`, `CodexMeta`, fixtures), test_amc_statusline ≈ **120**. It rests on: RULE-32's "token use per stage, role and model … shown with the project's progress" being dropped or narrowed; the page keeping only the window meters; `stage` markers and audit.py going too (I).

## 6. The usage gate
- **Inputs (V):** Claude's five-hour and weekly windows come from `~/.claude/amc-usage.json`. A window counts only if its `observed` is under 600 s old and its `resets_at` has not passed. Codex's weekly window is the newest rate limit in the last 20 Codex session files, account-wide, and counts only if it has not reset; there is no age limit on it (amc_host.py:500-506).
- **Defaults (V, claude/defaults.json:5-6):** maxima 90 / 95 / 95; `default_spawn_pct` 0.75, `default_lap_pct` 1, `save_reserve_pct` 3.
- **Estimate (V, 514-534):** per kind, role and window, the ratio of sums of the % moves from each admitted record of that role to the next record of any kind. Pairs that cross a reset, go down, last over 5 h or have no readable time are skipped. The default holds until 10 launches are measured. The ledger is per repository (`.git/amc-usage-log.jsonl`), so every new project starts on the defaults.
- **Decision (V, 562-594):** the largest k ≤ n with pct + est·k + reserve < max on each checked window; the smallest k over windows wins. 0 → `stop` (exit 1); k < n → `fits k of n`; an unknown window is reported, never a stop. Every call appends a ledger record.
- **Accuracy evidence:** docs/supporting/launches-and-usage/plan.md:40-54. The old formula refused 26 project-a writers from one +4 pair, and made a Codex lap "39.5%" from a 59 h pair; the replay says the new formula fixes both. My replay of the current formula (V): project-a per launch on five-hour: writer 0.77, checker 0.87, builder 2.57, design writer 2.07; a Codex lap 0.19% of the week. This repo: a Codex lap 1.09% (11 laps, learned), scout 1.33% (6, still default). So on a new project the defaults under-estimate builders about 3.4x and design writers 2.8x until 10 are measured (I). Readings are whole percents, and a move includes everything else the account did meanwhile (I).
- **Real use since B5's change (2026-11-19), V:** only this repo, 22 records: 12 Codex laps admitted; 8 refused at Codex weekly 96-98% (correct stops); 2 scout batches of 6. `fits k of n` has never fired in either ledger (0 records with `asked`). project-a's ledger ends 2026-11-12, before B5, so B5's "not yet seen: project-a's next run shows it" (BACKLOG.md:232) still stands.

## 7. Tests
| Class | File:lines | Lines | Serves | Verdict |
|---|---|---|---|---|
| `Takeover` (8 tests) | test_takeover.py:28-277 | 280 | (d) | only for code that would go. Runs Codex's `amc_manage.py transition` as a subprocess, and fails without codex/ (32). The two "missing or wrong source" tests (193, 268) repeat each other after `nest()`; `codex_source_cases` runs twice |
| `Boundary` | test_usage.py:499-554 | 56 | (d), S15 | the refusal at 543-545 duplicates test_takeover.py:182-185 |
| `DeliverableAttribution` | test_usage.py:556-649 | 94 | (e2) S34 | only for S34 |
| `UsageCommand` | test_usage.py:155-305 | 151 | (e2) | keeps a v1.2 "stage agent" case (164) |
| `BudgetCommand` | test_usage.py:307-463 | 157 | (e1) | needed. The project-a pair (370) and the 59 h pair (380) are named incidents |
| `CodexMeta` | test_usage.py:466-497 | 32 | (g) | pins `cli_version` (481, 486) |
| `StatusUsage` + fixtures | test_usage.py:1-153 | ~150 | shared | the hidden options in `paths()` (143-145) |
| `Deliverables` b-tests | test_deliverables.py:58-74, 237-276 | ~56 | (b) | only for code that would go |
| `Deliverables` c/d-tests | test_deliverables.py:118-137, 206-235, 278-305 | ~74 | (c), (d) | only guards |
| `Deliverables` a-tests, `ScopedProcedures` | test_deliverables.py:16-56, 76-116, 139-204 | ~150 | (a) | 175-186 also rests on the readiness policy |
| `Deliverables` | test_host_layer.py:94-146 | 53 | (a), (d) | substring checks on prose and HTML (99-107, 130-138): weak |
| `Statusline`, `Install` | test_amc_statusline.py | 129 | (f) | sound. 106-117 pins the vendor-split fix |

Totals (V): code 1,371; tests 1,673. Tests that exist only for code under premises (b), (c), (d) and (e2): about **720 lines** (test_takeover 280, `Boundary` 56, `DeliverableAttribution` 94, `UsageCommand` 151, test_deliverables ~130, test_host_layer ~9).

## Could not tell
- Whether project-a or project-p will start a second deliverable from the legacy layout. That decides the ~30 legacy lines in `start` and `parse_index`. The memory mentions "project-a's move"; I did not find what it means.
- Whether the owner ever asked for host takeover. The only words found are for repeated deliverables: "we need to allow multiple intakes and specs and see them as per deliverable rather than for the project once" (docs/supporting/codex-usage-feedback/proposal.md:20). The Claude hooks were built because "four real takeover tests in the Codex suite fail" (docs/supporting/deliverables-claude/plan.md, Context). RULE-33's "pending intent answered or explicitly withdrawn" is approved charter text. I searched only those two records for the owner's words.
- How much the AGENTS.md active-deliverable block helps agents compared with `context` and the pointer file.

## Questions only the owner can answer
1. Will a project ever switch between Claude and Codex in the middle of its life? If not, (d) goes: about 95 code lines and 355 test lines, and Codex's transition stops asking Claude.
2. Is an interrupted start rare enough that "git shows what is uncommitted" is the recovery? If yes, (b) goes: about 205 + 20 code lines and 70 test lines, and intake.md step 4 shrinks.
3. Does RULE-32's report (tokens by stage, role, model, deliverable, and Codex laps) earn its keep? Or does the gate plus the window meters do? That is about 300 code lines, 280 test lines, the `stage` markers and 2.45 s per `status`.
4. Should usage be split by deliverable now that this repo has one? With one deliverable at a time it equals the time window.
5. Will legacy projects (project-a, project-p, project-v) start a second deliverable in place, or be moved first?
6. Should the AGENTS.md active-deliverable block stay (20 lines, written for the first time today)?
7. Should the status line's install keep repointing to whichever checkout ran setup (the "updated" branch, the cause of B38)?
