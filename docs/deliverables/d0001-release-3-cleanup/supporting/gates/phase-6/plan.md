---
type: log
summary: Pre-review gate of phase-6/plan: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no note is blocking. The seven minor notes, G1-1 to G1-7, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. Candidate C30 (`supporting/issue-candidates.md` → `## C30`, the unused `WINDOWS` constant) goes to the same writer. It counts as send-back 1 of 2. Evidence checked by the orchestrator: for G1-4 (3), `spec.md` → `## Decisions` → "No compatibility with earlier releases" says "old record shapes and setup steps kept for projects set up before a feature existed all go". For G1-5, the option the owner ticked in intake `## Q14` reads "The compact status the session reads becomes about 40% smaller, and its small code tidy-ups ride along", and `docs/BACKLOG.md` → `## B10` names its approved plan, `docs/supporting/status-and-bookkeeping/plan.md`, which the draft's writer was not given and said it did not read: the send-back writer is given it. The draft's re-measure, run again by the orchestrator at `37b3fabd` with the repo's own `common/scripts/amc_check.py`: `--host claude status --root .` 6.04 s, with `--compact` 6.02 s, `status --root .` with no host 0.57 s; the draft's figures hold. The `read:` line holds every path under the task's `Must read:`.

Verdict on the four extra checks, before the notes:

