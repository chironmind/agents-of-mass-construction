---
type: supporting
summary: The migration of every open item into backlog entries B1 to B38, in the exact docs/BACKLOG.md format, with the owner's priorities of 2026-11-20 - copied into docs/BACKLOG.md at step 2 of plan.md. Kept apart from plan.md so the quote check never matches a quote against its own copy.
---

# Backlog migration: the entries

From `plan.md` (B1, B2), step 2 copies these into `docs/BACKLOG.md`. The priorities are the
owner's answers of 2026-11-20 (`plan.md` → "The interview, word for word"). All were as
proposed, except B18 (moved to Now) and B37 and B38 (added after the review lap). In the
"Your words" items, `interview.md` means `docs/supporting/claude-usage-feedback/interview.md`.
Quotes from 2026-11-20 cite `docs/supporting/backlog/plan.md`, which holds no entries.

Step 2 added B39 to B57 straight into `docs/BACKLOG.md`, from B18's triage
(`amc-notes-triage.md`). From then on, `docs/BACKLOG.md` is the live list and this file is
the record of the migration.

## B1 · The backlog, its check script and the two-version plans

- Priority: Now
- Status: planned
- Date: 2026-11-20
- Source: docs/supporting/backlog/plan.md (Your words)
- Area: repo
- Plan: docs/supporting/backlog/plan.md
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/backlog/plan.md · 09:30 message
  > So we need to track the priority of each item of feedback, but also extra information that you may need for implementation
- 2026-11-20 · docs/supporting/backlog/plan.md · 09:30 message
  > So we need two versions of the same plan. A human readable concise summary, and an AI readable verbose plan where everything small thing is addressed.
- 2026-11-20 · docs/supporting/backlog/plan.md · 12:02 message
  > how do we track multiple groups touching the same file? That was one of our major issues.
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > All of them; known issues stay (Recommended)

### What is known
- Design in the plan. Since 2026-11-17, eleven files were touched by three or more groups (the map, measured then). Groups 4 and 5 share 14 sections (measured for this plan).

### What is still missing
- nothing

### Touches
- docs/templates/backlog-entry.md (new)
- docs/templates/plan-summary.md (new)
- tools/backlog.py (new)
- tools/test_backlog.py (new)
- AGENTS.md → (top); Areas and who edits them; How changes are made; Commands; Backlog; Proposals
- claude/AGENTS.md → How changes are made; Commands
- CLAUDE.md
- common/PROPOSALS.md
- claude/PROPOSALS.md
- docs/KNOWN-ISSUES.md

## B2 · Release set-up: main is the release, a release checkout, a dev branch

- Priority: Now
- Status: planned
- Date: 2026-11-20
- Source: docs/supporting/backlog/plan.md (Your words)
- Area: repo
- Plan: docs/supporting/backlog/plan.md
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/backlog/plan.md · typed answer
  > so going forward we e meet want different branches (release branch, dev branch) so we didn't get ourselves into this situation
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > main = release, dev branch (Recommended)
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Finish in-flight, then release (Recommended)

### What is known
- AMC is loaded from the working checkout: by project-a's `CLAUDE.md`:34 and `AGENTS.md`:77, by `~/.claude/settings.json`:11 (the status line, every project), and by `~/.codex/config.toml` (amc-local source). The branch is 375 commits ahead of `main`.

### What is still missing
- Codex: whether its install refresh follows a new source path.

### Touches
- AGENTS.md → How changes are made; Commands
- claude/AGENTS.md → How changes are made; Commands
- CLAUDE.md

## B3 · Readiness records (map group 4): Codex adapts, then its lap 4

- Priority: Now
- Status: built
- Date: 2026-11-17
- Source: docs/supporting/codex-work-review/findings.md (review D4); docs/supporting/readiness-records/plan.md
- Area: shared
- Plan: docs/supporting/readiness-records/plan.md
- Approved at: <commit that saved the approved plan, found at step 2>
- Commits: 03e1d119..80bc8c1d

### Your words
- 2026-11-17 · docs/supporting/codex-work-review/findings.md · option you chose (D4)
  > "Remove": delete the split code and keep the simple check of lap number and limit; the Codex side is handed over by file

### What is known
- Built, not pushed.
- Codex adapts from `docs/supporting/readiness-records/codex-handover.md`. Its adaptation includes group 3's receipt drop (`lap-past-limit/codex-handover.md`) and group 1's three marker tests (`reviewer-route-removal/codex-handover.md`).
- Then implementation lap 4: `docs/supporting/readiness-records/review/implementation-lap-4-request.md`.
- The Codex suite fails until it adapts. B21 waits on this entry.
- Shared with B4, B6, B10 and B11, whose plans were saved before the backlog. Fixed order: B3 first. B4 and B6 are already built on it, so `drift B4` and `drift B6` are re-run after any fix that lap 4 brings. B10 and B11 build only after B3 is done.

### What is still missing
- Codex's adaptation and lap 4 (after 2026-11-21 10:22 UTC).

