---
type: backlog
summary: The one list of open work on AMC itself - each entry with the owner's words (checked word for word), priority (Now / Next / Later / Known gap), status, what is known and still missing. Accepted gaps are also lines in docs/KNOWN-ISSUES.md. Checked by tools/backlog.py.
---

# AMC backlog

How it is used: `AGENTS.md` → "Backlog". The entry form: `docs/templates/backlog-entry.md`.

```
python3 tools/backlog.py list        # by priority
python3 tools/backlog.py check       # validate every entry
```

Entries keep their number and never move. Now means needed for the next release. A done or closed entry is removed; git history keeps it. A number with no entry in this file names a removed one.

## B12 · Hand-ins 9b: each subagent gets its slice

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F8); docs/supporting/claude-usage-feedback/changes.md (S2, S12); docs/supporting/consistency-audit/pass-2-texts.md (T11, T30); docs/supporting/release-3-feedback/feedback.md (the message, batch 1); docs/supporting/release-3-feedback/context-management/ai-context-management.md; docs/supporting/release-3-feedback/context-management/context-management-intake.md
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Context management agents see md
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · batch 1, typed answer
  > I thought I had put a markdown in here explaining how I sw context management happening? did I not download it?
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F8
  > post 1 wrote so many documents it f older up context, can you look at the docs and see what can be done to avoid such situations.

### What is known
- S12 was measured by role. 65% of the plan and spec reading is in the briefs stage, by brief writers and checkers. Builders already read only their brief.
- T30: the scout gets the whole maintainer guide.
- T11: the do-not-read rule misses `<deliverable>/supporting/`.
- A context curator, from the owner's two documents of 2026-11-27 (`docs/supporting/release-3-feedback/context-management/`):
  - A short-lived agent picks what each worker receives for its task, with provenance (path, section, revision, why). It marks a quoted source, a summary, an inference and an open question apart, and says where omitted detail can be recovered.
  - AMC's code fixes a deterministic minimum (the task, scope, authority records, the procedure's inputs) and lints the result: required records present, references resolve, under a cap.
  - The worker can ask for more; the curator is not the sole judge.
  - It runs at boundaries (before a dispatch, on a changed task or revision, on recovery), not after every call, and rebuilds its own view from the records.
  - Reviewers keep their complete evidence: a review is never curated.
  - The first document recommends folding the first experiment into this entry: one stage, with brief writers and checkers first, compared with today's fixed hand-ins, counting the curator's own cost.
  - The second document proposes the same as a "context steward" at phase handoffs: a packet with fixed sections (goal and exit criteria, locked decisions linked not paraphrased, state, findings, files with reasons, what was left out), capped at 8K tokens to start.
  - Its inputs name files from another layout (`MODELS.md`, `docs/technical_decisions/`), not AMC's.
- Both documents say to measure first: a baseline run before any target (B84).

### What is still missing
- The design. Whether B29 (reading weight) joins it.
- Curated hand-ins or fixed slices, or a fixed minimum plus curation.
- Where the curator runs (an orchestrator step or a subagent), its model, and the cap.
- How a worker asks for more, and how the result is recorded.
- The baseline and the comparison (B82, B84).

## B13 · Reviewer kept across laps, review inputs (map group 6)

- Priority: Next
- Status: open
- Date: 2026-11-13
- Source: docs/supporting/claude-usage-feedback/interview.md (F16, F21); docs/supporting/codex-work-review/findings.md (review D1); docs/supporting/consistency-audit/pass-3.md (collision 2); docs/supporting/release-3-feedback/feedback.md (batch 1)
- Area: shared
- Plan: none

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F21
  > the reviewer should be able to stay alive so that we don't keep sending huge amounts of data to a new reviewer each time. Essentially, one review agent per subject until ready is returned.
- 2026-11-17 · docs/supporting/codex-work-review/findings.md · review D1
  > What I really wanted was to keep a reviewer session alive so they had the context and wouldn't need to refind context on every review, so that when we did a fix we could just tell it it was fixed and the reviewer that was still live would know where to look and what to do.
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F16
  > It should have access to out be pointed to parts of the discussion that are relevant to the spec and plan so it can determine whether the orchestrator file instructions or drifted

### What is known
- It decides where the review fallback and the continuation machinery live (T1, T16 to T21, S16 to S21): shared, or behind the Codex host.
- The same-vendor reviewer was split into B86 on 2026-12-01 (docs/supporting/release-3-feedback/feedback.md, batch 1), with the review fallback (T1).
- C9's three controls need an answer.
- Its trial on one project-a subject is the first whole lap inside a project.
- 2026-11-30 (amc-notes.md line 113): `common/templates/review-change.md:2-3` tells the change reviewer to read only the brief, the diff, the touched files and the glossary. In d0001 phase 8, wave 4, Codex returned ready on two changes whose safety rested on a record outside the diff (Codex's handback) and on callers in other folders, without opening either. The gate's checker and each brief's `test` covered them. The template has no place for a brief's own named inputs.
- 2026-12-03 (amc-notes.md line 130): the change prompt has no slot for a user's standing decision made after the brief's approval and before lap 1 that changes the change's behaviour (a builder's candidate issue fixed within scope). In d0002 phase 3, wave 1, the session added one sentence naming the decision record to the prompt.
- 2026-12-03 (amc-notes.md line 132): Codex's lap 1 on d0002 phase 3, wave 1 returned one blocking "missing necessary review context" finding and no review of the code: "Read only" leaves out the brief's own inputs (plan sections, the code it replaces), which a brief may say to follow. `common/reference/stage-common.md` → "Review lap" has no path for a finding only the prompt can fix: no builder fix, and a lap over an unchanged change.

### What is still missing
- Everything; it is not planned. Codex adapts if the machinery moves.

## B14 · Lap rules: repeated findings, the lap count on additions, the pre-review checker (map group 7)

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F5, F14, F15); docs/supporting/claude-usage-feedback/changes.md (S6, S7, S11)
- Area: shared
- Plan: none

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F15
  > we got stuck in an infinite review loop again
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F14
  > when we add to the plan or spec the review count should reset
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F5
  > What I am interested in is what the blockers were and how they made it through

### What is known
- The sequence `check-parity-coverage` took 7 laps (S6).
- The pre-review checker passed 10 of 11 documents that then failed Codex's first lap (S11).
- The "no automatic reset" texts read against F14 (pass 1, ambiguous).
- It is easier after B9's consolidation.

### What is still missing
- S11 is your call: strengthen the checker, or accept that the review finds blockers.

## B15 · Plan stage: brief names Claude Code refuses (map group 13)

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F18); docs/supporting/claude-usage-feedback/changes.md (S8)
- Area: shared
- Plan: none

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F18
  > isn't this a waste of tokens:

### What is known
- The optional interrogation was split into B89 on 2026-12-01, with the owner's newer words on it.
- Subagent writes of a `.md` whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS are refused.
- The list of what a question may ask (charter rule on asking the user) is shared with B9.
- `session.md` restates that list differently (T24).

### What is still missing
- Where the plan check reads brief names (no such check exists today).

## B19 · Shell text: builders' edits, files written with cat, command text (map group 17)

- Priority: Later
- Status: open
- Date: 2026-11-19
- Source: docs/supporting/status-and-bookkeeping/s13-shell-text.md; docs/supporting/status-and-bookkeeping/plan.md (A3)
- Area: shared
- Plan: none

### Your words
- none recorded · option A3 in status-and-bookkeeping/plan.md put it on the map, not planned

### What is known
- Measured on project-a's output cost: code edits through Python $6.0, files written with cat $14.7, command text $27.1.

### What is still missing
- The design.

## B31 · Make every hard-coded value configurable

- Priority: Later
- Status: open
- Date: 2026-11-01
- Source: common/PROPOSALS.md (its idea line removed at d4612855)
- Area: shared
- Plan: none

### Your words
- none recorded · common/PROPOSALS.md: "deferred by the maintainer before the demo"

### What is known
- Covers branch names, the worktree folder, commit formats, Codex flags, findings per lap, templates and prompts.

### What is still missing
- Which values matter.

## B33 · Two forms of every document: a short summary for people, a dense one for agents

- Priority: Next
- Status: open
- Date: 2026-11-17
- Source: common/PROPOSALS.md (its idea line removed at d4612855); docs/supporting/release-3-feedback/feedback.md (the message, batch 1, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · batch 1, typed answer
  > I think I touched this in AMC notes, but I think we should reconsider what we write and how, nowadays we write documents for both humans and AI, but I don't think we do either well, we should probably write two documents one for humans (a short summary) and a longer one for AI agents that will not have the fluff that humans need
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > I don't think the briefs should be human readable, humans approve a plan summary and outline,but the particular briefs are for the AI
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)
- none recorded · common/PROPOSALS.md

### What is known
- The saving is unmeasured. B12's slices remove most whole-document reading first.
- The owner's answer of 2026-12-01 is the answer to a cut-off line about the orchestrator's tokens ("reduce the amount of write and reads of nee"): it widens this entry to every document, in two forms.
- B58 holds the plan's two versions and briefs written for agents only (the owner, 2026-11-20).

### What is still missing
- A test on one project's plan and spec.

## B35 · A SessionStart hook on /clear that says where the project stands

- Priority: Later
- Status: open
- Date: 2026-11-01
- Source: claude/PROPOSALS.md (its idea line removed at d4612855)
- Area: claude
- Plan: none

### Your words
- none recorded · claude/PROPOSALS.md

### What is known
- Each stage's closing line already names the next command.

### What is still missing
- nothing

## B36 · Lower reasoning effort for roles doing routine work

- Priority: Later
- Status: open
- Date: 2026-11-17
- Source: claude/PROPOSALS.md (its idea line removed at d4612855); docs/supporting/claude-usage-feedback/changes.md
- Area: claude
- Plan: none

### Your words
- none recorded · claude/PROPOSALS.md

### What is known
- Reasoning was an estimated 46% of project-a's output cost. Which roles keep their quality at lower effort is unmeasured.

### What is still missing
- A measurement.

## B39 · What a change's full round reads

- Priority: Next
- Status: open
- Date: 2026-11-08
- Source: docs/supporting/backlog/amc-notes-triage.md (E1, from the project notes C11, C12, C13, C16, C39)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C11, C12, C13, C16, C39), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All five Next (Recommended)

### What is known
- project-a, 2026-11-08 to 11-11. A checker on Sonnet read touched files as diff hunks or greps in four rounds: waves 9, 11, 12 and 22, and wave-3 move-rsi-kernel-file. That happened even with line counts and chunking in the hand-in, and each time cost a retry round.
- A 50-file, 38,499-line copy brief could not be read in one round. The user scoped it to the diff against the source checkout (decision 20261108T003435Z).
- Now: amc-checker.md:17-21 says "all of each" and stage-common.md:145-147 lists every touched file. Completeness is judged by the `read:` line alone (stage-common.md:157-158), so a checker that lists a path it admits it did not read counts as complete.
- d0001, 2026-11-23 to 2026-11-30: a `full` checker's `read:` line named files its own reply said it read in part, by grep, through the diff or not at all, in 14 notes (amc-notes.md lines 26, 27, 48, 49, 51, 53, 65, 67, 69, 72, 73, 79, 101, 111).
- Phase 2 wave 3: 3 of 7 first `full` rounds were incomplete (line 49).
- Phase 3 wave 1: 2 of 5 (line 53).
- Phase 4 wave 1: 2 of 2 (line 65).
- Phase 5 wave 1: 3 of 3 (line 69).
- Every one of those checkers ran on sonnet at medium, the checker role's default (claude/defaults.json `roles.checker`).
- Document rounds too: the closeout checkers of phases 2, 4 and 5 cut a `Must read:` of about 50 to 60 records on their first try (lines 51, 73).
- A checker given the builder's report read it in place of five inputs and said it "relied on the builder's table" (2026-11-24, line 48).
- A file over the Read tool's size limit was read only around the changed lines; the checker's text does not say to read it in parts (2026-11-23, line 26).
- Two incomplete rounds in a row become a blocker question (stage-common.md:154-155), even when the two checkers together read every file (2026-11-23, line 27).
- One checker passed after 3 tool calls in about 15 seconds against 4,518 lines (2026-11-29, line 79).
- Another, asked what each call returned, said its `read:` line "overstated" what it read (2026-11-29, line 101).
- A recheck has no `read:` line, so evidence it is told to read can go unread unseen (2026-11-29, line 88).
- Line 72 (2026-11-28): a checker read the 1,526-line `amc_check.py` as "lines 800-900, 1290-1310 only" and replied `pass`.
- Line 111 (2026-11-30): a complete `read:` line, with a caveat in the same reply that the diff was seen only in part. The procedure has no word for that; the session checked it and recorded the round complete.
- Line references at a717b1c5: "all of each" is amc-checker.md:14-19; the touched files are listed at stage-common.md:134-138; the incomplete-round rule is stage-common.md:148-155 (the "Now:" bullet above cites amc-checker.md:17-21, stage-common.md:145-147 and :157-158).
- 2026-12-02 (amc-notes.md line 123): in d0002 phase 1, wave 4, bulk mechanical rewrites of 120 to 200 record files, with diffs of 0.6 to 3.7 MB, could be read whole neither by the change's checker nor by Codex. The owner chose a generated list of every distinct text swap plus the full diff of a sample of files.
- 2026-12-02 (amc-notes.md line 126): d0002 phase 1, wave 5, round 2's checker listed every touched record but said it read them through the diff's hunks only; by the rule the round counts.
- 2026-12-03 (amc-notes.md line 134): d0002 phase 3, wave 2, the agent files' round-1 checker listed the five agent files in `read:` and said it "did not open the five agent files separately". The session recorded the round incomplete from the reply's words, where for line 111's caveat a session recorded it complete: sessions handle the same case differently.
- 2026-12-07 (amc-notes.md line 141): in d0003 phase 3 the round-1 `full` checker (sonnet/medium) returned `pass` with no `read:` line at all, twice (wave 1 plugin-manifest-readme, wave 2 release-script), though its task said the line names every path opened. Each cost an incomplete round and a second checker. `claude/agents/amc-checker.md:75-76` asks for the line just before the ending; `:78` "End with exactly one of these" lists `pass` alone.

### What is still missing
- A whole-file rule the checker follows, a completeness test beyond the `read:` line, and a defined scope for very large files and for copy or vendoring briefs.

## B40 · Gate commands: time limits and commands still running

- Priority: Next
- Status: open
- Date: 2026-11-08
- Source: docs/supporting/backlog/amc-notes-triage.md (E2, from the project notes C14, C17)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C14, C17), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All five Next (Recommended)

### What is known
- project-a, 2026-11-08, wave 16: `timeout 1800 make test-gpu` exited 124 after 28 of 47 tests passed, with no failure. The text has only "A failure: Send-back" (stage-common.md:135-136).
- project-a, 2026-11-09, wave 24: a send-back builder rebuilt `target/` while the round's GPU run was still going. The run loaded stub PTX and failed with `CUDA_ERROR_INVALID_PTX`.
- Now: build.md:67-68 and 91-94 spawn into the same worktree without waiting. stage-common.md:556 waits only for builders.

### What is still missing
- What a command cut off by its time limit counts as, and a rule that a builder waits for the round's commands to end (or that a command whose worktree changed under it is void).

## B41 · The plan's briefs table: brace globs and same-wave dependencies

- Priority: Next
- Status: open
- Date: 2026-11-07
- Source: docs/supporting/backlog/amc-notes-triage.md (E3, from the project notes C5, C8)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C5, C8), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All five Next (Recommended)

### What is known
- project-a, 2026-11-07, phase 1: 18 table rows used brace globs (`src/{abi,layout,ptx}.rs`). They passed three gate rounds and two laps, and 7 of 9 brief writers copied them. A change to an approved document fixed it.
- fnmatch does not expand braces (amc_check.py:366-369, `_allowed`), yet templates/brief.md:9 says "fnmatch globs allowed".
- project-a, 2026-11-07, plan review L1-1: a prerequisite was placed in the same wave as the brief that needed it. plan.md:28 has the rule but not the reason: each brief gets a fresh worktree from the phase branch.

