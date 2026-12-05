---
type: plan
summary: Phase 5 (deliverables) - a start is one commit with no journal, recover, abandon, legacy hand-over or AGENTS.md block; the host takeover, index guards, index hash and legacy layout leave common, Claude and their texts; Codex stops its direct Lifecycle start and other calls from one Codex handoff; 8 briefs over 6 waves.
phase: 5
status: approved
ui: no
---

# Phase 5 plan: deliverables

## Approach
D = `docs/deliverables/d0001-release-3-cleanup`; CTX = `common/scripts/amc_context.py`, CHK = `common/scripts/amc_check.py`,
HOST = `claude/scripts/amc_host.py`, TD = `common/tests/test_deliverables.py`. Line numbers are at `2d72a935`, this
branch's base and HEAD (`git merge-base main HEAD`), found with `git grep -n` and `sed -n`; a brief rechecks them.

- **What goes** (spec → `## Decisions`, "Deliverables code", "No compatibility with earlier releases"):
  - Start journal: `Lifecycle`'s `journals`, `_write`, `save`, `records`, `pending`, `_committed`, `_resume`, `recover`,
    `_abandon` (CTX `:176, 184-221, 363-402, 424-500`), `_next_id`'s journal ids and reserved-ID scan (`:269-277`), the
    journal in `start` with its overwrite guard (`:350-360`); `deliverable-recover` (CHK `:829-835, 1378-1381, 1471`);
    status's `pending_starts` and `start_blockers` (CHK `:1134-1140, 1163, 1188`).
  - Legacy hand-over: `start`'s legacy checks, entry, snapshot and link (CTX `:295-301, 307, 316-321, 324-325`).
  - AGENTS.md block: CTX `:330-349`, and the block in this repo's `AGENTS.md:232-237` (`:231` stays). Only a start
    writes it and nothing reads it (`git grep -n AMC:DELIVERABLE`: CTX `:339`, TD `:163`, `AGENTS.md`, the glossary).
  - Host takeover: `Lifecycle.boundary`, `decision`, `resolve_boundary` (CTX `:240-255, 404-422, 502-508`), `start`'s hook
    call (`:304-306`); `context --boundary`, `deliverable-resolve` (CHK `:811-816, 838-844, 1371, 1382-1384, 1472`);
    HOST `:19-20, 637-679` (`_boundary`, `deliverable_boundary`); `common/tests/fixture_host/scripts/amc_host.py` (only hooks).
  - Index guards (intake → "Step 6", S33): `validate_deliverable_history`, `require_current_context` (CHK `:764-788`;
    callers `:427, 1223, 1297, 1339`), `cmd_review`'s inactive-deliverable guard (`:654-655`), `Source._path`'s symlink
    check (`:713-718`), `deliverable_states`' refusal (`:806-807`), `start`'s history call (CTX `:291`), `_unique` and
    every check in `parse_index` (`:32-78`), `render_index`'s re-parse (`:84`), `contexts`' intake check (`:143-145`).
  - Index hash and legacy layout: `Context.layout`, `index_hash`, `pin`, `as_dict`'s `indexed` (CTX `:88-128`), `index`'s
    digest (`:131-135`), the implicit legacy `d0001` (`:140-141`); the `index_hash` branches (CHK `:654, 947, 1228, 1243,
    1301, 1329, 1347`; HOST `:357-360, 575`); the legacy review root (CHK `:855`) and decision root (`:494`).
  - Texts naming any of it (rows 5 and 8), and tests that exist only for it (spec → `## Constraints`).