### Touches
- claude/templates/progress.html
- common/CHARTER.md → RULE-36
- common/GLOSSARY.md → known issue
- common/reference/readiness.md → Accepted, fixed, and removing a line; Act once and protect working behaviour; Committed triage records; Resolve an owner-scheduled deferred issue; Settle accepted or locally checked non-split findings
- common/reference/stage-common.md → Known issues; Review lap; Review partitions
- common/scripts/amc_check.py → (module); _immutable_review_data; _owner_answer; _phase; _review_decision; _review_hash; _reviews; _split_checked_fix; _split_child_laps; _split_declarations; _split_file_bytes; _split_requirements; _split_review_hash; _split_settlements; _split_source_revision; _split_status; _stage; cmd_review; compact_status; project_status; review_admission; review_limit; validate_review_scope
- common/scripts/amc_readiness.py → (module); _answered; _checked_resolution; _line_in; _listed; _retired; _review; effective; known_issue; triage
- common/tests/test_amc_check.py → (module); LapPastTheLimit; ReviewPartitions; ReviewRecords
- common/tests/test_readiness.py → (module); Readiness; Records; ResolutionLifecycle; SmallRow; SplitReadiness; UnsettledStatus
- docs/KNOWN-ISSUES.md

(Computed with the section keys of plan.md's design 1, read-only, over `03e1d119^..80bc8c1d`. The sections this group deleted, such as "Review partitions" and the `_split_*` functions, exist at the parent of its first commit, where `check` looks for a `built` entry.)

## B4 · One policy (map group 5): Codex adapts

- Priority: Now
- Status: built
- Date: 2026-11-17
- Source: docs/supporting/codex-work-review/findings.md (review D2); docs/supporting/one-policy/plan.md
- Area: shared
- Plan: docs/supporting/one-policy/plan.md
- Approved at: <found at step 2>
- Commits: 5c4cf0b9..060c59e2

### Your words
- 2026-11-17 · docs/supporting/codex-work-review/findings.md · option you chose (D2)
  > "One policy": first fix the two faults that stop `status` under the new policy, then offer it to project-a and delete the old path

### What is known
- Codex's implementation lap 4 was ready (`060c59e2`). project-a adopted the policy (project-a `0b7a2d7`).
- Codex adapts from `docs/supporting/one-policy/codex-handover.md`.
- T28's two edge rules came from this plan (B27 checks them).
- Shared with B3 (built on it; see B3), B6 (`amc-checker.md` → Both), B10 (`amc_check.py` → project_status) and B11 (`session.md` → The loop). Fixed order: B4 after B3; B10 and B11 build only after B4 is done.

### What is still missing
- Codex's adaptation.

### Touches
- claude/agents/amc-checker.md → (top); Both
- claude/tests/test_host_layer.py → AgentReplies
- common/CHARTER.md → RULE-12; RULE-13; RULE-36
- common/GLOSSARY.md → follow-up lap; readiness policy
- common/reference/readiness.md → Act once and protect working behaviour; Classify and record; Legacy projects before adoption; Select the project policy; The project's policy
- common/reference/session.md → Adoption check; Asking the user; Progress page; Project setup; Setup; The loop
- common/reference/stage-common.md → AMC stage procedures; Known issues; Review lap
- common/reference/stages/briefs.md → Inputs
- common/reference/stages/build.md → Inputs
- common/reference/stages/intake.md → The interview
- common/reference/stages/merge.md → Inputs; Merge
- common/reference/stages/plan.md → Branch
- common/reference/stages/spec.md → Inputs
- common/scripts/amc_check.py → project_status; review_admission
- common/scripts/amc_readiness.py → effective; known_issue; policy
- common/templates/known-issues.md
- common/templates/review-briefs.md
- common/templates/review-change.md
- common/templates/review-document.md
- common/tests/test_amc_check.py → (module); GitRepo; LapNeedsThePolicy; LapPastTheLimit; ReviewRecords
- common/tests/test_common_layer.py → (module); OnePolicy
- common/tests/test_readiness.py → Readiness; Records; UnsettledStatus
- docs/KNOWN-ISSUES.md

## B5 · Launches and usage (map group 11): Codex's implementation lap 1

- Priority: Now
- Status: built
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F1, F7); docs/supporting/launches-and-usage/plan.md
- Area: claude
- Plan: docs/supporting/launches-and-usage/plan.md
- Approved at: d9a1b2d3
- Commits: ba4f3bd3..ba5f2a23

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F1
  > we need to be explicit about what the models are when we launch them
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F7
  > I think something may be wrong there? Worth having a look once everything has run, that or it just didn't have information to provide a decent estimate

### What is known
- C1 and C2 are built (`changes.md`). Codex adapts nothing.
- Lap request: `docs/supporting/launches-and-usage/review/implementation-lap-1-request.md`.
- Shared with B11 (`host-claude.md` → Subagent, `build.md` → Waves). Fixed order: B5 first; B11 builds only after B5 is done.

### What is still missing
- Codex's lap 1. Whether the orchestrator passes the longer label as given (project-a's next run shows it).