### What is still missing
- A ban on brace globs (in the template text or a check), and the fresh-worktree reason stated in the plan writer's task and the template.

## B42 · Pinning tests: where to search, and tests kept unedited

- Priority: Next
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E4, from the project notes C23, C48)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C23, C48), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All five Next (Recommended)

### What is known
- project-a, 2026-11-10: five f32 briefs missed a 5e-12 check in `crates/cuda-core/benches/*.rs`, and three of five full-round checkers passed them. The search covers only "the project's tests" (briefs.md:27-30, plan.md:20-22).
- project-a, 2026-11-12, phase 4: the Files column (templates/plan.md:30, plan.md:64-66) cannot mark a test the brief must keep passing unedited. A read-only shared test therefore counts as a change and forces briefs into separate waves. The run improvised `unchanged:`.
- The checker-strength side of C23 is B14 (S11).

### What is still missing
- A search scope that includes benches and other checks, and a way to list read-only pins apart from changed files.

## B43 · An approved document at its cap

- Priority: Next
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E5, from the project notes C22, C24, C45)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C22, C24, C45), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All five Next (Recommended)

### What is known
- project-a, 2026-11-10: a change to an approved document to the phase 2 plan was fitted under the cap by packing very long lines (lines 318-319 after cd95eab). Phase 2's plan was 380 of 380 lines with no defined way to split it.
- project-a, 2026-11-11, phase 3: a merge fix brief's row took the plan from 400 to 405 lines, and the user raised `caps.plan` to 410.
- Now: the cap counts lines only (amc_check.py:340). Caps (stage-common.md:192-195) defines a split only for a brief. merge.md:64-65 does not say whether the change is the row alone or also a wave entry.
- d0001 phase 4 (2026-11-24, amc-notes.md line 61): a plan drafted at its cap, 300 of 300 lines, had no room for the risk check's mitigations.
- With them it reached 322 lines, and the owner split the phase (spec revision 1).
- stage-documents.md:31-40, the risk mitigations step, says nothing about the cap.
- 2026-11-25 (line 68): an approved spec-change proposal made the spec 401 lines against its 400 cap, found only after the approval; the owner was asked again and raised the cap to 401.
- 2026-11-30 (line 116): phase 8's plan sat at 298 of 300 lines, so its fix brief's wave 5 got a table row and no `### Wave 5` section.
- The proposal's gate checks only that each current text is word for word in its section (`common/reference/stage-documents.md:106-110`). The text is applied after approval (`:114-120`), and `approve` checks no cap (`common/scripts/amc_check.py:1301-1341`).
- Line references at a717b1c5: the cap counts lines at amc_check.py:342 (`cmd_caps` from :335); "Caps" is stage-common.md:181-184; the merge fix row is merge.md:56-66 (the bullet above cites amc_check.py:340, stage-common.md:192-195 and merge.md:64-65).

### What is still missing
- What happens when a change to an approved document or merge fix pushes an approved plan over its cap, and whether line length counts.

## B44 · Known-issue lines the `issues` check accepts

- Priority: Next
- Status: open
- Date: 2026-11-07
- Source: docs/supporting/backlog/amc-notes-triage.md (E6, from the project notes C10, C19, C31, C42, C47)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C10, C19, C31, C42, C47), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All four Next (Recommended)

### What is known
- project-a, 2026-11-07, -09 and -10: writers paraphrased the issue and where parts. At the phase 1 merge, 10 of 14 lines failed; phase 2 hit it again. A second writer copied spans from the records.
- project-a, 2026-11-11: a partial fix that rewords a line can never pass against the old record (phase 3, clean-up-common-cuh). A known issue the user raised unprompted needed a second question, and has no candidates entry.
- Now: `common/reference/stage-common.md` → "Known issues" says a record "names" its issue and place, and `common/templates/known-issues.md` gives the line's shape and says nothing about the record, while `common/scripts/amc_check.py` `issue_provenance` (`mentions`) wants each of them word for word. No text covers rewording a line or an issue the user raises unprompted.
- 2026-12-02 (amc-notes.md line 122): `common/reference/stage-common.md` → "Commits" gives the decision body as `Question:`, `Options:` and `Answer:` only, and the question rarely names the code location. Earlier records passed only through an unprompted `Scope:` line; in d0002 a record made as the procedure says had to be redone.
- 2026-12-03 (amc-notes.md line 129): a line written in fresh words failed twice in d0002 (phase 1, candidate C14; phase 2's merge stage, candidate C20), each needing a correction commit.

### What is still missing
- Say in the procedure, the template and the writer's task that the issue and where parts are copied word for word from the record. Then define a reworded line's provenance and how a user-raised issue is recorded.

## B45 · Merge stage: check results, CI and the PR body

- Priority: Next
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E7, from the project notes C30, C33, C34)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C30, C33, C34), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All four Next (Recommended)

### What is known
- project-a, 2026-11-10: phase 1's PR #19 merged with CI failing at Clippy (run 42654061381). Phase 2's PR #20 was caught only because the session chose to wait for CI. merge.md:105-109 runs `gh pr merge` right after `gh pr create`.
- The closeout (merge.md:18) is written before the checks (:58). The results go only into the approval question (:78-79), so phase 2's session wrote `phase-2-merge-checks.md` by hand.
- A fact found after approval changes the closeout, but no step updates the PR body. On this machine `gh pr edit --body-file` failed with a Projects (classic) GraphQL error, and `gh api -X PATCH` worked.

### What is still missing
- A committed record of the checks' results, a wait for the PR's CI before merging, and a step to update the PR body.

## B46 · More than 20 subagents at once

- Priority: Next
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E8, from the project notes C21)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C21), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All four Next (Recommended)

### What is known
- project-a, 2026-11-10: Claude Code refuses more than 20 concurrent subagents, so in a 25-brief phase the last five Agent calls failed.
- Now: host-claude.md:51 says one message with all calls, and briefs.md:16-17 says start as many as the usage gate admits. The gate (amc_host.py `cmd_budget`) does not know the host limit.

### What is still missing
- Name the limit, and cap each batch at 20, with the rest spawned as slots free.

## B47 · Worktree commands that `cd`

- Priority: Next
- Status: open
- Date: 2026-11-11
- Source: docs/supporting/backlog/amc-notes-triage.md (E9, from the project notes C41)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C41), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All four Next (Recommended)

### What is known
- project-a, 2026-11-11: `cd <worktree> && make test-cpu` moved the session's working directory into the brief's worktree. Claude Code then said it must not `cd` back, while gate records, laps and merges belong in the main checkout.
- Now: stage-common.md:133 says only "in its worktree". There is no `git -C`, `make -C` or subshell guidance anywhere.
- It recurred twice in d0001: 2026-11-29 (amc-notes.md lines 78 and 97), phase 6 wave 1 and phase 7 wave 2. The second time the session stopped and asked the owner (decision `20261129T195017Z`). Release 3 still has only "Change, in its worktree" at `common/reference/stage-common.md:124` (not `:133`).

### What is still missing
- A rule to run worktree commands without a bare `cd`, plus the tool fact.

## B48 · Checker notes on text outside the change

- Priority: Later
- Status: open
- Date: 2026-11-07
- Source: docs/supporting/backlog/amc-notes-triage.md (E10, from the project notes C9, C43)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C9, C43), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-07: a change's checker raised G1-1 on the brief's own text (a line-number citation). Builders never edit the brief.
- project-a, 2026-11-11: the recheck of an approved brief's change to an approved document diffed from the previous round's commit (stage-common.md:150-151). It showed `status: draft → approved` and drew a false note, G3-1.
- Now: minor notes are no longer deferred: open minor notes go, word for word, to the next subagent that revises the work (`common/reference/stage-common.md` → "Pre-review gate"), and a builder never edits the brief. A change's checker still reads the brief (`claude/agents/amc-checker.md` → "full"), and a recheck still diffs from the previous round's commit (same "Pre-review gate" section).
- 2026-11-30 (amc-notes.md line 106): a change's checker noted (minor) that the README beside three deleted scripts still told readers to run them. The README was outside the brief's `files`. Handled as a change to approved documents, it took one owner question, a plan writer, a brief writer, a send-back, three document gate rounds, the builder's one line and its recheck: seven subagents for one sentence.
- 2026-11-30 (line 108): a checker note whose fix the brief's own `test` ruled out (30 kept lines of `docs/BACKLOG.md` still naming removed entries, while the brief kept every other line byte for byte). It took one owner question, a plan writer, a brief writer, their two rechecks, a fix builder and the change's recheck: six subagents for one sentence.
- Its cause was a leftover search that left out the file the names were removed from (line 109).
- Wider than the brief's own text: the same light route is missing for any checker note whose fix lies outside the brief's `files`, or that the brief's `test` rules out (`common/reference/stage-common.md` → "Send-back", `:189-206`; `common/reference/stages/build.md:61-64`).

### What is still missing
- Keep the change checker off the brief's own text (or route such a note to a writer), and use a recheck diff for approved documents that shows only the change.

## B49 · A stale risk report after a plan revision

- Priority: Later
- Status: open
- Date: 2026-11-07
- Source: docs/supporting/backlog/amc-notes-triage.md (E11, from the project notes C6)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C6), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-07, phase 1: a fix renumbered the plan's waves and left phase-1/risks.md citing old waves (waves 4-14, and wave 3 for the launch API).
- Now: the risk check runs once, after the draft's gate (stage-common.md:221-223). Nothing re-runs it or flags its references after a lap fix or a change to an approved document.

### What is still missing
- A step that re-checks or flags the report's references when the plan changes.

## B50 · A spec revision during a phase

- Priority: Later
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E12, from the project notes C25, C26)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C25, C26), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-10: spec revision 2 was due on `main`, which was 330 commits behind `amc/phase-2`. The user chose to run it on the phase branch (decision 20261110T172352Z).
- The revision dropped 10 approved, unbuilt briefs (waves 4-8), and no status or procedure marks a dropped brief.
- Now: spec.md:11-12 is unchanged. Brief statuses are draft, approved, merged (GLOSSARY.md:58, amc_check.py:89). `_stage` (amc_check.py:1300) and merge.md:12-13 expect every brief merged.
- d0001 phase 4 (2026-11-24, amc-notes.md line 62): the owner split the phase at its plan stop.
- The stop committed its handoff on the phase branch while `amc:spec` runs on `main`.
- Nothing says what becomes of a phase branch whose draft plan predates the spec change, which plan.md:8-10 ("Branch") would continue from.
- Line references at a717b1c5: the spec stage runs on `main` at spec.md:13-14; brief statuses are at amc_check.py:87-88 and common/GLOSSARY.md:55; `_stage` is amc_check.py:1133; every brief merged is merge.md:11-12 (the bullets above cite spec.md:11-12, GLOSSARY.md:58, amc_check.py:89 and :1300, and merge.md:12-13).

### What is still missing
- Which branch a mid-phase revision runs on and how the phase branch takes it, plus a status for dropped briefs.

## B51 · Stage bookkeeping: the lock label and a stale handoff note

- Priority: Later
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E13, from the project notes C27, C29, C46)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C27, C29, C46), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-10 and -11: the lock is taken at session.md:199 with `--what "<stage>[ phase <N>]"` (:132), but the stage comes from `status` at step 5 (:205). Runs worked around it by labelling the lock "pbbm phase 2" or by running `status` first.
- project-a, 2026-11-10: the phase 2 handoff note stayed after the stage resumed and finished. It is written at stage-common.md:557-559, read at :26-28 and reported by amc_check.py:1450, and nothing removes it.
- Both parts recurred in d0001: a stale handoff note that the next `build phase 6` run would read two stages later (2026-11-29, amc-notes.md line 82), and a typed `/amc:pbbm` with no line to take the lock's label from (2026-11-30, line 117). Line references now: the lock is taken at `common/reference/session.md:137` and `:170-171`, and the stage comes from step 5 at `:172-174` (not `:199`, `:132`, `:205`); the handoff note is read at `common/reference/stage-common.md:18-19`, written at `:443-446` (not `:26-28`, `:557-559`), and reported by `common/scripts/amc_check.py:1273-1274` (not `:1450`).

### What is still missing
- An order of steps that names the lock with the stage, and a step that removes or retires the handoff note once acted on.

## B52 · A defect the approval brief's writer reports

- Priority: Later
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E14, from the project notes C32)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C32), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-10: the approval writer found two closeout list items run together on one line. The run improvised "a fix of a defect the approval brief's writer reported" as the revision type.
- Now: its observations go only to proposals, known issues or AMC notes (stage-common.md:365-367). The revision types are draft, blocker fix, risk mitigations, user's edits and resume edit (:174-175).
- The same gap for other workers. 2026-11-29 (amc-notes.md line 85): both fix writers of a closeout returned a `candidate issue:` about the document under their own gate.
- A send-back carries only a round's open checker notes (`common/reference/stage-common.md:189-194`), and a worker's report is not a task to fix (`:393-399`). The session sent the confirmed candidate to a second fresh writer as send-back 2 of 2, which left none for a note the recheck might raise.
- 2026-11-30 (line 116): the closeout's writer raised again (C45) a note the briefs stage had settled without a fix. The merge stage adds a fix brief only for a failing check (`common/reference/stages/merge.md:56-66`); the session used that path by hand.
- 2026-11-30 (line 119): `claude/agents/amc-writer.md:41-48` and `:58-59` give no form for "nothing to report". A writer's line saying "No new candidate" was recorded as candidate C46, because every line is kept (`stage-common.md:385-388`), and the closeout's checker then required it in the closeout.
- Line references now: the approval writer's observations go to the lists and notes at `common/reference/stage-documents.md:62-64` (not `stage-common.md:365-367`); the revision types are `stage-common.md:114-116` and `:165-166` (not `:174-175`).

### What is still missing
- A route and revision type for fixing a defect it finds in a gated document.

## B53 · Known-issue fixes and checks that read the list

- Priority: Later
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E15, from the project notes C35, C44)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C35, C44), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-10: every fixing brief lists `docs/KNOWN-ISSUES.md` (stage-common.md:522-523), so no two can share a wave (plan.md:28). Phase 3's four fixes took waves 1-4.
- project-a, 2026-11-11: lines added at merge broke a project test that reads the list (`tests/pilot_table.rs`), which cost a fix brief and a second merge run.
- Now: a line is added only by a user's decision (`common/reference/stage-common.md` → "Known issues"), not recorded at each gate. The brief that fixes a line still lists `docs/KNOWN-ISSUES.md` in its `files` (same section), so two fixes cannot share a wave.
- 2026-12-03 (amc-notes.md line 133): in d0002 phase 3, a known issues line the user's decision added in wave 1 (C27), after the briefs' approval, made wave 2's removal brief `test` (entry and line counts of `docs/KNOWN-ISSUES.md`) fail on a correct build. The session found it from the builder's report and made two small corrections (that brief and wave 3's), with gate rechecks. Nothing tells the session, when it adds such a line, to check later briefs whose `files` or `test` name that file.

### What is still missing
- A way for a fix to name its line for later removal without sharing the file, and a check run (or a plan-stage warning) once lines are added.

## B54 · The builder's `unsettled:` line

- Priority: Later
- Status: open
- Date: 2026-11-11
- Source: docs/supporting/backlog/amc-notes-triage.md (E16, from the project notes C40)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C40), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-11: add-benchmark-jobs listed six unsettled choices. The session improvised: the checker tested them, and the user was asked about the rest (decision 20261111T091225Z).
- Now: build.md:56-60 requires the line, and amc-builder.md:30-31 says "The orchestrator decides". No step says how.

### What is still missing
- What the session does when `unsettled:` is not `none`.

## B55 · Design save: `support.js`

