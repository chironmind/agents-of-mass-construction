---
type: supporting
summary: B18 - the AMC problems project-a's and project-p's runs noted in their docs/supporting/amc-notes.md (50 notes, 2026-11-07 to 11-12), each checked against AMC as of 2026-11-20 by a read-only Opus subagent; 12 handled, covered or one-off, 19 entries B39 to B57 with the owner's priorities, and one omitted at the owner's word (build caches, project-a-specific). $3.70 at Opus list, measured.
---

# B18: the projects' AMC notes, triaged

Step 2 of `plan.md`, 2026-11-20. The notes, read-only:
- `~/Projects/project-a/docs/supporting/amc-notes.md`: C1 to C48, in file order
- `~/Projects/project-p/docs/supporting/amc-notes.md`: R1 and R2

Agents wrote these notes during the runs; they are not the owner's words.

**The sweep.**
- Who: a fresh read-only Opus 5.5 subagent of the building session. It wrote no file.
- What it did: checked each note against `common/`, `claude/` and, for R1 and R2, `codex/`, and proposed one entry per problem still open.
- Cost, measured from its transcript (87 requests): $3.70 at list price (re-reads 8.94M tokens $1.79, newly cached 0.16M $0.79, output 56k $1.12).
- Spot-checks by the building session, all true: `merge.md`:105-109 (merge right after create), `session.md` "The loop" (the lock before `status`), `host-claude.md`:51 (one message, no limit named).

## The owner's answers, word for word

- Question: "B18: project-a's and project-p's AMC notes (50 problems, written 2026-11-07 to 11-12) were checked against today's AMC. 12 are handled, already in the backlog, or one-offs. The rest become 20 entries. Proposed Next, group 1: E1 a checker reads touched files as diff hunks and the round still counts as complete; E2 a gate command cut off by its time limit, and a builder started while the round's command still runs; E3 brace globs in the plan's file lists, and why same-wave briefs can't see each other; E4 pinning tests outside the tests folder, and tests a brief must keep passing unedited; E5 an approved plan already at its line cap. All Next?"
  - Options: "All five Next (Recommended)" — "Each cost project-a a retry round, a failed run or a user question, and a live run is likely to hit it again."; "E1 and E2 Next, the rest Later" — "Only the checker's reading and the gate commands come soon."
  - Answer: "All five Next (Recommended)"
- Question: "Proposed Next, group 2: E6 known-issue lines the `issues` check refuses unless copied word for word from the record (10 of 14 failed at project-a's phase 1 merge); E7 the merge stage merges a PR without waiting for its CI, and keeps no record of the checks it ran; E8 Claude Code refuses more than 20 subagents at once, which the briefs stage does not know; E9 a gate command run with `cd` moves the session into the brief's worktree. All Next?"
  - Options: "All four Next (Recommended)" — "E7 merged a PR with failing CI in project-a; the others each stopped or slowed a stage."; "E7 and E8 Next, the rest Later" — "Only the CI wait and the subagent limit come soon."
  - Answer: "All four Next (Recommended)"
- Question: "Proposed Later: E10 checker notes on text outside the change; E11 a stale risk report after the plan's waves are renumbered; E12 a spec revision during a phase (which branch, and dropped briefs); E13 the run lock's label, and a handoff note never removed; E14 a defect the approval brief's writer finds; E15 known-issue fixes that can't share a wave; E16 what the session does with a builder's 'unsettled' choices; E17 the design save's missing support.js; E18 the Remote Control line after an approval that already cleared context; E19 quoted frontmatter values not unescaped (project-p). All Later?"
  - Options: "All ten Later (Recommended)" — "Each happened once and was worked around; none blocks a run."; "E12 and E13 Next, rest Later" — "The spec revision mid-phase and the stage bookkeeping come sooner."
  - Answer: "All ten Later (Recommended)"
- Question: "E20: a project's build cache (project-a's CUDA kernel cache) is cold in every brief's fresh worktree, so each brief's checks rebuild it. Proposed as a known gap: a line in docs/KNOWN-ISSUES.md, revisited when a second project hits it, with the project working around it in its own checks. Agree?"
  - Options: "Known gap (Recommended)" — "AMC has no setting for project caches; the project's own checks can point at a shared cache."; "Later" — "An entry to design a cache setting, with no date."
  - Answer (typed): "This has nothing to do with AMC, this is project-a specific please omit unless you can convince me otherwise"