### Touches
- claude/reference/host-claude.md → Design; Subagent; Usage
- claude/scripts/amc_host.py → (module); _estimate; claude_transcripts; cmd_budget
- claude/tests/test_usage.py → BudgetCommand; UsageCommand
- common/GLOSSARY.md → usage gate
- common/reference/stage-common.md → Subagents; Usage gate
- common/reference/stages/briefs.md → Draft
- common/reference/stages/build.md → Waves

## B6 · Small Claude-edition items (map group 15): Codex's implementation lap 1

- Priority: Now
- Status: built
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F2, F6, F11); docs/supporting/small-claude-items/plan.md
- Area: claude
- Plan: docs/supporting/small-claude-items/plan.md
- Approved at: 4bacae2a
- Commits: f6a39536..a7441a1b

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F6
  > it would be helpful for the artifact to have summaries or additional information for each phase rather than just a tittle
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F11
  > /tmp is out of bounds for the AI agents, they always dump too much in there crashing my laptop
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F2
  > we need to make sure we're not burning tokens on filler words

### What is known
- C5, C6 (Claude part) and C7 are built. Lap request: `docs/supporting/small-claude-items/review/implementation-lap-1-request.md`.
- Shared with B3 (`progress.html`), B4 (`amc-checker.md`) and B11 (`claude/AGENTS.md` → Verified tool facts). B6 was built after B3 and B4. B11 builds only after B6 is done.

### What is still missing
- Codex's lap 1.

### Touches
- claude/AGENTS.md → Verified tool facts
- claude/agents/amc-builder.md
- claude/agents/amc-checker.md → Both
- claude/agents/amc-designer.md → All tasks
- claude/agents/amc-scout.md
- claude/agents/amc-writer.md
- claude/reference/host-claude.md → Scratch
- claude/templates/progress.html
- claude/templates/project-agents.md → Built with AMC
- claude/tests/test_host_layer.py → (module); SmallItems
- docs/KNOWN-ISSUES.md

## B7 · AMC is not built with AMC

- Priority: Known gap
- Status: closed
- Date: 2026-11-20
- Source: docs/supporting/backlog/plan.md (Your words)
- Area: charter
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/backlog/plan.md · typed answer
  > Shouldn't that be a known gap and something we should focus on? Surely we're at a point where we could do this.

### What is known
- RULE-25: "The plugin is not built with its own process until v1 is done." Known-issues line in design 6. Revisit at B8.

### What is still missing
- nothing

### Touches
- docs/KNOWN-ISSUES.md

## B8 · AMC builds AMC: priority intake and two-version plans in the plugin

- Priority: Next
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/backlog/plan.md (Your words)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Yes, after the release (Recommended)
- 2026-11-20 · docs/supporting/backlog/plan.md · 09:30 message
  > For intake I think We need a script or a template (or both) that populates our ideas md, or similar file

### What is known
- RULE-24: a project's `docs/PROPOSALS.md` holds one line per idea, with no priority. Phase plans have no human summary.
- This repo's backlog (B1) is the trial; its form is copied after use.

### What is still missing
- What "v1 is done" means now (charter → "v1 is done when").
- Whether AMC's own backlog becomes a project's list.
- The intake questions for priority and missing detail.

### Touches
- common/CHARTER.md → RULE-24; RULE-25
- common/reference/stages/intake.md → The interview
- common/reference/stages/plan.md → Draft; Review and approval
- common/templates/plan.md
- common/templates/proposals.md
- common/scripts/amc_check.py → _proposals
- claude/templates/project-agents.md → Built with AMC
- AGENTS.md → How changes are made
- claude/AGENTS.md → How changes are made

## B9 · Minor findings by context (map group 18)

- Priority: Next
- Status: paused
- Date: 2026-11-19
- Source: docs/supporting/consistency-audit/pass-1.md (M1); docs/supporting/away-from-desk/review/plan-lap-1-triage.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-19 · docs/supporting/away-from-desk/review/plan-lap-1-triage.md · M1
  > for minors and nits it is up to the AI discretion to decide whether to fix or put in known issues. If the ai can't decide it can escalate to the user
- 2026-11-20 · docs/supporting/consistency-audit/pass-1.md · M1, restated
  > the orchestrator decides whether or not to fix minor issues based on context, and if it cannot decide it refers back to the human

### What is known
- Contradicted in 22 places (pass 1).
- Consolidate first: T22, T23, T25, T26, and T8 (whether a "scheduled" state exists).
- RULE-13's list is shared with B15 (T24).
- Paused until B1 lands ("Pause 18, do this first").

### What is still missing
- Whether a minor fixed by the orchestrator's choice gets another lap or only the gate.
- Whether project-a, which adopted under the old question, is asked again.