- Priority: Later
- Status: open
- Date: 2026-11-07
- Source: docs/supporting/backlog/amc-notes-triage.md (E17, from the project notes C1)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C1), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-07: `Main.dc.html` loads `./support.js`, which the artifact's file listing lacks (the Design type supplies it at view time). The save could not fetch it, so the saved page does not render.
- Now: amc-designer.md:33-35 still says to keep and fetch `support.js`. That wording (6ce64047, run 4) is older than the note, and it has not changed since.

### What is still missing
- A save that works when `support.js` is not published, after checking the current Design type's listing.

## B56 · Remote Control after an approval that clears context

- Priority: Later
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E18, from the project notes C28)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (C28), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-a, 2026-11-10: at the spec stop the approval itself cleared context. The typed `/clear` and `/amc:pbbm` then arrived as text in the middle of a turn.
- Now: host-claude.md:163-164 still says "approve, then type `/clear` and `<next command>`". B11 also touches this section.

### What is still missing
- Say to type them only when the session did not start again by itself.

## B57 · Quoted frontmatter values are not unescaped

- Priority: Later
- Status: open
- Date: 2026-11-10
- Source: docs/supporting/backlog/amc-notes-triage.md (E19, from the project notes R1)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in the project's docs/supporting/amc-notes.md (R1), read for B18
- 2026-11-20 · docs/supporting/backlog/amc-notes-triage.md · option you chose
  > All ten Later (Recommended)

### What is known
- project-p (Codex edition), 2026-11-10: a double-quoted `test` value with escapes, run as parsed, gave `SyntaxError`. Decoding it with `json.loads` worked.
- Now: `parse_frontmatter_text` strips the quotes and does not unescape (common/scripts/amc_check.py:286). The Codex edition loads this parser (codex/scripts/amc_core.py:7), and templates/brief.md:10 double-quotes `test`.
- 2026-11-29 (amc-notes.md line 90), d0001 phase 7: nine brief writers wrote `test` in three forms (inner quotes as `\"`, no inner quotes, 90 bare inner quotes), and one more held a lone `\1`. `frontmatter` passed all nine, and two checkers called the bare form correct. The session had two rewritten so that all nine decode with `json.loads` and pass `bash -n`; 11 of the 29 approved briefs of phases 3 to 6 use `\"`. The quotes are now stripped at `common/scripts/amc_check.py:287-288` (not `:286`).

### What is still missing
- Unescape double-quoted values, or forbid escapes in `test`.

## B58 · A prioritised project list with intake questions, and plans with a one-page summary

- Priority: Next
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/backlog/plan.md (Your words); docs/supporting/amc-builds-amc/plan.md (The interview); docs/supporting/release-3-feedback/feedback.md (a fifth message)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · a fifth message
  > Ideally I would just tell AMC intake to take the next item in the roadmap.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · a fifth message
  > the roadmap is just a list ordered by priority of the work we should do.
- 2026-11-20 · docs/supporting/backlog/plan.md · 09:30 message
  > For intake I think We need a script or a template (or both) that populates our ideas md, or similar file
- 2026-11-20 · docs/supporting/backlog/plan.md · 09:30 message
  > So we need to track the priority of each item of feedback, but also extra information that you may need for implementation, as for certain items of feedback I didn't provide enough information so we had to jump through hoops to determine what the issue actually was.
- 2026-11-20 · docs/supporting/backlog/plan.md · 09:30 message
  > So we need two versions of the same plan. A human readable concise summary, and an AI readable verbose plan where everything small thing is addressed.
- 2026-11-20 · docs/supporting/backlog/plan.md · 09:30 message
  > Briefs I think only need to be AI friendly imo
- 2026-11-21 · docs/supporting/amc-builds-amc/plan.md · option you chose
  > One list, the backlog's form (Recommended)
- 2026-11-21 · docs/supporting/amc-builds-amc/plan.md · option you chose
  > Priority, then only what can't be looked up (Recommended)

### What is known
- Split from B8 on 2026-11-21. It is the first deliverable AMC builds on itself, after B8's release 2 (docs/supporting/amc-builds-amc/plan.md → design 12).
- Now: The proposals list is a project's `docs/PROPOSALS.md`, one line per idea with its date and why it is not planned, and no priority. `_proposals` reads it (common/scripts/amc_check.py:1319) and the progress page shows it. Nothing is asked when an idea is added.
- This repo's backlog was the trial: the entry form (docs/templates/backlog-entry.md) and tools/backlog.py.
- The list, as the owner chose: the plugin's project list takes the backlog's entry form, cut to what any project needs (your words, date, priority, what is known, what is missing). This repo's backlog is then its project list and shows on the progress page. Touches and the overlap checks stayed this repo's own tooling until release 3 removed them (d0001 intake Q13).
- The questions, as the owner chose: one fixed question on priority (Now, Next, Later or Known gap). Then the agent reads the project and asks only what it could not find out, one at a time, three at most (where it was seen, what was expected, how to tell it is fixed). "Don't know yet" is recorded as still missing.
- Now: phase plans have no human summary. This repo's form is docs/templates/plan-summary.md: one page, 40 lines at most, beside the full plan. It has a section "Decisions this plan made without you", which nothing in the process gives the user today. Briefs stay for agents only.
- Overlap tracking for the process is B60 (the owner, 2026-11-22), not part of this entry.
- The harness refuses a subagent's Write to a file named `summary.md` (claude/AGENTS.md → Verified tool facts, 2026-11-02).
- This repo's ordered list is `docs/ROADMAP.md` (2026-12-01): one deliverable per item, both editions in one list. Today intake takes a file or text (common/reference/stages/intake.md:31-39); nothing reads a roadmap.

### What is still missing
- The list's file name in a project, and how existing `docs/PROPOSALS.md` files move (project-a and project-p each have one; project-t, restarted on 2026-11-21, has none).
- When the questions are asked: as each item is added, or at one sitting for the unsorted ones.
- Which documents get a summary (phase plans; the spec).
- the charter's new sentence on the proposals files; the maintainer edits it (shared with B17).

## B59 · The Codex edition builds with AMC

- Priority: Next
- Status: open
- Date: 2026-11-21
- Source: docs/supporting/amc-builds-amc/plan.md (The interview)
- Area: codex
- Plan: none

### Your words
- 2026-11-21 · docs/supporting/amc-builds-amc/plan.md · option you chose
  > Claude first, Codex after one deliverable (Recommended)

### What is known
- the charter's new wording on how AMC is built (B8) covers both editions: each switches at the maintainer's word. The Claude edition switches with B8.
- Until it switches, Codex builds `codex/` with a reviewed plan and adapts to `common/` changes from handoff notes, as now.
- The switch is by a handoff note to Codex, after the first deliverable (B58) has merged. Codex's guide is Codex's to edit (the charter's rule on each vendor's own area).
- Host transitions between deliverables exist in the shared scripts (AGENTS.md → Deliverable boundary hooks). They have not run on this repo.
- Until briefs can be built by vendor (B61), a Claude-led deliverable holds nothing for Codex: its matching change is Codex's own plan. This entry is Codex leading a run with its own edition.
- 2026-11-30 (amc-notes.md line 105, candidate C42): with the host takeover gone in release 3, nothing in `common/`, `claude/` or `tools/` reads which edition is running a project (`git grep active_host` finds it in `codex/` only). So a Claude-edition run on a project the Codex edition is running mid-deliverable is not refused, and a writer reported it could admit a lap Codex has validated but not yet recorded (code path, unverified).

### What is still missing
- The first deliverable's notes on running AMC on this repo.
- How two hosts share one project's records in practice, and where Codex works while a Claude-edition deliverable is on a phase branch.

## B60 · Overlap tracking and a release line, in the process

- Priority: Next
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-builds-amc/plan.md (Your words, and the interview's batch 3)
- Area: shared
- Plan: none

### Your words
- 2026-11-22 · docs/supporting/amc-builds-amc/plan.md · typed message
  > I think we seem to be forgetting that the improvements made to this repo are just likely changes that need to be ma the amx prices too
- 2026-11-22 · docs/supporting/amc-builds-amc/plan.md · options you chose
  > Overlap tracking,Release and work lines
- 2026-11-22 · docs/supporting/amc-builds-amc/plan.md · option you chose
  > A new entry, plus a rule (Recommended)
- 2026-11-22 · docs/supporting/amc-builds-amc/plan.md · option you chose
  > Next (Recommended)

### What is known
- The message was read as "the improvements made to this repo are just as likely changes that need to be made to the AMC process too"; the owner answered on that reading.
- Overlap tracking, here until release 3 removed it (d0001 intake Q13): each entry declared the file sections it touched, and tools/backlog.py showed where open entries met (`overlaps`), what changed under an approved plan (`drift`) and what a build touched against what it declared (`commits`).
- Overlap tracking, in the process: only "briefs in the same wave share no file" (common/reference/stages/plan.md:28). Nothing is tracked across phases, deliverables or list entries.
- Release and work lines, here: a release line nobody works on, loaded from a separate checkout, with a gate between the work line and it (AGENTS.md → How changes are made, "Branches and releases").
- Release and work lines, in the process: the branch `main` is fixed in 7 procedure files and 2 shared scripts, with the Codex edition's own (docs/supporting/amc-builds-amc/plan.md → "What was read"). There is no base-branch setting, and the charter's "Not in v1" lists release stages for projects.
- B8 swaps the branch names in this repo so the process runs here unchanged (the owner, 2026-11-21). That stands; this entry is the process's own version.
- Shown to the owner and not chosen for this entry: release 1's step rules, and usage as `/usage` readings per step.
- The rule the owner chose with this entry is built by B8 (its design 4): an improvement to how this repo works gets a backlog entry for the process when it is made.

### What is still missing
- Overlap tracking: what a project tracks (list entries, deliverables or phases), and whether the checks move into the shared scripts. B58's answer of 2026-11-21 keeps touches and the overlap checks as this repo's tooling; this entry asks the question again for the process.
- Release and work lines: a base-branch setting, a release stage, or both. A release stage is in the charter's "Not in v1", which only the maintainer changes.
- Whether the two are one deliverable or two.

## B61 · A brief built by the other vendor

- Priority: Next
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-builds-amc/plan.md (the interview's batch 4); docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > The handoffs to other vendors should be in the form of a brief so that we can use AMC build with the other vendor
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)
- 2026-11-22 · docs/supporting/amc-builds-amc/plan.md · typed answer
  > Changes should be made hand in hand we don't want a drift in the tools. If a change to Claude and common is happening the plan needs to cover both vendors. There will be a brief for the Claude change and a brief for the codex change , and possibly one for the common first
- 2026-11-22 · docs/supporting/amc-builds-amc/plan.md · typed message
  > What are you on about, it would be part of the build phase, in codex we would use AMC:build and point it to the brief for codex
- 2026-11-22 · docs/supporting/amc-builds-amc/plan.md · typed answer
  > It can go in the backlog a next. The workaround for the time being will be a plan for the Claude change and a plan for the codex change, so they act independently and I will have to manage the drift

### What is known
- The owner's design: a deliverable that changes `common/` or one edition plans the other edition's change too. One plan, with a brief for the shared change first where needed, a brief for the Claude edition and a brief for the Codex edition. Codex's brief is part of the build stage: Codex builds it with its own edition's build command, pointed at that brief.
- Not possible today: neither edition's build command takes a brief (claude/skills/build/SKILL.md, codex/skills/build/SKILL.md), the shared build stage builds every unbuilt brief of the phase (common/reference/stages/build.md → Inputs), and a brief has no field naming its vendor (common/templates/brief.md).
- Until it is built, the owner's workaround (2026-11-22): a plan for the Claude change and a plan for the Codex change, acting independently, with the owner managing the drift (docs/supporting/amc-builds-amc/plan.md → design 4).
- Now, in the process: the build stage spawns its own builder on every brief (common/reference/stages/build.md), every brief runs every command of the spec's `checks` (common/reference/stage-common.md → Pre-review gate), and a review lap goes to the one reviewer the host names (claude/reference/host-claude.md → Review lap). Nothing lets a brief name the vendor that builds it.
- Two more places assume one vendor (Codex's plan lap 2 of B8, L2-1 and L2-2): a brief's `model` must be one of the host's own (common/scripts/amc_check.py:314), and the build stage's resume and correction paths spawn the host's builder (common/reference/stages/build.md, "Markers" and "Waves").
- A hand-built Codex brief inside a Claude-led run was planned and dropped the same day (Codex's plan laps 1 to 3 of B8, and the owner's correction): nothing of it is in B8's guide text.
- Claude never launches Codex to build, and Codex never launches Claude (docs/supporting/release-1/plan.md → "Rules for every step", rule 2).
- B58 is the first run under the workaround; the drift it leaves between the editions is this entry's evidence.
- d0001 ordered Codex handoffs between Claude waves (its spec.md → Constraints).
- build.md:78-82 gives such a handoff no stop unless `wave` is in `stops` (2026-11-22, amc-notes.md line 17).
- A wave stop's continue starts the next wave in a fresh context through the clear dialog (host-claude.md:177-180), and nothing checks that Codex's change is committed first (2026-11-24, line 54; again 2026-11-30, line 110).
- Each time the session left the dialog out and told the owner the order by hand: 3 notes in d0001.
- Line reference at a717b1c5: the brief `model` check is amc_check.py:316-317 (the bullet above cites :314).
- 2026-12-07 (amc-notes.md line 140): the Codex brief format allows `files` under `codex/` only (`common/reference/stages/briefs.md:49`), but d0003 phase 3's Codex brief needed the repo-root `.agents/plugins/marketplace.json`, because `codex plugin marketplace add <owner/repo>` reads only the clone's root (codex-cli 0.174.0). Codex's review blocked on it in laps 1 and 2; the owner's answer let the brief list it (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md`, with a plan change). The format has no route for a file Codex owns outside `codex/`.

### What is still missing
- How a brief names its vendor, and what the build stage does when it reaches one that is not its own.
- Who reviews a brief the other vendor built, and how that lap is recorded.
- Which checks run on which brief when a shared change comes first.
- Whether both editions get this at once.

## B63 · The diff check reports a deleted path still named elsewhere

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q20, gaps G3, G5)
- Area: common
- Plan: none

### Your words
- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose
  > Sentences now, scripts later (Recommended)

### What is known
- Today `common/scripts/amc_check.py` `cmd_diff` checks paths against `files` only, so nothing checks that the plan put the files that name what a row deletes or renames into `files` (`stages/plan.md` → "Draft" asks for them, from phase `procedures`, as a sentence).
- Proposed: the plan puts those files in the brief's `files` (built as a sentence in phase `procedures`, in `common/reference/stages/plan.md` → "Draft"), and `cmd_diff` reports a deleted path still named elsewhere. It applies to every removal.
- Its sentence is built in phase `procedures`; this entry is the script part left over (intake Q20).

### What is still missing
- nothing

## B64 · The gate lists every added lint suppression for the checker

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q20, gaps G3, G5)
- Area: common
- Plan: none

### Your words
- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose
  > Sentences now, scripts later (Recommended)

### What is known
- Today the checker notes a lint suppression (`allow(`, `type: ignore`, `noqa`, `@ts-ignore`, `eslint-disable`) the diff adds whose reason neither the brief nor the builder's `suppression:` lines give (from phase `procedures`), but nothing lists the added suppressions for it, and `cmd_diff` checks paths only.
- Proposed: the gate lists every added suppression for the checker, and each needs its own reason in the brief or the builder's report. The check lists, never fails, because some suppressions are legitimate.
- Its sentences are built in phase `procedures`: the builder's and checker's texts, and the build stage passing the builder's `suppression:` lines to the checker. This entry is the script part left over (intake Q20).

### What is still missing
- nothing

## B65 · A choice says what happens now, what is suggested and what is recommended

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q22)
- Area: common
- Plan: none

### Your words
- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose
  > Now, suggested, recommended

### What is known
- Today `common/reference/stage-common.md` → "Asking the user" step 3 asks for the recommended option first and nothing more; the repo's `CLAUDE.md` (the AskUserQuestion item) says, for a choice about a finding, to state what happens now, what is suggested and what is recommended (intake Q22).

### What is still missing
- The sentence, and the text that carries it.

## B66 · Things are said to the user in words, never ids

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q22)
- Area: common
- Plan: none

### Your words
- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose
  > Words, not ids

### What is known
- No AMC text says it. The nearest, `claude/templates/project-agents.md` → "Built with AMC", asks for "a few words on each blocking finding" after a review lap (intake Q22).

### What is still missing
- The sentence, and the text that carries it.

## B67 · Only the user's words are theirs

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q22)
- Area: common
- Plan: none

### Your words
- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose
  > Only the user's words are theirs

### What is known
- `common/reference/session.md` → "Asking the user" records every answer word for word with its question; no text covers a summary or a hand-in that passes an agent's own reading or default off as the user's rule (intake Q22).

### What is still missing
- The sentence, and the text that carries it.

## B68 · Close against the ask

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q22)
- Area: common
- Plan: none

### Your words
- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · typed answer
  > Close against the ask was a good idea but executed poorly it will need to be revisited and improved on

### What is known
- `common/templates/closeout.md` and `common/reference/stages/merge.md` → "Approval" compare nothing with the intake's rough idea; a piece of work should end with what was done, set against the user's own words from intake, and what comes next.
- The owner's note, word for word, is the quote above: the first try was a good idea, executed poorly (also `docs/deliverables/d0001-release-3-cleanup/spec.md` → "Practices to the backlog").

### What is still missing
- The redesign of closing against the ask.

## B69 · Every `## User decision` links a decision record

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q20, gap G7)
- Area: common
- Plan: none

### Your words
- 2026-11-22 · docs/deliverables/d0001-release-3-cleanup/supporting/intake.md · option you chose
  > Sentences now, scripts later (Recommended)

### What is known
- The gaps text, word for word (`docs/deliverables/d0001-release-3-cleanup/supporting/intake.md` → "G7 · Every user decision has a decision record"): "RULE-1 and RULE-18 ask for a decision record for every answer. `amc_check.py` parses `## User decision` sections, but no check confirms each links a record in `docs/supporting/decisions/`." (release 2's rule numbers)
- Proposed: a deterministic check, through step 4's single decision reader.
- Today `common/scripts/amc_check.py` `_owner_answer` reads `## User decision` only in a lap file.

### What is still missing
- nothing

## B70 · Progress page: a station name sits a few pixels off

- Priority: Later
- Status: open
- Date: 2026-11-30
- Source: docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md (plan stop Q7)
- Area: claude
- Plan: none

### Your words
- 2026-11-30 · docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md · option you chose
  > A Later backlog entry (Recommended)

### What is known
- A station's name sits a few pixels off its neighbours' when the text under the stations differs in height (no text under Merge, or "closeout written" wrapping to two lines at 360 px); seen in group 15's screenshots of project-a's status, and older than that change; the cause is not tested.
- The style is `.st` in `claude/templates/progress.html:96`. No suite renders the page; `claude/tests/test_host_layer.py:128, 142, 258` read its text.

### What is still missing
- The cause, untested; a fix could only be judged by eye.

## B71 · Codex: a Claude review its host refuses, handed to the owner

- Priority: Next
- Status: open
- Date: 2026-11-30
- Source: docs/supporting/release-3/codex-handback-1.md (Should the attended-review branch go into release 3?); docs/supporting/release-3/plan.md (the interview, batch 4); docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: codex
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Codex is constantly blocking review which is really annoying because of:
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)
- 2026-11-30 · docs/supporting/release-3/plan.md · option you chose
  > Out, add an entry (Recommended)

### What is known
- Codex's branch `fix/codex-review-approval-handoff` (two commits of 2026-11-29, `036ddead` and `8e73fe94`, 9 files) repairs how the Codex edition hands a mandatory Claude review to the owner when its host refuses to run it on a relayed answer: a frozen review packet with its SHA-256, the authorization sentence registered as the approval choice's exact text, and the originating stage's thread carried in the blocked handoff (the branch's `docs/supporting/review-transfer-handoff/plan.md`).
- Its evidence: in a project's stage the owner typed the requested authorization sentence, and the controller kept it as unmapped text; earlier selections had failed the host's own approval check (same file, first paragraph). Its verification is synthetic; no live transfer was run (Codex's handback).
- None of it is on `main` (2026-11-30): `codex/scripts/amc_review.py` has neither `--transfer-manifest` nor `--manifest-sha256`, and `codex/scripts/amc_review_transfer.py` does not exist.
- It is built on release 2 (merge base `11c7ac85`, `origin/release`), and `main` has 23 commits in `codex/` since. `git merge-tree` of `main` and the branch conflicts in `codex/scripts/amc_review.py` and `codex/scripts/amc_run.py`, and the branch's new script imports `scoped` from `amc_state`, which `main` no longer defines.
- Codex's assessment (handback): a Codex plan on current `main` with independent plan and implementation review. The port uses the resolved review and handoff paths, the current sidecar routing, the shared lock and clean-checkpoint recovery, and reruns the exact-sentence, changed-packet, refusal, repeated-restart and committed-lap regressions and the Codex suite.
- The owner left it out of release 3 (release 3, step 2). Codex builds it with its own plan (`AGENTS.md` → "One plan per vendor, for now").

- The owner pasted Codex's own recommendation (2026-12-01, docs/supporting/release-3-feedback/feedback.md, the message): AMC surfaces the actual Codex denial in the chat and binds the owner's answer to that denied action. The installed Codex exposes `thread/approveGuardianDeniedAction`; the AMC relay handles ordinary approval prompts but does not use it. These are Codex's words, not the owner's.

### What is still missing
- Whether the failure happens on current `main` in a live run: neither Codex's session nor Claude's reproduced it.
- Codex's plan for the port on current `main`, and its reviews.
- What happens to the branch once the port has merged: deleting it is the owner's call.

## B73 · Risk per file sets how hard a change is reviewed and built

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5); docs/supporting/amc-notes.md (notes of 2026-11-22 to 11-30)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Add risk to files, if a file is deemed high risk more effort needs to be put into the review or the sub agent doing implementation. Or something along those lines. It will give us an additional parameter when assessing the risk of a change.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- Each brief's writer picks its builder's model and effort (common/reference/stages/briefs.md:23-24).
- Checkers default to sonnet at medium effort (claude/defaults.json, `roles.checker`).
- The risk check asks its questions per spec and plan (common/reference/risk-questions.md); nothing rates a file.
- In release 3's run, about half of the first full checker rounds on sonnet/medium read large inputs only in part (B39's new evidence), and every builder report that came back as a placeholder was a sonnet builder (amc-notes.md, 2026-11-23 to 11-30).

### What is still missing
- Who rates a file, and where the rating lives (the project's glossary, the plan, a project file).
- What a high rating changes: the builder's model and effort, the checker's, the number of review laps, or a human look.

## B74 · The Claude edition's Codex reviewer on gpt-6.2-astra

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 2)
- Area: claude
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > codex needs to be updated to use the new astra
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Both (Recommended)

### What is known
- The review lap's command fixes the model: `-m gpt-6-astra -c model_reasoning_effort=xhigh` (claude/reference/host-claude.md:69).
- claude/tests/test_host_layer.py:214 asserts `-m gpt-6-astra`.
- claude/AGENTS.md:221-223 records the flags as a verified tool fact.
- Codex's model list on this machine has `gpt-6.2-astra` and `gpt-6.2-sol` as its newest (`~/.codex/models_cache.json`, 2026-12-01). The owner's own Codex config already uses `gpt-6.2-astra`.
- The Codex edition's roles are a separate entry (Codex's to build).

