---
type: brief
summary: Write phase 6's Codex handoff 1 (what rows 1 and 4 changed in common, Codex's matching parts, start and end conditions) and run the phase's leftover sweep S1 to S5.
phase: 6
wave: 3
model: sonnet
effort: high
depends_on: [wave-1/merge-the-duplicated-readers-in-the-common-checks, wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status, wave-1/show-only-the-window-meters-on-the-progress-page, wave-2/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern]
files: [docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md]
test: "D=~/Projects/amc-probes/write-codex-handoff-1-and-sweep-the-phase && mkdir -p \"$D\" && { A='common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md'; c() { local s=$1 w; shift; for w; do sed -n \"/^## $s\\. /,/^## $((s+1))\\. /p\" $H | grep -qF -- \"$w\" || return 1; done; }; TMPDIR=\"$D\" python3 -m unittest discover -s common/tests && TMPDIR=\"$D\" python3 -m unittest discover -s claude/tests && TMPDIR=\"$D\" python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && H=docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md && head -5 $H | grep -q '^type: log$' && head -5 $H | grep -q '^phase: 6$' && test \"$(grep -c -E '^## [1-9]\\. ' $H)\" = 9 && c 1 'git worktree list' 'git status --porcelain' 'git rev-parse HEAD' '<start>' 'amc/d0001/brief/' && c 2 'unittest discover -s codex/tests' 'git status --porcelain' '<start>..HEAD -- common claude tools' && c 3 'issue_provenance' 'read_open_findings' '_take_run_lock' 'LAP_FILE' 'decision' 'usage=True' && c 4 'no call to stop' 'check.start_deliverable' 'core.review_location' 'check.review_admission' 'codex/scripts/amc_host.py' 'codex/scripts/amc_review_records.py' && c 5 \"project_status calls: $(git grep -n -E 'project_status\\(' -- codex | wc -l)\" \"table lines: $(git grep -n -E 'start_deliverable|review_admission|review_location' -- codex | wc -l)\" \"none-pattern lines: $(git grep -n -E 'check> stage|STAGE_MARK|_lap_sessions|LAP_FILE|lap-\\(\\\\d' -- codex | wc -l)\" && c 6 'amc_host.py' 'amc_usage.py' 'amc_manage.py' 'amc_run.py' && c 7 'codex/tests/test_runtime.py' 'test_iteration.py' 'none other named in the plan' && c 8 'blocker for the owner' && c 9 'Differences from the plan:' && ! { git grep -n -E '_session_deliverable|STAGE_MARK|deliverable d[0-9]' -- $A | grep -v -E '^(claude/tests/test_usage\\.py|common/tests/test_deliverables\\.py):'; } && ! { git grep -n -E '\\.tokens\\b|\"tokens\"|renderClaude|renderCodex|claude-use|codex-use|[Tt]oken use|r\\.deliverable|l\\.deliverable' -- $A | grep -v -E '^(claude/tests/test_host_layer\\.py|claude/reference/host-claude\\.md|claude/scripts/amc_host\\.py|common/CHARTER\\.md|common/GLOSSARY\\.md|common/reference/session\\.md|common/reference/stage-common\\.md|common/reference/stages/intake\\.md):'; } && ! { git grep -n -E 'split\\(\" — \", 4\\)|amc-run\\.lock|%Y%m%dT%H%M%SZ' -- $A | grep -v -E '^common/tests/test_(deliverables|amc_check)\\.py:|^common/scripts/amc_check\\.py:[0-9]+:.*(amc-run\\.lock|%Y%m%dT%H%M%SZ)'; } && test \"$(git grep -c 'amc-run\\.lock' -- common/scripts/amc_check.py | cut -d: -f2)\" = 1 && test \"$(git grep -c '%Y%m%dT%H%M%SZ' -- common/scripts/amc_check.py | cut -d: -f2)\" = 1 && ! git grep -n -E '\\(\"scope\",\\)|next_deliverable.\\) if k in status|deliverable \\{context\\.id\\}' -- $A && ! git grep -n -E 'lap-\\(\\\\d\\+\\)' -- $A; rc=$?; rm -rf \"$D\"; exit $rc; }"
status: merged
---

# Write Codex handoff 1 and sweep the phase

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md` (shape in Context), then run
the sweep below. Write nothing else; a sweep hit outside the allowed lines is not fixed here but listed in your report
under `unsettled:`. Waves 1 and 2 have merged: describe `common/` and `claude/` as they are now, and re-measure every
line number and count against the checked-out tree with `git grep -n`, `sed -n` and `ast`; a changed one goes in the
handoff as measured. The handoff is read by Codex, which plans and builds its own matching change (`AGENTS.md` →
`## How changes are made`, "Areas and who edits them"). It is not the run's handoff note
(`docs/GLOSSARY.md` → "Codex handoff"). Do not edit `codex/` (RULE-37).

## Context