### Touches
- common/CHARTER.md → RULE-11; RULE-12; RULE-13; RULE-36
- common/GLOSSARY.md → candidate issue; checker note; finding; triage; known issue; known issues list
- common/reference/readiness.md → The project's policy; Classify and record; Committed triage records; Accepted, fixed, and removing a line; Act once and protect working behaviour
- common/reference/stage-common.md → Pre-review gate; Review lap; Approval; Known issues
- common/reference/stages/build.md → Waves
- common/reference/stages/merge.md → Closeout; Approval
- common/reference/stages/intake.md → The interview
- common/reference/session.md → Asking the user
- common/templates/review-document.md
- common/templates/review-change.md
- common/templates/review-briefs.md
- common/templates/known-issues.md
- common/templates/closeout.md
- claude/agents/amc-checker.md → Both
- claude/agents/amc-writer.md
- claude/templates/project-agents.md → Built with AMC
- claude/AGENTS.md → How changes are made

## B10 · Status: Git reads once, a smaller compact form (map group 8)

- Priority: Next
- Status: approved
- Date: 2026-11-17
- Source: docs/supporting/codex-work-review/findings.md (step 7); docs/supporting/status-and-bookkeeping/plan.md
- Area: common
- Plan: docs/supporting/status-and-bookkeeping/plan.md
- Approved at: 7d9b3e15
- Commits: —

### Your words
- 2026-11-19 · docs/supporting/status-and-bookkeeping/plan.md · option you chose (A5)
  > Step 7 only
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Revise before its lap (Recommended)

### What is known
- Planned and approved for step 0. Before Codex's plan lap it is revised (2026-11-20, "Revise before its lap"):
  - delete the per-read symlink check rather than cache it (S33)
  - trim the full status payload (S36)
  - drop `scope` (S7)
  - take S29

  The queued request is rewritten with it.
- It builds on B3's unreviewed code.
- Shared with B3 and B4 (`amc_check.py` → project_status, compact_status, _reviews, _phase). Fixed order: B10 builds only after B3 and B4 are done, and `drift B10` runs before it builds.

### What is still missing
- The revision. Codex's plan lap 1.

### Touches
- common/scripts/amc_check.py → _git_run; Source; compact_status; project_status; cmd_status; _phase; _reviews; deliverable_complete
- common/tests/test_amc_check.py

## B11 · Orchestrator context 9a: a clear after each wave, what the session says, Fable recommended

- Priority: Next
- Status: approved
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F1, F2, F5, F8, F13, F22); docs/supporting/orchestrator-context/plan.md
- Area: shared
- Plan: docs/supporting/orchestrator-context/plan.md
- Approved at: 7b1c5f32
- Commits: —

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F13
  > in cases where we have a lot of waves, like for project-a, the context will get bloated, does it make sense to clear between waves
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F5
  > What I am interested in is what the blockers were and how they made it through
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F1
  > the default orchestrator is going to be fable the reason we were using opus was because we ran out of tokens.

### What is known
- Plan approved for step 0. Codex's plan lap 1 is queued.
- Fold in before its lap (audit, 2026-11-20):
  - T4: the wave-stop sentence, and the dead bullet in "Approval"
  - `settings.md`'s stops question
  - C10's "Fable is used only when the settings say so"
- Shared with B3, B4, B5 and B6 (`stage-common.md` → Review lap, `host-claude.md` → Subagent, `build.md` → Waves, `session.md` → The loop, `claude/AGENTS.md` → Verified tool facts). Fixed order: B11 builds only after those four are done, and `drift B11` runs before it builds.

### What is still missing
- Codex's plan lap 1.

### Touches
- common/reference/stages/build.md → Waves
- common/reference/session.md → The loop; Finishing a stage
- common/reference/stage-common.md → Finishing; Asking the user; Approval; Review lap
- common/reference/stage-common.md → (new) Telling the user
- common/reference/settings.md → The questions
- claude/reference/host-claude.md → Clear; Subagent
- common/GLOSSARY.md → wave
- claude/AGENTS.md → Verified tool facts
- common/tests/test_common_layer.py
- claude/tests/test_host_layer.py

## B12 · Hand-ins 9b: each subagent gets its slice

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F8); docs/supporting/claude-usage-feedback/changes.md (S2, S12); docs/supporting/consistency-audit/pass-2-texts.md (T11, T30)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F8
  > post 1 wrote so many documents it f older up context, can you look at the docs and see what can be done to avoid such situations.

### What is known
- S12 was measured by role. 65% of the plan and spec reading is in the briefs stage, by brief writers and checkers. Builders already read only their brief.
- T30: the scout gets the whole maintainer guide.
- T11: the do-not-read rule misses `<deliverable>/supporting/`.

### What is still missing
- The design. Whether B29 (reading weight) joins it.

### Touches
- common/reference/stage-common.md → Hand-in; Subagents; Risk check; Secrets
- common/reference/stages/briefs.md → Draft; Review and approval
- common/reference/stages/build.md → Waves
- claude/agents/amc-builder.md
- claude/agents/amc-writer.md
- claude/agents/amc-checker.md
- claude/agents/amc-scout.md
- claude/reference/host-claude.md → Subagent
- common/scripts/amc_check.py → (new) the hand-in writer

## B13 · Reviewer kept across laps, a same-vendor reviewer, review inputs (map group 6)

