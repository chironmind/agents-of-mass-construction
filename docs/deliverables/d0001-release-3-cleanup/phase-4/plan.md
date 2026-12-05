---
type: plan
summary: Phase 4 (reviewer) - the Codex-only review code (review provenance and continuation, amc_review_policy.py) and the review_fallback setting leave common's scripts, texts and tests, with Context.branch(brief=) and Lifecycle's controller parameter, in 5 briefs over 4 waves, one Codex handoff before the removals.
phase: 4
status: approved
ui: no
---

# Phase 4 plan: reviewer

## Approach

D = `docs/deliverables/d0001-release-3-cleanup`. Line numbers are at `861aafe4`, this branch's base and HEAD
(`git merge-base main HEAD`), found with `git grep -n`, `sed -n` and `python3 -I` `ast` ranges; a brief
rechecks them before editing.

- **What goes** (`docs/GLOSSARY.md` → "Codex-only review code"; spec → `## Decisions`, "Reviewer"):
  - `common/scripts/amc_review_policy.py` (`select`, `receipt`, `policy_hash`, `validate_receipt`) and its
    import as `review_policy` in `amc_check.py:63`;
  - review provenance and continuation in `amc_check.py`: the sidecar read of `immutable_review_text`
    (`:562-568`), `_immutable_review_data` (`:577-589`), `validate_review_scope` (`:592-607`),
    `validate_review_session` (`:654-705`), `validate_meta`'s `revisions`, `selection` and session parts
    (`:718-737`), `render_lap`'s `bundle_hash`, `reviewed_base/head`, `review_subject`, `review_lap_limit`,
    `preferred_reviewer`, `review_route` lines (`:749-758`), `cmd_review`'s session and scope checks (`:803-809`)
    and `--reviewed`/`revisions` check (`:818-819`), not its previous-lap check (`:810-817`, kept by row 4). These are
    `core-check-scripts.md` → `## 2. The outside plan, checked at HEAD`, row "5 · list complete?" (about
    178 lines), mapped from `39b859f0` by content (`git show 39b859f0:common/scripts/amc_check.py`);
  - `review_fallback`: `common/defaults.json:4`, `validate_settings` (`amc_check.py:178, 197`), its question in
    `common/reference/settings.md` (`:21, 37-40`); the continuation paragraph and fallback route of
    `stage-common.md` → "Review lap" (`:245-257`, `:267-271`) and of the three review templates (`review-document.md:5-8`,
    `review-briefs.md:6-9`, `review-change.md:6-9`, all added by 301d8388 "qualified reviewer continuity",
    `git log -S`); the same-vendor clause of `AGENTS.md:10-12`;
  - `Context.branch`'s `brief` parameter (`amc_context.py:113-120`) and `Lifecycle`'s `controller` parameter
    (`locked` `:227`, `boundary` `:250, 256`, `start` `:292, 299, 316`), with the controller lock it skips.