- Check 1 (tests in each row's files): rows 2, 3 and 4 are complete. For row 1 I found no test file outside TC and TD that pins what it changes. The Codex tests that touch it (`issue_provenance`, `_reviews`, `start_deliverable`, `review_location`, `amc-run.lock`) don't depend on lock contents, error texts or the known-issues shape. TC and TD are in rows 1 and 4, which sit in waves 1 and 2, so the rule holds.
- Check 2 (session work and owner choices): the plan puts no work on the session.
  - Choice 1 (Git-read cache) is covered by the spec in `## Non-goals` and in `## Decisions` → "Backlog entries in release 3", and by intake Q14's option text: no cache unless the re-measure shows the need. No threshold is given, so the verdict is a judgement.
  - Choice 2 (compact keys) is partly covered by intake Q14 ("about 40% smaller").
  - Choice 3 (five-part known-issues lines) is settled by the spec's `## Decisions` → "No compatibility with earlier releases" and by intake step 4's S26 ("splits into six parts"). All 64 lines in `docs/KNOWN-ISSUES.md` have six parts.
- Check 3 (facts at HEAD): cited paths, line ranges, the S1 to S4 counts, the 64 six-part lines, the done-earlier items (S22, S25, S33, S36), the `git grep` results over `codex/` and the "no Codex caller" claims all match HEAD. Code at `33b02e1d` and HEAD is the same. Two statements are wrong: G1-1 and G1-7 below. The timing commands would measure what the plan claims. The "about 0.4 s after rows 1 and 2" figure is a prediction, not a measurement.
- Check 4 (scope coverage): every part of the phase line, B22, B10 and B26 is in a row, except the atomic-write half of S27 (G1-2).

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/closeout.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/backlog-and-known-issues.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/demo-and-backlog-tools.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/practices-and-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Step 4, Step 6, group 8 text, Q10, Q11, Q14), ~/Projects/amc/docs/BACKLOG.md (B10, B22, B26), ~/Projects/amc/AGENTS.md, ~/Projects/amc/claude/AGENTS.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md (## 6, ## 7), ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/scripts/amc_check.py, ~/Projects/amc/common/scripts/amc_context.py, ~/Projects/amc/claude/scripts/amc_host.py, ~/Projects/amc/claude/scripts/amc_statusline.py, ~/Projects/amc/claude/templates/progress.html, ~/Projects/amc/common/tests/test_amc_check.py, ~/Projects/amc/common/tests/test_deliverables.py, ~/Projects/amc/common/tests/test_common_layer.py, ~/Projects/amc/claude/tests/test_usage.py, ~/Projects/amc/claude/tests/test_host_layer.py, ~/Projects/amc/claude/reference/host-claude.md, ~/Projects/amc/common/reference/session.md, ~/Projects/amc/common/reference/stage-common.md, ~/Projects/amc/common/reference/stages/intake.md, ~/Projects/amc/common/CHARTER.md, ~/Projects/amc/claude/CHARTER.md, ~/Projects/amc/docs/KNOWN-ISSUES.md, ~/Projects/amc/codex/scripts/amc_usage.py, ~/Projects/amc/codex/scripts/amc_run.py, ~/Projects/amc/codex/scripts/amc_manage.py, ~/Projects/amc/codex/scripts/amc_host.py, ~/Projects/amc/codex/skills/status/SKILL.md, ~/Projects/amc/codex/reference/host-codex.md, ~/Projects/amc/codex/templates/project-agents.md, ~/Projects/amc/codex/tests/test_runtime.py, ~/Projects/amc/codex/tests/test_pbbm.py, ~/Projects/amc/codex/tests/test_review_migration.py, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:152-154 — Row 1 says "`_reviews` still skips a lap whose frontmatter differs". At HEAD `_reviews` (`common/scripts/amc_check.py:983-994`) does not read a lap's frontmatter to skip anything. It counts by file name and reads only the last lap's `verdict`; only `_subject_laps` refuses a mismatch (`:930-940`). Moving both onto one `LAP_FILE` also changes `_reviews`' `lap-(\d+)\.md` to `lap-([1-9][0-9]*)\.md`, so a `lap-0.md` stops being counted, and the plan does not say so. Evidence: code path. Trigger: a builder follows the plan's sentence. Consequence: it either adds a new skip rule, which breaks the plan's "no added guard" line at `plan.md:118-119`, or cannot satisfy the sentence. New in this draft. Fix: state that `_reviews` keeps counting by name with the last lap's verdict, and say whether `lap-0.md` and `lap-01.md` are now ignored; drop "still skips".
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:155-157 — B22's S27 is "one run-lock writer and one atomic write, in place of two and three" (intake Step 4, S27). Row 1 merges only the lock writers. No row places the atomic-write half (`cmd_mark`'s `tempfile.mkstemp` + `os.replace` at `amc_check.py:1324-1328`, and `write_atomic` at `amc_statusline.py:23-27`), and the plan gives no source for leaving it out. The exploration (`host-and-context-scripts.md` → `## 2`, S27) says the status line runs standalone, so sharing costs import plumbing. Evidence: code path. Consequence: part of B22's scope is silently undone, and the closeout cannot say so. New in this draft. Fix: add a sentence saying S27's atomic write is not built, with that source (the status line imports nothing from AMC), or place it in a row.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:167-169 — Tests (c) and (d) would pass without the task. (c) checks that `lock take --what x` writes the keys `time`, `what`, `deliverable` and that a start then refuses with "Project run lock is held". The first already holds in `cmd_lock` (`amc_check.py:1367`), and the second at `:798` and in `test_deliverables.py:64-71`. (d) checks `temp --label ../x` and `decision --label ../x`, which both refuse today (`:420`, `:517`, TC `:604-605`). Neither test shows that the merged writer or the `LABEL` constant exists. Evidence: code path. Consequence: a brief that skips S27 or S30 passes its test. The changed behaviour is that a start's own lock record goes from `{what, pid}` to `{time, what[, deliverable]}`, and nothing pins it. New in this draft. Fix: have (c) hold the lock during a start and assert its keys, for example by patching `_git_run` to read the lock file, so it fails at `33b02e1d`; say that (d) is a guard only, or add an assertion on the shared constant.
G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:61-67 — Choices (1) and (3) go to the owner although the record already settles them.
  - (3) Whether an old five-part known-issues line is parsed is settled by the spec's `## Decisions` → "No compatibility with earlier releases" ("old record shapes ... all go"), by intake Q27, and by intake Step 4's S26 ("splits into six parts"). Evidence: all 64 lines of `docs/KNOWN-ISSUES.md` have six parts, and `issue_provenance` (`amc_check.py:480-482`) requires six.
  - (1) The cache is settled as a rule by the spec's `## Non-goals` (line 48), by `## Decisions` → "Backlog entries in release 3", and by intake Q14's option text: built only if a re-measure shows the need. The plan did that re-measure and read it as no need, so it should state that verdict. The spec gives no threshold, so a judgement is left; the plan can name it as such.
  Consequence: the owner is asked questions already answered, and the stop carries a choice with no real options. Evidence: spec and intake text. New in this draft. Fix: state (3) as decided with its source; state (1) as decided by the re-measure, and ask the owner only if the plan wants the judgement confirmed.