- Priority: Next
- Status: open
- Date: 2026-11-13
- Source: docs/supporting/claude-usage-feedback/interview.md (F16, F20, F21); docs/supporting/codex-work-review/findings.md (review D1); docs/supporting/codex-usage-feedback/interview.md (I3); docs/supporting/consistency-audit/pass-3.md (collision 2)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F21
  > the reviewer should be able to stay alive so that we don't keep sending huge amounts of data to a new reviewer each time. Essentially, one review agent per subject until ready is returned.
- 2026-11-17 · docs/supporting/codex-work-review/findings.md · review D1
  > What I really wanted was to keep a reviewer session alive so they had the context and wouldn't need to refind context on every review, so that when we did a fix we could just tell it it was fixed and the reviewer that was still live would know where to look and what to do.
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F20
  > we need to consider self reviews when we're put of tokens
- 2026-11-13 · docs/supporting/codex-usage-feedback/interview.md · I3
  > we should also allow the orchestrator to review from the same vendor
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F16
  > It should have access to out be pointed to parts of the discussion that are relevant to the spec and plan so it can determine whether the orchestrator file instructions or drifted

### What is known
- It decides where the review fallback and the continuation machinery live (T1, T16 to T21, S16 to S21): shared, or behind the Codex host.
- T1: `/amc:settings` offers Claude users a fallback this edition lacks.
- C9's three controls need an answer.
- Its trial on one project-a subject is the first whole lap inside a project.

### What is still missing
- Everything; it is not planned. Codex adapts if the machinery moves.

### Touches
- common/CHARTER.md → RULE-3; RULE-12; RULE-32
- claude/CHARTER.md → RULE-3
- common/GLOSSARY.md → reviewer; reviewer session
- common/reference/stage-common.md → Review lap
- common/reference/settings.md → The questions; Deliverable settings scope
- common/reference/session.md → Reviewer preflight
- common/reference/stages/plan.md → Review and approval
- common/templates/review-document.md
- common/templates/review-change.md
- common/templates/review-briefs.md
- claude/reference/host-claude.md → Review lap
- common/defaults.json
- common/scripts/amc_check.py → validate_review_session; validate_review_scope; validate_meta; render_lap; cmd_review; _immutable_review_data; validate_settings
- common/scripts/amc_review_policy.py
- AGENTS.md → AGENTS.md — AMC (agents-of-mass-construction)

## B14 · Lap rules: repeated findings, the lap count on additions, the pre-review checker (map group 7)

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F5, F14, F15); docs/supporting/claude-usage-feedback/changes.md (S6, S7, S11)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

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

### Touches
- common/reference/stage-common.md → Review lap; Pre-review gate; Changes to approved documents
- common/CHARTER.md → RULE-12; RULE-16
- common/GLOSSARY.md → follow-up lap
- claude/agents/amc-checker.md
- claude/defaults.json

## B15 · Plan stage: brief names Claude Code refuses, optional interrogation (map group 13)

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F18, F23); docs/supporting/claude-usage-feedback/changes.md (S8, S9)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F23
  > most of the time users won't read the plan nor the spec, so we need to find a way to interrogate the user on the plan to make sure that what the user wants and what is in the plan lines up, this needs to be optional.
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · F18
  > isn't this a waste of tokens:

### What is known
- Subagent writes of a `.md` whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS are refused.
- RULE-13's list is shared with B9.
- `session.md` restates that list differently (T24).

### What is still missing
- Where the plan check reads brief names (no such check exists today).

### Touches
- unknown: the check of a plan's brief names does not exist yet; planning names its home in `amc_check.py`
- common/reference/stages/plan.md → Review and approval
- common/reference/stage-common.md → Approval
- common/reference/session.md → Asking the user
- common/reference/settings.md → The questions
- common/CHARTER.md → RULE-13
- common/defaults.json

## B16 · Run boundaries: nothing outside the project, no /tmp, no cross-vendor authoring (map group 14)

- Priority: Next
- Status: open
- Date: 2026-11-14
- Source: docs/supporting/claude-usage-feedback/interview.md (F3, F11, answer 1, 2026-11-15); docs/supporting/small-claude-items/plan.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-14 · docs/supporting/claude-usage-feedback/interview.md · answer 1
  > No don't touch anything outside of this repo, if there is something you think we should change in another repo, add it to their roadmap or a similar file
- 2026-11-19 · docs/supporting/small-claude-items/plan.md · typed
  > nothing under /tmp one could argue it's a good rule for everyone
- 2026-11-15 · docs/supporting/claude-usage-feedback/interview.md · 2026-11-15
  > Letting it run Claude code itself was catastrophic and burnt an incredible amount of tokens for no reason.

### What is known
- No procedure says a run changes nothing outside its project.
- `common/` has no `/tmp` line.
- Open questions: whether setup's write of `statusLine` to `~/.claude/settings.json` counts as outside, and whether D2 needs a charter line.

### What is still missing
- What Codex CLI itself writes under `/tmp`.

### Touches
- common/reference/stage-common.md → Subagents
- common/reference/risk-questions.md → Risk questions
- claude/reference/host-claude.md → Usage
- common/CHARTER.md → RULE-22