- **What the Claude edition keeps.** A fresh Codex reviewer each lap and no fallback: `codex_lap_meta` writes only
  `provider`, `session_id`, `model`, `effort` (`claude/scripts/amc_host.py:615-627`), so nothing above runs in a Claude
  lap. Kept in common: `validate_meta`'s four keys, `REVIEWERS` with `"claude"` (the Codex edition's laps go through the
  shared `review`, `amc_check.py:45`), `render_lap(meta=None)`, `--reviewed`, `review-admit`, `APPENDIX`
  (`_owner_answer`, `:1061`), `_Core`, the previous-lap check, unconditional (`D/supporting/intake.md` → "Step 5 · The
  reviewer's provenance lives with the Codex edition"). No row adds a guard, recovery path or fallback.
- **Already gone** (phase 3 and earlier; `git grep -n -E "REVIEW_ROOT|readiness_policy|'review_policy'" -- codex
  common claude`: none): the spec's Codex list's `status` `review_policy` key, `readiness_policy`, `REVIEW_ROOT`.
- **The controller lock.** `controller=True` skips the flock on `.git/amc-controller.lock` in `locked` (`:233-237`) and
  hands `controller_pid` to the host hook (`:256`). Only Codex takes that lock (`codex/scripts/amc_manage.py:22-28`, held
  around the whole controller at `codex/scripts/amc_run.py:890`); no common or Claude code does
  (`git grep -n amc-controller.lock -- common claude`: `amc_context.py:233` and a listing exclusion in
  `claude/tests/test_takeover.py:123`). Codex starts a deliverable inside that lock (`amc_run.py:709`), so it can stop
  passing `controller=True` only once the flock is gone: row 2 removes it first, the parameter then only sets
  `controller_pid`, and row 5 removes the parameter after Codex's change. The run lock (`amc_context.py:238-247`) stays and
  still refuses a start during a run or a Codex host transition, which takes it too (`codex/scripts/amc_manage.py:337-339`).
  What the flock alone kept apart, a Codex controller between stages and a Claude start in another process, needs both
  editions on one project at once, the host takeover phase 5 removes (spec → `## Decisions`, "Deliverables code"). **For the
  owner at the plan stop** (risks → `## Further findings (medium)`): removing the flock is this plan's choice, beyond the
  spec's words (phase 4's line names the parameter and Codex dropping `controller=True` first; no Decision names the flock),
  pulled forward from phase 5's floor (`host-and-context-scripts.md` → "5. Floors" (i), "the run lock covering the start").
  What drops: from row 2's merge in wave 1 until phase 5 removes `Lifecycle`, no caller of `locked` takes the flock: `start`
  (`:299`, `deliverable-start`), and `recover` (`:439`, `deliverable-recover`) and `resolve_boundary` (`:515`,
  `deliverable-resolve`), which take it today with `controller=False`
  (`git grep -n -E "\.locked\(" -- common claude codex tools`: these three and Codex's own `amc_sites.py:207, 220`, another
  class). All three keep the run lock; row 2's test pins both outcomes. If the owner declines, row 2 moves after Codex's
  change, with row 5, and the waves change: wave 1 is row 1 alone; Codex keeps `controller=True` through handoff 1, as its
  controller holds the flock around that start (`amc_run.py:709, 890`) and a second `LOCK_NB` flock on another open of the
  file is refused even in one process (flock(2): the lock belongs to the open file description), so the table's
  `controller=True` row and row 3's `controller` and `locked` items move to a Codex handoff 2; wave 4 is row 2 and a row 6
  writing handoff 2, in parallel; Codex works from it; wave 5 is row 5. The closing table gains row 6, unless Codex's own
  plan stops holding its lock around that start.
- **Left for phase 5** (`deliverables`): `Lifecycle` itself (journal, `locked`, `boundary`, `start`,
  `recover`, `resolve_boundary`), Codex's direct `Lifecycle(check._Core(), …).start` call
  (`codex/scripts/amc_run.py:709`, its arguments less `controller=True`), `context --boundary` and both
  `deliverable_boundary` hooks, `cmd_review`'s inactive-deliverable guard (`amc_check.py:782-783`, an index
  guard), `AGENTS.md:217-229` ("Deliverable boundary hooks"). Rows 2 and 5 change only the lines named here.
- **Index hash.** No row removes it: `git grep -n index_hash -- common claude` gives 20 lines, none in code
  rows 2, 4 or 5 remove (`amc_check.py:782` is the index guard above). It stays for phase 5, and candidate
  issue C24 (16 Codex texts carrying "index hash") goes to phase 5's plan.
- **No brief changes** `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`,
  `docs/KNOWN-ISSUES.md` or D, except `D/phase-4/codex-handoff-1.md` (row 3) and the stage records. Release 2
  reads them while it runs and records this phase's laps with its own check script
  (`~/Projects/amc-release/common/scripts/amc_check.py`), so no row changes how this phase is reviewed.
  `docs/BACKLOG.md` stays (`check` no longer reads Touches); `docs/GLOSSARY.md` → "Codex-only review code" stays.
