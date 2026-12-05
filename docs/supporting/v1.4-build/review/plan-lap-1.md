---
type: review
summary: Codex lap 1 on the v1.4 plan: not ready, 8 blocking and 2 minor findings, all checked and fixed.
lap: 1
verdict: not ready
codex_session: 01a1a3b5-0185-7090-9d1c-3804048fbb8f
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, everything under reference/, skills/ and agents/, templates/review-document.md, templates/review-briefs.md, templates/review-change.md, templates/project-agents.md, templates/proposals.md, scripts/amc_check.py, demo/audit.py, tests/, and, read-only, ~/Projects/project-t/docs/supporting/amc-notes.md. Do not look anywhere else, and change nothing.

What this plan must do: release v1.4 of the plugin from demo run 3 with no demo run before the Codex plugin work. (a) Move every Claude-Code-only step of the shared procedures into one host file, with behaviour unchanged, so a later Codex host only adds files. (b) Let the plan stop be one approval that also clears context and continues (Claude Code plan mode's clear-context option) if a probe passes, else keep today's two runs with a clearer message. (c) Fix the run-3 maintainer notes: plans leave lookups to the user or session work; no gate named for a RULE-16 change in a later stage; open gate minor notes with no fix step; spec lap inputs and lap-3 file names; writers editing through Bash (keep Bash, add a stray check); builders' bare "placeholder" reports. (d) Add a per-project known-issues list for accepted limitations only (Charter Draft 7, RULE-36), review rules unchanged. (e) Fix stage attribution of session tokens when the session calls amc_check.py through a shell variable, without changing old transcripts' results or totals. (f) Keep the risk questions unchanged and record their data for a later decision. The interview record at the end of the plan is the maintainer's words; do not review it.

Review as an adversary, but only for what matters:
1. Behaviour the host-layer step would change or break: a moved step lost or altered, a reference that would not resolve, an entry point that loses `${CLAUDE_PLUGIN_ROOT}` or `$ARGUMENTS` substitution (both are substituted only in SKILL.md and agent text), a test that would pass while a stage breaks.
2. The plan-mode stop: steps that could lose or misrecord the approval and its word-for-word answer, leave the run lock held or taken twice, skip the spec-change proposal, or leave the run unable to continue.
3. Contradictions with the charter (including the Draft 7 text), the glossaries, AGENTS.md's verified facts, or the scripts and tests it changes; gaps that leave the implementer unable to act.
4. Attribution changes that would misattribute, double-count, or change totals.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `<plan>:133` — The thin entry-point contract omits `$ARGUMENTS`: moving intake's argument line into a reference file leaves it unsubstituted, and thinning the spec skill loses its revision-request override of the loop's stage check. Both behaviors currently depend on text in SKILL.md. Fix: Keep `$ARGUMENTS` substitution in the intake and spec skills, pass the evaluated text to their procedures, and preserve the spec revision-entry override.
2. **BLOCKING** — `<plan>:102` — P1 passes on (a)–(c) even if the fresh context cannot recover the actual approval answer or the rejection path cannot revise and commit documents. Step 2 nevertheless relies on both, allowing an unrecordable approval or an unusable request-changes path. Fix: Require P1 to demonstrate word-for-word recovery of the actual question, options and answer plus a complete reject, revise, gate, commit and reapprove cycle; otherwise retain today's stop.
3. **BLOCKING** — `<plan>:149` — The lock is released before plan mode, but the fresh context applies the spec-change proposal and commits approval before entering the loop that reacquires it. The rejection and approval-without-clear branches also perform writes without any specified reacquisition, violating RULE-33. Fix: Run setup, lock acquisition and resume checks before any post-dialog mutation, then continue the loop after its lock-acquisition step so the lock is taken exactly once.
4. **BLOCKING** — `<plan>:186` — A brief-set review has subject `phase-<N>/briefs`, but its gates are separate `phase-<N>/brief/<slug>` records (`reference/stages/briefs.md:45,58`). Checking the subject's gate record therefore still misses the reported run-3 case: zero Codex minors with open notes on individual briefs. Fix: For a brief-set review, aggregate open minor notes from every constituent brief's gate record when deciding whether to run the minor fix.
5. **BLOCKING** — `<plan>:217` — Allowing builders to append outside-task limitations directly conflicts with their allowed-file restriction and the unchanged `cmd_diff` check. A normal brief that does not list `docs/KNOWN-ISSUES.md` fails its build gate after making the newly permitted addition. Fix: Have builders report outside-task known-issue entries for the session to commit in the main checkout, retaining the existing worktree and allowed-file restrictions.
6. **BLOCKING** — `<plan>:197` — Brief writers draft in parallel before individual gates run, so sibling drafts remain uncommitted when one brief needs a send-back. Checking the entire checkout against that single writer's task files falsely treats those sibling drafts as stray edits and stops the run. Fix: Capture a pre-writer change baseline and validate the writer's changes against its allowed paths, including changes to files that were already dirty.
7. **BLOCKING** — `<plan>:161` — Neither existing Project setup commit includes `.claude/settings.json` (`reference/session.md:42–55`). When this new setting changes the file and intake proceeds with design, the designer stray check rejects it because only the intake record and design files may be dirty. Fix: Commit the project settings change during Project setup before any designer or other clean-tree check runs.
8. **BLOCKING** — `<plan>:154` — The continuation always runs `/amc:pbbm`, including when the approved plan came from `/amc:plan`. That changes the documented single-stage command into one that starts briefs, builds and potentially merges. Fix: Carry the originating command and stage scope through the handoff, continuing subsequent stages automatically only for `/amc:pbbm`.
9. **MINOR** — `<plan>:128` — The extraction leaves Claude-specific project setup in shared procedures: creation of `CLAUDE.md`, the new `.claude/settings.json` mutation, and the Sonnet/Opus builder selection in `reference/stages/briefs.md:21`. The proposed forbidden-token tests permit these, so the promised host boundary remains incomplete. Fix: Route host-specific project setup and builder model selection through named host actions, preserving their current Claude implementations.
10. **MINOR** — `<plan>:132` — The move removes the Design section from `skills/intake/SKILL.md`, but `reference/stage-common.md:48` explicitly points there. Moving that instruction verbatim preserves a dead reference, which the proposed checks of only `<host>` references would miss. Fix: Retarget the Design reference to its new procedure location and include references to relocated sections in the host-layer checks.

**Verdict:** not ready