D = `docs/deliverables/d0001-release-3-cleanup`; CHK = `common/scripts/amc_check.py`. Follow, read-only, the shape of
`docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md`: frontmatter `type: log`, `summary` (one line),
`phase: 6`; a title `# Codex handoff 1`; a lead paragraph (base commit `git rev-parse HEAD`, D, P = `D/phase-6/plan.md`,
that every count and line was re-measured with `git grep -n -E` over `codex/`); then these nine sections, in this order and
with these headings (numbers kept), each adapted to phase 6:

1. `## 1. Start condition`. Codex runs the commands before it writes; if one fails it does not start and says so. Waves 1
   to 3 merged: `grep -L '^status: merged' D/phase-6/wave-{1,2,3}/*.md` prints nothing. No Claude brief building:
   `git worktree list` shows only the main checkout and `git branch --list 'amc/d0001/brief/*'` is empty.
   `git status --porcelain` is empty. Codex records `git rev-parse HEAD` as `<start>`. It writes only in `codex/` and its
   own `docs/supporting/<work>/` folders.
2. `## 2. The one checkable end`. At Codex's commit on `amc/d0001/phase-6`: `PYTHONDONTWRITEBYTECODE=1 python3 -m
   unittest discover -s codex/tests` passes (`TMPDIR` under `~/Projects/amc-probes/<dir>`, removed after); `git status
   --porcelain` is empty; `git diff --stat <start>..HEAD -- common claude tools` is empty. No Claude brief follows; the
   phase merges once it is committed and every suite passes.
3. `## 3. What common is after waves 1 and 2` (this phase removes nothing Codex calls). Names kept, with signature, return
   shape and messages: `check.issue_provenance(root)` (name, problems), `core.read_open_findings`, `core.APPENDIX`,
   `core.review_location`, `check.review_admission`, `check._reviews(src, prefix)` (`{subject: {laps, verdict}}`),
   `check.start_deliverable` (refusal texts), `check._git_run`, `check._git`, `check._git_ok`. Changed inside:
   - `known_issues` items gain `decision` (path, backticks stripped; `""` in the fallback form); `when` ends at the fifth
     part, without " — decision: <path>" (`_issue_parts`, `_known_issues`; a line needs six parts).
   - `_reviews` counts only `lap-([1-9][0-9]*)\.md` (the one `LAP_FILE`): `lap-0.md` and `lap-01.md` no longer count.
   - The run lock `<common dir>/amc-run.lock` is written by one `_take_run_lock`, as `{"time", "what"[, "deliverable"]}`
     (the start's record was `{"what", "pid"}`).
   - `start_deliverable` calls `_git`; a `CheckError` is raised as `ContextError` with text `git <args>: <stderr>`.
   - Compact `status`: `deliverable` is `{id, title}` or `None`; `deliverables` rows are `{id, title, complete}`; every other
     key kept; the full status unchanged. `status --compact` calls no `usage_status` hook (`usage` is `None`).
     `project_status(root, activity="", usage=True)` gains `usage`; the default keeps `usage` for Codex's own hook (all 21
     Codex calls pass `root` alone). `stage` prints `stage <name>[ phase <N>]` and names no deliverable.
4. `## 4. Calls to stop`: none in this phase. Write that no row removes or renames a name Codex calls, then the table of
   Codex's calls: `check.issue_provenance(root)`: `codex/tests/test_iteration.py:242-262`; `core.read_open_findings`,
   `core.APPENDIX`: `codex/scripts/amc_review_records.py:27, 28, 36`; `core.review_location`:
   `amc_review.py:197, 241, 371`, `amc_review_records.py:49`, `test_review_policy.py:242, 246`;
   `check.review_admission`: `amc_review.py:679`, `amc_review_session.py:243, 597`, `test_review_sessions.py:176, 205`;
   `check._reviews`: `amc_sites.py:113`; `check.start_deliverable`: `amc_review_session.py:584`, `amc_run.py:751`,
   `test_deliverables.py:20, 240`, `test_runtime.py:48`; `check._git_run`,
   `_git`, `_git_ok`: `test_iteration.py:43-44`, `test_shared_runtime.py:69, 71`; `check.project_status(root)`:
   `amc_run.py:709, 817, 884, 922`, `test_runtime.py:334`; `core.cmd_status(args)`: `codex/scripts/amc_host.py:84`; and the
   texts naming compact keys (`codex/skills/status/SKILL.md` → "AMC status", `codex/reference/host-codex.md` →
   "Progress page", `codex/templates/project-agents.md` → "Built with AMC", `codex/README.md` → "Records and checks",
   "Repeated deliverables"). Each with what row 1 or 4 changed inside it (item 3). These lines are the measure at this brief's writing
   (`git grep -n -E 'start_deliverable|review_admission|review_location' -- codex`); re-read them call by call after waves
   1 and 2 have merged, and name each difference from the plan's table (these included: the plan lists
   `amc_review_session.py:584` under `review_admission`, omits `test_deliverables.py:240` and `test_review_sessions.py:205`)
   in the "Differences from the plan:" line.