E20 (C4) is omitted: no entry and no known-issues line. E1 to E19 became B39 to B57, in order.

## The sweep's report, as returned

The proposed priority in each entry is the sweep's own. The owner's answers above decide.

```markdown
# AMC notes from project-a and project-p: status against current AMC

I numbered the project-a notes C1–C48 in file order (lines 8–55) and the project-p notes R1–R2. Nothing in `common/` or `claude/` changed between 2026-11-06 (ab8f96f9) and 2026-11-13, so every project-a note was written against the post-vendor-split texts.

## 1. Status per note

| Note | Status | Evidence | Entry |
|---|---|---|---|
| C1 | open | claude/agents/amc-designer.md:33-35 is unchanged since c156b18d. Its "run 4: `support.js`" wording (6ce64047, 2026-11-05) is older than the note, and project-a still could not fetch the file | E17 |
| C2 | one-off | common/reference/stage-common.md:88 and claude/agents/amc-writer.md:57 both say `type: log`. project-a's intake created the file as `type: notes` (project-a 02efb09) | — |
| C3 | one-off | One spec-writer task's example contradicted its input. No rule is involved | — |
| C4 | open | stage-common.md:133-134 runs all `checks` in each fresh worktree (build.md:43-44). No text covers build caches; only risk-questions.md:33 asks about a cache folder | E20 |
| C5 | partly | plan.md:28 has the rule ("a brief that needs another goes in a later wave"). Neither it nor templates/plan.md:24 says why: each brief is built in a fresh worktree from the phase branch | E3 |
| C6 | open | stage-common.md:221-223: the risk check runs once, after the draft's gate. Nothing re-runs it or flags stale wave references after a revision | E11 |
| C7 | covered by B5 | ba4f3bd3 and b6a99ff4 added `fits k of n` (claude/scripts/amc_host.py:567-569, 587-590) and batches sized to what the gate admits (briefs.md:16-17). The estimate itself is B5's | — |
| C8 | open | templates/brief.md:9 says "fnmatch globs allowed". amc_check.py:366-369 (`_allowed`) uses fnmatch. Nothing rejects brace globs | E3 |
| C9 | partly | Minor notes are now deferred and never handed to a builder (stage-common.md:186-190, amc-checker.md:57). But a change's checker still reads the brief and can note its text (amc-checker.md:17-21, 31) | E10 |
| C10 | partly | Triage rows carry the exact issue and location (readiness.md:80, amc_readiness.py:172). An owner-answer record still needs a word-for-word mention (amc_check.py:506), while stage-common.md:513-515 and templates/known-issues.md:8 only say "naming" | E6 |
| C11 | open | stage-common.md:145-147: every touched file is a `Must read:`. Same in review-change.md:3 | E1 |
| C12 | open | amc-checker.md:17-21 says "all of each" file. There is no size rule and no guidance on reading in chunks | E1 |
| C13 | open | Same as C12. amc-checker.md never says that a hunk or a grep is not a reading | E1 |
| C14 | open | stage-common.md:135-136 has only "A failure: Send-back". Nothing covers a command cut off by a time limit | E2 |
| C15 | handled | f7e6c6cb: `<check> readiness` reports `accepted_findings` apart from open ones (amc_readiness.py:189, 224; stage-common.md:335-338) | — |
| C16 | open | Same as C12 and C13 | E1 |
| C17 | open | build.md:67-68 and 91-94 send work back into the same worktree without waiting for running commands. stage-common.md:556 waits only for builders | E2 |
| C18 | covered by B14 | B14's S6 is this exact wave-24 case (docs/supporting/claude-usage-feedback/changes.md:265-267) | — |
| C19 | partly | Same as C10 | E6 |
| C20 | one-off | The risk-report commit is empty by design (stage-common.md:241-242, `--allow-empty`). No AMC text points to the previous report as `<commit>~1` (git grep finds none) | — |
| C21 | open | host-claude.md:51 says parallel subagents are spawned in one message, and briefs.md:16-17 says start as many as the gate admits. No text names Claude Code's limit of 20 at once | E8 |
| C22 | open | The cap counts lines only (amc_check.py:340). stage-common.md:192-195 | E5 |
| C23 | open; the checker-strength part is B14 (S11) | briefs.md:27-30 and plan.md:20-22 search only "the project's tests", not benches or other checks | E4 |
| C24 | open | stage-common.md:192-195 says how to split a brief; for any other document it only says to ask the user | E5 |
| C25 | open | spec.md:11-12: the spec stage "runs on `main`, including a revision during a phase" | E12 |
| C26 | open | GLOSSARY.md:58 and amc_check.py:89 (`STATUS`) have no status for a dropped brief. `_stage` (:1300) and merge.md:12-13 expect every brief merged | E12 |
| C27 | open | Written at stage-common.md:557-559, read at :26-28, reported by amc_check.py:1450 while it exists. No step removes it | E13 |
| C28 | open | host-claude.md:163-164 is unchanged | E18 |
| C29 | open | session.md:199 takes the lock before step 5's `status` (:205). The lock label it needs is at :132 | E13 |
| C30 | partly | merge.md:78-79 puts the check results in the approval question, which is recorded only at a stop. The closeout (:18) is written before the checks (:58) | E7 |
| C31 | partly | Same as C10 | E6 |
| C32 | open | stage-common.md:365-367 sends the approval writer's observations only to proposals, known issues or AMC notes. The revision types at :174-175 have none for this | E14 |
| C33 | open | merge.md:105-109: `gh pr create`, then `gh pr merge` at once, with no look at CI | E7 |
| C34 | open | merge.md:105-109. No step updates the PR body | E7 |
| C35 | open | stage-common.md:522-523 puts the list in a fixing brief's `files`, and plan.md:28 forbids shared files within a wave | E15 |
| C36 | one-off | Note ids are G\<r\>-\<n\> (stage-common.md:128, amc-checker.md:83). project-a's round 1 checker wrote G3- (project-a docs/supporting/gates/phase-3/plan.md:6, 18) | — |
| C37 | covered by B15 | B15's S8: brief names Claude Code refuses | — |
| C38 | covered by B15 | Same as C37 | — |
| C39 | open | stage-common.md:157-158 judges a round complete by the `read:` line alone | E1 |
| C40 | open | build.md:56-60 requires the `unsettled:` line, and amc-builder.md:30-31 says "The orchestrator decides". No step says what the orchestrator does | E16 |
| C41 | open | stage-common.md:133 says "in its worktree". host-claude.md and claude/AGENTS.md give no `cd` / `git -C` guidance | E9 |
| C42 | open | stage-common.md:522-524 and readiness.md:133-139 cover only removing a line, not rewording it. amc_check.py:506 | E6 |
| C43 | open | stage-common.md:150-151 still diffs against `<previous round's commit>` | E10 |
| C44 | partly | The merge stage no longer adds lines (merge.md:15-16 only reads them). Non-blockers are recorded at each gate (stage-common.md:180-181), but a line added after the last brief's gate first meets the project's checks at merge.md:58-60 | E15 |
| C45 | open | merge.md:64-65 ("append a row … in a new last wave") and stage-common.md:192-195 | E5 |
| C46 | open | Duplicate of C29 | E13 |
| C47 | open | stage-common.md:505-508 covers only workers' candidates, and :443-445 covers unsolicited steering. amc_check.py:506 | E6 |
| C48 | open | templates/plan.md:30 and plan.md:64-66 | E4 |
| R1 | open | common/scripts/amc_check.py:286 strips quotes without unescaping. The Codex edition loads this parser (codex/scripts/amc_core.py:7), and templates/brief.md:10 double-quotes `test` | E19 |
| R2 | handled | 53db250d (2026-11-13): codex/scripts/amc_review_budget.py:121-142 admits a packet against a qualified input budget. It is called at codex/scripts/amc_review.py:589 | — |