G1-5 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:53-65 — Choice (2), the compact keys, ignores what the record says.
  - The owner ticked intake Q14's "A smaller status — the compact status ... becomes about 40% smaller". The plan keeps six keys (93% smaller), or ten keys (89%) as the alternative, and never cites the 40% figure.
  - Both sizes are measured with `current_wave` null (phase 6 has no waves yet), so they say nothing about the main weight. `current_wave` carries the whole active wave, with each brief's `title`, `model`, `effort`, `laps` and `verdict` (`_phase`, `amc_check.py:1055-1060`). The plan keeps it whole although its readers need only `run` and `slug` (`session.md` → "Resume").
  - The plan keeps `deliverable` as "the run's pin", but the same paragraph says no text reads it and that the session takes paths from `context` (`session.md` → "Setup" takes the pin from `<check> context`). So the sixth key has no reader under the plan's own rule.
  Evidence: code path and intake Q14. Consequence: the owner decides on figures that do not describe a working run, and one kept key is unexplained. New in this draft. Fix: cite Q14's 40% and say why the plan goes past it; give sizes with an active wave, or trim `current_wave`'s briefs to what is read; either name the reader of `deliverable` or drop it from the kept keys (and from the TC expectation at `plan.md:207-209`).
G1-6 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:229 — Row 5's `test` "fails on a line the plan does not keep", but the plan's own new test lines trip S2 and are not listed as kept.
  - Row 3 requires TH assertions that `"u.tokens"`, `"renderClaude"`, `"renderCodex"` and `"Token use"` are not in the page (`plan.md:196`). These lines match S2's regex (`\.tokens\b|renderClaude|renderCodex|[Tt]oken use`), yet S2's "after" list (`plan.md:107-110`) names only product-text lines.
  - Row 1's tests may add an `amc-run.lock` line that S3 would also catch.
  - Phase 5's lap 1 had the same defect at its final sweep, L1-1 blocking: new test lines failed the sweep, and a file-scoped exemption fixed it.
  Evidence: code path and the phase 5 closeout. Consequence: row 5's `test` as written cannot pass once rows 1 and 3 land, or the brief writer must invent an exemption the plan does not state. New in this draft (repeats a phase 5 finding). Fix: say the final sweep also lets through the earlier rows' new test lines that name a removed thing, scoped by file (TH, TC, TD, TU), and list those files in the S2 and S3 "after" lines.
G1-7 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:58 — Markdown documents are cited by line number with no section heading: `host-claude.md:283` (`:58`); `codex/skills/status/SKILL.md:18-19`, `codex/reference/host-codex.md:378`, `codex/templates/project-agents.md:15-16` and `codex/README.md:129, 196` (the table at `:83`); and `host-claude.md:46` in S2's kept lines (`:107-110`). The S2 lines are grep results and may stay as such. Evidence: code path (the cited text). Consequence: the brief writer and Codex's plan cite lines that move with the next edit. New in this draft. Fix: cite each by its section heading (host-claude.md → "Resume" or whichever section holds `:283`; host-codex.md → "Progress page"; the SKILL by its step; the README by its heading), keeping line numbers only for code.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): every round 1 note, G1-1 to G1-7, and candidate C30 are settled by the send-back's diff; no blocking note is open, so the gate passes. G2-1 is minor, its severity unchanged, and is fixed now, not deferred, by the owner's standing answer (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): it goes to the plan's next reviser (the risk-mitigation writer, or a fresh writer when the risk check asks for no mitigation) and is rechecked in the next round. Its fix is the first one the note offers, row 4 building item 3 with its test: `spec.md` → `## Decisions` → "Backlog entries in release 3" and the option the owner ticked in intake `## Q14` take only the Git-read cache out of B10, and item 3 is part of the design the owner approved. Evidence checked by the orchestrator: `docs/supporting/status-and-bookkeeping/plan.md` → `## The design` item 3 reads "Compact skips the usage hook. `project_status(root, activity="", usage=True)`, and `cmd_status` passes `usage=not args.compact`. Compact never carried `usage`."; at HEAD `project_status` always runs the hook (`common/scripts/amc_check.py:1193-1197`) and `cmd_status` builds the full status before it compacts (`:1220-1224`). The writer also added one line to `docs/PROPOSALS.md` (the six-key compact idea, not planned), committed with this round. The reply's `read:` line is `diff`, as a recheck's is.