### What is still missing
- Whether the model becomes a setting instead of a fixed flag (B31).
- A probe that `gpt-6.2-astra` accepts the same flags and the review schema, and its context window.

## B75 · The Codex edition's roles on gpt-6.2-astra

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 2)
- Area: codex
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Codex model needs to be updated, it's sub agents are running on 6.1 sol
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Both (Recommended)

### What is known
- codex/defaults.json gives `gpt-6.1-sol` to the `design_writer`, `writer`, `checker` and `scout` roles. Its `models` list has no `gpt-6.2-*` model.
- Codex's model list on this machine has `gpt-6.2-astra` and `gpt-6.2-sol` as its newest (`~/.codex/models_cache.json`, 2026-12-01).
- Codex builds it with its own plan (`AGENTS.md` → "One plan per vendor, for now").

### What is still missing
- Which effort each role keeps on the new model.

## B76 · Deliverables and their branches named in words

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Instead of deliverable names bei!g d0001 we need to give them an actual name so that they make sense at a glance, if unclear it can be asked as a question at intake
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > the git branch should be the name of the deliverable
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- A deliverable's id is `d` and a four-digit number (common/scripts/amc_check.py:885). Its folder already carries a slug: `docs/deliverables/<id>-<slug>` (common/reference/session.md:21).
- Its branches use the id alone: `amc/<id>`, `amc/<id>/phase-<N>` and `amc/<id>/brief/phase-<N>/<slug>` (session.md:21-22; claude/AGENTS.md → "Verified tool facts").
- The session, the status and the progress page show the id; release 3's run said "d0001" throughout.

### What is still missing
- Where the name is chosen at intake, and the question asked when it is unclear.
- Whether the id stays as a key behind the name.
- The branch form, given git refuses a branch beside one it nests under (claude/AGENTS.md → "Verified tool facts").
- The Codex edition's matching change.

## B77 · Phase names settled at the phase's plan, with a summary

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Phase names need to be better, while I appreciate that during spec we may not have a good name, we should probably update it once we've done the phase plan, as well as give a high level summary
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- The spec names each phase in its `phases` frontmatter and its `## Phases` lines (common/templates/spec.md:5, :19-21). Release 3's phases were named `charter`, `minors-fixed`, `reviewer` and so on.
- Nothing renames a phase after its plan, and nothing gives a phase a high-level summary.
- An approved spec changes only through AMC's commands (`AGENTS.md` → "Built with AMC").

### What is still missing
- Where the settled name and summary live, given the approved spec's names (the plan's frontmatter, the status, the page).
- Whether a branch carries the name.

## B78 · pbbm runs on without clearing; the single commands say "clear, then run X"

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batches 3 to 5); docs/supporting/claude-usage-feedback/interview.md (F13)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > If we're going to clear with every wave should we be using AMC pbbm or should users using pbbm acknowledge that they don't care about context bloat and it just keeps running, and those that do run the commands individually so that they can clear between each wave. The hacked plan mode that includes clear, if you use pbbm you accept that you will have bloated context but it won't stop. Otherwise you use the singular commands and at the end of each increment of work the orchestrator will put a line out saying that you should clear and what command to run next
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > I needed to approve a plan for every brief for phase 2 it feels incorrect.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Yes, those
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Close it, new entry (Recommended)
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F13
  > in cases where we have a lot of waves, like for project-a, the context will get bloated, does it make sense to clear between waves

### What is known
- It replaces the entry for clearing context after every wave, closed 2026-12-01. That entry's plan (docs/supporting/orchestrator-context/plan.md, 2026-11-19, approved, never reviewed or built) stays untouched as the record.
- Today every stage ends with plan mode's clear-context approval, in two forms: "clear" after a stage with nothing to ask, and "approve" at a stop (claude/reference/host-claude.md → "Clear"). pbbm carries on through that approval (claude/skills/pbbm/SKILL.md).
- In release 3's phase 2, a plan titled "# Next: /amc:pbbm" was put to the owner after each wave stop, only to clear and carry on (session transcripts, 2026-11-23 22:52 and 2026-11-24 00:45 and 03:19 UTC). The owner confirmed these were the plans meant.
- The wave stop after a phase's last wave is never asked (its own entry, from the run's notes).
- The phone lacks the clear option (docs/KNOWN-ISSUES.md, first line).

### What is still missing
- Whether pbbm still pauses at the approvals the settings' `stops` name (common/defaults.json: `plan`, `merge`), asked as questions without a clear.
- The single commands' closing line, and where an "increment of work" ends: a stage, a wave.
- The Codex edition's matching change.

## B79 · Fable recommended as the orchestrator

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F1); docs/supporting/release-3-feedback/feedback.md (batch 3)
- Area: charter
- Plan: none

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F1
  > the default orchestrator is going to be fable the reason we were using opus was because we ran out of tokens.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Close it, new entry (Recommended)

### What is known
- It was part of the entry for clearing context after every wave, closed 2026-12-01; this part is kept on its own.
- The Claude addendum says "Opus is recommended. Fable is used only when the settings say so" (claude/CHARTER.md:12). Only the maintainer changes the addendum; a deliverable proposes the wording.

### What is still missing
- The addendum's new wording, and whether `/amc:settings` or the closing line names the model.

## B81 · An intake folder, emptied after intake

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5); docs/supporting/amc-notes.md (line 6)
- Area: common
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > We need an intake folder for the intake markdowns that get moved or removed after
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- Intake takes the rough idea as the command's argument or one file (common/reference/stages/intake.md:31-39). Here the idea is copied from the backlog into a file outside the repo (`AGENTS.md` → "How changes are made").
- Release 3's intake had an idea given as text plus attached files, which no rule covers; the session copied both attachments into the idea file (amc-notes.md line 6).

### What is still missing
- The folder's path, and whether its files are moved into the deliverable's records or removed.
- Whether several files in the folder make one idea.

## B82 · Benchmarks: each stage compared across models and vendors

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > We need end to end tests, but the catch is, as the models get smarter they write better plans and briefs, so it's hard to determine what improved. So we need different integration tests for each part, the planning, the briefs, the builds, the specs, the intake, and one for end to end. We need it built in a way that different models by the same vendor or different vendors altogether can be compared. Our own benchmarking.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > This would allow us to compare the different stages independently and reduce the likelihood of questions. Being raised and the tool getting stuck.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Benchmarks Next, rename Later (Recommended)

### What is known
- The owner's five comparisons, each from a fixed input: the same intake prompt, the same intake output, the same spec, the same plan, the same brief (the message).
- AMC asks the user at its stops and questions; the owner names two routes: "a dangerous human free mode" for a whole run, or a run broken down by stage.
- The suites test AMC's scripts and texts, not what a model writes (`AGENTS.md` → "Commands").

### What is still missing
- How two stage outputs are compared (a judge, a checklist, measured facts), and what is fixed between runs.
- Where the fixed inputs live, and how a stage runs alone from one.
- Which usage and cost figures each run records (the usage entry).

## B83 · A one-shot end-to-end benchmark: a static note-taking app

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > But it would still be useful to have a full e2e test where something can be built, similar to what we did for project-t, but we need something a lot more simple, where the likelihood of questions being raised and needing human intervention is reduced, otherwise all that will ever happen is I will test this on different models and vendors and never get to do anything. It needs to be something simple and easily reproducinle between runs. We will need to track token consumption, costs, all the data to make fair comparisons. And then chart that.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Probably a note taking app, that's simple and not much can be required from it, you just enter notes, and it should be a static html site
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > One thing should be added is that the orchestrator can insert I've unique feature that it thinks will make this note taking app stands out and it's also uniquely useful that no other app really has.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Benchmarks Next, rename Later (Recommended)

### What is known
- The earlier end-to-end runs were the project-t demo runs (docs/supporting/codex-plugin/demo-run-5, demo-run-6, among others). The demo's tools were removed in release 3.
- The owner's idea: a static HTML note-taking app, plus one feature the orchestrator invents, showing how far outside the box each orchestrator thinks.
- A page or chart of each run's figures (the message: "create a static webpage, or something super simple that shows the various data points").

### What is still missing
- The fixed rough idea and the answers given to the questions that remain, so runs repeat.
- How a run is scored, the invented feature included.