- **Codex in step** (spec → `## Constraints`, the sequential-handoff rule). Codex reaches the script through
  `codex/scripts/amc_core.py` (`check`, `__getattr__` `:22-23`), so `from amc_core import review_policy` reads
  `amc_check.review_policy`. Each shared call, the handoff that stops it and the brief that removes it, whose
  `test` runs the Codex suite:

  | Codex call now (`git grep -n` over `codex/`) | Stopped by | Removed by |
  |---|---|---|
  | `review_policy` via `amc_core`: `amc_preflight.py:16, 23`; `amc_review.py:18, 175, 209, 566, 598, 742, 772, 810`; `amc_review_session.py:555, 583`; `test_review_policy.py:12-38`; `test_review_sessions.py:14, 129` | handoff 1 | row 4 |
  | `immutable_review_text`, `validate_review_scope`, `validate_review_session`: `amc_review.py:339, 352, 354`; `amc_review_session.py:247, 398, 412, 616, 618` | handoff 1 | row 4 |
  | `review_fallback` from the shared settings: `amc_preflight.py:23`; `amc_review.py:730, 742, 772`; `amc_review_session.py:583, 597` | handoff 1 | row 4 |
  | `validate_meta`'s `revisions`, `selection`/receipt, `requested_binding`, `forbidden_sessions`, policy and session checks (`amc_check.py:718-737`): `amc_review.py:140, 315, 600-601, 726, 818`; `amc_review_session.py:423, 525`; pins `test_review_policy.py:191-195` (`test_forged_provider_model_or_known_author_metadata_refused`: for `provider='claude'` only this block refuses) | handoff 1 | row 4 |
  | `read_open_findings`' sidecar hash and appendix refusal (`_immutable_review_data`, `:577-589`): `amc_review.py:310, 320`; `amc_review_session.py:396, 411`; pins `test_review_policy.py:229` ('redefines') | handoff 1 | row 4 |
  | lap frontmatter common's `render_lap` writes from Codex's metadata: `amc_review.py:308, 329-333, 340`; `test_runtime.py:383`; `test_shared_runtime.py:91` | handoff 1 | row 4 |
  | `Context.branch(n, 'placeholder')`: `amc_run.py:65` | handoff 1 | row 5 |
  | `Lifecycle(…).start(…, controller=True)`: `amc_run.py:709`; `controller_pid` read: `amc_host.py:105` | handoff 1 | row 5 |
  | `_Core()`: `amc_run.py:709`; `test_deliverables.py:13`; `test_iteration.py:549` | stays (`set_host`) | — |

  Codex starts on handoff 1 only when waves 1 and 2 have merged to `amc/d0001/phase-4`, no Claude brief is
  building and `git status` is clean; wave 3 starts only when Codex's change is committed on that branch,
  meets the handoff's end and `git status` is clean (spec → `## Constraints`; risks → `## 7. Shared
  resources`). Codex checks the first as handoff 1's start (row 3), row 4 the second as its first step, by
  command: merged = every brief record in `D/phase-4/wave-1/` and `wave-2/` at `status: merged`; none
  building = `git worktree list` shows only the main checkout and `git branch --list 'amc/d0001/brief/*'` is
  empty, as the build stage removes both at a brief's merge (release 2's `stages/build.md` → `## Waves`,
  step 6; at c99a2603 both hold). Codex tests pin refusals row 4 removes, by
  `assertRaises(CheckError)` or a word ('redefines', `test_review_policy.py:229`, the only hit of
  `git grep -n -F redefines -- codex`); more reach the two `validate_meta`/`read_open_findings` rows through
  `record_lap`, `verify_lap`, `prior_lap`, `subject_scope` (`git grep -c -E "routed_fixture|self\.fallback\(\)|
  verify_lap|subject_scope|record_lap|prior_lap" -- codex/tests`: `test_review_policy.py` 26, `test_review_sessions.py`
  9, `test_deliverables.py` 7, `test_review_budget.py` 6, `test_iteration.py`, `test_runtime.py`, `test_shared_runtime.py`
  2 each). "controller or host transition" hits only `amc_manage.py:27`, Codex's own message. One handoff still
  suffices: written after wave 1, it names every behaviour rows 4 and 5 remove; its end (row 3) checks the pins.