## 2. Proposed entries

### E1 · What a change's full round reads
- **Notes:** C11, C12, C13, C16, C39
- **What is known:**
  - project-a, 2026-11-08 to 11-11. A checker on Sonnet read touched files as diff hunks or greps in four rounds: waves 9, 11, 12 and 22, and wave-3 move-rsi-kernel-file. That happened even with line counts and chunking in the hand-in, and each time cost a retry round.
  - A 50-file, 38,499-line copy brief could not be read in one round. The user scoped it to the diff against the source checkout (decision 20261108T003435Z).
  - Now: amc-checker.md:17-21 says "all of each" and stage-common.md:145-147 lists every touched file. Completeness is judged by the `read:` line alone (stage-common.md:157-158), so a checker that lists a path it admits it did not read counts as complete.
- **What is still missing:** A whole-file rule the checker follows, a completeness test beyond the `read:` line, and a defined scope for very large files and for copy or vendoring briefs.
- **Area:** shared
- **Touches:**
  - claude/agents/amc-checker.md → full; Both
  - common/reference/stage-common.md → Pre-review gate
  - common/templates/review-change.md
  - common/templates/brief.md
- **Proposed priority:** Next

### E2 · Gate commands: time limits and commands still running
- **Notes:** C14, C17
- **What is known:**
  - project-a, 2026-11-08, wave 16: `timeout 1800 make test-gpu` exited 124 after 28 of 47 tests passed, with no failure. The text has only "A failure: Send-back" (stage-common.md:135-136).
  - project-a, 2026-11-09, wave 24: a send-back builder rebuilt `target/` while the round's GPU run was still going. The run loaded stub PTX and failed with `CUDA_ERROR_INVALID_PTX`.
  - Now: build.md:67-68 and 91-94 spawn into the same worktree without waiting. stage-common.md:556 waits only for builders.