## B17 · One charter sitting

- Priority: Next
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-3.md (One charter sitting)
- Area: charter
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/consistency-audit/pass-3.md · request for pass 3
  > do a pass 3 that then looks at what is left to do in our groups and if we're doing anything redundant
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Yes, as proposed (Recommended)

### What is known
- The list is in `pass-3.md` → "One charter sitting":
  - RULE-31 (B11)
  - RULE-11, -12 and -13 (B9); RULE-13 (B15)
  - RULE-11's checker and its never-to-review clause; RULE-8
  - RULE-32 and RULE-3/12 after B13
  - the addendum's RULE-28 and RULE-13/27
  - glossary rows
  - version labels (T14)
- Added by this plan: RULE-24's sentence naming the PROPOSALS files, and RULE-25 (B8).
- You edit, at one sitting. Each entry's plan proposes its wording.

### What is still missing
- The wordings from B9, B11, B13, B14 and B15. Fixed order: after them.

### Touches
- common/CHARTER.md → AMC charter; RULE-3; RULE-8; RULE-11; RULE-12; RULE-13; RULE-16; RULE-24; RULE-25; RULE-32
- claude/CHARTER.md → RULE-13; RULE-28; RULE-31
- claude/GLOSSARY.md → progress page
- common/GLOSSARY.md → stage; intake; intake record; closeout; decision record; design; gate record; handoff note; reviewer

## B18 · Read the projects' AMC notes into the backlog

- Priority: Now
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/claude-usage-feedback/changes.md (Not verified)
- Area: repo
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · changes.md: "`docs/supporting/amc-notes.md` in both projects has not been read"
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Now, in this migration (Recommended)

### What is known
- Read at step 2 of this plan, read-only, in the two projects. Each problem still open becomes an entry, and its priority is asked then.
- RULE-24 sends AMC problems found in a run to the project's `docs/supporting/amc-notes.md`.
- project-a's file: 48 items, last written 2026-11-12. project-p's: 2 items, 2026-11-10.

### What is still missing
- Which notes are already handled by later work.

### Touches
- none: reading only; any problem found becomes a new entry

## B19 · Shell text: builders' edits, files written with cat, command text (map group 17)

- Priority: Later
- Status: open
- Date: 2026-11-19
- Source: docs/supporting/status-and-bookkeeping/s13-shell-text.md; docs/supporting/status-and-bookkeeping/plan.md (A3)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · option A3 in status-and-bookkeeping/plan.md put it on the map, not planned

### What is known
- Measured on project-a's output cost: code edits through Python $6.0, files written with cat $14.7, command text $27.1.

### What is still missing
- The design.

### Touches
- claude/agents/amc-builder.md
- claude/agents/amc-writer.md
- claude/reference/host-claude.md → Subagent
- common/reference/stage-common.md → Commits; Pre-review gate

## B20 · Cleanup: unused script code (S1 to S3, S6 to S9, S13, S15)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-scripts.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/consistency-audit/pass-3.md · request for pass 3
  > if we're doing anything redundant

### What is known
- About 37 lines; the risk is mostly test fixtures.
- S7's `scope` line belongs to B10.

### What is still missing
- nothing

### Touches
- common/scripts/amc_check.py → cmd_deliverables; cmd_context; cmd_review; project_status; review_readiness; cmd_readiness; main
- common/scripts/amc_readiness.py → effective
- common/scripts/amc_context.py → index; Lifecycle.recover
- claude/scripts/amc_host.py → cmd_codex_meta; codex_lap_meta; register; _usage_paths; resolve_deliverable_boundary
- common/tests/test_amc_check.py
- claude/tests/test_usage.py

## B21 · Cleanup after group 4's review (S10, S11, S12, S22, S35)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-scripts.md
- Area: common
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/consistency-audit/pass-3.md · request for pass 3
  > if we're doing anything redundant

### What is known
- After B3's lap 4. S11 also waits on Codex's adaptation. S12 waits on the branch merging.

### What is still missing
- B3 done.

### Touches
- common/scripts/amc_readiness.py → effective; _saved; _block
- common/scripts/amc_check.py → _saved_review_json; validate_review_scope; _review_bytes; _Core
- common/scripts/amc_context.py → Lifecycle._committed
- common/tests/test_readiness.py

## B22 · Cleanup: merge duplicated readers (S23 to S28, S30, S31)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-scripts.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/consistency-audit/pass-3.md · request for pass 3
  > if we're doing anything redundant

### What is known
- About 90 lines. S26 also fixes the page's known-issue `when` field, which carries the decision path.

### What is still missing
- nothing

### Touches
- common/scripts/amc_check.py → _review_bytes; immutable_review_text; _saved_review_text; _immutable_review_data; _review_hash; _owner_answer; _known_issues; _proposals; issue_provenance; cmd_lock; cmd_mark; cmd_decision
- common/scripts/amc_readiness.py → _block; _line_in; policy; _answered
- common/scripts/amc_context.py → Lifecycle.decision; Lifecycle._next_id; Lifecycle.locked; Lifecycle._write; parse_index
- claude/scripts/amc_host.py → _epoch; _session_stage; _session_deliverable
- claude/scripts/amc_statusline.py