- **Tests that pin what a row changes**, found with `grep -rn` over `common/tests`, `claude/tests`, `tools` and
  `codex/tests` for each name and phrase a row changes, are in its files. Read, not edited, and kept passing:
  - `common/tests/test_common_layer.py` → `References` and `claude/tests/test_host_layer.py` → `References`
    resolve every `` `<file>.md` → "<heading>" ``; no row removes a heading. Codex's texts cite only
    `stage-common.md` → "Approval" and "Changes to approved documents"; `codex/reference/host-codex.md:293`
    cites "Review lap" step 6, so "Review lap" keeps steps 1 to 8 and their numbers.
  - `common/tests/test_deliverables.py:17-24` counts the spec-change path in `stage-common.md` (≥1); row 1 keeps it.
  - `claude/tests/test_host_layer.py:193-198, 232, 210-216` pin `claude/CHARTER.md`'s "no fallback reviewer" and
    `host-claude.md` → "Review lap"'s "Every lap is a fresh session", "No fallback reviewer": both stay.
  - `claude/tests/test_usage.py:487` passes `codex-meta`'s output to `validate_meta`, which keeps its four keys.
  - `common/tests/test_deliverables.py:80` calls `branch(1)`; no test passes `brief=` or `controller=`
    (`grep -rn -E "controller=|brief=|\.branch\(" common/tests claude/tests`).
  - The previous-lap check: no test holds its refusal (`grep -rn "immediately preceding lap" common claude codex tools`:
    `amc_check.py:817` only); `common/tests/test_amc_check.py:483-498` (row 4's) wants "bare.md" in the refusal of a
    `--previous` without frontmatter, which the kept check's `parse_frontmatter` (`:263-272`) gives. The other
    `grep -rn -- "--previous\|previous=" common/tests claude/tests codex/tests` hits are refused first (`:781-797`), go
    with `SessionMetadata` or name lap k-1 beside `--out`; Codex's already pass it (`codex/scripts/amc_review.py:258-268`).
- **Leftover check.** Each brief's last step, after its suites: its searches over its own files return only
  the lines below. Row 5 runs S1 and S2 over the whole tree and S3 to S5 over `codex/`, once every other row
  and Codex's change are in. A hit outside its files goes in `unsettled:`. `A` = `common claude tools AGENTS.md
  CLAUDE.md docs/templates docs/GLOSSARY.md`. Each pattern is one line, wrapped here. S1 and S2 also allow the
  lines of rows 2 and 4's new tests and row 1's `assertNotIn`, which name removed keys to show them ignored or gone.
  Row 1's also allow `common/tests/test_common_layer.py` → `SessionMetadata` (`:109-167`), unchanged until row 4
  removes it: S1 17 lines, S2 4 (`:115, 132, 143, 148`), run over row 1's files at `861aafe4`; rows 4 and 5 allow none.
  - S1, `git grep -n -w -E "amc_review_policy|review_policy|validate_receipt|policy_hash|immutable_review_text|
    _immutable_review_data|validate_review_scope|validate_review_session|review_fallback|controller_pid|
    record_bytes|record_sha256|requested_binding|forbidden_sessions|policy_config|usage_snapshot|bundle_hash|
    review_scope|review_session|reviewed_base|reviewed_head|review_route|preferred_reviewer|review_subject|
    review_lap_limit" -- A`: 80 lines in 7 files now; after row 4 only
    `amc_context.py:256` (row 5's) and `docs/GLOSSARY.md:14`; after row 5 only `docs/GLOSSARY.md:14`.
  - S2, `git grep -n -i -E "fallback|continuation|continued review|retained|receipt|same-vendor|same-provider|
    switch providers|vendor switch|\bnative\b" -- A`: 73 lines in 19 files now; after the phase 12 lines in 9
    files: `AGENTS.md:227` (phase 5's); `claude/AGENTS.md:197` (clearing); `claude/CHARTER.md:17`;
    `claude/GLOSSARY.md:10`; `claude/reference/host-claude.md:78`; `claude/tests/test_host_layer.py:196, 215`;
    `common/tests/test_deliverables.py:156, 159, 238` (phase 5's); `tools/backlog.py:232`; `docs/GLOSSARY.md:14`.
    Line numbers may shift; the lines may not change.
  - S3, `git grep -n -E "\b(check|core|amc_core)\.(immutable_review_text|_immutable_review_data|
    validate_review_scope|validate_review_session|review_policy)\b|import .*\breview_policy\b|'placeholder'\)|
    controller=True|controller_pid" -- codex`: 16 lines in 7 files now, 0 after Codex's change.
  - S4, `git grep -n review_fallback -- codex`: 9 lines in 5 files now; after Codex's change only lines that
    read Codex's own setting, each named in Codex's plan.
  - S5, `git grep -n -E "\b(check|core|amc_core)\.(validate_meta|read_open_findings)\b|import .*\bvalidate_meta\b"
    -- codex`: 10 lines in 3 files now; after Codex's change none in `codex/tests`, and in `codex/scripts` only
    lines Codex's plan names, each after the Codex-owned check that does the part row 4 removes.
- **Checks.** Every brief runs the spec's `checks` with `TMPDIR` in its own folder,
  `~/Projects/amc-probes/<its title's kebab-case name>/`, removed after (`AGENTS.md` → `## Commands`); its `test`
  states the folder is outside the worktree (`.git/amc-worktrees/`). Rows 2, 4 and 5 change scripts Codex
  imports, so their `test` also runs `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`
  (spec → `## Checks`): it may run Codex's tests, never edit them or write under `codex/`. Every run of the
  Codex suite this plan names, handoff 1's end and the session's run on the phase branch before the merge
  question (spec → `## Constraints`) included, carries `PYTHONDONTWRITEBYTECODE=1`.
- **Size.** Each row is one builder's task; its brief fits 150 lines. Row 4, the largest, deletes about 130 lines
  of `amc_check.py` (the ranges above), the 40 of `amc_review_policy.py` and about 100 test lines, and adds four tests.

## Waves

### Wave 1

Rows 1 and 2 in parallel; they share no file. Row 1 holds only texts and the test that pins them; row 2
only `amc_context.py`'s lock and its test. Neither removes a name Codex calls.

1. **Remove continuation and fallback from the review texts**:
   - `common/reference/stage-common.md` → "Review lap": the first paragraph (`:245-257`) becomes its lap-3 sentence
     alone, "From lap 3, a lap reads only the earlier findings and the fix's diff, with the affected-boundary evidence
     it needs."; step 1 (`:267-271`) keeps "Check usage for one lap." and goes on with "Fill the matching template"; the
     fallback, route and vendor-switch sentences go. Steps keep their numbers; every `##` heading stays.
   - `common/templates/review-document.md:5-8`, `review-briefs.md:6-9`, `review-change.md:6-9`: the
     continuation paragraph goes but its sentence "Report missing necessary context instead of guessing.",
     a barrier against guessing, which stays as that paragraph.
   - `common/reference/settings.md`: "review fallback; " in "Which to change" (`:21`), leaving four ticks
     for "two to four options" (`:17`), and the **Review fallback** item (`:37-40`).
   - `AGENTS.md:10-12`: "and permit an independent same-vendor reviewer under the charter's reviewer rule when
     usage blocks the preferred reviewer" becomes, in words free of S2's terms: the Claude edition reviews each
     lap with a fresh Codex session and no other reviewer (`claude/CHARTER.md`); the Codex edition's reviewer route is its own (`codex/reference/host-codex.md` →
     "Review lap"). Nothing else in `AGENTS.md` changes.
   - `common/tests/test_common_layer.py` → `TemplatesFollowReviewRules.test_review_templates` (`:69-74`):
     add `"continued reviewer session"` to its `gone` tuple (`:72`).
2. **Drop the controller lock from the deliverable start** (`common/scripts/amc_context.py`):
   - `locked` (`:227-248`) loses its `controller` parameter, the open of `amc-controller.lock`, the flock and
     its refusal (`:233-237`) and the `fcntl` import; it keeps the run lock. `start` (`:299`) calls
     `self.locked()`; `start`, `boundary` and `controller_pid` (`:256`) stay until row 5.
   - New test in `common/tests/test_deliverables.py`, expected values written out: with another open file holding
     `fcntl.flock(LOCK_EX)` on `.git/amc-controller.lock`, `self.life.start('First', 'first', 'idea')` returns
     `id == 'd0001'`; with `.git/amc-run.lock` present it raises `ContextError` whose text holds "Project run lock is held".

### Wave 2

Row 3 alone, after wave 1 has merged: the handoff describes common as wave 1 leaves it. Then Codex works from
handoff 1 (Approach → "Codex in step"); wave 3 follows.

3. **Write Codex handoff 1** (`D/phase-4/codex-handoff-1.md`, `type: log`), as phase 3's handoffs are written
   (`D/phase-3/codex-handoff-1.md`), its counts re-measured at its base:
   - the start condition and the wave-3 condition above, each with its commands (Approach → "Codex in
     step"); Codex runs the start's before it writes, and if one fails it does not start and says so;
     Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders;
   - one checkable end: S3 returns nothing, S4 and S5 only lines Codex's plan names, Codex's plan names the `codex/`
     function that now raises for `test_review_policy.py`'s forged-metadata test and 'redefines' assertion,
     `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes at Codex's commit, so it passes
     after rows 4 and 5 (they run it), and that commit is on `amc/d0001/phase-4` with `git status --porcelain` empty;
   - what rows 4 and 5 remove from common, by name (S1's names and `amc_check.review_policy`) and behaviour: the shared
     `review` checks only `provider`, `model`, `effort` and `session_id` in a lap's metadata, ignores every other key,
     and writes only `reviewer`, `<provider>_session`, `reviewer_model`, `reviewer_effort` and `reviewed` in the lap's
     frontmatter; `read_open_findings` reads the lap file alone, with no `.meta.json` sidecar; `review_fallback` is not
     in common's defaults and an `amc.json` holding it fails as an unknown key; `Context.branch(number)` only;
     `Lifecycle.start(title, slug, idea)` and `boundary(context)` take no `controller` and pass no `controller_pid`;
     since row 2, `locked` takes no controller lock, so a start inside Codex's `controller_lock` is not refused;
   - Codex's calls and pins to stop: the table's rows and the tests named under it, S3's 16 lines, S4's 9 and S5's 10,
     by file and line; Codex takes the review code it still needs into `codex/`, as its own plan judges (spec →
     `## Decisions`, "Reviewer"); its `review_fallback` and `reviewer_fallback` (`codex/codex-defaults.json:12`)
     settings, its continuation and fallback texts (`codex/reference/host-codex.md` → "Review lap", `:198-201`) and
     `codex/tests/test_review_policy.py` are Codex's own;
   - what row 1 removed from the shared texts (stage-common → "Review lap" paragraph and step 1, the templates'
     continuation paragraph, settings.md's question): Codex's continued laps no longer get that text from
     common; any of it Codex still needs goes in its own area;
   - what stays: `_Core`; the direct `Lifecycle(check._Core(), …).start` call less `controller=True`,
     `context --boundary`, both boundary hooks and Codex's `Controller.recover` (phase 5's handoff); "index
     hash" in Codex's texts (C24, phase 5); `REVIEWERS`, `render_lap(meta=None)`, `review-admit`, `--reviewed`;
     `cmd_review`'s previous-lap check, now for every lap and any metadata, as row 4 gives it.
   - If Codex finds a count or line that differs, or cannot finish a part, it says so in `unsettled` when it hands back.

### Wave 3

Row 4 alone, after Codex's change.

4. **Remove the Codex-only review code from the check script**:
   - First step, the wave-3 condition (Approach → "Codex in step"): its base holds a commit after row 3's
     merge that changes `codex/` (`git log --oneline <row 3's merge>.. -- codex`); S3 returns nothing there;
     `git worktree list` shows only the main checkout and this worktree; `git -C <main checkout> status
     --porcelain` is empty. If one fails, it edits nothing and reports it in `unsettled:`.
   - `git rm common/scripts/amc_review_policy.py`; `amc_check.py`: the import (`:63`); `immutable_review_text`
     and `_immutable_review_data` go, and `read_open_findings` (`:610-612`) reads `Path(path).read_text()`;
     `validate_review_scope`, `validate_review_session`; `validate_meta` keeps its four keys (`:708-717`) and
     loses `:718-737`; `render_lap` loses `:749-758`; `cmd_review` loses `:803-809` and `:818-819`; `review_fallback`
     leaves `validate_settings` (`:178`, `:196-197`) and `common/defaults.json:4`; every import or name left without a use.
   - The previous-lap check (`:810-817`) leaves `if 'review_scope' in meta:` for right after `:794-797`: given
     `--previous`, it parses its frontmatter and returns "Previous lap must be the immediately preceding lap of this
     subject" unless its resolved parent is `--out`'s, its name `lap-<k-1>.md` and its `lap` k-1. The subject is `--out`'s
     folder (`:784`); `review_subject` (`:816`) goes: common stops writing it (S1), `validate_review_scope` held it there.
   - `common/tests/test_amc_check.py`:
     - `ReviewCommand`: `test_the_reviewer_its_session_model_effort_and_reviewed_go_in_the_frontmatter`
       (`:418-436`) keeps its Codex-lap part (`:420-427`); its Claude-provider part (`:429-436`) moves to the new
       test below; `test_bad_or_mismatched_metadata_fails_and_writes_nothing` loses its `revisions` case (`:442`);
     - `LapPastTheLimit`: the docstring's "No receipt file is needed, with plain metadata" (`:746-747`) and the
       name `test_dated_answer_admits_and_lap_6_is_recorded_with_no_receipt` (`:796`) lose "receipt";
     - `ReviewRecords` (`:888-931`): `test_a_lap_past_its_limit_validates_and_a_saved_scope_key_of_old_is_refused`
       and `test_lap_with_selection_metadata_may_carry_a_dated_appendix_and_no_other_heading` go;
       `test_wrong_output_filename_cannot_record_an_unaccounted_review` keeps, its metadata without
       `review_scope` (`:911-912`); the class docstring says only where a lap may be written; its `scope`
       helper (`:892-893`), left without a caller, and `hashlib` (`:8`) go;
     - `Settings.test_review_fallback_is_closed_and_preserves_explicit_preference` (`:1262-1265`) goes;
     - new tests, expected values written out, not read from the code: (a) in `ReviewCommand`, a lap 2
       recorded with metadata `{"provider": "claude", "session_id": "s-9", "model": "m-2", "effort": "xhigh",
       "bundle_hash": "h1", "revisions": {"base": "b1", "head": "x"}, "selection": {}, "review_scope":
       {"subject": "other"}, "review_session": {"mode": "continued"}}` and `--reviewed 7c04e0d` exits 0, its
       frontmatter has `reviewer: claude`, `claude_session: s-9`, `reviewed: 7c04e0d` and no `bundle_hash`,
       `reviewed_base`, `reviewed_head`, `review_subject`, `review_lap_limit`, `preferred_reviewer` or
       `review_route`, and its text holds `# Claude lap 2`; (b) `read_open_findings` of a lap whose
       `## Open findings` lists `1. **L1-1** **BLOCKING** — x`, followed by `## User decision` and text, beside a
       `lap-1.meta.json` holding `{"selection": {}, "record_bytes": 1}`, returns `[("L1-1", "BLOCKING", "x")]`;
       (c) in `Settings`, `passes({})` has no `review_fallback` key and `fails({"review_fallback": "never"})`;
       (d) in `ReviewCommand`, with `META`, each exits 1, prints "Previous lap must be the immediately preceding lap of
       this subject" and writes no lap: lap 2, `--previous` `docs/supporting/reviews/other/lap-1.md` at `lap: 1`
       (another subject's); lap 3, laps 1 and 2 committed, `--previous` the ledger's `lap-1.md` (an older lap); lap 2,
       `--previous` the ledger's committed `lap-1.md` rewritten, uncommitted, at `lap: 2` (admission reads `HEAD`).
   - `common/tests/test_common_layer.py` → `SessionMetadata` (`:109-167`) goes: it pins only `validate_review_session`
     and the selection appendix; `copy`, `hashlib`, `json`, `tempfile`, `uuid` (`:11-16`) go if no other line uses them.

### Wave 4

Row 5 alone, after row 4: it and row 2 both hold `amc_context.py`, and its sweep needs every other row and
Codex's change in.

5. **Remove the controller and brief parameters and sweep the phase** (`common/scripts/amc_context.py`):
   - `Context.branch(self, number)` returns `f'{prefix}/phase-{number}'`; the `brief` branch and its
     "Invalid brief slug" refusal (`:113-120`) go. `boundary(self, context)` and `start(self, title, slug,
     idea)` lose `controller` and `controller_pid` (`:250, 256, 292, 316`, as row 2 leaves them).
   - No new test: no test passes either parameter. The brief's `test` asserts with `inspect.signature` that
     `Context.branch`, `Lifecycle.start` and `Lifecycle.boundary` have no `brief` or `controller` parameter, runs the suites
     and the Codex suite (with `PYTHONDONTWRITEBYTECODE=1`), then S1 to S5 as Approach → "Leftover check" gives them.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | Remove continuation and fallback from the review texts | common/reference/stage-common.md, common/templates/review-document.md, common/templates/review-briefs.md, common/templates/review-change.md, common/reference/settings.md, AGENTS.md, common/tests/test_common_layer.py |
| 1 | Drop the controller lock from the deliverable start | common/scripts/amc_context.py, common/tests/test_deliverables.py |
| 2 | Write Codex handoff 1 | docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md |
| 3 | Remove the Codex-only review code from the check script | common/scripts/amc_check.py, common/scripts/amc_review_policy.py, common/defaults.json, common/tests/test_amc_check.py, common/tests/test_common_layer.py |
| 4 | Remove the controller and brief parameters and sweep the phase | common/scripts/amc_context.py |