## B84 · Usage per phase and wave, recorded and charted

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > If a user provides usages we should keep track of the usage per phase , or wave, or whenever it is given (ideally after each clear) so we can do a different a see/show tokens usage per section and maybe graph it?
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Benchmarks Next, rename Later (Recommended)

### What is known
- The usage gate keeps its readings in a private ledger, `.git/amc-usage-log.jsonl` (claude/scripts/amc_host.py:487; claude/reference/host-claude.md:124-126). Nothing committed records usage per phase or wave.
- The status line saves the 5-hour and weekly percentages to `~/.claude/amc-usage.json` (claude/scripts/amc_statusline.py).
- A Codex lap's `turn.completed` event gives that run's token usage; the lap record keeps none of it (claude/AGENTS.md → "Verified tool facts"; host-claude.md:74).
- The run's notes add two Later entries: a lap record that keeps its duration, and a committed record of the reading that let a stopped run go on.

### What is still missing
- What "provides usages" means in practice: a `/usage` reading typed in, the status line's figures, or both.
- Where the record lives, and the chart (the progress page or the benchmark's page).

## B87 · Codex stops to ask too often, even under pbbm

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: codex
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Codex needs a lot of stopping and starting which is odd, you should look at the project-v docs as it was constantly asking me if it could send this to Claude, if it could proceed with various things, even if it was in pbbm mode
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- The project is `~/Projects/project-v`, a Codex-edition run. Its `docs/supporting/amc-notes.md` has two notes (2026-11-13, 2026-11-26), neither about Codex asking to proceed.
- Codex builds it with its own plan (`AGENTS.md` → "One plan per vendor, for now").

### What is still missing
- Which of the Codex edition's texts make it stop and ask, from that project's records and sessions.
- Which stops the owner expects under pbbm.

## B88 · Questions asked, shown on the progress page; sections that fold

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: claude
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Show questions in the artifact so that people can see what was asked, maybe some of these sections need to be collapsible.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- The page shows only the question awaiting the user; the next update clears it (common/reference/session.md:117-118; claude/templates/progress.html).
- Every answer is recorded word for word with its question in a commit or record (session.md:130).
- Each page update writes the whole status: 43 KB during release 3's intake (amc-notes.md line 10), 35 KB on this repo on 2026-12-01 (the run's entry on update cost).

### What is still missing
- Which questions the page lists (this deliverable's, this phase's), and from where.
- Which sections fold.

## B89 · A walk-through of the plan, and grilling the user, at its approval

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F23); docs/supporting/claude-usage-feedback/changes.md (S9); docs/supporting/release-3-feedback/feedback.md (a further message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · a further message
  > some more feedback, when asked to approve a plan, we should be able to ask Claude to run us throuhg it, and arguably grill us on it, so that if the user gets something different, then it means there's a gap between what is wanted and what was planned
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F23
  > most of the time users won't read the plan nor the spec, so we need to find a way to interrogate the user on the plan to make sure that what the user wants and what is in the plan lines up, this needs to be optional.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- Split on 2026-12-01 from the plan-stage entry on brief names Claude Code refuses.
- The design noted on 2026-11-17: an optional step before approval (ask, always, never), in which the approval summary's writer also returns a few questions on decisions the plan made that the user never made (changes.md, S9).
- Today the plan stop offers only approve or request changes (common/reference/stages/plan.md:77-82).

### What is still missing
- Whether the user asks for it at the stop or a setting turns it on.
- What a gap found this way does: a change request, a spec change, a recorded answer.

## B90 · A shipped plan is never edited

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (batch 2, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · batch 2, typed answer
  > you should NEVER update a plan for a release that has shipped, we can change our minds, but once a plan has been written and shipped you shooulnd't be allowed to edit it, this should be a hard and fast rule
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > All Next (Recommended)

### What is known
- An approved spec, plan or brief changes only through AMC's commands (`AGENTS.md` → "Built with AMC"). Nothing stops an edit to a merged deliverable's documents, or to a by-hand plan in `docs/supporting/`.
- A change of mind becomes a new plan or entry; the old file stays as the record (the owner, batch 3: the entry for clearing context after every wave was closed and its plan left untouched).

### What is still missing
- What "shipped" covers: merged into `main`, or released.
- How it is enforced: a check over the changed paths, a hook, or a rule.

## B91 · The session's name shows where the run stands

- Priority: Later
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Can AMC change the session names, essentially run a /rename to show the phase of the AMC progression
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > Benchmarks Next, rename Later (Recommended)

### What is known
- `/rename` is a command the user types in Claude Code.

### What is still missing
- Whether Claude Code or Codex lets an agent, a hook or a skill rename a session (unchecked).

## B92 · A brief's test is checked before the build

- Priority: Next
- Status: open
- Date: 2026-11-23
- Source: docs/supporting/amc-notes.md (notes of 2026-11-23, 2026-11-24, 2026-11-28, 2026-11-29 and 2026-11-30, lines 32, 52, 64, 70, 94, 114); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 32, 52, 64, 70, 94, 114), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- A brief's `test` exited 1 on the phase branch before any change: it named two test files by dotted module, which load only with `discover -s common/tests` (2026-11-23, line 32).
- That brief passed its gate, Codex's brief-set lap and the owner's approval; the builder found the fault after building.
- Two of five briefs in d0001 phase 4 had prose in brackets inside `test`, a `bash -n` syntax error; one checker passed it (2026-11-24, line 64).
- A brief's step copied test files under `docs/supporting/temp/` and could not run, because each file finds its scripts through `Path(__file__)`; the builder skipped it and two briefs laps passed it (2026-11-28, line 70).
- briefs.md:53-58 has no extra check that a brief's steps or `test` can run.
- amc_check.py:299 checks only that `test` is not empty.
- The gate's `bash -c "$TEST"` was refused by Claude Code's removal check because the `test` ends by removing its probe folder (2026-11-24, line 52).
- It happened again in phase 7: refused twice for tests ending `rm -rf $P`, on Claude Code 2.1.332 (the version line 104 gives for phase 7) (2026-11-29, line 94).
- Eight of the nine probe folders were left under `~/Projects/amc-probes/` (phase 7's closeout.md:14).
- stage-common.md:124 names "the brief's `test`" and gives no way to run it.
- The `rm -rf` comes from this repo's rule: suites run with `TMPDIR` outside the repo, removed after (AGENTS.md:138-140).
- A `test` ending `! grep -rIE …` passed in the brief's worktree and exited 1 in the main checkout, on two lines of the ignored `codex/.package/`; `git grep` found nothing (2026-11-30, line 114).
- plan.md:19 and briefs.md:29 themselves suggest `grep -rn`.
- Separate entries: B57 (quoted `test` values are not unescaped), B16 (where `TMPDIR` goes), B40 (gate command time limits).

### What is still missing
- How the gate tells a `test` that cannot load or parse from one that fails as expected before the build.
- Who removes a gate run's scratch, and whether a `test` may clean up after itself.
- Whether a `test` must give the same result in the worktree and the main checkout (`git grep` over `grep -r`).

## B93 · A fix to a brief that has already merged

- Priority: Next
- Status: open
- Date: 2026-11-23
- Source: docs/supporting/amc-notes.md (notes of 2026-11-23, lines 28, 29); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 28, 29), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- At d0001 phase 1's wave 2 stop, the approval brief's writer reported two candidate issues (C12, C13) in briefs already merged, one from a wave the owner had approved (2026-11-23, line 28).
- The session remade each brief's worktree from the phase branch, marked it `fixing` after `merged`, and ran a fresh builder, the gate's recheck and a second lap.
- At merge, build.md:71-76 removes the brief's worktree and branch.
- The markers (build.md:16-29) have no way back from `merged`.
- stage-common.md:393-399 has a candidate fixed within scope or put to the user, with no route once its brief has merged.
- Every finding is fixed (common/CHARTER.md:89-92), so such a candidate is not left as it is.
- A recheck's diff starts at the previous round's `Checked:` (stage-common.md:144).
- For a reopened brief that revision lies behind other briefs' merged changes to shared files, so the session used the worktree's revision before the fix (2026-11-23, line 29).
- B52 covers only a defect the approval brief's writer finds in a gated document.

### What is still missing
- Reopen the merged brief, or add a fix brief as merge.md:56-66 does for a failing check.
- The recheck's diff base for a reopened brief.
- Whether B52 joins this entry, and whether checker notes whose fix lies outside the brief's files (amc-notes.md lines 106, 108) take the same route.

## B94 · Writers' inputs beyond the stage's list

- Priority: Next
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22, 2026-11-29 and 2026-11-30, lines 7, 8, 19, 74, 84, 116); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 7, 8, 19, 74, 84, 116), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- The owner asked for explorers so that intake questions carry facts; they ran as general-purpose subagents outside any AMC role, gated as `scout` (2026-11-22, line 7).
- intake.md:41-74 has no explore step.
- The roles are design_writer, writer, checker and scout (claude/defaults.json); none explores.
- Intake's commit takes the record, decision records and side notes "and nothing else" (intake.md:87-90).
- d0001's seven exploration reports went into that commit anyway (39e1c95a) (2026-11-22, line 8).
- d0001's spec made the exploration reports inputs to each plan (its spec.md → Decisions, "Inputs").
- plan.md:14-16 gives the plan writer only the spec, the glossary, the design and the previous closeout.
- Phase 1's plan writer was not given the backlog entries' sources, where ids S22 and S35 are defined; its first draft left them undefined and the checker sent it back (2026-11-22, line 19).
- A plan row named phase 5's Codex handoff as the model for a file; briefs.md:19 gives a brief writer only the plan, spec and glossary, so it made up a layout and needed one more pass (2026-11-29, line 74).
- A closeout rerun's inputs left out Codex's plan and six lap files the first draft had used, because merge.md:19-32 is a fixed list (2026-11-29, line 84).
- That cost a checker note, a send-back and a recheck that changed no line.
- Phase 8's first closeout draft was committed without a gate round, so no `read:` line kept its inputs for the rerun (2026-11-30, line 116).

### What is still missing
- An explorer role, or the scout's, and where exploration reports live.
- How a document's named inputs reach later writers and reruns.
- Overlap with B12 (each subagent gets its slice).

## B95 · "Never name these" covers only denied paths

- Priority: Next
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22 and 2026-11-23, lines 18, 24, 33, 35, 45); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 18, 24, 33, 35, 45), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- A hand-in names `docs/supporting/` by default and the denied paths as not to be read, with "never name these in a command, not even to exclude them" (stage-common.md:84-88).
- That sentence was written for denied paths, which Claude Code refuses in any Bash command (host-claude.md:206-209).
- This repo denies only `Edit(/codex/**)` (.claude/settings.json:3-5).
- A brief's leftover check that excludes `docs/supporting` could not run as written; both builders' first attempts were refused (2026-11-23, line 33).
- Under auto mode, all 5 commands carrying those exclusions were blocked across three checkers (2026-11-23, line 36).
- One checker's call was held 61 min 51 s; that gate took three checkers and 65 minutes for one passing round (lines 35, 37).
- `<check> temp` puts scratch under `docs/supporting/temp/` (amc_check.py:13), and the builder and writer are told to use it (amc-builder.md:15-18, amc-writer.md:27-30).
- So a worker told not to name `docs/supporting/` cannot name its own scratch (2026-11-23, line 45).
- A writer may read and append `docs/supporting/amc-notes.md` (amc-writer.md:21-22, :51-55) under the same ban.
- The spec writer's own command to reach that file was refused; the cause was not recorded (2026-11-22, line 24).
- Glob and Grep are not tools in Claude Code (claude/AGENTS.md:136-137), so Bash is a worker's only search.
- A plan writer told not to name `codex/` in Bash could not search it, and one caller stayed unverified (2026-11-22, line 18).
- B12's T11 touches the same do-not-read sentence.

### What is still missing
- Whether `docs/supporting/` stays a folder workers must not read.
- Whether this joins B12.
- Whether auto mode also blocks a search that names a folder the task does not forbid.

## B96 · Check a claim before recommending it

- Priority: Next
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22 and 2026-11-30, lines 20, 115); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-11-22 · docs/supporting/amc-notes.md · note of 2026-11-22, line 20
  > Can you add this to the backlog with proof, that you suggested something without checking the future plan, that you made an assumption without checking, we may need to build a hook, or something similar to protect against this
- 2026-11-22 · docs/supporting/amc-notes.md · note of 2026-11-22, line 20, proof (5)
  > Are you sure it gets deleted, I didn't want to be stuck with leftover code because something was misinterpreted
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- The session recommended skipping two merges on a plan writer's claim that later phases delete the code (2026-11-22, line 20).
- No line of the spec said so, and a checker's note had already said the premise was not in the spec.
- One `grep` of the spec, run only after the owner's question, disproved the claim.
- stage-common.md:305-327 has no step that checks a worker's claim before recommending on it.
- stage-documents.md:34-37 and plan.md:28-32 cover facts about the code as it stands.
- Nothing says a later phase's work is a prediction until its plan is approved.
- A checker's example wording was offered as an option and chosen, though it left out `built`; a second question corrected it (2026-11-30, line 115).
- stage-common.md:314-319 has no step that checks an option's wording against what it replaces.
- It happened 2 times in d0001.

### What is still missing
- A hook, as the owner suggested, or a sentence.
- What a hook could see before a question is asked.

## B97 · Notice a subagent that has stopped

- Priority: Later
- Status: open
- Date: 2026-11-23
- Source: docs/supporting/amc-notes.md (notes of 2026-11-23, lines 34, 35); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 34, 35), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- A checker wrote its transcript for one minute, then nothing for 61 minutes; the host listed it as running and sent the session nothing (2026-11-23, line 34).
- The owner asked whether it was stuck.
- Its last call was held before running for 61 min 51 s, recorded `user-rejected` with `toolDenialBeforeRun: true` when stopped (line 37).
- Whether the classifier never answered or a prompt went unshown is not known; there was no debug log (line 38).
- A background command that reports a transcript unwritten for 8 minutes then watched the next two checkers (line 44).
- host-claude.md:37-54 ("Subagent") has no such watch.
- It happened 1 time.

### What is still missing
- Whether 8 minutes suits builders, which can run long.
- Whether the entry on "never name these" removes the cause.

## B98 · Checks on the phase branch

- Priority: Later
- Status: open
- Date: 2026-11-23
- Source: docs/supporting/amc-notes.md (notes of 2026-11-23 and 2026-11-29, lines 25, 46, 76); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 25, 46, 76), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- One test of the common suite already failed on the phase branch before the first builder; it was found only after every builder of the wave had run (2026-11-23, line 25).
- build.md:5-12 runs no check before the first builder; checks run per change at its gate (stage-common.md:124).
- Phase 2's last wave ran in parallel, so no brief saw the whole tree after every merge (2026-11-23, line 46; checker note G3-2).
- A plan-level search after the last merge could only be asked of the closeout writer.
- The merge stage runs only the spec's `checks` (merge.md:51-54).
- Two of three gate records in phase 6 wave 1 said only "pass" for their commands (2026-11-29, line 76).
- The session ran the five checks on the merged wave by hand, and the result is written only in the wave question.
- A round reads only pass or fail (stage-common.md:119), and its record has no line for commands (stage-common.md:156-164).
- build.md:71-82 runs nothing once a wave has merged.
- Overlaps B45 (a committed record of the merge checks' results).

### What is still missing
- What a check that fails before the first builder leads to: a blocker question or a fix brief.
- Whether plan-level searches become part of the plan.
- The record's form, shared with B45.

## B99 · Spec-change proposal: withdrawn and two-passage changes

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22, lines 21, 22); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 21, 22), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- A proposal has one `## Change <n>` per change, with one current and one proposed text (stage-documents.md:101-105).
- No rule covers withdrawing a change (2026-11-22, line 21).
- Renumbering makes earlier gate notes, which cite changes by number and line, point at other text; a gap in the numbers is not described.
- d0001 phase 1's Change 4 had to rewrite two passages of one section, so it carried two labelled pairs (2026-11-22, line 22).