- **What is still missing:** What a command cut off by its time limit counts as, and a rule that a builder waits for the round's commands to end (or that a command whose worktree changed under it is void).
- **Area:** common
- **Touches:**
  - common/reference/stage-common.md → Pre-review gate; Send-back
  - common/reference/stages/build.md → Waves; Phase branch first
- **Proposed priority:** Next

### E3 · The plan's briefs table: brace globs and same-wave dependencies
- **Notes:** C5, C8
- **What is known:**
  - project-a, 2026-11-07, phase 1: 18 table rows used brace globs (`src/{abi,layout,ptx}.rs`). They passed three gate rounds and two laps, and 7 of 9 brief writers copied them. A RULE-16 correction fixed it.
  - fnmatch does not expand braces (amc_check.py:366-369, `_allowed`), yet templates/brief.md:9 says "fnmatch globs allowed".
  - project-a, 2026-11-07, plan review L1-1: a prerequisite was placed in the same wave as the brief that needed it. plan.md:28 has the rule but not the reason: each brief gets a fresh worktree from the phase branch.
- **What is still missing:** A ban on brace globs (in the template text or a check), and the fresh-worktree reason stated in the plan writer's task and the template.
- **Area:** common
- **Touches:**
  - common/templates/plan.md → Waves; Briefs
  - common/templates/brief.md
  - common/reference/stages/plan.md → Draft
  - common/scripts/amc_check.py → cmd_diff; _allowed
- **Proposed priority:** Next

### E4 · Pinning tests: where to search, and tests kept unedited
- **Notes:** C23, C48
- **What is known:**
  - project-a, 2026-11-10: five f32 briefs missed a 5e-12 check in `crates/cuda-core/benches/*.rs`, and three of five full-round checkers passed them. The search covers only "the project's tests" (briefs.md:27-30, plan.md:20-22).
  - project-a, 2026-11-12, phase 4: the Files column (templates/plan.md:30, plan.md:64-66) cannot mark a test the brief must keep passing unedited. A read-only shared test therefore counts as a change and forces briefs into separate waves. The run improvised `unchanged:`.
  - The checker-strength side of C23 is B14 (S11).
- **What is still missing:** A search scope that includes benches and other checks, and a way to list read-only pins apart from changed files.
- **Area:** common
- **Touches:**
  - common/templates/plan.md → Briefs
  - common/templates/brief.md → Tests that pin this behaviour
  - common/reference/stages/plan.md → Draft
  - common/reference/stages/briefs.md → Draft
  - common/scripts/amc_check.py → cmd_diff
- **Proposed priority:** Next

### E5 · An approved plan at its cap
- **Notes:** C22, C24, C45
- **What is known:**
  - project-a, 2026-11-10: a RULE-16 change to the phase 2 plan was fitted under the cap by packing very long lines (lines 318-319 after cd95eab). Phase 2's plan was 380 of 380 lines with no defined way to split it.
  - project-a, 2026-11-11, phase 3: a merge fix brief's row took the plan from 400 to 405 lines, and the user raised `caps.plan` to 410.
  - Now: the cap counts lines only (amc_check.py:340). Caps (stage-common.md:192-195) defines a split only for a brief. merge.md:64-65 does not say whether the change is the row alone or also a wave entry.