G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved
G1-6 [minor] resolved
G1-7 [minor] resolved
C30 [minor] resolved. Row 2, which holds `claude/scripts/amc_host.py`, now deletes `WINDOWS`. The `git grep` shows only HOST `:47` and PAGE `:226, 473`, the page's own JavaScript constant. It finds no test under `common/tests`, `claude/tests`, `codex/tests` or `tools`.

I checked the diff against the stage's extra checks, on the changed lines only:
- **Cited headings:** every heading it now cites exists, in `codex/skills/status/SKILL.md`, `host-codex.md`, `project-agents.md`, `codex/README.md` and `host-claude.md`. The README lines 129 and 196 fall under "Records and checks" and "Repeated deliverables". The lines that remain are S2 grep results.
- **Test files by wave:** TC and TD are in rows 1 and 4, which are different waves. No test file is shared inside a wave.
- **Work for the session or owner:** the plan assigns no work to the session. It leaves the owner nothing that the spec or intake record settles. The one owner item is the no-cache judgement, which it labels as a judgement.
- **Compact sizes:** the stated method (a clone with an active phase-5 wave, HEAD's `status --compact`, the trim applied to the JSON, `json.dumps(indent=1)`) would measure what it claims. It has an active wave, which round 1's figures lacked. The plan also explains why 53% falls short of Q14's 40%.

I raised one new note. B10's `## The design` has four items:
- Item 1, the Git read cache, is covered by the re-measure.
- Item 2, the compact form, is row 4.
- Item 4, the records, is not code.
- Item 3, "Compact skips the usage hook", is in no row. The plan also gives no source for leaving it out. Today `cmd_status` (`amc_check.py:1220-1224`) always calls `project_status`, which runs the usage hook (`:1193-1197`). That is true for `--compact` as well.

read: diff

notes:
G2-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:52-70 and :222-237 — B10's `## The design` item 3 ("Compact skips the usage hook": `project_status(root, activity="", usage=True)`, `cmd_status` passes `usage=not args.compact`) is in the spec's release-3 scope ("B10's compact trim with its small tidy-ups"), but no row builds it. The plan gives no source for leaving it out. Trigger: a builder follows row 4. Consequence: compact `status` still runs the usage hook, and B10's compact-status speed-up is silently dropped. The closeout cannot say so. Evidence: code path, `cmd_status` and `project_status` at `amc_check.py:1193-1197, 1220-1224`. Origin: new in this draft. It follows from the G1-5 fix, which made row 4 build B10's plan but left this item out. After row 2, `usage_status` returns windows only and reads no transcript, so item 3's gain may be small now. The plan does not say that. Fix: either add item 3 to row 4 with a test that compact never calls the hook, or state in the compact-form bullet that item 3 is not built. The stated source would be that row 2 makes the hook read only the windows, with its measured cost if you give one.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-29): G2-1 is settled by the risk-mitigation writer's diff, and both mitigations it was given are applied: the medium one (`phase-6/risks.md` → `## 7. Shared resources`, here `M-7`) and the first further finding's (`_lap_sessions` on the shared `LAP_FILE`, here `M-F1`), which is low and applied by the owner's standing answer (`supporting/gates/phase-6/risks.md` → `## Round 2 (recheck)`). No blocking note is open, so the gate passes. G3-1 is minor, its severity unchanged, and is fixed now, not deferred, by the same standing answer (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`): it goes to a fresh writer before the reviewer's first lap, as send-back 1 of 2 of this revision. Evidence checked by the orchestrator: `git grep` at HEAD gives the old pattern `lap-(\d+)\.md` at `common/scripts/amc_check.py:987` and `claude/scripts/amc_host.py:362` only, and the plan's leftover check has no search for it. The plan is 292 of 300 lines. The reply's `read:` line is the diff and the affected-boundary evidence the task named.

I read the diff in full and checked its facts against HEAD (`amc_check.py`, `amc_host.py`, both test files and `codex/`) and the risk report. G2-1, M-7 and M-F1 are resolved. I raised one new note on the leftover check, and I did not run any tests.

read: diff, risks.md, plan.md, amc_check.py, amc_host.py, test_amc_check.py, test_usage.py, codex/ (git grep)

G2-1 [minor] resolved. Row 4 now builds B10's item 3: `project_status(root, activity="", usage=True)` skips the `usage_status` hook (`:1193-1197`) when `usage` is false, and `cmd_status` passes `usage=not args.compact`. The `HostHooks` test (`:1130-1180`) checks that compact leaves `USAGE == []` and that the full `status` prints `{"windows": {}}` with one hook call. The test would fail without the task. The test host module is kept across the two `main` calls (`set_host` returns the same module for the same root), so `USAGE` accumulates as the test expects. The plan also states the measured cost: compact 5.95-5.99 s with the Claude host, 0.58 s without, and the post-row-2 saving not measured.

M-7 [minor] resolved. Row 5's "one checkable end" bullet now has the risk report's wording:
- Codex lists in `unsettled:` each Codex test it changed and each that fails against `common`.
- A failure needing a change in `common/`, `claude/` or `tools/` is a blocker for the owner, who chooses a fix brief (RULE-16) or Codex's adaptation from a handoff.
- The plan has no wave for a fix brief after Codex.

This does not contradict the waves, the files, the `test` lines, or the spec's `## Constraints`.

M-F1 [minor] resolved. Row 4 is in wave 2, after row 1 makes `LAP_FILE`. It has `_lap_sessions` match `re.fullmatch(core.LAP_FILE, path.name)`, with `# noqa: F821`. `claude/scripts/amc_host.py` and `claude/tests/test_usage.py` are in row 4's files and in the closing table. The new test adds `lap-0.md` and `lap-01.md` with sessions T5 and T6, and expects `{"T1": ("spec", 1), "T2": ("spec", 1)}`. The 2-tuple matches row 2's "gives `(subject, lap)`"; at HEAD the function returns 3-tuples. Under the old `lap-(\d+)` pattern that test would count T5 and T6, so it fails without the change.

Checks on the changed lines, all of which hold:
- **Cited lines:** HOST `:351-362`, `_lap_sessions` at `:397`, TC `:726`, `HostHooks` `:1130-1180`, TU `:69-77`, `:179` and `:595-607` are as cited. No test names `_lap_sessions`.
- **Codex facts:** there are 21 `project_status(` calls in `codex/`, all passing `root` alone. The `amc_run.py` lines `709, 817, 884, 922` and `test_runtime.py:334` are right. `core.cmd_status` is at `codex/scripts/amc_host.py:84` and `usage_status` at `:56`.
- **Tests that pin the changes:** I found no other test pinning the usage hook or `--compact` in the compact path.
- **Waves and files:** wave 2 holds row 4 alone. Its overlaps with rows 1 and 2 are in earlier waves. The closing table, the wave text, the Codex table and row 5's handoff agree.
- **Citations and owner work:** citations are by section heading, and no work is given to the session or left to the owner.
- **Row 4's size:** it is five files and three pieces, but the plan's own size line says the lap piece is "one line and one test", and the item 3 piece is a keyword argument, a conditional and one test. It is still one short task that fits in a 150-line brief. The risk report's size check covers this: it expects the briefs stage to split row 4 only if it exceeds the size.

G3-1 [minor] plan.md:122-134 (the leftover check's S1 to S4; the lap bullets at `:173-177` and `:243`) — Rows 1 and 4 replace the name `lap-(\d+)`, at `amc_check.py:987` (`_reviews`) and at HOST `:362` (`_lap_sessions`). None of S1 to S4 searches for it, so row 5's `test` and each brief's last step cannot show the old pattern gone. If row 1 or row 4 leaves one behind, nothing catches it. Trigger: a brief changes one of the two readers and leaves the other. Consequence: two lap-file patterns stay in the code, which is the divergence B22's shared pattern is meant to remove. Evidence: code path; the S1-S4 text at `:125-134` has no such search, and the writer also flagged it as unsettled. Origin: new in this work. It dates from the G1-5 fix that made row 1 own `LAP_FILE`, and the HOST half comes from the M-F1 addition in this draft. Fix: add S5 (rows 1 and 4), for example `lap-\(\\d\+\)` over A, with its count at `33b02e1d` (`amc_check.py:987`, `amc_host.py:362`) and "none after". Then change "S1 to S4" to "S1 to S5" in the leftover check, row 4's and row 5's `test` lines and the "dropping by file" list. Both rows run the new search over their own files.

notes:
G2-1 [minor] resolved
M-7 [minor] resolved
M-F1 [minor] resolved
G3-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md:122-134 — no leftover search covers the old lap pattern `lap-(\d+)` (`amc_check.py:987`, `amc_host.py:362`) that rows 1 and 4 replace, so the check cannot show it gone; a surviving copy would leave two lap-file patterns — add S5 for it (rows 1 and 4; count at `33b02e1d`; none after) and extend "S1 to S4" to "S1 to S5" in the leftover check, row 4's `test` and row 5's `test`

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: risk mitigations
- Disposition (orchestrator, 2026-11-29): G3-1 is settled by the send-back's diff, and no new note is raised; no note is open, so the gate passes and the plan goes to the reviewer's first lap. The orchestrator ran S5 as the plan writes it at HEAD: `git grep -n -E 'lap-\(\\d\+\)'` over `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` gives `claude/scripts/amc_host.py:362` and `common/scripts/amc_check.py:987`, and none over `codex`. The plan is 294 of 300 lines. The reply's reading is the diff and the affected-boundary evidence the task named.

G3-1 [minor] resolved

Checks, all on the changed lines:
- **Count and lines:** S5, run as written with `git grep -n -E` over A, gives 2 hits in 2 files. They are `claude/scripts/amc_host.py:362` and `common/scripts/amc_check.py:987`. `codex/` has none, so the plan's "2 in 2 (CHK `:987`, HOST `:362`; `codex/` none)" holds.
- **Pattern:** In ERE, `lap-\(\\d\+\)` matches the literal text `lap-(\d+)`. The new form `lap-([1-9][0-9]*)` does not match it. The hits in `common/scripts/amc_check.py:933` and `codex/scripts/amc_review.py:674` are the new form and are not matched.
- **Quoting:** The pattern sits in backticks like the other searches. A brief writer has to wrap it in single quotes to run it, which the other searches need as well. I don't count that as a defect.
- **"S1 to S4":** The only remaining hits are the two the writer changed. `grep` finds none left in the plan.

Rulings on the writer's reports:
- **Briefs for rows 1 and 4:** Yes, each would put S5 in its last step over the right file. The leftover-check rule makes each brief's last step run its searches over its own files. S5 is tagged "(rows 1, 4)", and "Row 1's last step shows CHK's gone, row 4's HOST's" names which hit each row removes. Row 4's HOST edit is the `_lap_sessions` bullet, which drops its own `lap-(\d+)\.md`. Row 1's CHK edit is the S23-S24 bullet for `_reviews`. The note's "both rows run the new search over their own files" holds.
- **Dropping-by-file list:** No exemption is needed. The tests the rows add name `lap-0.md` and `lap-01.md` (TU in row 4's tests, and the row 1 bullet's prose). Neither matches S5. The plan's own `lap-(\d+)\.md` text at lines 22 and 247 is outside A.

pass

## Round 5 (recheck)

- Checked: `25c6f583`, the change's commit; the plan is unchanged since
- Send-backs: 0 of 2, revision: RULE-16 change approved by user (the fix brief's row, wave 4)
- Disposition (orchestrator, 2026-11-29): pass; no open note was carried and none is raised. The round rechecks only the change the owner approved in the merge stage (`supporting/decisions/20261129T121550Z-merge-phase-6-add-fix-brief.md`): one row added to `## Briefs`, its diff `git diff 25c6f583^..25c6f583` on the plan. The gate's commands on the changed plan, before the checker: `amc_check.py frontmatter` and `amc_check.py caps`, both `ok` (295 of 300 lines).

pass

I checked the new row against the diff, the owner's decision record, C32, the `## Briefs` table and `claude/tests/test_usage.py`. Nothing needs a note.

- **Wave:** the row is in a new last wave, 4, after waves 1 to 3.
- **Title:** "Give a status test a Codex weekly reading" matches the title in C32's disposition update. The decision approves "a status test with a Codex session", and the title says the same thing.
- **File:** the row names only `claude/tests/test_usage.py`. The `StatusUsage` class is at line 69 and the `codex_session` helper at line 133, in `UsageFixture`. The row names no file under `codex/`.
- **Form:** the row is `| 4 | title | files |`, the same three columns as the other rows. The diff adds only that one line, and the plan stays within its 300-line cap.
- **Scope:** the row adds nothing beyond what the owner approved.