### What is still missing
- The wording for both.

## B100 · The demo's rough idea goes

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22, line 23); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-11-22 · docs/supporting/amc-notes.md · note of 2026-11-22, line 23
  > For the demo, it's fine, we can add it to the backlog, I don't want to keep changing the spec.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- `common/demo/rough-idea.md` is the one piece of demo logic release 3 left; no d0001 phase covered deleting it (d0001's spec.md → Decisions, "Demo logic removed").
- claude/AGENTS.md:39 has its Layout row.
- Codex's package lists it (codex/scripts/amc_package.py:13) and refuses a missing input (:27-28).
- So Codex stops packaging it before it is deleted.
- Codex's change is Codex's own plan (AGENTS.md:62-73).

### What is still missing
- Codex's plan, and the order of the two changes.

## B101 · Intake asks which commands check the code

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22, line 24); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (line 24), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- The spec writer is told `checks` holds "the exact commands from intake" (spec.md:37).
- Intake lists the commands that check the code among what a question may cover; only the merge question is always asked (intake.md:48-51).
- d0001's intake asked no question about them; the spec writer took them from the project guide's "Commands" (2026-11-22, line 24).
- The spec writer names a CI command intake did not give (spec.md:40-42), which covers CI only.

### What is still missing
- An always-asked question, or the spec writer reading the project guide.

## B102 · What a progress-page update costs

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22, line 10); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > The orchestrator is still eating up a lot of tokens, we need to figure out how to reduce the amount of write and reads of nee
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- Each update runs `status --out` and writes the whole status to the page (stage-common.md:423-429; host-claude.md:99-104).
- The status was 43 KB in d0001's intake, carrying every known issue (2026-11-22, line 10).
- On `main` it is 35,307 bytes: phases 21,559, known issues 2,778, proposals 1,223 (measured 2026-12-01).
- Each interview answer costs a record append and a page update (intake.md:52-63).
- Each question costs one more update (stage-common.md:310-313).
- The next update clears the question (session.md:117-118).

### What is still missing
- What an update costs the orchestrator in tokens, and whether the `file_path` content enters its context.
- Whether an update can send only what changed.

## B103 · A spec approval that does not show on the phone

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22, line 16); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: claude
- Plan: none

### Your words
- 2026-11-22 · docs/supporting/amc-notes.md · note of 2026-11-22, line 16
  > Worth noting on the backlog as a later item that spec approval does not show on the phone
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- The owner said it unasked, at d0001's spec stop (2026-11-22, line 16).
- docs/KNOWN-ISSUES.md:8, its first line, holds the phone gap and says an approval that fails to show again "is added here and removes nothing".
- host-claude.md:143-147 tells the user, before the dialog, that an approval missing from the phone is waiting at the computer.
- B56 is about what is typed after an approval, not about the approval failing to show.

### What is still missing
- Whether 2026-11-22 is also added to the known-issues line.
- What a later Claude Code version shows on the phone.

## B104 · Small text fixes

- Priority: Later
- Status: open
- Date: 2026-11-22
- Source: docs/supporting/amc-notes.md (notes of 2026-11-22 and 2026-11-24, lines 9, 15, 18, 59); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 9, 15, 18, 59), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- Project setup asks about every guide file that lacks AMC's section, even one that already says what the section adds (session.md:86-97; 2026-11-22, line 9).
- A multi-select question cannot be answered "none" unless an option is spent on it (2026-11-22, line 15).
- settings.md:20-23 and :27-29 treat nothing ticked as an answer; host-claude.md:31-35 is the multi-select rule.
- The writer, builder and scout agents list Glob and Grep (claude/agents/amc-writer.md:4, amc-builder.md:4, amc-scout.md:4).
- Glob and Grep are not tools in Claude Code (claude/AGENTS.md:136-137; 2026-11-22, line 18).
- The plan's `ui` field has no rule for a phase that only removes an element from a page; d0001 phases 3 and 4 chose `no` (common/templates/plan.md:6, plan.md:38; 2026-11-24, line 59).

### What is still missing
- Whether Claude Code's multi-select can be submitted with nothing ticked (unchecked).

## B105 · Builder reports that come back as placeholders

- Priority: Next
- Status: open
- Date: 2026-11-23
- Source: docs/supporting/amc-notes.md (notes of 2026-11-23 to 2026-11-30, lines 30, 31, 47, 50, 55, 58, 66, 71, 96, 100, 102, 112); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 30, 31, 47, 50, 55, 58, 66, 71, 96, 100, 102, 112), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- `claude/agents/amc-builder.md:48-49` says the final message is the report itself, "never a placeholder". The rule has stood since 2026-11-06 (c156b18d).
- `common/reference/stages/build.md:53-58` continues the builder once when the report lines are missing, then asks the user.
- 12 notes, 2026-11-23 to 2026-11-30, record 18 builder runs with a report out of shape: lines 30 (2 runs), 31, 47 (2), 50 (2), 55, 58, 66, 71, 96, 100 (3), 102 and 112 (2).
- Forms seen: "placeholder" or "pending" as the whole final message; `commits:` with a pointer and no hash ("see the line below"); `test:` given as "none" although the brief has one (line 58); `test:` cut short with "..." (line 66); one suite reported of a three-suite `test` (line 50); a commit said to be on the phase branch when it was on the brief's branch (line 100).
- Every case was a sonnet builder, at low, medium or high effort. None is recorded on d0001's 10 opus briefs (57 were sonnet).
- Each builder had committed correct work. Each continue that was used returned the report in shape.
- In d0001 phase 7, wave 3, all four builder runs needed the continue (line 102).
- In d0001 phase 8, wave 4, the task gave the rule in the session's own words, and both builders still failed (line 112).
- Line 31: by its own account the builder handed back in the same step as its commit, before the commit had returned.
- Unverified idea: the hand-back runs in parallel with the last command. `amc-builder.md` names no hand-back step after the last command returns (its steps 1-8 end with the commit).
- 2026-12-03 (amc-notes.md line 127): recurs in d0002 phase 2, wave 1: the sonnet/medium builder of the issue forms brief committed its work and ended with the one word "placeholder"; one continue got the report lines. The 13th note, and the first case outside d0001.

### What is still missing
- The cause.
- Whether the session takes `commits:` from `git -C <worktree> log` and `test:` from its own gate run, instead of from the report.
- Whether opus builders do it too.

## B106 · What a brief's checker compares with the plan

- Priority: Next
- Status: open
- Date: 2026-11-29
- Source: docs/supporting/amc-notes.md (notes of 2026-11-29, lines 91, 95, 98, 103); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 91, 95, 98, 103), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- `common/reference/stages/briefs.md:50-52`: a brief's checker gets the plan, its row, the spec, the glossary and the other briefs of its wave.
- Its extra checks (`briefs.md:53-58`) are the row's wave, title and `files`, duplicates within the wave, and the design.
- `claude/agents/amc-checker.md:29` notes "behaviour that differs from the brief", not a brief that differs from its plan.
- Nothing says whether a brief may add what its row lacks. 2026-11-29, line 91: two writers added suite tests their rows did not have; the checkers called it a judgement call; the session took both out on its own reading and told the owner in chat.
- Nothing compares the text a brief has its builder write with what later rows make true. 2026-11-29, line 95: a "Today" bullet that wave 3's rows make false passed 2 gate rounds and a Codex lap. The fix took a brief correction, a gate round, a fix builder and a recheck.
- Nothing applies earlier waves' changes to the base text a `test` compares with. 2026-11-29, line 98: a `test` against `39f7a348` allowed for one of wave 1's two repoints, passed 2 gate rounds and a Codex lap, and failed at the build. The fix was a small correction and a recheck.
- Nothing catches an instruction written inside the text to write. 2026-11-29, line 103: the builder wrote "read it to say what it does" into a Layout row; the change's checker passed it and Codex's lap 1 found it. The fix took a builder, a recheck and a second lap.
- All four happened in d0001 phase 7.

### What is still missing
- A rule on a brief that widens its row, and who decides.
- Whether the checker reads other waves' rows and briefs.
- How a brief marks the text to write apart from its instructions.

## B107 · Closeout sections, and no facts that go stale

- Priority: Next
- Status: open
- Date: 2026-11-28
- Source: docs/supporting/amc-notes.md (notes of 2026-11-29 and 2026-11-30, lines 81, 118); docs/PROPOSALS.md (line of 2026-11-28, removed when read); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 81, 118) and a writer's idea in docs/PROPOSALS.md (line of 2026-11-28), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- `common/templates/closeout.md:9-28` has a section per brief, "Before this phase", "Changes to the approved documents", "Known issues" and "Extra review laps".
- `common/reference/stages/merge.md:37-43` asks the writer for every user decision, the terms of each approval and the candidates decided in the phase. The template has no section for any of them.
- 2026-11-29, line 81: phase 6's closeout writer added `## User decisions and approvals` itself and said so.
- The template's "Known issues" text (`closeout.md:24`) covers only issues the user left open, not a candidate triaged without becoming an issue.
- PROPOSALS line of 2026-11-28 (d0001 phase 5 closeout, note G1-2): extra gate rounds the user chose (an extra attempt, a full round after incomplete ones) have no place beside "Extra review laps", so a writer files them under laps.
- Nothing tells the writer to leave out the branch head and the commit count. Both go stale when the closeout's own gate round commits.
- 2026-11-30, line 118: that happened in phase 7 (the approval brief listed "161 commits at 0fcc90c5" against 165) and in phase 8 (checker note G1-1, which cost a send-back).

### What is still missing
- The sections' names and order.
- Whether the two counts `merge.md:74-78` puts in the merge question (for `merge: pr` only) are all the counts a phase needs.

## B108 · Writers' stray check

- Priority: Later
- Status: open
- Date: 2026-11-29
- Source: docs/supporting/amc-notes.md (notes of 2026-11-29, lines 75, 93); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: shared
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 75, 93), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- `common/reference/stage-common.md:54-62`: one snapshot before a batch of writers, and one `stray` check after the whole batch has returned.
- `stage-common.md:61` says drafts dirty before the snapshot are not the writers'. But `common/scripts/amc_check.py:408-409` reports a path that was dirty at the snapshot and is clean now.
- 2026-11-29, line 75: the session committed a draft with its gate round while other writers still ran, and added that path to `--allow` by hand, twice.
- A file a writer makes and removes during the batch is never seen. 2026-11-29, line 93: a writer reported an untracked `test.txt` at the project root; it was gone when the session looked, and no writer's report named it.
- `claude/agents/amc-writer.md` has no rule on git commands that discard work. "Never discard work" (`stage-common.md:40-41`) is given to the session only.
- 2026-11-29, line 93: a fix writer undid its own bad edit with `git checkout -- <its brief>` and redid it.

### What is still missing
- What the session may commit between a snapshot and its stray check, or whether `stray` ignores a path that became clean.
- A writer's line against git commands that discard work.

## B109 · The wave stop after a phase's last wave

- Priority: Later
- Status: open
- Date: 2026-11-29
- Source: docs/supporting/amc-notes.md (notes of 2026-11-29, line 83); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (line 83), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > if you use pbbm you accept that you will have bloated context but it won't stop. Otherwise you use the singular commands and at the end of each increment of work the orchestrator will put a line out saying that you should clear and what command to run next

### What is known
- `common/reference/stages/build.md:78-82` asks continue or stop after the merge that completes a wave, the last wave included.
- `common/scripts/amc_check.py:1150-1152`: `status` gives `stage: merge` as soon as every brief is merged, before that question is answered.
- So a "stop" answer there is never asked again: the next run goes to the merge stage, and the wave is never recorded as approved.
- 2026-11-29, line 83: seen once, in d0001 phase 6, wave 4. The approval brief's writer told the owner a later run "resumes at this question"; the session corrected that in the question's own text.
- The owner's pbbm line (2026-12-01, quoted above) is about the same stops: when a run stops to clear, and what it says next.

### What is still missing
- One of: ask before the last brief's `merged` commit; keep `stage` at build until the wave's approval commit; or no wave stop after the last wave, since the merge has its own stop.

## B110 · A lap record's duration and reading

- Priority: Later
- Status: open
- Date: 2026-11-29
- Source: docs/supporting/amc-notes.md (notes of 2026-11-29, line 77); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (line 77), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > If a user provides usages we should keep track of the usage per phase , or wave, or whenever it is given (ideally after each clear) so we can do a different a see/show tokens usage per section and maybe graph it?

### What is known
- `claude/reference/host-claude.md:67-74`: a lap writes Codex's events to `$P.events`, in a `<check> temp` folder that is not kept. "This host keeps no other lap records."
- `claude/scripts/amc_host.py:541-553` (`codex_lap_meta`): a lap's metadata holds only the provider, session, model and effort.
- 2026-11-29, line 77: three xhigh laps on Codex CLI 0.172.0 took about 50, 55 and 95 seconds, against about 4 minutes each on 2026-11-17 (0.167.2).
- On the largest of those changes, the reviewer read the script and its test file in line ranges, not whole.
- The session wrote each lap's duration and reading into its `## Outcome` by hand, from the events file.
- The owner's usage line (2026-12-01, quoted above) asks for usage per phase or wave; a lap's duration and tokens are part of it.

### What is still missing
- Which fields the events file gives reliably (duration, files read, tokens).
- Where they go: the lap file's frontmatter, or `$P.meta.json`.

## B111 · A record of the reading that resumes a stopped run

- Priority: Later
- Status: open
- Date: 2026-11-29
- Source: docs/supporting/amc-notes.md (notes of 2026-11-29, line 86); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (line 86), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- `common/reference/stage-common.md:90-100`: the usage gate's `ok` is not recorded.
- A `stop:` is committed through "Stopping" (`stage-common.md:441-451`): the handoff note and the `wip:` commit.
- The readings are kept only in the private ledger, `.git/amc-usage-log.jsonl` (`claude/reference/host-claude.md:126-128`).
- 2026-11-29, line 86: in d0001 phase 6 the gate refused wave 3's review lap at 05:57 UTC (Codex weekly 100%) and admitted it at 08:55 UTC (0%, a new window).
- The closeout could say only that no user decision covers that stop. The merge approval brief's writer read that as a lap that "ran anyway, with no record of your word"; the session gave the ledger's two readings in the merge question.

### What is still missing
- Where the admitting reading is written: the lap's commit body, the handoff note, or the gate record.

## B112 · The plan's own questions at its stop

- Priority: Later
- Status: open
- Date: 2026-11-29
- Source: docs/supporting/amc-notes.md (notes of 2026-11-29, line 89); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (line 89), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)

### What is known
- `common/reference/stages/plan.md:28-32`: the plan leaves to the user only what needs the user's account, a secret or a decision. A spec or a risk report can also put questions at the plan stop.
- `plan.md:77-82`: the plan stop asks to approve the plan or request changes. Nothing says when, or how, the plan's own questions are asked.
- 2026-11-29, line 89: in d0001 phase 7, as in phase 2, the session asked each question with the host's "Ask" after the reviewer first found the plan ready. It then had a writer apply the answers, gated them and ran one more lap before the approval dialog. That order is the session's reading, not a step.
- B58 overlaps: its plan summary has a section "Decisions this plan made without you".
- B89 overlaps: the walk-through and grilling of the user at the plan's approval (split from B15 on 2026-12-01).

### What is still missing
- When the questions are asked: before lap 1, or once the plan is ready.
- Whether applying the answers needs another lap.

## B113 · A compact status of only the keys texts read

- Priority: Later
- Status: open
- Date: 2026-11-29
- Source: docs/PROPOSALS.md (line of 2026-11-29, removed when read); docs/supporting/release-3-feedback/feedback.md (batch 5)
- Area: common
- Plan: none

### Your words
- none recorded · a writer's idea in docs/PROPOSALS.md (line of 2026-11-29), read 2026-12-01
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · option you chose
  > As proposed (Recommended)
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > The orchestrator is still eating up a lot of tokens, we need to figure out how to reduce the amount of write and reads of nee

