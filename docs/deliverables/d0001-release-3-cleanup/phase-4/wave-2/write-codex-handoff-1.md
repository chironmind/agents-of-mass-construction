---
type: brief
summary: Write phase 4's Codex handoff 1 (codex-handoff-1.md, type log) - the Codex calls and pins to stop before rows 4 and 5 remove the Codex-only review code and the controller and brief parameters from common, with counts re-measured at its base.
phase: 4
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/remove-continuation-and-fallback-from-the-review-texts, wave-1/drop-the-controller-lock-from-the-deliverable-start]
files: [docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md]
test: "D=docs/deliverables/d0001-release-3-cleanup/phase-4; P=$HOME/Projects/amc-probes/write-codex-handoff-1; mkdir -p $P && export TMPDIR=$P && test -f $D/codex-handoff-1.md && f=$D/codex-handoff-1.md && head -2 $f | grep -q '^type: log$' && head -6 $f | grep -q '^summary: .' && wc -l < $f && b=$(sed -n 's/^Base: `\\([0-9a-f]\\{7,\\}\\)`.*/\\1/p' $f | head -1) && test -n \"$b\" && git cat-file -e $b^{commit} && n3=$(git grep -n -P '\\b(check|core|amc_core)\\.(immutable_review_text|_immutable_review_data|validate_review_scope|validate_review_session|review_policy)\\b|import .*\\breview_policy\\b|\\x27placeholder\\x27\\)|controller=True|controller_pid' -- codex | wc -l) && grep -q \"S3: $n3 lines\" $f && n4=$(git grep -n -F review_fallback -- codex | wc -l) && grep -q \"S4: $n4 lines\" $f && n5=$(git grep -n -P '\\b(check|core|amc_core)\\.(validate_meta|read_open_findings)\\b|import .*\\bvalidate_meta\\b' -- codex | wc -l) && grep -q \"S5: $n5 lines\" $f && for t in '## 1. Start condition' '## 2. The one checkable end' '## 3. What common removes' '## 4. Codex calls and pins' '## 5. What stays' '## 6. Searches' 'status: merged' 'git worktree list' 'git status --porcelain' 'Codex writes only in' 'unittest discover -s codex/tests' test_forged_provider_model_or_known_author_metadata_refused amc_review_policy.py immutable_review_text validate_review_scope validate_review_session validate_meta read_open_findings review_fallback amc_preflight.py amc_review.py amc_review_session.py amc_run.py amc_host.py test_review_policy.py test_review_sessions.py test_runtime.py test_shared_runtime.py host-codex.md review-admit unsettled; do grep -q -F -e \"$t\" $f || { echo missing $t; exit 1; }; done && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; rc=$?; rm -rf $P; exit $rc  # $P is outside the worktree (.git/amc-worktrees/)"
status: merged
---

# Write Codex handoff 1

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md` (`type: log`), the file Codex
works from before rows 4 and 5 remove the Codex-only review code from common. Follow the shape of phase 3's
handoff (`docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md`: header with the base commit,
`## 1. Start condition`, `## 2. The one checkable end`, what common removes, Codex's calls and pins, what stays,
searches). D = `docs/deliverables/d0001-release-3-cleanup`. Frontmatter `summary` is one line; the file is
terse, facts by path and line. Write only that file. Fixed wording the `test` greps: header line ``Base: `<short hash>` ``
(a commit that exists); headings `## 1. Start condition`, `## 2. The one checkable end`, `## 3. What common removes`,
`## 4. Codex calls and pins`, `## 5. What stays`, `## 6. Searches`; under 6, `S3: <n> lines`, `S4: <n> lines`,
`S5: <n> lines` with n re-measured at the base; the files, commands and names this brief lists are written out.

## Context

Source of truth: `D/phase-4/plan.md` → `## Approach` ("What goes", "The controller lock", "Codex in step",
"Leftover check") and `## Waves` → "Wave 2", row 3. Wave 1 has merged when you start. Plan lines were taken at
`861aafe4`; wave 1 changes only texts, `amc_context.py`'s lock and two test files, so Codex's lines should hold.
Re-measure every count and line below at your base (`git rev-parse --short HEAD`) with `git grep -n`, name the
base in the header, and say in the file which lines moved. Measured at `0409a3fe` (plan commit):