- **What is still missing:** What happens when a RULE-16 change or merge fix pushes an approved plan over its cap, and whether line length counts.
- **Area:** common
- **Touches:**
  - common/reference/stage-common.md → Pre-review gate; Changes to approved documents
  - common/reference/stages/merge.md → Checks on the phase branch
  - common/scripts/amc_check.py → cmd_caps
- **Proposed priority:** Next

### E6 · Known-issue lines the `issues` check accepts
- **Notes:** C10, C19, C31, C42, C47
- **What is known:**
  - project-a, 2026-11-07, -09 and -10: writers paraphrased the issue and where parts. At the phase 1 merge, 10 of 14 lines failed; phase 2 hit it again. A second writer copied spans from the records.
  - project-a, 2026-11-11: a partial fix that rewords a line can never pass against the old record (phase 3, clean-up-common-cuh). A known issue the user raised unprompted needed a second question, and has no candidates entry.
  - Now: triage rows carry the exact fields (readiness.md:80, amc_readiness.py:172). An owner-answer record still needs a word-for-word mention (amc_check.py:506), while stage-common.md:513-515 and templates/known-issues.md:8 say only "naming". Nothing covers rewording a line (readiness.md:133-139) or user-raised issues (stage-common.md:505-508).
- **What is still missing:** Say in the procedure, the template and the writer's task that the issue and where parts are copied word for word from the record. Then define a reworded line's provenance and how a user-raised issue is recorded.
- **Area:** common
- **Touches:**
  - common/reference/stage-common.md → Known issues; Commits
  - common/reference/readiness.md → Accepted, fixed, and removing a line
  - common/templates/known-issues.md
  - common/scripts/amc_check.py → issue_provenance
  - claude/agents/amc-writer.md
- **Proposed priority:** Next

### E7 · Merge stage: check results, CI and the PR body
- **Notes:** C30, C33, C34
- **What is known:**
  - project-a, 2026-11-10: phase 1's PR #19 merged with CI failing at Clippy (run 42654061381). Phase 2's PR #20 was caught only because the session chose to wait for CI. merge.md:105-109 runs `gh pr merge` right after `gh pr create`.
  - The closeout (merge.md:18) is written before the checks (:58). The results go only into the approval question (:78-79), so phase 2's session wrote `phase-2-merge-checks.md` by hand.
  - A fact found after approval changes the closeout, but no step updates the PR body. On this machine `gh pr edit --body-file` failed with a Projects (classic) GraphQL error, and `gh api -X PATCH` worked.
- **What is still missing:** A committed record of the checks' results, a wait for the PR's CI before merging, and a step to update the PR body.
- **Area:** common
- **Touches:**
  - common/reference/stages/merge.md → Closeout; Checks on the phase branch; Approval; Merge
  - common/templates/closeout.md
- **Proposed priority:** Next

### E8 · More than 20 subagents at once
- **Notes:** C21
- **What is known:**
  - project-a, 2026-11-10: Claude Code refuses more than 20 concurrent subagents, so in a 25-brief phase the last five Agent calls failed.
  - Now: host-claude.md:51 says one message with all calls, and briefs.md:16-17 says start as many as the usage gate admits. The gate (amc_host.py `cmd_budget`) does not know the host limit.
- **What is still missing:** Name the limit, and cap each batch at 20, with the rest spawned as slots free.
- **Area:** claude
- **Touches:**
  - claude/reference/host-claude.md → Subagent
  - claude/AGENTS.md → Verified tool facts
  - claude/scripts/amc_host.py → cmd_budget
- **Proposed priority:** Next

### E9 · Worktree commands that `cd`
- **Notes:** C41
- **What is known:**
  - project-a, 2026-11-11: `cd <worktree> && make test-cpu` moved the session's working directory into the brief's worktree. Claude Code then said it must not `cd` back, while gate records, laps and merges belong in the main checkout.
  - Now: stage-common.md:133 says only "in its worktree". There is no `git -C`, `make -C` or subshell guidance anywhere.
- **What is still missing:** A rule to run worktree commands without a bare `cd`, plus the tool fact.
- **Area:** shared
- **Touches:**
  - common/reference/stage-common.md → Pre-review gate
  - common/reference/stages/build.md → Waves
  - claude/AGENTS.md → Verified tool facts
- **Proposed priority:** Next