## B23 · Close the bypass in `review` (S4)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-scripts.md (S4)
- Area: common
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · pass 2 (scripts), S4

### What is known
- Admission runs only when `--out` is under the reviews folder. The procedures always write there. ReviewCommand's 10 tests need a git fixture.

### What is still missing
- nothing

### Touches
- common/scripts/amc_check.py → cmd_review
- common/tests/test_amc_check.py

## B24 · A start is one commit: drop the start journal, recovery and abandonment (S32)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-scripts.md (S32); docs/supporting/consistency-audit/pass-3.md (collision 1)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Drop it, close group 10 (Recommended)

### What is known
- About 170 lines that have never run outside tests. Codex's recovery adapts by handover note. The charter's RULE-22 text is involved.

### What is still missing
- nothing

### Touches
- common/scripts/amc_context.py → Lifecycle
- common/scripts/amc_check.py → cmd_deliverable_recover; project_status
- common/reference/stages/intake.md → Before the first question
- common/CHARTER.md → RULE-22
- common/tests/test_deliverables.py
- claude/tests/test_restart.py

## B25 · Index guards (S33, apart from the symlink check, which is in B10)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-scripts.md (S33)
- Area: common
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · pass 2 (scripts), S33; pass 3 lists it as needing your word

### What is known
- About 45 lines. None of the guards has fired, because no index exists.

### What is still missing
- Your word.

### Touches
- common/scripts/amc_check.py → validate_deliverable_history; require_current_context; cmd_approve
- common/scripts/amc_context.py → parse_index; _unique

## B26 · Usage by deliverable (S34)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-scripts.md (S34)
- Area: claude
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · pass 2 (scripts), S34

### What is known
- About 55 lines. The deliverable is always None in this edition. After B5's lap.

### What is still missing
- Your word.

### Touches
- claude/scripts/amc_host.py → _session_deliverable; read_claude_messages; usage_report; format_usage; usage_status; cmd_budget
- common/scripts/amc_check.py → cmd_stage
- claude/tests/test_usage.py

## B27 · Cleanup: small text fixes (T5 to T7, T10, T12, T13, T15, T20, T21, T27 to T29, T31)

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-texts.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/consistency-audit/pass-3.md · request for pass 3
  > if we're doing anything redundant

### What is known
- T20 and T21 need Codex to adapt. T28 checks group 5's choices first. T10 is the one a user can meet.

### What is still missing
- nothing

### Touches
- common/GLOSSARY.md → reviewer
- common/schemas/review.schema.json
- claude/agents/amc-writer.md
- common/reference/stages/briefs.md → Draft
- common/reference/stages/merge.md → Closeout; Merge
- common/reference/settings.md → Finish; Deliverable settings scope
- common/reference/stage-common.md → Known issues; Approval; Review lap
- common/reference/stages/build.md → Waves
- claude/reference/host-claude.md → Progress page; Host-specific files
- claude/AGENTS.md → How changes are made
- common/reference/session.md → Setup; Reviewer preflight; Adoption check
- common/reference/readiness.md → Committed triage records
- common/templates/review-document.md
- common/templates/review-change.md
- common/templates/review-briefs.md

## B28 · Cleanup: the review's step-8 list, and D5's record

- Priority: Later
- Status: open
- Date: 2026-11-17
- Source: docs/supporting/codex-work-review/findings.md (Order of the work, step 8, and D5)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-17 · docs/supporting/codex-work-review/findings.md · option you chose (D5)
  > "Accept all three": the three reviewer blockers Codex overruled stay in the known-issues list as minor

### What is known
- The list: piece 1 F4 to F6; piece 2 F8, F11; piece 3 F13; piece 4 F6 to F8 (charter, so B17); R3 L2-1, L2-3; piece 5 F8.
- D5's acceptance is not recorded (pass 1).

### What is still missing
- Its touches: the pieces were not read for this plan.

### Touches
- unknown: findings.md pieces 1 to 5 not read; planning fills these
- docs/KNOWN-ISSUES.md

## B29 · Reading weight: split stage-common.md and host-claude.md by when they are used

- Priority: Later
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-texts.md (Reading weight)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · pass 2 (texts); pass 3 offered it to 9b "if you want it here"

### What is known
- About 30k of a build wave's 115k characters is never used by it.

### What is still missing
- Your word, and whether it joins B12.

### Touches
- common/reference/stage-common.md
- claude/reference/host-claude.md
- common/reference/stages/build.md
- common/reference/stages/briefs.md
- common/reference/stages/spec.md
- common/reference/stages/plan.md
- common/reference/stages/merge.md

## B30 · The release re-check for newer Claude Code and Codex versions (RULE-30, T14)

- Priority: Next
- Status: open
- Date: 2026-11-20
- Source: docs/supporting/consistency-audit/pass-2-texts.md (T14); claude/AGENTS.md (At each new Claude Code or Codex release)
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · pass 2 (texts), T14