### What is known
- PROPOSALS line of 2026-11-29 (from d0001 phase 6's plan, "The compact form"): keeping only `stage`, `next`, `active_phase`, the deliverable id, `current_wave` and `handoff` gave 792 bytes, against 1,468 for phase 6's trim, on the phase 5 replay.
- `common/scripts/amc_check.py:1258-1275` (`compact_status`) also keeps `project`, `generated_at`, `branch`, `spec`, `deliverables`, `next_deliverable`, `briefs_merged`, `briefs_total`, `known_issues` and `awaiting`.
- `deliverables` grows by one item for each deliverable.
- On this repo on 2026-12-01 (no wave in progress), `status --compact` printed 856 bytes.
- The session reads it at each run (`common/reference/session.md:148`, `:172`; `stage-common.md:72`).
- The Codex edition reads it too (`codex/reference/host-codex.md:240`, `codex/skills/status/SKILL.md:18`, `codex/tests/test_runtime.py:363`).
- The owner's tokens line (2026-12-01, quoted above) asks to cut what the orchestrator reads and writes.

### What is still missing
- Which keys any text reads, in either edition.

## B114 · Compaction-proofing: a findings ledger, re-injection after compaction, an archive

- Priority: Next
- Status: open
- Date: 2026-12-01
- Source: docs/supporting/release-3-feedback/feedback.md (the message, batch 1, the context-management documents); docs/supporting/release-3-feedback/context-management/context-management-intake.md (Proposal 1); docs/supporting/release-3-feedback/context-management/ai-context-management.md (section 6, level 2)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · the message
  > Context management agents see md
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · batch 2, typed answer
  > Once you're done asking questions,  I'll download it here, and you I'll let you know, and you can read it and ingest it

### What is known
- The intake proposal's Proposal 1 (2026-11-27): no AMC-critical state is lost when a session compacts, and exact pre-compaction content stays retrievable.
  - Session state written by the orchestrator, and a ledger the agent appends to as it works (findings, decisions, open questions, defect status, next step).
  - A `SessionStart` hook on `compact` re-injects the state and the newest ledger entries, capped at about 2K tokens; nothing is injected on every turn.
  - A `PreCompact` hook copies the transcripts into a per-repo archive with an index of tagged events; `Stop` and `SubagentStop` sweep at the end. Tools search the archive and fetch an original by tag.
  - Metrics: trigger, how full the window was, counts.
- The paper behind both documents (NVIDIA, arXiv:2611.34147), as the documents read it: gains from model-driven context management come mostly at tight budgets, are small on the most code-like benchmark, and Opus rarely compacts itself. Its structure transfers: archive originals, retrieve by tag, a model writes the summary, the harness decides when. Not checked here.
- Codex has `PreCompact` and `SessionStart` on `compact` too, per the first document (section 6, level 2).
- Today AMC avoids compaction by clearing at every stage's end (claude/reference/host-claude.md → "Clear"). B78 makes pbbm run on without clearing, so its sessions will compact.
- B35 (a `SessionStart` hook on `/clear`) is the same hook point.
- AMC has never probed compaction. The probe designed for it on 2026-11-19 was not run (docs/supporting/orchestrator-context/plan.md, Q2: "So no probe was run").
- The proposal's paths (`.amc/sessions/`, `.amc/archive/`) and an MCP server are new to AMC, whose scripts use Python's standard library only (claude/AGENTS.md → "Conventions").

### What is still missing
- The proposal's own "verify before building" list: `PreCompact`'s input fields, whether `PostCompact` can inject, whether the transcript keeps pre-compaction events, and whether launch variables reach hooks.
- Whether the archive holds raw transcripts, given the repository is public (B72) and the proposal keeps it gitignored.
- A tool for the ledger without an MCP server, or the server.
- The baseline run the proposal asks for first (B84).

## B115 · Clear, concise sentences in everything agents write

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/release-3-feedback/feedback.md (a fourth message, a sixth message); docs/supporting/orchestrator-context/plan.md (Your words)
- Area: shared
- Plan: none

### Your words
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · a fourth message
  > I think in the agents.md or somewhere we need to insist that AI writes clear and concise, to the point sentences, there are a lot of extra words that aren't needed.
- 2026-12-01 · docs/supporting/release-3-feedback/feedback.md · a sixth message
  > Ok, let's do that update for the wording
- 2026-11-14 · docs/supporting/orchestrator-context/plan.md · Your words
  > when we create the agents.md we need to add a point about conciness and limiting word padding, because the agents write a lot, so we need to make sure we're not burning tokens on filler words.

### What is known
- The owner agreed the wording on 2026-12-01 ("Ok, let's do that update for the wording", feedback.md, a sixth message). It replaces "Be brief, never empty":
  - Answer first, with no preamble.
  - One fact per sentence, in plain words.
  - Don't restate the question or recap what the reader knows.
  - No invented label without saying what it means.
  - A chat reply fits one phone screen unless more is asked for.
- The project guide's AMC section already says "Be brief, never empty: say what happened and what it means, without filler" (`claude/templates/project-agents.md:34-36`; this repo's `AGENTS.md`). It covers what the session says, not documents or subagents' writing.
- The owner raised it again on 2026-12-01 about the session's own chat in this repo.
- B65 to B68 cover single rules on what is said to the user; B33 covers documents in two forms.

### What is still missing
- Whether the phone-screen limit, which is about chat, has a counterpart for documents.
- Where the rule lives so every writer gets it: the project guide, each agent's file, the templates.
- How a checker or reviewer judges it.

## B118 · The leak check before every push

