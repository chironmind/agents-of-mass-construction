---
type: review
summary: Codex lap 2 on the v1.4 plan: not ready, lap 1's 10 resolved, 2 blocking and 1 minor, all fixed.
lap: 2
verdict: not ready
codex_session: 01a1a3bb-a85a-7ed2-b757-5025caf27c93
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, everything under reference/, skills/ and agents/, templates/review-document.md, templates/review-briefs.md, templates/review-change.md, templates/project-agents.md, templates/proposals.md, scripts/amc_check.py, demo/audit.py, tests/, and, read-only, ~/Projects/project-t/docs/supporting/amc-notes.md. Do not look anywhere else, and change nothing.

What this plan must do: release v1.4 of the plugin from demo run 3 with no demo run before the Codex plugin work. (a) Move every Claude-Code-only step of the shared procedures into one host file, with behaviour unchanged, so a later Codex host only adds files. (b) Let the plan stop be one approval that also clears context and continues (Claude Code plan mode's clear-context option) if a probe passes, else keep today's two runs with a clearer message. (c) Fix the run-3 maintainer notes: plans leave lookups to the user or session work; no gate named for a RULE-16 change in a later stage; open gate minor notes with no fix step; spec lap inputs and lap-3 file names; writers editing through Bash (keep Bash, add a stray check); builders' bare "placeholder" reports. (d) Add a per-project known-issues list for accepted limitations only (Charter Draft 7, RULE-36), review rules unchanged. (e) Fix stage attribution of session tokens when the session calls amc_check.py through a shell variable, without changing old transcripts' results or totals. (f) Keep the risk questions unchanged and record their data for a later decision. The interview record at the end of the plan is the maintainer's words; do not review it.

This is lap 2. These findings were open after lap 1:
1. BLOCKING — <plan>:133 — The thin entry-point contract omits `$ARGUMENTS`: moving intake's argument line into a reference file leaves it unsubstituted, and thinning the spec skill loses its revision-request override of the loop's stage check. Both behaviors currently depend on text in SKILL.md. Fix: Keep `$ARGUMENTS` substitution in the intake and spec skills, pass the evaluated text to their procedures, and preserve the spec revision-entry override.
2. BLOCKING — <plan>:102 — P1 passes on (a)–(c) even if the fresh context cannot recover the actual approval answer or the rejection path cannot revise and commit documents. Step 2 nevertheless relies on both, allowing an unrecordable approval or an unusable request-changes path. Fix: Require P1 to demonstrate word-for-word recovery of the actual question, options and answer plus a complete reject, revise, gate, commit and reapprove cycle; otherwise retain today's stop.
3. BLOCKING — <plan>:149 — The lock is released before plan mode, but the fresh context applies the spec-change proposal and commits approval before entering the loop that reacquires it. The rejection and approval-without-clear branches also perform writes without any specified reacquisition, violating RULE-33. Fix: Run setup, lock acquisition and resume checks before any post-dialog mutation, then continue the loop after its lock-acquisition step so the lock is taken exactly once.
4. BLOCKING — <plan>:186 — A brief-set review has subject `phase-<N>/briefs`, but its gates are separate `phase-<N>/brief/<slug>` records (`reference/stages/briefs.md:45,58`). Checking the subject's gate record therefore still misses the reported run-3 case: zero Codex minors with open notes on individual briefs. Fix: For a brief-set review, aggregate open minor notes from every constituent brief's gate record when deciding whether to run the minor fix.
5. BLOCKING — <plan>:217 — Allowing builders to append outside-task limitations directly conflicts with their allowed-file restriction and the unchanged `cmd_diff` check. A normal brief that does not list `docs/KNOWN-ISSUES.md` fails its build gate after making the newly permitted addition. Fix: Have builders report outside-task known-issue entries for the session to commit in the main checkout, retaining the existing worktree and allowed-file restrictions.
6. BLOCKING — <plan>:197 — Brief writers draft in parallel before individual gates run, so sibling drafts remain uncommitted when one brief needs a send-back. Checking the entire checkout against that single writer's task files falsely treats those sibling drafts as stray edits and stops the run. Fix: Capture a pre-writer change baseline and validate the writer's changes against its allowed paths, including changes to files that were already dirty.
7. BLOCKING — <plan>:161 — Neither existing Project setup commit includes `.claude/settings.json` (`reference/session.md:42–55`). When this new setting changes the file and intake proceeds with design, the designer stray check rejects it because only the intake record and design files may be dirty. Fix: Commit the project settings change during Project setup before any designer or other clean-tree check runs.
8. BLOCKING — <plan>:154 — The continuation always runs `/amc:pbbm`, including when the approved plan came from `/amc:plan`. That changes the documented single-stage command into one that starts briefs, builds and potentially merges. Fix: Carry the originating command and stage scope through the handoff, continuing subsequent stages automatically only for `/amc:pbbm`.
9. MINOR — <plan>:128 — The extraction leaves Claude-specific project setup in shared procedures: creation of `CLAUDE.md`, the new `.claude/settings.json` mutation, and the Sonnet/Opus builder selection in `reference/stages/briefs.md:21`. The proposed forbidden-token tests permit these, so the promised host boundary remains incomplete. Fix: Route host-specific project setup and builder model selection through named host actions, preserving their current Claude implementations.
10. MINOR — <plan>:132 — The move removes the Design section from `skills/intake/SKILL.md`, but `reference/stage-common.md:48` explicitly points there. Moving that instruction verbatim preserves a dead reference, which the proposed checks of only `<host>` references would miss. Fix: Retarget the Design reference to its new procedure location and include references to relocated sections in the host-layer checks.

For each, give one `resolved` entry (its number, RESOLVED or NOT RESOLVED, one sentence of evidence citing file and line). Then review the whole plan again as in lap 1, but only for what matters:
1. Behaviour the host-layer step would change or break: a moved step lost or altered, a reference that would not resolve, an entry point that loses `${CLAUDE_PLUGIN_ROOT}` or `$ARGUMENTS` substitution, a test that would pass while a stage breaks.
2. The plan-mode stop: steps that could lose or misrecord the approval and its word-for-word answer, leave the run lock held or taken twice, skip the spec-change proposal, or leave the run unable to continue.
3. Contradictions with the charter (including the Draft 7 text), the glossaries, AGENTS.md's verified facts, or the scripts and tests it changes; gaps that leave the implementer unable to act.
4. Attribution changes that would misattribute, double-count, or change totals.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases. A finding still open from lap 1 is listed in `resolved` as NOT RESOLVED, not again in `findings`.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 new findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:138-143 retains intake and spec argument substitution in SKILL.md, including the spec revision-entry override.
2. **RESOLVED** — <plan>:99-103 requires exact approval recovery and a full request-changes cycle, defined at lines 175-176 to include the fresh writer, gate and commit before reapproval.
3. **RESOLVED** — <plan>:168-176 puts lock acquisition before proposal application and approval, with explicit reacquisition for the same-context branches.
4. **RESOLVED** — <plan>:207-209 explicitly aggregates open minor notes from every constituent brief's gate record.
5. **RESOLVED** — <plan>:244-247 routes builders' outside-task known issues through their reports for the session to append and commit.
6. **RESOLVED** — <plan>:219-228 introduces content snapshots before writers or parallel batches and checks subsequent changes, including changes to already-dirty files.
7. **RESOLVED** — <plan>:179-181 explicitly commits the project settings change during Project setup before designer or clean-tree checks.
8. **RESOLVED** — <plan>:164-172 preserves the originating command and continues to briefs only for /amc:pbbm.
9. **RESOLVED** — <plan>:125-128 adds Project files and Models host actions covering Claude project setup and builder model selection.
10. **RESOLVED** — <plan>:144-151 retargets the Design reference and extends reference checks beyond host-action references.

### Findings

1. **BLOCKING** — `<plan>:182` — The existing-project migration writes and commits settings during Setup, which precedes Codex preflight, lock acquisition and Resume (reference/session.md:118-125). It can therefore mutate a checkout held by another run or commit pre-existing settings edits before the required resume decision. Fix: Run the migration after preflight, lock acquisition and resolution of resume edits, committing it before the first stage's clean-tree check.
2. **BLOCKING** — `<plan>:240` — Creating KNOWN-ISSUES.md in any stage has no corresponding initialization commit outside the spec stage. An existing project entering build is consequently left dirty for either its entry check or its builder-return stray check, both of which stop the run (reference/stages/build.md:7-9,52-53). Fix: Specify an initialization commit under the run lock before stage clean-tree checks and before spawning builders.
3. **MINOR** — `<plan>:164` — Including the complete plan text in the plan-mode handoff loads that document into the fresh orchestrator context, contrary to RULE-1's prohibition on the session reading whole documents (CHARTER.md:15-18). Draft 7 changes RULE-27 but provides no exception to RULE-1. Fix: Keep the handoff to the approval question, options, required decision details and continuation instructions, referencing the committed plan by path.

**Verdict:** not ready