- **What stays.** `deliverable-start`, as `start_deliverable(root, title, slug, idea)` in CHK (row 1): the run lock
  as `locked` holds it (CTX `:223-238`, same message, pinned by phase 4's TD `:83-89`); checks of idea, one-line title,
  slug (`SLUG`, at most 64), clean `main` (`:257-265`) and, with an index, that the current deliverable is complete;
  the index, the intake (`rough_idea_hash` kept: `codex/scripts/amc_run.py:717` reads it), `docs/supporting/handoff.md`
  and the deliverable's handoff, in one `git commit --only -m "intake: start deliverable <id>"`; `ContextError` and
  `as_dict()`, as `Lifecycle.start`. Also `safe_path`, `Context.base/paths/phase/branch/run_root`, `contexts`, `resolve`,
  `context_for_path`, `parse_index`, `render_index`, `INDEX`, `ID`, `PROJECT_DECISIONS`, `decision --project`,
  `deliverable_complete`, status's `deliverables` rows, the approval's active-deliverable checks (for every project),
  `_Core` for `set_host` (CHK `:100-124`; spec → `## Phases`). No row adds a guard, recovery path or fallback.
- **No deliverable yet** (one layout: `common/CHARTER.md` → RULE-18, RULE-19). From row 7 a project without
  `docs/deliverables.md` has none: `resolve` returns `None`, `context` prints `null`, `contexts` is `[]`; status gives
  `deliverable` null, `deliverables` [] and `stage` `intake`; `stage` names no deliverable, `lock take` records none;
  `decision` writes to `docs/supporting/project-decisions/` (as with `--project`); `approve`, `mark` and `review-admit`
  refuse: "No deliverable yet: intake starts one"; `review` refuses first in `review_location` (CHK `:854-866`), as
  "Path does not belong to a known deliverable" or "Review output must stay in the shared subject ledger". `parse_index`
  reads `id`, `title`, `slug`, ignores other keys (this repo's index stays readable); a start writes those three.
- **For the owner at the plan stop**, choices beyond the spec's words (now / instead / changes). (1) Now: rows 1 to 3
  keep the start's call to a host's `deliverable_boundary`, if it has one, so Codex drops its hooks in handoff 1 while
  its pin stands (`codex/tests/test_deliverables.py:137`). Instead: a Codex handoff before wave 1 drops the pin and row
  1 the call. Changes: one Codex round, not two, for four interim lines row 4 deletes. (2) Now, no incident named: the
  overwrite guard (CTX `:354-355`) goes, so a start replaces an intake or handoff already committed at its new folder
  (exploration `host-and-context-scripts.md` → `## 3. What the audit missed`, "Overwrite guard"), and Claude's hook
  (HOST `:639-675`), so a start goes ahead with unmerged brief markers or `amc/…/brief/*` worktrees, their work left out
  of the new one; the prior-deliverable check stays. Instead: keep either in `start_deliverable` (about 2 and 36 lines).
  Changes: whether the start refuses then. (3) Now: "No deliverable yet" (row 7). Instead: `resolve` raises, so
  `context` and `status` exit 1 before a first start and session.md → "Setup" needs an empty-project path. Changes:
  whether read-only commands work then. (4) Now: row 1 deletes `claude/tests/test_takeover.py`, which runs Codex's
  `transition` and the legacy hand-over (`nest()`, `:155-162`). Instead: it stays to row 4, and a Codex handoff 2
  removes `transition`. Changes: one Codex handoff, not two; from wave 1 no test switches editions, which this phase
  removes. D → `supporting/phase-5-spec-change.md`, Change 1, words the spec's Constraints bullet for this order.
- **No brief changes** `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`,
  `docs/KNOWN-ISSUES.md` or D but `D/phase-5/codex-handoff-1.md` (row 3) and the stage records (release 2 reads them).
- **Codex in step** (spec → `## Constraints`). Codex reaches common through `codex/scripts/amc_core.py`. Each shared
  call, the handoff that stops it, the brief that removes it (its `test` runs the Codex suite):

  | Codex call now (`git grep -n` over `codex/`) | Stopped by | Removed by |
  |---|---|---|
  | `check.amc_context.Lifecycle(check._Core(), root).start(…)`: `amc_run.py:712`; `test_deliverables.py:13`; `test_iteration.py:552` (to row 1's `check.start_deliverable`) | handoff 1 | row 4 |
  | the shared start's pending-intent refusal through Codex's `deliverable_boundary` (`amc_host.py:169`; `amc_run.py:663`), pin `test_deliverables.py:137`; `resolve_deliverable_boundary` (`amc_host.py:174`) | handoff 1 | row 4 |
  | `context --boundary`: `amc_manage.py:448` (`host_boundary`, used by `transition` `:511`); `test_deliverables.py:217` | handoff 1 | row 4 |
  | `require_current_context`: `amc_assets.py:21, 43`; `amc_review.py:663`; `amc_run.py:221, 660, 773`; `amc_sites.py:241`; `test_deliverables.py:165`, pin `:174` ('Deliverable context changed') | handoff 1 | row 6 |
  | a context's `.index_hash`, `.pin`, `.layout`: `amc_assets.py:54`; `amc_host.py:142`; `amc_manage.py:176, 244, 339`; `amc_questions.py:140`; `amc_review_records.py:53`; `amc_review_session.py:433`; `amc_run.py:296, 662, 664, 666, 668, 713`; `amc_state.py:246, 249, 267`; `test_deliverables.py:49, 55, 56, 80, 91, 95, 138, 165, 166, 197, 209, 212, 246, 340`; `test_iteration.py:554` | handoff 1 | row 7 |
  | a deliverable without an index (the legacy `d0001`): C4's lines, fixtures in 10 test files | handoff 1 | row 7 |
  | Claude's `test_takeover.py` runs Codex's `amc_manage.py transition` | — | row 1, before handoff 1 |
  | `_Core()`: only the three `Lifecycle` calls above; `_Core` stays (`set_host`) | handoff 1 | — |

  Codex starts on handoff 1 only when waves 1 and 2 have merged to `amc/d0001/phase-5`, no Claude brief is building and
  `git status` is clean; wave 3 starts only once Codex's change is committed there, meets the handoff's end and `git
  status` is clean (spec → `## Constraints`; risks → `## 7. Shared resources`). Merged = `grep -L '^status: merged'
  D/phase-5/wave-1/*.md D/phase-5/wave-2/*.md` prints nothing; none building = `git worktree list` shows only the main
  checkout and `git branch --list 'amc/d0001/brief/*'` is empty (release 2's `stages/build.md` → `## Waves`, step 6).
  Codex tests against common as wave 2 leaves it, rows 4, 6 and 7 only as the handoff words them; if row 6's or 7's
  Codex suite fails, the spec's Constraints apply (a blocker: the owner chooses a fix brief or a Codex handoff 2).
- **Tests that pin what a row changes** (`grep -rn` over `common/tests`, `claude/tests`, `tools`, `codex/tests` for each
  name and message) are in its files. Read and kept passing: both editions' `test_host_layer.py` and
  `test_common_layer.py` resolve every `` `<file>.md` → "<heading>" ``, so no row changes a `##` heading (`pbbm/SKILL.md:14-15`
  cites "Deliverable boundary"); `test_common_layer.py:19-22` bars host-only words from `common/reference`;
  `test_amc_check.py:546-556` wants `context` to print an `id`. No Codex test imports a common test (`git grep`).
- **Leftover check.** Each brief's last step, after its suites: its searches over its own files return only the lines
  below, and the rows' new test lines that name a removed thing to show it gone. Row 8 runs S1 to S5 over A and C1 to
  C4 over `codex/` as commands in its `test`, the stay-lines filtered by file and fixed string (it also lists, not failing, `codex/` key reads of `layout` and `index_hash` and the README's `context [--boundary]`). A hit outside a brief's
  files goes in `unsettled:`. A = `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`; S1 to S4
  with `git grep -n -i -E`, S5 and C1 to C4 with `-E`; each pattern is one line, wrapped here.
  - S1 (rows 1, 5, 8), `amc-deliverable-starts|deliverable-recover|AMC-Deliverable-Transaction|amc-deliverable-recovery|
    start-recovery|start_blockers|pending_starts|legacy-d0001-handoff|AMC:DELIVERABLE|reserved_id|_abandon|interrupted
    start|start transaction|the transaction|start journal|\.recover\(|\.pending\(\)`: 64 in 11; after, `docs/GLOSSARY.md:10, 33`.
  - S2 (rows 4, 5, 8), `deliverable_boundary|resolve_boundary|deliverable-resolve|--boundary|brief-recovery|
    amc-deliverable-withdrawal|pending intent|takeover|host transition|withdraw|state: recorded` (C27): 73 in 13; after, `docs/GLOSSARY.md:21`.
  - S3 (row 6), `validate_deliverable_history|require_current_context|_unique|Committed deliverable path is a symlink|
    Indexed intake is missing|Deliverable context changed|historical deliverable is not complete|inactive deliverable|
    IDs, layouts and slugs are immutable`: 19 in 3; none after.
  - S4 (rows 5, 7, 8; row 4 its last two names), `index_hash|index hash|\.pin\b|\.layout\b|'layout'|"layout"|\blegacy\b|unindexed|dv\.indexed|
    'indexed'|Lifecycle|_Core\(\)`: 79 in 16; after, CHK's `module.core = _Core()` (`set_host`), `common/tests/
    test_common_layer.py:67` ("Under legacy"), `claude/tests/test_host_layer.py:190`, `docs/GLOSSARY.md:26, 27`.
  - S5 (rows 2, 5, 7, 8), `docs/(spec\.md|risks\.md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|
    amc/phase-|amc/brief/phase|amc-runs/phase|"amc-runs" / f"phase`: 99 in 11; after, `docs/GLOSSARY.md:27`, rows 1 and 7's legacy tests.
  - C1, `Lifecycle|_Core\(\)|require_current_context|'--boundary'|\.index_hash\b|\.pin\b|\.layout\b`: 43 in 12; 0 after.
  - C2, `deliverable_boundary|resolve_deliverable_boundary|host_boundary|def transition|manage\.transition|'transition'`:
    43 in 7; after, only lines Codex's plan names.
  - C3 (C24), `-i "index hash|deliverable-recover|deliverable-resolve"`: 18 in 17 (`git grep -n -i "index hash" -- codex`:
    16, as C24 counted at 2315859b; plus `codex/README.md:235-236`); 0 after.
  - C4, S5's pattern over `codex/scripts codex/tests`: 106 in 13; after, only lines Codex's plan names, none an unindexed deliverable.
- **Checks.** Every brief runs the spec's `checks` with `TMPDIR` in `~/Projects/amc-probes/<its title's kebab-case
  name>/`, removed after (`AGENTS.md` → `## Commands`); its `test` states the folder is outside the worktree, is valid
  bash joined with `&&`, and removes the folder last keeping the exit status (phase 4's gate findings). Rows 1 and 4
  to 8 also run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` (spec → `## Checks`).
- **Size.** Each row is one builder's task; its brief fits 150 lines. Row 1, the largest, deletes about 260 lines of
  CTX, `test_takeover.py` (280) and nine TD tests, and adds about 50 lines and six tests. The guards (row 6, about 70
  lines out) and the hash, legacy layout and "No deliverable yet" (row 7) are two briefs: one would be two tasks.

## Waves
### Wave 1
Rows 1 and 2 in parallel; they share no file. Row 1 holds the start and its tests; row 2 only fixtures, valid against
the code as it is. Neither removes a name Codex calls; the Codex suite passes on both.
1. **Make the deliverable start one commit**:
   - CHK: `start_deliverable` as Approach → "What stays"; until row 4 it holds `amc_context.Lifecycle(_Core(),
     root).locked()` and, only when `_hook('deliverable_boundary')` is set, refuses on `.boundary(current)`'s pending
     items; until row 6 it calls `validate_deliverable_history` and `deliverable_states`. `cmd_deliverable_start` calls
     it; `deliverable-recover`, `pending_starts` and `start_blockers` go.
   - CTX: `Lifecycle` keeps `__init__` (no `journals`), `locked`, `boundary`, `decision`, `resolve_boundary` and a `start`
     returning `self.core.start_deliverable(self.root, title, slug, idea)` for Codex until row 4; the journal, recover,
     abandon, `git`, `_clean_main`, `_next_id`, legacy hand-over and AGENTS.md block go, with imports left unused.
   - `git rm claude/tests/test_takeover.py`. TD: `decision`, `interrupt_start` (`:59-75`), the AGENTS.md (`:154-175`),
     legacy (`:190-216`) and journal (`:239-278`) tests go; `self.life.start` becomes `amc.start_deliverable`; in `:228-237`
     `pending()` goes, `boundary` is patched on the class and, with `_hook` giving `None`, the start gives `id == 'd0001'`.
   - New tests, expected values written out: (a) `start_deliverable(root, 'First', 'first', 'idea')` adds one commit,
     subject `intake: start deliverable d0001`, files exactly `docs/deliverables.md`, `docs/supporting/handoff.md`,
     `docs/deliverables/d0001-first/supporting/intake.md` and `…/supporting/handoff.md`; `git status --porcelain` empty;
     no `.git/amc-deliverable-starts`; (b) a committed `AGENTS.md` `Owner\n<!-- AMC:START -->\nx\n<!-- AMC:END -->\n`
     is byte-identical after and not in that commit; (c) no index, and committed by literal path as TD `:190-195` has
     them `docs/supporting/intake.md` `status: done`, approved `docs/spec.md`, `docs/phase-{1,2}/closeout.md` and
     `docs/supporting/handoff.md` (today's start then writes the snapshot: CTX `:295, 318-321`): the start gives `d0001`,
     and no `docs/supporting/legacy-d0001-handoff.md` exists; (d) `run('deliverable-recover', '--root', root,
     '--transaction', 'a'*32)` raises `SystemExit` 2, and `project_status(root)` has no `start_blockers` key; (e) a
     start of `Second` after `First` raises `ContextError` matching "unfinished", HEAD unchanged (TD `:215`); (f) slugs
     `'../escape'`, `'/absolute'`, `'x'*65` each raise `ContextError`, `git status --porcelain` empty (TD `:303`).
2. **Move the test fixtures to the folder-per-deliverable layout**:
   - `common/tests/test_amc_check.py`: a helper writes `docs/deliverables.md` as literal text (`type: deliverables`, a
     summary, one `amc-deliverables` block `{"version": 1, "active": "d0001", "entries": [{"id": "d0001", "title":
     "Fixture", "layout": "nested", "slug": "fixture"}]}`) and `D1/supporting/intake.md`, D1 =
     `docs/deliverables/d0001-fixture`; `GitRepo.setUp` calls it before its base commit. Every path S5 finds moves under
     D1 (branch `amc/d0001/phase-1`, markers `.git/amc-runs/d0001/phase-<N>`), with the values the tests expect; so do
     `ApproveCommand`'s paths S5 misses, which the indexed guard (CHK `:1228`) rejects: `plan.md`, `draft.md`, `done.md`,
     `rev.md`, `missing.md`, `glossary.md`, `log.md`, `gone.md`, `a.md`, `b.md`, `c.md` (`:954-1007`, `:983`'s list too;
     `body.txt` stays); the admissions `:819, 844, 886` gain `"deliverable": "d0001"` (CHK `:947`). `StatusCommand`'s
     walk, open-intake and compact tests call it before their first record (`:631, 684, 704`), earlier steps keeping no
     index; the compact test's handoff and expected path (`:704-706`, not S5's) become `D1/supporting/handoff.md` (CHK
     `:1192`). Behavioural assertions and TD's imports (`amc`, `FIXTURE`, `SPEC`, `run`) stay.
   - `claude/tests/test_usage.py`: `UsageCommand` writes the helper's two files as literal text in `self.root`, and its
     lap (`:166-167`) under that D1; in `DeliverableAttribution` (`:624-646`) the legacy entry becomes `{"id": "d0001",
     "title": "First", "layout": "nested", "slug": "first"}`, its lap moves under `docs/deliverables/d0001-first/`,
     which gains `supporting/intake.md` (CTX `:143-145` wants one per nested entry); expected values unchanged.
   - S5 over both files then finds only `test_usage.py:539, 540, 542` (`Boundary`, row 4's). Replay at HEAD's code, both
     files copied under `docs/supporting/temp/` (`TMPDIR`, `GIT_CEILING_DIRECTORIES` there), `unittest discover` per suite:
     index alone, 29 of 98 (26 of `GitRepo`'s 46) and 2 of 27 fail; the text lap 2 reviewed, 2 and 1; this row, 0.

### Wave 2
Row 3 alone, after wave 1 merges (the handoff describes common as wave 1 leaves it); then Codex ("Codex in step").

3. **Write Codex handoff 1** (`D/phase-5/codex-handoff-1.md`, `type: log`, phase 4's shape), counts re-measured at its base:
   - the start and wave-3 conditions with their commands; Codex runs the start's before it writes and, if one fails,
     does not start and says so; it writes only in `codex/` and its own `docs/supporting/<work>/` folders;
   - one checkable end: C1 and C3 return nothing, C2 and C4 only lines Codex's plan names; the Codex suite (Approach →
     "Checks") passes at Codex's commit on `amc/d0001/phase-5`, `git status --porcelain` empty; nothing changed in
     `common`, `claude`, `tools`: `git diff --stat <HEAD before Codex writes>..HEAD -- common claude tools` is empty;
   - by name and behaviour, what row 1 changed and rows 4, 6 and 7 remove (Approach → "What goes", "No deliverable yet"):
     `check.start_deliverable(root, title, slug, idea)` is the start; a start calls no host hook; a context has only
     `id`, `title`, `slug`, `as_dict()` those and `base`, `paths`, `run_root`; `review_admission` always has `deliverable`;
   - Codex's calls and pins to stop: the table's rows, C1's 43, C2's 43, C4's 106 lines; Codex drops its side of the
     host takeover (hooks, `transition`, `amc_host.py:160`) and, of `Controller.recover` (`amc_run.py:330-403`; D →
     `phase-4/codex-handoff-1.md` → `## 5. What stays`), only the host transition's `require_transition_finished` (`:331`,
     `amc_state.py:230-237`, reads `amc-transition.json`; `codex/scripts` has no start journal), as its plan judges; the
     rest, its call (`:753`) and tests stay: run recovery (checkpoint, expired questions, workers, stale lock, dirty work)
     and saved-answer replay (`git grep -n '\.recover(' -- codex`: 22 in 5 files; pin `test_questions.py:320-329`); texts:
     "index hash" (C24; `git grep -n -i "index hash" -- codex`'s 16 lines by file: `codex/GLOSSARY.md:17`, four agents,
     ten skills, `codex/templates/handoff.md:8`), `codex/README.md:235-237`;
   - what stays: Approach → "What stays", and `deliverable_context(root, ref, deliverable)`;
   - a count or line that differs, a part Codex cannot finish, and each Codex call it keeps that reads an entry's
     `layout` key or a missing index (a C4 line it keeps) go in `unsettled` when it hands back.

### Wave 3
Rows 4 and 5 in parallel, after Codex's change; they share no file. Each first checks the wave-3 condition: its base
holds a commit after row 3's merge that changes `codex/` (`git log --oneline <row 3's merge>.. -- codex`); C1 and C3
return nothing; `git worktree list` shows the main checkout and no worktree but rows 4 and 5's (the build stage →
`## Waves`, step 1, makes both), W = `<git-common-dir>/amc-worktrees/d0001`: `W/phase-5-remove-the-host-takeover-and-the-
lifecycle-class`, `W/phase-5-remove-the-removed-deliverables-code-from-the-common-texts-and-guides`; `git -C <main
checkout> status --porcelain` is empty. If one fails, it edits nothing and says so in `unsettled:`.

4. **Remove the host takeover and the Lifecycle class**:
   - CTX: `class Lifecycle` goes. CHK: `start_deliverable` takes the run lock itself (`O_EXCL` on `<common
     dir>/amc-run.lock`, same message, as `locked`) and calls no hook; `cmd_context` prints
     `deliverable_context(root).as_dict()`; `--boundary`, `cmd_deliverable_resolve` and its parser go; `_Core()` is then
     only in `set_host`. HOST `:19-20, 637-679` go, and `_require_common` if unused; `git rm` the fixture host's
     `scripts/amc_host.py` (leaving `defaults.json`, as `test_amc_check.py:2-3` says).
   - Tests: `test_usage.py` → `Boundary` (`:506-552`) and `test_host_layer.py:98-106` go, its class docstring (`:94-96`)
     loses the boundary; TD's hook test and `Lifecycle` import go. New, expected values written out: `run('context',
     '--root', root, '--boundary')` and `run('deliverable-resolve', '--root', root, '--decision', 'x.md')` raise
     `SystemExit` 2; with `amc._hook` patched to give a function raising `AssertionError` for `deliverable_boundary`
     (`None` for other names), `start_deliverable` gives `id == 'd0001'`; `hasattr(amc_context, 'Lifecycle')` is false;
     `"def deliverable_boundary"` is not in HOST.
5. **Remove the removed deliverables code from the common texts and guides**, headings unchanged:
   - `common/reference/session.md` → "Setup" (`:20-57`): `<deliverable-root>` is `docs/deliverables/<id>-<slug>`,
     `<branch-root>` `amc/<id>`, `<worktree-root>` `<git-common-dir>/amc-worktrees/<id>`; pin `id` for the run; before the
     first deliverable `context` prints `null` and only `amc:intake` runs. The legacy, `index_hash`, changed-index and
     migration sentences, "host transition, start recovery and withdrawal", "once indexed", and the tree's
     `legacy-d0001-handoff.md`, `start-recovery/`, "layout" and "legacy d0001 stays above" go.
   - `common/reference/stages/intake.md`: `:19-20` reads "Resume/Stop leave the input in a project decision record
     (`<check> decision --project`)" (C27): `state: recorded` is Codex's own (`codex/scripts/amc_run.py:676`; `git grep
     -l stages/intake -- codex`: none), a pending revision goes with pending intent. Step 4 (`:22-33`): the start checks
     clean `main` and the previous deliverable complete, and commits index, intake and both handoffs at once; if
     interrupted, `git status` shows what it wrote. It takes the run lock and fails "Project run lock is held" while any
     run, this one included, holds it (session.md → "The loop", step 4): release this session's idle lock before it,
     take it again after success; never release another run's. The pending-intent, `deliverable-recover`, legacy-draft
     and start-transaction sentences go; `:41` "The transaction does this" reads "The start does this".
   - `common/reference/settings.md:67` `docs/spec.md` → `<deliverable-root>/spec.md`; `:76` loses "boundary recovery and
     transition choices". `common/GLOSSARY.md:68` loses "index hash, ".
   - `AGENTS.md`: "Deliverable boundary hooks" (`:217-229`) and the block (`:232-237`) go; `:246-247` reads
     "`<deliverable-root>` below is its `base`, `docs/deliverables/<id>-<slug>`."
   - S1, S2, S4, S5 over its files then return nothing.

### Wave 4
Row 6 alone, after rows 4 and 5: it shares CTX, CHK and TD with rows 1 and 4.

6. **Remove the index guards** (Approach → "What goes"):
   - CTX: `_unique` and `contexts`' intake check go; `parse_index` finds the block and loads its JSON (`ContextError`
     when either fails); `render_index` only renders. CHK: the guards go; their four callers read
     `deliverable_context(root)`; `start_deliverable` drops its history and states calls.
   - Tests: TD `:218-226, 280-286, 298-307` go (the slug cases live on in row 1's (f)). New: `hasattr` is false for
     `amc.validate_deliverable_history`, `amc.require_current_context` and `amc_context._unique`;
     `parse_index(render_index(v)) == v` for a `v` whose entry has `'extra': True`.

### Wave 5
Row 7 alone, after row 6: it shares CTX, CHK and TD with rows 1, 4 and 6, HOST with row 4, and both fixture files with
row 2. Each `index_hash` branch tells an indexed context from the legacy one, so the hash goes with the legacy layout.

7. **Remove the index hash and the legacy layout**:
   - CTX: `Context(id, title, slug)`, one form each of `base`, `branch`, `run_root`, no `pin`, `as_dict` as row 3's
     handoff gives it; `index` returns the value; `contexts`, `resolve` as Approach → "No deliverable yet"; no `hashlib`.
   - CHK: `active_context(root)`, raising "No deliverable yet: intake starts one", for `approve`, `mark`,
     `review_admission`; the `index_hash` branches become unconditional (`deliverable` is `context.id` in markers, the
     lock and the admission); `review_location` takes only `docs/deliverables/<id>-<slug>/supporting/reviews`; the
     legacy decision root and docstrings (`:16`, `:956`) go; `project_status` and `compact_status` handle no
     deliverable; `start_deliverable` writes entries as `id`, `title`, `slug`.
   - HOST: `_lap_sessions` keys each ledger by `c.id`, with no legacy ledger (`:353-360`); `cmd_budget` records
     `deliverable` when a context exists (`:572-575`).
   - Tests: `"layout": "nested"` leaves the fixtures of `test_amc_check.py` and `test_usage.py`. New, expected values
     written out: (a) in a fresh repository `context` prints `null`, status has `deliverable` `None`, `deliverables`
     `[]`, `stage` `intake`, and after `context` and status `git status --porcelain` is unchanged, no `docs/deliverables.md`;
     `decision` prints a path matching `^docs/supporting/project-decisions/\d{8}T\d{6}Z-x\.md$`; `mark 1 a building`
     and `review-admit --subject spec --lap 1` exit 1 with "No deliverable yet"; (b) after a start,
     `set(deliverable_context(root).as_dict()) == {'id', 'title', 'slug', 'base', 'paths', 'run_root'}` and the
     index's entry is `{"id": "d0001", "title": "First", "slug": "first"}`; (c) with committed `docs/spec.md`
     (approved) and `docs/phase-1/closeout.md` and no index, status `deliverable` is `None` and a start gives `d0001`
     at `docs/deliverables/d0001-next`, `docs/spec.md` unchanged. Each failing Codex test goes in `unsettled:` by name.

### Wave 6
Row 8 alone: it shares `test_host_layer.py` with row 4, and its sweep needs every other row and Codex's change in.

8. **Remove the deliverables leftovers from the Claude texts and sweep the phase**, headings unchanged:
   - `claude/reference/host-claude.md`: `:89-91` keeps "names the active deliverable and lists the finished ones",
     without "In a project with a deliverable index" and the interrupted start; both clear forms (`:172, 193`) read
     `Deliverable: <id, or none>`, and `:181-182` "`id` from `<check> context` (`none` before the first deliverable)";
     "Deliverable boundary" (`:277-297`) keeps only that this host saves nothing between runs outside its committed
     records, that an interrupted review lap is run again, and the `next_deliverable` paragraph; `:305`'s legacy clause
     and `:374`'s "and the deliverable boundary hook" go.
   - `claude/templates/progress.html` (`:585-606`): the panel shows when `s.deliverable` is set; the blockers go.
     `claude/templates/project-agents.md:16-17` reads as `AGENTS.md:246-247` after row 5;
     `claude/agents/amc-builder.md:40`'s example is `docs/deliverables/d0001-news/phase-1/wave-2/fetch-feeds.md`;
     `claude/AGENTS.md:35` loses "and the deliverable boundary hook (root `AGENTS.md`)", `:107-109` names only
     `amc/<id>/phase-1` and `amc/<id>/brief/phase-<N>/<slug>`.
   - `claude/tests/test_host_layer.py`: `:111` counts `"   Deliverable: <id, or none>\n"`; `:134` drops
     `"s.start_blockers"`, and the test asserts `"start_blockers"` and `".indexed"` are not in the page; `:116-123`
     asserts no line of those files matches `fixed`.
   - Then S1 to S5 over A and C1 to C4 over `codex/` (Approach → "Leftover check"), as commands in its `test`, which also lists `codex/` key reads of `layout` and `index_hash` and the README's `context [--boundary]`.

## Briefs
| Wave | Title | Files |
|---|---|---|
| 1 | Make the deliverable start one commit | common/scripts/amc_context.py, common/scripts/amc_check.py, common/tests/test_deliverables.py, claude/tests/test_takeover.py |
| 1 | Move the test fixtures to the folder-per-deliverable layout | common/tests/test_amc_check.py, claude/tests/test_usage.py |
| 2 | Write Codex handoff 1 | docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md |
| 3 | Remove the host takeover and the Lifecycle class | common/scripts/amc_context.py, common/scripts/amc_check.py, claude/scripts/amc_host.py, common/tests/fixture_host/scripts/amc_host.py, common/tests/test_deliverables.py, claude/tests/test_usage.py, claude/tests/test_host_layer.py |
| 3 | Remove the removed deliverables code from the common texts and guides | common/reference/session.md, common/reference/stages/intake.md, common/reference/settings.md, common/GLOSSARY.md, AGENTS.md |
| 4 | Remove the index guards | common/scripts/amc_context.py, common/scripts/amc_check.py, common/tests/test_deliverables.py |
| 5 | Remove the index hash and the legacy layout | common/scripts/amc_context.py, common/scripts/amc_check.py, claude/scripts/amc_host.py, common/tests/test_deliverables.py, common/tests/test_amc_check.py, claude/tests/test_usage.py |
| 6 | Remove the deliverables leftovers from the Claude texts and sweep the phase | claude/reference/host-claude.md, claude/templates/progress.html, claude/templates/project-agents.md, claude/agents/amc-builder.md, claude/AGENTS.md, claude/tests/test_host_layer.py |