5. `## 5. Counts`. Re-measure, every search `git grep -n -E` over `codex/`: the table's lines; `project_status\(` (21 calls, all `root`
   alone); and `check> stage|STAGE_MARK|_lap_sessions|LAP_FILE|lap-\(\\d` (none: Codex calls no `cmd_stage`, reads no
   `STAGE_MARK`, uses no lap-file pattern, so row 4's additions need nothing from it). The plan gives no other counts.
6. `## 6. What Codex drops`. Codex's matching parts, for its own plan to judge (spec → `## Decisions`, "Token report on
   demand", "Codex in step"): its status usage block (`codex/scripts/amc_host.py:56-58` → `amc_usage.summary`,
   `amc_usage.py:322-331`, token totals on each status); its split by deliverable (`amc_usage.py:70, 75, 241`); its own
   repeated readers and run-lock writes (`amc_manage.py:142-145`, `amc_run.py:467, 510`); its compact readers (item 4).
   Re-measure these lines.
7. `## 7. Pins and fixtures`. The Codex tests that pin them: `codex/tests/test_runtime.py:329-335` (the status usage
   block), `test_iteration.py:242-262`, and the pins in item 4's table. The plan names no legacy fixture: write "none other
   named in the plan".
8. `## 8. What Codex hands back in `unsettled:``. By name, each Codex test it changed and each that fails against `common`
   as waves 1 and 2 leave it; a count or line that differs; a part Codex cannot finish. A failure needing a change in
   `common/`, `claude/` or `tools/` is a blocker for the owner, who chooses a fix brief or Codex's adaptation from a
   handoff (spec → `## Constraints`); the plan has no wave for a fix brief after Codex.
9. `## 9. Order`. Codex starts when waves 1 to 3 have merged; no Claude brief follows its change. End with
   "Differences from the plan:" listing what the re-measure found (or "none").

The test greps these strings, each in its own section, so write them verbatim: 1: `git worktree list`, `git status
--porcelain`, `git rev-parse HEAD`, `<start>`, `amc/d0001/brief/`; 2: `unittest discover -s codex/tests`, `git status
--porcelain`, `<start>..HEAD -- common claude tools`; 3: `issue_provenance`, `read_open_findings`, `_take_run_lock`,
`LAP_FILE`, `decision`, `usage=True`; 4: `no call to stop` (the sentence that no row removes or renames a name Codex calls),
`check.start_deliverable`, `core.review_location`, `check.review_admission`, `codex/scripts/amc_host.py`,
`codex/scripts/amc_review_records.py`; 5, as labels with the re-measured count: `project_status calls: <n>`,
`table lines: <n>` (`start_deliverable|review_admission|review_location` over `codex/`), `none-pattern lines: <n>` (the
`check> stage|…` search); 6: `amc_host.py`, `amc_usage.py`, `amc_manage.py`, `amc_run.py`; 7: `codex/tests/test_runtime.py`,
`test_iteration.py`, `none other named in the plan`; 8: `blocker for the owner`; 9: `Differences from the plan:`.

Not in this phase, so nothing to write for it: no common code is removed that Codex calls.

## The sweep (the `test` runs it)

Over A = `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`, all `git grep -n -E`. Earlier rows'
new test lines are dropped by file; any other line fails the test.
- S1 `_session_deliverable|STAGE_MARK|deliverable d[0-9]`: allowed, `common/tests/test_deliverables.py` (the start's commit
  subject, one line) and `claude/tests/test_usage.py` (row 2's stage-call transcript line).
- S2 `\.tokens\b|"tokens"|renderClaude|renderCodex|claude-use|codex-use|[Tt]oken use|r\.deliverable|l\.deliverable`:
  allowed, the token-use-for-`usage` lines: `claude/reference/host-claude.md` (→ "Subagent"), `claude/scripts/amc_host.py`
  (docstring), `common/CHARTER.md` (two lines), `common/GLOSSARY.md`, `common/reference/session.md`,
  `common/reference/stage-common.md`, `common/reference/stages/intake.md`; and `claude/tests/test_host_layer.py` (row 3's
  absence checks).
- S3 `split\(" — ", 4\)|amc-run\.lock|%Y%m%dT%H%M%SZ`: allowed, one CHK line each for the lock name and the stamp, and
  the lines in `common/tests/test_deliverables.py` and `common/tests/test_amc_check.py`.
- S4 `\("scope",\)|next_deliverable.\) if k in status|deliverable \{context\.id\}`: none.
- S5 `lap-\(\\d\+\)`: none, and no new test line matches it.
The test filters by file. Also read each remaining hit by hand and confirm it is one of the allowed lines above (for
example CHARTER's two lines, test_deliverables' one commit-subject line); name any other in `unsettled:`.

## Tests that pin this behaviour

none (`git grep -n -i -E 'codex-handoff' -- common claude tools codex AGENTS.md` finds no test or text naming the file).

## New names

- `docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md`: the Codex handoff of phase 6, as above.