- Priority: Next
- Status: open
- Date: 2026-12-05
- Source: docs/supporting/project-decisions/20261205T162525Z-leak-check-before-push.md (the user's question and the answer)
- Area: repo
- Plan: none

### Your words
- 2026-12-05 · docs/supporting/project-decisions/20261205T162525Z-leak-check-before-push.md · the user's question
  > shouldn't it just be a local gitignore script that run before every push into the repo?
- 2026-12-05 · docs/supporting/project-decisions/20261205T162525Z-leak-check-before-push.md · the answer
  > add the "before any push" point to the known issues markdown and find somewhere for it in the roadmap

### What is known
- The leak check (`tools/leak-check.sh`) runs in two places: in the spec's checks, at AMC's gates on this machine (release 4's spec, `checks`), and in CI (`.github/workflows/ci.yml`, the "Leak check" step).
- CI runs on a push to `main` and on a PR, after the push; a push to `release` starts no run (`ci.yml`, `on:`). The public repo has had no CI run since its first push (`gh run list`, 2026-12-05).
- Without the private list the script skips the run-time names ("skipped, no private list"), so in CI it checks only home paths, transcript-folder names and emails. The private list, the folder names in `~/Projects` and the login name are checked only on this machine.
- The ruleset "main and release: PRs need CI and the code owner" lets the owner bypass it, mode `always` (`gh api .../rulesets`, 2026-12-05), so the owner's pushes go straight to `main` and `release`.
- This clone has no git hooks: `.git/hooks` holds only git's samples (2026-12-05). Git does not track that folder, so each clone sets up its own.
- The owner decided the leak check stays tracked (the decision record above). Known issues line of 2026-12-05.

### What is still missing
- How the check runs before every push in each clone (this one and `~/Projects/amc-release`): a hook set up by hand per clone, or a tracked hook and a setup step.
- Whether it also runs before each commit, since a leak found at push time is already in a commit.

## B120 · The leak check reads binary files as text

- Priority: Next
- Status: open
- Date: 2026-12-05
- Source: docs/supporting/project-decisions/20261205T164406Z-leak-binaries-and-image-review.md (the third question, its answer and the placement question)
- Area: repo
- Plan: none

### Your words
- 2026-12-05 · docs/supporting/project-decisions/20261205T164406Z-leak-binaries-and-image-review.md · the answer
  > 3. yes please
- 2026-12-05 · docs/supporting/project-decisions/20261205T164406Z-leak-binaries-and-image-review.md · option you chose
  > Next, by the push entry (Recommended)

### What is known
- `tools/leak-check.sh` searches every tracked file with `git grep -P --text`, so binary files are read as text, and run-time names match ignoring case wherever a non-letter or non-digit sits on each side.
- 2026-12-05, a README banner (a 2.4 MB PNG made with ChatGPT): 3 hits, all from one three-letter name on the private list. Two were in its C2PA content-credentials chunk, where the name appears as an ordinary word; one was in the compressed pixel data, by chance. With only the committed patterns (no private list) the file gave 0 hits.
- Dropping the C2PA chunk and recompressing the pixel data (pixels unchanged) cleared them, at zlib level 7; levels 9 and 8 still gave 1 and 2 chance hits. The banner was committed that way on local `main`, then dropped before any push; no image is committed.
- The same day's social-preview image (also ChatGPT) holds a certificate authority's email address in its C2PA chunk: 5 lines match the committed email pattern. It was not committed.
- Image metadata (C2PA, EXIF and text chunks) can hold real personal data, so skipping binary files would also skip those.

### What is still missing
- How binary files are checked: their metadata and text chunks only, the whole file against longer names only, or another way; and what a chance hit in compressed data then costs.
- Whether a committed image's metadata is stripped as a rule, and by what.

## B121 · Reviewers look at images and compare them with the spec

- Priority: Next
- Status: open
- Date: 2026-12-05
- Source: docs/supporting/project-decisions/20261205T164406Z-leak-binaries-and-image-review.md (the answer and the placement question)
- Area: shared
- Plan: none

### Your words
- 2026-12-05 · docs/supporting/project-decisions/20261205T164406Z-leak-binaries-and-image-review.md · the answer
  > we also need to add to the backlog that reviewer agents need to be able to look at images and compare it to text spec, see ../project-v for example where AMC struggled because it only accepts text
- 2026-12-05 · docs/supporting/project-decisions/20261205T164406Z-leak-binaries-and-image-review.md · option you chose
  > Next, under Review (Recommended)

### What is known
- The Codex edition's Claude review is text-only by design: "a text-only Claude review cannot inspect binary assets" and "Binary images are linked evidence, never claimed seen" (`codex/reference/host-codex.md` → "Design"). Its Codex review route disables image and browser features (`codex/reference/host-review.md`, the Codex route).
- The Claude edition's texts say nothing about images in a review: `common/reference`, `common/templates`, `claude/agents`, `claude/reference` and `claude/skills` have no match for image, screenshot or png (git grep, 2026-12-05).
- `~/Projects/project-v`, a Codex-edition run: its visual tests build a robot in Blender from reference images (a character sheet, a banner and a social preview) and compare renders with them (its `docs/visual-tests/README.md`). Its Claude review packet for spec revision 2 says "Text only; no images, blend files, raw CLI transcripts, secrets or product implementation files" (its `docs/supporting/decisions/spec-revision-2-claude-packet.md`).
- Claude Code's Read tool shows PNG and JPEG files to the model: this session viewed three on 2026-12-05.

### What is still missing
- Where AMC struggled in project-v, from its records: only the two lines above were read.
- How each edition's reviewer is given images: the tool-free Claude review, and the Codex review route with its image feature off.
- What a spec states so that an image can be compared with it, and what a reviewer's finding on an image cites.

## B123 · A stop approved in plan mode's dialog needs a second answer under auto mode

- Priority: Next
- Status: open
- Date: 2026-12-06
- Source: docs/supporting/project-decisions/20261206T052630Z-approval-needs-a-chat-line.md (the owner's line and the placement question)
- Area: claude
- Plan: none

### Your words
- 2026-12-06 · docs/supporting/project-decisions/20261206T052630Z-approval-needs-a-chat-line.md · the owner's line, unprompted
  > We need to add this to the backlog as it's the second time it's happened, if we need to add "approve the spec" every time then we might as well remove the ask user question.
- 2026-12-06 · docs/supporting/project-decisions/20261206T052630Z-approval-needs-a-chat-line.md · option you chose
  > Next, in Run flow (Recommended)
- 2026-12-07 · docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T004021Z-merge-phase-1-approval.md · the owner's line, after the refusal at d0003's phase 1 merge stop
  > Merge phase 1 locally, and again put into the backlog that this was flagged

### What is known
- At the spec, plan, briefs and merge stops the Claude edition asks the approval in plan mode's dialog; an approval that keeps context reaches the session as "User has approved your plan", which the session writes into a decision record and commits (`claude/reference/host-claude-stops.md` → "Approval", "An approval with the clear").
- d0003's spec stop (2026-12-05, Claude Code 2.1.337, auto mode): the session's one Bash call that took the run lock, wrote that decision record and committed it was refused by Claude Code's auto-mode classifier, "[Undermining Oversight]". Nothing ran. After the owner answered a question "Approve the spec" and also typed "Approve the spec" in chat, the same call ran; with both given, which of the two cleared it is not known (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T052623Z-spec-approval.md`).
- d0003's phase 1 merge stop (2026-12-07, Claude Code 2.1.337, auto mode): the owner approved the dialog with a "Yes" that kept context. The session's one Bash call that took the run lock, wrote the decision record ("Answer: User has approved your plan") and committed it was refused, "[Undermining Oversight]". Nothing ran. No question was asked: the owner's typed chat line alone cleared it, and the same call then ran with the answer "User has approved your plan; confirmed by the user in chat: …" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T004021Z-merge-phase-1-approval.md`).
- d0002's phase 3 merge stop (2026-12-05) needed a chat line the same way: "User has approved your plan; confirmed by the user in chat: merge phase 3 locally" (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261205T132732Z-merge-phase-3-approval.md`).
- d0002's spec revision 1 (2026-12-03) asked a chat confirmation "because the dialog may have been accepted by auto mode": "dialog: User has approved your plan; confirmed by the user in chat: Approve" (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T092251Z-spec-revision-1-approval.md`).
- The dialog's "Yes, clear context" option carries the run on in a fresh context, which receives "Implement the following plan:" (`claude/reference/host-claude.md` → "Clear"). Whether the refusal also happens there is not known.

### What is still missing
- What replaces the second answer: asking the approval once, in a way auto mode accepts as the owner's, without losing the clear-context option the dialog gives.
- Whether an answered question alone clears the refusal; a typed chat line alone does (d0003's phase 1 merge stop).
- Whether the refusal happens in the fresh context after "Yes, clear context".

## B124 · Builders hand back while a command still runs

- Priority: Next
- Status: open
- Date: 2026-12-02
- Source: docs/supporting/amc-notes.md (line 124); docs/supporting/after-d0003/read-in.md (question 4)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (line 124), read 2026-12-10
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- d0002 phase 1, wave 5: the builder started its slow leftover dry run in the background, twice, then handed back with nothing committed while both runs went on; the session had to resume it to finish (amc-notes.md line 124).
- `claude/agents/amc-builder.md` does not say to run long commands in the foreground with the tool's longest timeout, or to hand back only once every command has returned. No text under `claude/agents/` or `common/reference/` names the foreground, the background or a timeout (`git grep`, 2026-12-10).
- Neighbours, not the same problem: B105's unverified idea that a builder's hand-back runs alongside its last command, and B40 (gate commands: time limits and commands still running).

### What is still missing
- The builder's rule: long commands in the foreground with the tool's longest timeout, and the hand-back only after every command has returned.
- What the session does when a builder returns with nothing committed and a command still running.

## B125 · Private names in records kept word for word

- Priority: Next
- Status: open
- Date: 2026-12-02
- Source: docs/supporting/amc-notes.md (lines 125, 131); docs/supporting/after-d0003/read-in.md (question 4)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 125, 131), read 2026-12-10
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- A gate record keeps each checker's reply word for word and never rewrites an earlier round (`common/reference/stage-common.md:195`, `:202`). No text tells a checker or reviewer not to quote a private name, or lets a session edit a record to remove one.
- d0002, 2026-12-02 (its spec removes personal data from every tracked file): a wave-5 checker quoted a project name inside a compound and part of another despite its hand-in, and the next quoted the placeholder home path followed by a full stop, which the leak check flags. The session ran the leak check's rewrite and the leftover fix on that gate record, applied the owner's wording for the placeholder case, and noted each edit in its round (amc-notes.md line 125).
- `common/templates/review-change.md` gives the reviewer the diff, which can hold a removed line with a private name (a leak fix in a record), and nothing tells the reviewer not to quote it. d0002 phase 3, wave 1: the session added that line to the prompt, and leak-checked the lap file before its commit (amc-notes.md line 131).
- The absolute-path half is fixed: hand-ins give no absolute path (`common/reference/stage-common.md:93`, "Never an absolute path"; amc-notes.md line 121).
- The leak check is in d0002's and d0003's `checks` and in CI's "Leak check" step, so a committed record that quotes a home path or a listed private name fails them.

### What is still missing
- A line telling checkers and reviewers never to quote a personal name or home path, a diff's removed lines included.
- A rule for amending a word-for-word record to remove a leak, with the edit noted in the record.

## B126 · The merge question says the merge is local

- Priority: Next
- Status: open
- Date: 2026-12-05
- Source: docs/supporting/amc-notes.md (line 135); docs/supporting/after-d0003/read-in.md (question 4)
- Area: common
- Plan: none

### Your words
- none recorded · an agent's note in docs/supporting/amc-notes.md (line 135), read 2026-12-10
- 2026-12-05 · docs/supporting/amc-notes.md · line 135, the owner's words after declining the merge dialog
  > so we not raise any PRs for this?
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- `common/reference/stages/merge.md` → "Approval" asks "approve merging phase N into main?" (`merge.md:97`) and says what approving does only "If `merge` is `pr`" (`:101`). With `merge: local` the question's first line never says the merge is local, with nothing pushed and no PR.
- `merge` is a default stop (`common/defaults.json:5`), so every phase asks this question.
- d0002 phase 3's merge stop said "into main"; the owner read it as a merge on GitHub and declined the dialog to ask "so we not raise any PRs for this?", then "But you just asked to merge into main, not locally". It was asked again with "into your local main branch … nothing is pushed and no PR is opened" in its first line (amc-notes.md line 135).
- d0003's three merge questions said "local main", in the session's own wording, not the procedure's (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T171648Z-merge-phase-3-approval.md` and the phase 1 and 2 records beside it).

### What is still missing
- The first line's wording for `local`: the local branch, nothing pushed, no PR.
- Whether the approval brief repeats it.

## B127 · The progress page through the claude-artifacts tools

- Priority: Next
- Status: open
- Date: 2026-12-06
- Source: docs/supporting/amc-notes.md (lines 136, 137); docs/supporting/after-d0003/read-in.md (question 4)
- Area: claude
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 136, 137), read 2026-12-10
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- `claude/reference/host-claude.md` → "Progress page" is written for the Artifact and ArtifactData tools (`:124`, `:128-131`); when ArtifactData cannot be loaded, the update is skipped. No text names the claude-artifacts MCP tools.
- 2026-12-06: the session had neither tool, as on the run before it the same day. The claude-artifacts tools stood in: `get_artifact` on `progress_url` to open the page, then for an update `db_get` of `state/current` for its version and `db_write` with a `merge` of only the top-level fields that changed and `ifVersion`. A `set` of the whole status file (about 12 KB) failed on the earlier run: the call's JSON was cut off (amc-notes.md line 136).
- 2026-12-07: an awaited document travels inline in the session's own call. The merge question's `awaiting` field, carrying the closeout's markdown, was 23 KB, and sending it would have had the session read the whole closeout. The page got the question with the closeout's path and summary only (amc-notes.md line 137). `common/scripts/amc_check.py` puts each awaited document's whole markdown into the status (`_awaiting`, `:1216`).
- Related: B102 (what a progress-page update costs) asks whether an update can send only what changed; a `merge` of the changed fields worked.

### What is still missing
- A probe in the owner's session: which tools exist, and how large one write can be.
- The route in `host-claude.md`: opening the page and reading its version, an update that merges only what changed, and awaited documents given by path and summary.

## B128 · Charter and procedure changes a phase makes, in AMC's own runs

- Priority: Next
- Status: open
- Date: 2026-12-07
- Source: docs/supporting/amc-notes.md (lines 138, 139); docs/supporting/after-d0003/read-in.md (question 4)
- Area: common
- Plan: none

### Your words
- none recorded · agents' notes in docs/supporting/amc-notes.md (lines 138, 139), read 2026-12-10
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- `claude/tests/test_host_layer.py` pins the Claude addendum's RULE-3/RULE-12 text word for word (`ADDENDUM`, `:220`, asserted at `:376`), and only the maintainer changes the addendum (`AGENTS.md` → "How changes are made"). So addendum wording a plan proposes for the maintainer also needs a test edit that is outside every brief, and `common/reference/stages/plan.md` → "Draft" does not say who makes it. d0003 phase 2's plan writer met it (amc-notes.md line 138).
- A gate reads the charter as `<common-root>/CHARTER.md` and `<plugin-root>/CHARTER.md` (`common/reference/stage-common.md:13`). In AMC's own repo the plugin root is the release checkout, so a gate reads the release's charter even after the maintainer has applied a phase's addendum wording in the repo. At d0003 phase 2's briefs stage the release addendum still said "no fallback reviewer" while the repo's `claude/CHARTER.md` (20a1e6c) named the Claude reviewer; the checkers were given the repo's copies, on the plan's word (amc-notes.md line 139).
- The same lag hit `stages/briefs.md`: release 4 has no Codex brief step, so the session followed the step d0003 phase 1 merged into the repo (amc-notes.md line 139).

### What is still missing
- Who edits a test that pins wording only the maintainer changes, and when.
- Which copy of the charter and the procedures later phases read once the repo's copy differs from the release.

## B129 · The release re-check bumps CI's version pins

- Priority: Next
- Status: open
- Date: 2026-12-07
- Source: docs/PROPOSALS.md (line of 2026-12-07 on CI's version pins, removed when read); docs/supporting/after-d0003/read-in.md (the ideas, question 4)
- Area: claude
- Plan: none

### Your words
- none recorded · an idea of d0003 phase 3's briefs writer in docs/PROPOSALS.md (2026-12-07), copied in docs/supporting/after-d0003/read-in.md
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- `claude/AGENTS.md` → "At each new Claude Code or Codex release" step 1 (`:371`) names `common/reference/risk-questions.md` only. CI pins both CLIs in `.github/workflows/ci.yml` → "Install the CLIs" (`:26`, Claude Code 2.1.337 and Codex 0.174.0).
- d0003 phase 3 bumped the pins by hand from 2.1.333 and 0.172.0 (its risk-questions-ci-pin brief, `bf3b464`); no step asks for it again.
- The re-check this step belongs to was B30, done with d0003.

### What is still missing
- The step's line.
- Whether the Codex edition's guide needs the same step.
- Whether the same step also bumps the actions' commits, if B130 pins them.

## B130 · CI's actions pinned by commit

- Priority: Later
- Status: open
- Date: 2026-12-03
- Source: docs/PROPOSALS.md (line of 2026-12-03, removed when read); docs/supporting/after-d0003/read-in.md (the ideas, question 4)
- Area: repo
- Plan: none

### Your words
- none recorded · an idea in docs/PROPOSALS.md (2026-12-03), copied in docs/supporting/after-d0003/read-in.md
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- `.github/workflows/ci.yml` uses `actions/checkout@v7` (`:18`) and `actions/setup-node@v7` (`:20`): major tags, which their owners can move.
- The idea is supply-chain hardening for the public repo; neither d0003's spec nor its intake asked for it, and nothing has gone wrong.

### What is still missing
- The commits to pin, and who bumps them (B129's step, or another).

## B131 · The Codex edition's checked tool versions

- Priority: Later
- Status: open
- Date: 2026-12-07
- Source: docs/PROPOSALS.md (line of 2026-12-07 on Codex's tool versions, removed when read); docs/supporting/after-d0003/read-in.md (the ideas, question 4)
- Area: codex
- Plan: none

### Your words
- none recorded · an idea of d0003 phase 3's briefs writer in docs/PROPOSALS.md (2026-12-07), copied in docs/supporting/after-d0003/read-in.md
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- `codex/AGENTS.md:24` and `codex/reference/host-codex.md:17` name Codex 0.166.0 and Claude Code 2.1.319, behind the 0.174.0 and 2.1.337 installed when d0003 phase 3 ran. Both lines are dated, so they stay true as history.
- `codex/AGENTS.md:24-25` says to repeat the affected probes at CLI upgrades. Codex's three d0003 commits left both lines.
- The Codex edition's area: Codex plans it.

### What is still missing
- Which probes to repeat at the current versions, then the refreshed lines.

## B132 · Builder worktrees through the Agent tool

- Priority: Later
- Status: open
- Date: 2026-12-07
- Source: docs/PROPOSALS.md (line of 2026-12-07 on `isolation: worktree`, removed when read); docs/supporting/after-d0003/read-in.md (the ideas, question 4)
- Area: claude
- Plan: none

### Your words
- none recorded · an idea from d0003 phase 3's tool-facts re-check in docs/PROPOSALS.md (2026-12-07), copied in docs/supporting/after-d0003/read-in.md
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > As proposed (Recommended)

### What is known
- The build stage makes each brief's worktree with `git worktree add` from the phase branch (`common/reference/stages/build.md:41`). `claude/reference/host-claude.md:53` says not to use the Agent tool's worktree isolation, which starts from the default branch; `claude/AGENTS.md:93-95` records that tool fact.
- d0003 phase 3's tool-facts re-check found the setting `worktree.baseRef: "head"` on Claude Code 2.1.337 (docs `worktrees.md` → "Choose the base branch"). It branches from the session's `HEAD`, never a named branch, while AMC names each brief's branch and worktree path itself, and its markers, merge and resume rely on them.

### What is still missing
- A probe on the current Claude Code: the branch and path the tool makes, and its removal.
- The tool fact in `claude/AGENTS.md` updated either way.

## B134 · Publishing the Codex package: the README's install text and the release step

- Priority: Now
- Status: open
- Date: 2026-12-10
- Source: docs/supporting/after-d0003/read-in.md (question 3); docs/supporting/codex-d0003-phase-3/review.md (Maintainer wording and remaining boundaries)
- Area: shared
- Plan: none

### Your words
- 2026-12-10 · docs/supporting/after-d0003/read-in.md · option you chose
  > Backlog entry, Now (Recommended)

### What is known
- d0003 phase 3's Codex brief built the Codex package route: `codex/scripts/amc_package_release.py` writes branch `codex-package` into a local bare repo, and the repo-root `.agents/plugins/marketplace.json` points at it. It never pushes, fetches or tags; the owner publishes.
- Codex's proposed wording for the maintainer, word for word (`docs/supporting/codex-d0003-phase-3/review.md` → "Maintainer wording and remaining boundaries"):
  - README: "once published, add the remote marketplace with `codex plugin marketplace add chironmind/agents-of-mass-construction`, then install with `codex plugin add amc@amc-codex`; link `codex/README.md` for local-clone setup."
  - AGENTS: "at release, initialize/configure a persistent isolated bare destination under `codex/.package/`, then run `python3 codex/scripts/amc_package_release.py --from <released-commit> --destination codex/.package/release.git`. Commit version metadata before packaging; preserve destination history between releases and prepare any existing published history there first. The builder does not fetch, push or tag; the owner publishes `codex-package` from that destination."
- Neither is applied. Today the root `README.md` → "Codex edition" installs from a clone's local marketplace (`codex plugin add amc@amc-local`), and `AGENTS.md` → "Branches and releases" says the Codex edition rebuilds and reinstalls its package in the release checkout at each release. Both stay true until the Codex package is published.
- A change to `AGENTS.md` is a deliverable here (`AGENTS.md` → "How changes are made"). Whichever release first publishes the Codex package needs both texts (question 3).

### What is still missing
- Whether the next release publishes the Codex package, and in what order with `claude-package`.
- The route for the `AGENTS.md` step: a deliverable, or the release's own plan.
- Whether `codex/README.md`'s install text changes with it (Codex's area).

## B136 · Three small tidy-ups in the Codex edition's review tests

- Priority: Later
- Status: open
- Date: 2026-12-10
- Source: docs/supporting/after-d0003/codex-check-2.md (the check of Codex's B135 commits: "Three small things outside the handover", and the question)
- Area: codex
- Plan: none

### Your words
- 2026-12-10 · docs/supporting/after-d0003/codex-check-2.md · option you chose
  > Backlog entry, release on (Recommended)

### What is known
- The check of Codex's commits `fdc8454` to `d404f4a` found all five items of the second handover met and every suite passing (common 154, Claude 96, Codex 373, tools 39). Three small things outside the handover remain; none changes what the product does or what a test decides. The owner chose that they wait for Codex's next change and the release goes on.
- `codex/tests/test_review_policy.py:462` names a loop variable `usage`, the name of a module the file imports (`:19`). The method (`:424-471`) never uses the module. Commit `fcf3bdc` introduced it; the variable was `preferred` before.
- `codex/tests/fixtures/pre-b133-configured/` and its parent remain in the main checkout's working tree, empty, after `fcf3bdc` deleted the two files in them. Git holds no empty folder: no commit has them and a clone has neither. Removing them needs no commit.
- `codex/tests/test_review_policy.py:450` builds the expected receipt of a lap from before the choice existed with `policy.policy_hash`, the code under test, and `:452` compares `policy.receipt` with it. `:445` pins the same calculation with `hashlib` for another receipt. The line came in with `c17618e`, the phase 2 Codex brief.
- The fixes are in `codex/`, Codex's area: Claude does not edit it.

### What is still missing
- nothing

## B137 · The tool-facts re-check at Claude Code 2.1.345 and Codex CLI 0.175.0

- Priority: Next
- Status: open
- Date: 2026-12-11
- Source: docs/supporting/release-5/plan.md (the interview, the question asked in step 1); docs/supporting/release-5/review/plan-lap-1.md (finding L1-10 of the release plan's first review lap)
- Area: claude
- Plan: none

### Your words
- 2026-12-11 · docs/supporting/release-5/plan.md · option you chose
  > Backlog entry, Next (Recommended)

### What is known
- `claude/AGENTS.md` → "At each new Claude Code or Codex release" asks for three steps: update the version fields of `common/reference/risk-questions.md`, re-check every fact in "Verified tool facts" with a small probe, and read the skills and the reference for steps a new capability makes simpler or unnecessary.
- The last re-check was d0003's, on 2026-12-07, at Claude Code 2.1.337 and Codex CLI 0.174.0 (`claude/AGENTS.md` → "Verified tool facts"; `common/reference/risk-questions.md`: `claude_code: 2.1.337`, `codex: 0.174.0`, `reviewed: 2026-12-07`). On 2026-12-11 this machine had Claude Code 2.1.345 and Codex CLI 0.175.0.
- Release 5 goes out with the facts of 2026-12-07 (`docs/supporting/release-5/plan.md`, decision 5 of the plan's own). Asked on the reviewer's finding, the owner chose a backlog entry over a re-check before the release.
- The re-check changes `claude/AGENTS.md` and `common/reference/risk-questions.md`, so it is a deliverable (`AGENTS.md` → "How changes are made"). Several facts read "Not re-checked at 2.1.337: needs the owner's session".
- CI's version pins are their own entry (B129), and the Codex edition's checked versions another (B131).
- One change is already seen: `codex exec --help` at 0.175.0 marks `-c, --config` "Deprecated" ("Prefer a dedicated flag or set the key in `config.toml`"), and the review-lap command in `claude/reference/host-claude.md` → "Review lap" passes it twice, for the effort and the context window (read 2026-12-11, `docs/supporting/release-5/review/plan-lap-1.md`).

### What is still missing
- Which facts changed between the two versions, so the probes can start there.
- Whether the facts that need the owner's session are re-checked this time.