- **Start condition** (give each with its command; Codex runs the start's before it writes, and if one fails it
  does not start and says so):
  - Start: every brief record in `D/phase-4/wave-1/` and `D/phase-4/wave-2/` has `status: merged`
    (`grep -L '^status: merged' D/phase-4/wave-1/*.md D/phase-4/wave-2/*.md` prints nothing); `git worktree list`
    shows only the main checkout; `git branch --list 'amc/d0001/brief/*'` is empty; `git status --porcelain` is
    empty. The build stage removes both worktree and branch at a brief's merge.
  - Wave 3 (row 4) starts only when Codex's change is committed on `amc/d0001/phase-4`, meets the end below and
    `git status --porcelain` is empty.
  - Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.
- **The one checkable end**, all of:
  - S3 returns nothing. S4 returns only lines that read Codex's own setting, each named in Codex's plan. S5
    returns none in `codex/tests` and in `codex/scripts` only lines Codex's plan names, each after the
    Codex-owned check that does the part row 4 removes.
  - Codex's plan names the `codex/` function that now raises for `codex/tests/test_review_policy.py`'s
    `test_forged_provider_model_or_known_author_metadata_refused` (`:191-195`; for `provider='claude'` only the
    `validate_meta` block of `amc_check.py:718-737` refuses today) and for its 'redefines' assertion (`:229`,
    the only hit of `git grep -n -F redefines -- codex`).
  - `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes at Codex's commit, so it
    passes after rows 4 and 5 (they run it); that commit is on `amc/d0001/phase-4` with `git status --porcelain`
    empty.
- **Searches** (`git grep -n -E "<pattern>" -- codex`; give lines and files now, after as stated):
  - S3 `\b(check|core|amc_core)\.(immutable_review_text|_immutable_review_data|validate_review_scope|validate_review_session|review_policy)\b|import .*\breview_policy\b|'placeholder'\)|controller=True|controller_pid`: 16 lines in 7 files at `0409a3fe`; after: 0.
    Lines: `amc_host.py:105`; `amc_preflight.py:16`; `amc_review.py:18, 339, 352, 354`;
    `amc_review_session.py:247, 398, 412, 555, 616, 618`; `amc_run.py:65, 709`; `test_review_policy.py:12`;
    `test_review_sessions.py:14`.
  - S4 `review_fallback`: 9 lines in 5 files; `host-codex.md:198, 201`; `amc_preflight.py:23`;
    `amc_review.py:730, 742, 772`; `amc_review_session.py:583, 597`; `test_review_sessions.py:130`.
  - S5 `\b(check|core|amc_core)\.(validate_meta|read_open_findings)\b|import .*\bvalidate_meta\b`: 10 lines in 3
    files: `amc_review.py:140, 310, 315, 320, 600, 726`; `amc_review_session.py:396, 411, 423`;
    `test_review_policy.py:229`.
- **What rows 4 and 5 remove from common** (by name and behaviour; Codex reaches the script through
  `codex/scripts/amc_core.py`, `check`, `__getattr__` `:22-23`, so `from amc_core import review_policy` reads
  `amc_check.review_policy`):
  - `common/scripts/amc_review_policy.py` (`select`, `receipt`, `policy_hash`, `validate_receipt`) and
    `amc_check.review_policy`; from `amc_check.py`: `immutable_review_text`, `_immutable_review_data`,
    `validate_review_scope`, `validate_review_session`.
  - The shared `review` checks only `provider`, `model`, `effort`, `session_id` in a lap's metadata and ignores
    every other key; `validate_meta` keeps those four. It writes only `reviewer`, `<provider>_session`,
    `reviewer_model`, `reviewer_effort`, `reviewed` in the lap's frontmatter: no `bundle_hash`,
    `reviewed_base`, `reviewed_head`, `review_subject`, `review_lap_limit`, `preferred_reviewer`, `review_route`.
  - `read_open_findings` reads the lap file alone, no `.meta.json` sidecar, no appendix refusal ('redefines').
  - `review_fallback` is not in common's defaults; an `amc.json` holding it fails as an unknown key.
  - `Context.branch(number)` only (no `brief`). `Lifecycle.start(title, slug, idea)` and `boundary(context)`
    take no `controller` and pass no `controller_pid`. Since wave 1's row 2, `locked` takes no flock on
    `.git/amc-controller.lock`, so a start inside Codex's `controller_lock` (`amc_manage.py:22-28`, held at
    `amc_run.py:890`) is not refused; the run lock stays.
- **Codex's calls and pins to stop** (table from `D/phase-4/plan.md` → `## Approach`, "Codex in step"; re-measure
  each line; give it as a table of call, files and lines, brief that removes it):
  - `review_policy` via `amc_core`: `amc_preflight.py:16, 23`; `amc_review.py:18, 175, 209, 566, 598, 742, 772,
    810`; `amc_review_session.py:555, 583`; `test_review_policy.py:12-38`; `test_review_sessions.py:14, 129`.
  - `immutable_review_text`, `validate_review_scope`, `validate_review_session`: `amc_review.py:339, 352, 354`;
    `amc_review_session.py:247, 398, 412, 616, 618`.
  - `review_fallback` from shared settings: `amc_preflight.py:23`; `amc_review.py:730, 742, 772`;
    `amc_review_session.py:583, 597`.
  - `validate_meta`'s `revisions`, `selection`/receipt, `requested_binding`, `forbidden_sessions`, policy and
    session checks (`amc_check.py:718-737`): `amc_review.py:140, 315, 600-601, 726, 818`;
    `amc_review_session.py:423, 525`; pin `test_review_policy.py:191-195`.
  - `read_open_findings`' sidecar hash and appendix refusal: `amc_review.py:310, 320`;
    `amc_review_session.py:396, 411`; pin `test_review_policy.py:229`.
  - Lap frontmatter `render_lap` writes from Codex's metadata: `amc_review.py:308, 329-333, 340`;
    `test_runtime.py:383`; `test_shared_runtime.py:91`.
  - `Context.branch(n, 'placeholder')`: `amc_run.py:65`. `Lifecycle(…).start(…, controller=True)`: `amc_run.py:709`;
    `controller_pid` read: `amc_host.py:105`.
  - Other Codex tests reach these through `record_lap`, `verify_lap`, `prior_lap`, `subject_scope`
    (`test_review_policy.py` 26, `test_review_sessions.py` 9, `test_deliverables.py` 7, `test_review_budget.py` 6,
    `test_iteration.py`, `test_runtime.py`, `test_shared_runtime.py` 2 each); Codex's plan checks each still passes.
  - Codex takes the review code it still needs into `codex/`, as its own plan judges (spec → `## Decisions`,
    "Reviewer"). Its own, not touched by rows 4 and 5: `review_fallback` and `reviewer_fallback`
    (`codex/codex-defaults.json:12`) settings, its continuation and fallback texts (`codex/reference/host-codex.md`
    → "Review lap", `:198-201`), `codex/tests/test_review_policy.py`.