### E10 · Checker notes on text outside the change
- **Notes:** C9, C43
- **What is known:**
  - project-a, 2026-11-07: a change's checker raised G1-1 on the brief's own text (a line-number citation). Builders never edit the brief.
  - project-a, 2026-11-11: the recheck of an approved brief's RULE-16 change diffed from the previous round's commit (stage-common.md:150-151). It showed `status: draft → approved` and drew a false note, G3-1.
  - Now: minor notes are deferred and not handed to builders (stage-common.md:186-190). But the checker's scope still covers the brief (amc-checker.md:17-21, 31), and the recheck diff is unchanged.
- **What is still missing:** Keep the change checker off the brief's own text (or route such a note to a writer), and use a recheck diff for approved documents that shows only the change.
- **Area:** shared
- **Touches:**
  - claude/agents/amc-checker.md → full; recheck
  - common/reference/stage-common.md → Pre-review gate; Changes to approved documents
- **Proposed priority:** Later

### E11 · A stale risk report after a plan revision
- **Notes:** C6
- **What is known:**
  - project-a, 2026-11-07, phase 1: a fix renumbered the plan's waves and left phase-1/risks.md citing old waves (waves 4-14, and wave 3 for the launch API).
  - Now: the risk check runs once, after the draft's gate (stage-common.md:221-223). Nothing re-runs it or flags its references after a lap fix or a RULE-16 change.
- **What is still missing:** A step that re-checks or flags the report's references when the plan changes.
- **Area:** common
- **Touches:**
  - common/reference/stage-common.md → Risk check; Review lap; Changes to approved documents
- **Proposed priority:** Later

### E12 · A spec revision during a phase
- **Notes:** C25, C26
- **What is known:**
  - project-a, 2026-11-10: spec revision 2 was due on `main`, which was 330 commits behind `amc/phase-2`. The user chose to run it on the phase branch (decision 20261110T172352Z).
  - The revision dropped 10 approved, unbuilt briefs (waves 4-8), and no status or procedure marks a dropped brief.
  - Now: spec.md:11-12 is unchanged. Brief statuses are draft, approved, merged (GLOSSARY.md:58, amc_check.py:89). `_stage` (amc_check.py:1300) and merge.md:12-13 expect every brief merged.
- **What is still missing:** Which branch a mid-phase revision runs on and how the phase branch takes it, plus a status for dropped briefs.
- **Area:** common
- **Touches:**
  - common/reference/stages/spec.md → Inputs
  - common/reference/stage-common.md → Changes to approved documents
  - common/reference/stages/merge.md → Inputs
  - common/GLOSSARY.md → status
  - common/scripts/amc_check.py → (module); _stage
- **Proposed priority:** Later

### E13 · Stage bookkeeping: the lock label and a stale handoff note
- **Notes:** C27, C29, C46
- **What is known:**
  - project-a, 2026-11-10 and -11: the lock is taken at session.md:199 with `--what "<stage>[ phase <N>]"` (:132), but the stage comes from `status` at step 5 (:205). Runs worked around it by labelling the lock "pbbm phase 2" or by running `status` first.
  - project-a, 2026-11-10: the phase 2 handoff note stayed after the stage resumed and finished. It is written at stage-common.md:557-559, read at :26-28 and reported by amc_check.py:1450, and nothing removes it.
- **What is still missing:** An order of steps that names the lock with the stage, and a step that removes or retires the handoff note once acted on.
- **Area:** common
- **Touches:**
  - common/reference/session.md → The loop; Run lock
  - common/reference/stage-common.md → Setup; Stopping
  - common/scripts/amc_check.py → compact_status; cmd_lock
- **Proposed priority:** Later

### E14 · A defect the approval brief's writer reports
- **Notes:** C32
- **What is known:**
  - project-a, 2026-11-10: the approval writer found two closeout list items run together on one line. The run improvised "a fix of a defect the approval brief's writer reported" as the revision type.
  - Now: its observations go only to proposals, known issues or AMC notes (stage-common.md:365-367). The revision types are draft, blocker fix, risk mitigations, user's edits and resume edit (:174-175).
- **What is still missing:** A route and revision type for fixing a defect it finds in a gated document.
- **Area:** common
- **Touches:**
  - common/reference/stage-common.md → Approval; Pre-review gate
- **Proposed priority:** Later