### What is known
- `risk-questions.md` is written for 2.1.317 and 0.166.0, so Q9 adds a risk line to every report. The facts were checked up to 2.1.328 and 0.167.2.

### What is still missing
- nothing

### Touches
- common/reference/risk-questions.md
- claude/AGENTS.md → Verified tool facts

## B31 · Make every hard-coded value configurable

- Priority: Later
- Status: open
- Date: 2026-11-01
- Source: common/PROPOSALS.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · common/PROPOSALS.md: "deferred by the maintainer before the demo"

### What is known
- Covers branch names, the worktree folder, commit formats, Codex flags, findings per lap, templates and prompts.

### What is still missing
- Which values matter.

### Touches
- unknown: depends on which values

## B32 · Trim the risk questions

- Priority: Later
- Status: open
- Date: 2026-11-03
- Source: common/PROPOSALS.md; docs/supporting/risk-check-data.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · common/PROPOSALS.md

### What is known
- Keep Q1, merge Q2 and Q4, keep Q3 and Q6, drop Q5, Q7 and Q8, and make Q9 a version check. The data comes from one project.

### What is still missing
- Reports from other projects.

### Touches
- common/reference/risk-questions.md
- common/scripts/amc_check.py → (new) the version check

## B33 · A dense agent-only format for documents only agents read

- Priority: Later
- Status: open
- Date: 2026-11-17
- Source: common/PROPOSALS.md
- Area: shared
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · common/PROPOSALS.md

### What is known
- The saving is unmeasured. B12's slices remove most whole-document reading first.

### What is still missing
- A test on one project's plan and spec.

### Touches
- common/templates/brief.md

## B34 · `claude plugin eval` suites for the stage skills

- Priority: Later
- Status: open
- Date: 2026-11-01
- Source: claude/PROPOSALS.md
- Area: claude
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · claude/PROPOSALS.md

### What is known
- No rule needs behavioural evals in v1. Each eval costs runs × arms.

### What is still missing
- nothing

### Touches
- none: new files only

## B35 · A SessionStart hook on /clear that says where the project stands

- Priority: Later
- Status: open
- Date: 2026-11-01
- Source: claude/PROPOSALS.md
- Area: claude
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · claude/PROPOSALS.md

### What is known
- Each stage's closing line already names the next command.

### What is still missing
- nothing

### Touches
- claude/reference/host-claude.md → Clear

## B36 · Lower reasoning effort for roles doing routine work

- Priority: Later
- Status: open
- Date: 2026-11-17
- Source: claude/PROPOSALS.md; docs/supporting/claude-usage-feedback/changes.md
- Area: claude
- Plan: none
- Approved at: —
- Commits: —

### Your words
- none recorded · claude/PROPOSALS.md

### What is known
- Reasoning was an estimated 46% of project-a's output cost. Which roles keep their quality at lower effort is unmeasured.

### What is still missing
- A measurement.

### Touches
- claude/defaults.json

---

## B37 · RC3 settlement deferred: the Codex edition's reviewer continuation is not re-qualified on current code

- Priority: Known gap
- Status: closed
- Date: 2026-11-16
- Source: docs/supporting/codex-usage-feedback/resumption-2026-11-16/delivery-closeout.md; docs/KNOWN-ISSUES.md (R7 L1-4); docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/status.md
- Area: codex
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-16 · docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/status.md · declining the self-test
  > We're not doing that, you've burnt 80% of my weekly allowance so far, this just seems like a waste of tokens
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Defer: release without the test (Recommended)

### What is known
- Codex's records require, before any release, that RC3 aggregate qualification and settlement are completed or deferred by a recorded owner decision. A declined campaign does not count as a deferral (`delivery-closeout.md`, R7 L1-4).
- Recorded deferral: the owner's answer of 2026-11-20, found by plan lap 1's finding 2. The release goes ahead without the native self-test.
- Known-issues line at step 2. Revisit when B13 decides where the continuation machinery lives.

### What is still missing
- nothing

### Touches
- docs/KNOWN-ISSUES.md

## B38 · The user status line follows the last checkout that ran AMC

- Priority: Known gap
- Status: closed
- Date: 2026-11-20
- Source: claude/scripts/amc_statusline.py; claude/reference/host-claude.md (Usage); docs/supporting/backlog/review/plan-lap-1.md (finding 9)
- Area: claude
- Plan: none
- Approved at: —
- Commits: —

### Your words
- 2026-11-20 · docs/supporting/backlog/plan.md · option you chose
  > Known gap (Recommended)

### What is known
- On every run, `amc_statusline.py --install` points `~/.claude/settings.json`'s `statusLine` at the copy of the script that ran it, and prints `updated`.
- So a trial with `claude --plugin-dir claude` from this checkout points every project's status line at dev, until a run from `~/Projects/amc-release` points it back. It only feeds the usage gate.
- Known-issues line at step 2. Revisit if dev's status-line script changes what it writes.

### What is still missing
- nothing

### Touches
- docs/KNOWN-ISSUES.md
