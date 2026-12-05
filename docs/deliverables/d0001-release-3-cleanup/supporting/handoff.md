---
type: log
summary: briefs phase 8: stopped by the usage gate (Claude's 5-hour window at 89% of 90%, resets 2026-11-30T11:50Z); all nine briefs are drafted, five have passed their gate, two have open minor notes with decided fixes, two await their first round; resume with /amc:pbbm.
---

Deliverable: `d0001`, "Release 3: a clean and lean AMC". The briefs stage of phase 8 (`backlog-and-records`), on `amc/d0001/phase-8`, stopped on the usage gate before a batch of three writers and one checker: `stop: claude_five_hour 89% resets 2026-11-30T11:50:00+00:00 (needs 2.01235% + reserve 3%, max 90%)`. Paths below are under `docs/deliverables/d0001-release-3-cleanup/` unless they start with `docs/`.

## Done

- The plan's approval is recorded and committed (`324b3b4a`, decision record `supporting/decisions/20261130T105638Z-plan-phase-8-approval.md`).
- One owner question in this stage, answered "Same place as before (Recommended)": Codex's handback for phase 8 is the committed file `docs/supporting/codex-d0001-phase-8/handback.md`, one line per known-issues line: fixed, gone or unfixed (`supporting/decisions/20261130T111353Z-briefs-phase-8-codex-handback-place.md`). The plan's wave 3 item 6 was changed for it by a fresh writer (`fc9155cb`, a RULE-16 change approved by the user; the plan is 292 of 300 lines) and passed its gate recheck, round 9 (`0f4dd25b`).
- All nine briefs are drafted, each by its own writer, each stray check passed. Every draft's `frontmatter` and `caps` checks pass, and every `test` value decodes with `json.loads` and parses with `bash -n -c`.
- Gate passed and committed (five briefs, all of waves 1 and 2):
  - `phase-8/wave-1/cut-the-backlog-tool-to-check-and-list.md`: round 1, pass.
  - `phase-8/wave-1/delete-the-record-code-outside-codexs-folders.md`: round 1, pass.
  - `phase-8/wave-1/say-blocking-finding-where-a-review-laps-findings-are-meant.md`: round 1, pass.
  - `phase-8/wave-1/point-the-guides-at-the-cut-backlog-tool.md`: round 1, 1 blocking and 2 minor notes; one send-back; round 2, pass (`a79f5f6f`).
  - `phase-8/wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog.md`: round 1, 1 minor note; one send-back; round 2, pass (`a7feb633`).
- Candidate C44 (the new known-issues summary holds `: `) is recorded and settled as not a limitation: both frontmatter readers print `ok` on it (`supporting/issue-candidates.md` → `## C44`, `85d89531`).

## In flight

Nothing is running: no subagent, no worktree, no brief branch. Not started, in this order:

1. `phase-8/wave-3/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones.md`: round 1 is committed (`6541982a`) with one minor note open, G1-1: the B44 "Now:" text says `common/templates/known-issues.md` says a record "names" its issue and place, and the template does not say it (only `common/reference/stage-common.md` does). The approved plan's "B44, B48, B53" point makes the same claim. Two fixes, both decided in the gate record's disposition and neither started: a RULE-16 small correction of that one phrase in the plan (a fresh plan writer, `roles.design_writer`; then the plan's gate recheck, round 10, its diff from `0f4dd25b`; commit `briefs phase 8: RULE-16 correction: …`), and send-back 1 of the brief (a fresh writer with G1-1 word for word from the gate record; then its recheck, round 2, diff from `6541982a`).
2. `phase-8/wave-3/write-codex-handoff-1.md`: round 1 is committed (`583959ff`) with three minor notes open, G1-1 to G1-3. Send-back 1 is not started. How each is fixed is in the gate record's disposition: the count of the backlog search over `codex/` is re-measured in the `test`; the handoff's section 5 names each carried copy's original (known-issues lines 42/54, 44/56, 46/58, 48/66, 50/68, 86/88) and tells Codex that a line and its copy are one finding and get the same word; `<evidence>` is the rest of the handback line after the third ` | `. Then its recheck, round 2, diff from `583959ff`.
3. `phase-8/wave-4/sweep-the-known-issues-list.md`: a draft, committed with this note, no gate round yet. Run its first round (`full`) after item 2's fix, and give its checker the handoff brief as an input: it reads the handback in that brief's line form, `- KI <line> | <id> | <word> | <evidence>`. Its writer's readings, for the checker: the six pairs are as in item 2, and a copy goes when its own word is fixed or gone; a pair whose two words differ fails the `test` and the builder reports it in `unsettled:`; the handback is read with `git show HEAD:docs/supporting/codex-d0001-phase-8/handback.md`, and a missing or malformed one stops the builder (`unsettled:`); the 40 lines that go for certain are known-issues lines 10-25, 28-40 even, 52, 70, 74-84 even, 96-108 even, 112 and 118; `depends_on` is the two wave 1 briefs that fix line 25, the wave 2 brief (for the S2 count) and the handoff brief; the `test` does not check the `summary:` rewrite or the collapse of blank-line runs, because the plan's "Test:" line has neither.
4. `phase-8/wave-4/require-lap-metadata-when-writing-a-lap-file.md`: a draft, committed with this note, no gate round yet (`full`; the other wave 4 brief is item 3's). Its writer's readings, for the checker: no test for a bare call is added (the plan's "Test:" line has none); `ReviewCommand.META` goes in as the seventh positional argument; the S4 search runs over the plan's whole set A, a hit outside the brief's files fails the `test` and goes in `unsettled:`; a Codex call still without metadata at build time goes in `unsettled:`. Today the `ast` walk finds `common/tests/test_amc_check.py:815` and `codex/tests/test_review_sessions.py:491, 513, 570` without metadata.
5. Then the review laps on the whole set (`review-briefs`, subject `phase-8/briefs`; no lap has run), and the approval. `briefs` is not a stop in the settings: `approve` runs with `briefs phase 8: approved after review`.

## Next

1. `/amc:pbbm`, once Claude's 5-hour window has reset (2026-11-30T11:50Z). The stage goes on from the committed records above.
2. By the owner's standing answer (intake decision `supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`), every checker note and review finding is fixed before approval, minor ones included.
3. Told to the owner in chat, not asked, and still open to their word: `AGENTS.md:117` ("no deliverable is part-way: each backlog entry going in is `done`") stays as written, named as a kept line in the guides brief, because the plan names no change to the release conditions (gate record of that brief, rounds 1 and 2); and the plan's one wrong phrase about the known-issues template gets the small correction in item 1 above.
4. For the next session's tasks: the shared task texts this session gave its writers and checkers, and the helper that copies a checker's reply into a gate record, are in `docs/supporting/temp/briefs-task-20261130T105939Z-1/` (untracked scratch: `common.md`, `checker-common.md`, `gate.py`, whose transcript path names this session's file and must be changed). A stray snapshot lists the paths dirty when it was taken: commit none of them until that batch's stray check has run.
5. The backlog clean-up writer left an empty probe folder, `~/Projects/amc-probes/remove-finished-entries-and-the-tracking-fields-from-the-backlog/`; its builder reuses it.