- **What row 1 removed from the shared texts** (wave 1, merged): `stage-common.md` → "Review lap" first paragraph
  (kept: its lap-3 sentence) and step 1's fallback, route and vendor-switch sentences; the continuation paragraph
  of `review-document.md`, `review-briefs.md`, `review-change.md` (their "Report missing necessary context instead
  of guessing." stays); `settings.md`'s review-fallback question and item. Codex's continued laps no longer get
  that text from common; any of it Codex still needs goes in its own area. Check the files at your base and
  state what is there.
- **What stays**: `_Core` (`amc_run.py:709`, `test_deliverables.py:13`, `test_iteration.py:549`; `set_host`);
  the direct `Lifecycle(check._Core(), …).start` call, its arguments less `controller=True`; `context --boundary`,
  both boundary hooks and Codex's `Controller.recover` (phase 5's handoff); "index hash" in Codex's texts (C24,
  phase 5); `REVIEWERS` with `"claude"`, `render_lap(meta=None)`, `review-admit`, `--reviewed`; `cmd_review`'s
  previous-lap check, now for every lap and any metadata (Codex's laps already pass it,
  `amc_review.py:258-268`).
- Close with: if Codex finds a count or line that differs, or cannot finish a part, it says so in `unsettled`
  when it hands back.

## Tests that pin this behaviour

none. A `grep -rn -E "codex-handoff|handoff-1" common/tests claude/tests tools` finds no test reading a handoff
file. The Codex tests named above are Codex's, pinned in the handoff's text, not edited here.

## New names

- `docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md`: the Codex handoff for phase 4's first
  Codex change (a record file, `type: log`).