### E15 · Known-issue fixes and checks that read the list
- **Notes:** C35, C44
- **What is known:**
  - project-a, 2026-11-10: every fixing brief lists `docs/KNOWN-ISSUES.md` (stage-common.md:522-523), so no two can share a wave (plan.md:28). Phase 3's four fixes took waves 1-4.
  - project-a, 2026-11-11: lines added at merge broke a project test that reads the list (`tests/pilot_table.rs`), which cost a fix brief and a second merge run.
  - Now: the merge stage only reads the list (merge.md:15-16), and lines are recorded at each gate (stage-common.md:180-181). A line added after the last brief's gate still first meets the checks at merge.md:58-60.
- **What is still missing:** A way for a fix to name its line for later removal without sharing the file, and a check run (or a plan-stage warning) once lines are added.
- **Area:** common
- **Touches:**
  - common/reference/stage-common.md → Known issues
  - common/reference/readiness.md → Accepted, fixed, and removing a line
  - common/reference/stages/plan.md → Draft
  - common/reference/stages/merge.md → Checks on the phase branch
- **Proposed priority:** Later

### E16 · The builder's `unsettled:` line
- **Notes:** C40
- **What is known:**
  - project-a, 2026-11-11: add-benchmark-jobs listed six unsettled choices. The session improvised: the checker tested them, and the user was asked about the rest (decision 20261111T091225Z).
  - Now: build.md:56-60 requires the line, and amc-builder.md:30-31 says "The orchestrator decides". No step says how.
- **What is still missing:** What the session does when `unsettled:` is not `none`.
- **Area:** shared
- **Touches:**
  - common/reference/stages/build.md → Waves
  - claude/agents/amc-builder.md
- **Proposed priority:** Later

### E17 · Design save: `support.js`
- **Notes:** C1
- **What is known:**
  - project-a, 2026-11-07: `Main.dc.html` loads `./support.js`, which the artifact's file listing lacks (the Design type supplies it at view time). The save could not fetch it, so the saved page does not render.
  - Now: amc-designer.md:33-35 still says to keep and fetch `support.js`. That wording (6ce64047, run 4) is older than the note, and it has not changed since.
- **What is still missing:** A save that works when `support.js` is not published, after checking the current Design type's listing.
- **Area:** claude
- **Touches:**
  - claude/agents/amc-designer.md → save
  - claude/reference/host-claude.md → Design
- **Proposed priority:** Later

### E18 · Remote Control after an approval that clears context
- **Notes:** C28
- **What is known:**
  - project-a, 2026-11-10: at the spec stop the approval itself cleared context. The typed `/clear` and `/amc:pbbm` then arrived as text in the middle of a turn.
  - Now: host-claude.md:163-164 still says "approve, then type `/clear` and `<next command>`". B11 also touches this section.
- **What is still missing:** Say to type them only when the session did not start again by itself.
- **Area:** claude
- **Touches:**
  - claude/reference/host-claude.md → Clear
- **Proposed priority:** Later

### E19 · Quoted frontmatter values are not unescaped
- **Notes:** R1
- **What is known:**
  - project-p (Codex edition), 2026-11-10: a double-quoted `test` value with escapes, run as parsed, gave `SyntaxError`. Decoding it with `json.loads` worked.
  - Now: `parse_frontmatter_text` strips the quotes and does not unescape (common/scripts/amc_check.py:286). The Codex edition loads this parser (codex/scripts/amc_core.py:7), and templates/brief.md:10 double-quotes `test`.
- **What is still missing:** Unescape double-quoted values, or forbid escapes in `test`.
- **Area:** common
- **Touches:**
  - common/scripts/amc_check.py → parse_frontmatter_text; _parse_list
  - common/templates/brief.md
- **Proposed priority:** Later

### E20 · Build caches across brief worktrees
- **Notes:** C4
- **What is known:**
  - project-a, 2026-11-07: a CUDA kernel cache under the project tree is cold in every fresh brief worktree. One stem alone takes 8.5 minutes cold.
  - Now: all `checks` run in each fresh worktree (stage-common.md:133-134, build.md:43-44). The only mention of caches is risk-questions.md:33.
- **What is still missing:** A way to name a shared cache, or an accepted limit that the project works around.
- **Area:** common
- **Touches:**
  - common/reference/stages/build.md → Waves
  - unknown: AMC has no setting for project build caches; it could be a spec field or the project's own `checks`
- **Proposed priority:** Known gap
```
