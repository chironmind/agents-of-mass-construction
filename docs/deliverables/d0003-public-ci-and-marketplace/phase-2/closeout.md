---
type: closeout
summary: Phase 2 (same-vendor-reviewer) delivered the Claude reviewer as Codex's fallback and as a setting (5 Claude briefs built and merged in 3 waves; Codex's half approved, not built here); one known issue left open.
phase: 2
---

# Phase 2 closeout

Each of the five Claude briefs passed its build gate and Codex lap 1 ready with no findings. The Codex brief's brief-set lap 1 was "ready with edits": finding L1-1 (see codex-brief below) was fixed in db0f8ca and resolved by lap 2. No brief had a lap finding left unfixed or an extra lap. Brief-stage findings (below, under codex-brief and the gate notes) were fixed before the build.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-wording.md

- **Built:** `claude/GLOSSARY.md` "Codex" row reworded and a new "Claude reviewer" row; `AGENTS.md` opening paragraph names the Claude reviewer; `claude/templates/progress.html` labels "Reviews" and "No review laps yet."; test class `ReviewerWording` in `claude/tests/test_host_layer.py`.
- **Why:** the spec's same-vendor reviewer must be worded where agents and users read about reviewers (plan row 1). No new glossary term.
- **Findings that changed something:** none (gate round 1 pass, no notes; Codex lap 1 ready, no findings).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md

- **Built:** `validate_settings` in `common/scripts/amc_check.py` accepts `claude_reviewer` (`fallback` or `always`, optional) and a `reviewer` role; `claude/defaults.json` sets `fallback` and `roles.reviewer` to opus/xhigh; tests in `common/tests/test_amc_check.py` and new `claude/tests/test_settings.py`.
- **Why:** the setting that makes the Claude reviewer take every lap. A new key name was needed because `review_fallback` is pinned as an unknown `amc.json` key (plan → `### Design`).
- **Findings that changed something:** brief stage only: gate note G1-1 (the exact error text was unasserted) fixed in the brief, resolved in gate round 2. Build: none (gate pass; Codex lap 1 ready, no findings).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/claude-lap-metadata.md

- **Built:** host command `claude-meta --agent <id> --out <file>` in `claude/scripts/amc_host.py` (reads a Claude reviewer lap's model and effort from its subagent transcript; fails rather than guesses); `reviewer` added to `BUDGET_ROLES`; tests `ClaudeMeta` and a `BudgetCommand` test in `claude/tests/test_usage.py`, on a fixture shaped like a real transcript.
- **Why:** a Claude lap's record needs model and effort for `review --meta`, and the usage gate needs a reviewer role (plan row 3; risk mitigation for the transcript layout).
- **Findings that changed something:** brief stage: gate notes G1-1 to G1-4 (a test that passed without the task, unasserted items, ambiguous error text, a wrong line reference) fixed, resolved in round 2. Build: gate round 1 was incomplete (the checker read two files in part, no notes); round 2 full, pass. Codex lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md

- **Built:** `claude/agents/amc-reviewer.md` (tools `Read, Glob, Grep, Bash, Write`, no `Edit`; its only write is the reply file); named in `claude/reference/host-claude.md` "Subagent" and `claude/AGENTS.md` "Layout"; test class `ReviewerAgent`, with the glob tests extended to the new file.
- **Why:** the Claude reviewer needs a fresh, read-only subagent. Read-only holds by the tools line and text only, since plugin subagents ignore `permissionMode` (risk report → `## 2`, medium; the session-side stray-write check was dropped by the risk gate: no incident).
- **Findings that changed something:** brief stage: gate notes G1-1 to G1-6 (untestable or always-true assertions, an unpinned removed-route test, an unflagged choice) fixed, resolved in round 2. Build: gate pass; Codex lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md

- **Built:** `claude/reference/host-claude.md` "Review lap", "Usage" and "Settings": the Claude reviewer takes a lap when Codex fails its preflight, or the usage gate stops a Codex lap, or `claude_reviewer` is `always`; chat line, summary prefix, `claude-meta` metadata, `budget --role reviewer --count 1`, and a stop when neither can review. `common/reference/session.md` "Reviewer preflight" stops the run only when the host names no other reviewer; `common/reference/stage-common.md` "Usage gate" asks the host first; `claude/AGENTS.md` Layout and 2026-12-07 tool facts; 11 new `ReviewLapFallback` tests (the 11 is from the wave-3 approval question; mutation check as the builder reports it in 60ae9bb: each asserted phrase removed once, each failing; the gate could not verify it).
- **Why:** the spec's behaviour for Codex unable to run, usage stop, or the setting. The common edit was needed because the old preflight stopped before any fallback (plan gate G1-1, blocking, fixed before approval).
- **Findings that changed something:** brief stage: gate notes G1-1 to G1-4 (unasserted items, unnamed order-test strings, an unflagged reason text, an unflagged tool-facts scope) fixed, resolved in round 2. Build: gate pass; Codex lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md

- **Built:** nothing in this phase. It is Codex's half, approved with the brief set (status `approved`, outside the plan's table, model `gpt-6.1-sol`, effort high), and Codex builds it itself after the phase merges. It adds a Codex-reviewer-every-lap choice in `amc-codex.json` and Codex's settings questions (never `amc.json`'s `review_fallback`), Claude unable to run as a Codex fallback trigger, and no reading of `claude_reviewer` or `roles.reviewer`. `codex/` was not touched. Any `codex/CHARTER.md` wording goes to the maintainer.
- **Why:** the spec's same-vendor reviewer covers both editions; the Codex edition is changed only through its own brief.
- **Findings that changed something:** brief set lap 1, L1-1 (minor): the leftover check forbade the strings the brief's own negative tests assert; fixed (the check allows only the negative-assertion lines in `codex/tests/test_host_layer.py`), resolved by lap 2. Gate notes G1-1 to G1-5 (line-number citations into a document, the same leftover conflict, the test left receipt, `policy_config`, records-check and preflight behaviour unasserted; a `role` the receipt does not hold; the `test` omitted `RoutedReview` and `test_review_sessions`; two unsettled `always` cases now named as Codex's choice) fixed, resolved in round 2.
- **Findings the user chose to leave unfixed:** none.

## Before this phase

Not phase 1; none.

## Changes to the approved documents

- Plan and risk report: no change after approval (7d0e8b2). Before it: the risk mitigations were applied (1e13cd4) and the plan's leftover checks scoped per brief (4bed956, plan lap 1 L1-1, blocking, resolved by lap 2).
- `claude/CHARTER.md` and the `ADDENDUM` constant in `claude/tests/test_host_layer.py` (20a1e6c, a change approved by the user). Question: "The plan proposes new wording for two entries of the Claude addendum to the charter (shown in chat): the review rule now names the Claude reviewer as Codex's fallback and as a setting, and the model rule puts the Claude reviewer on Opus. Only you change the charter. When should it be applied?" Answer: "Apply it now (Recommended)". Applied word for word from the plan's `### Wording for the maintainer` (RULE-2 entry; RULE-3, RULE-12 entry); Claude suite 61 tests OK; Codex did not review that commit. Decision record: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T090208Z-plan-phase-2-charter-wording.md
- Maintainer note (6f9e916): the gate reads the release charter in AMC's own repo.
- User approvals: the plan (7d0e8b2, "Implement the following plan:", with the risk mitigations and the two decisions above shown; decision record docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T093141Z-plan-phase-2-approval.md); wave 1 (035a003), wave 2 (5c3a5b8) and wave 3 (d327d00), each answered "Continue (Recommended)". Wave 3's question: "Continue to the merge stage, or stop?" The user was told Codex's weekly window was at 97% and resets on 10 December. The brief set has no user approval: `briefs` is not among the project's `stops` in amc.json, so no user answer exists for it; it was approved by f1c704a once review lap 2 passed.

## Known issues

One line added in 82fd39b, reworded in a008d90 (from candidate C6; docs/KNOWN-ISSUES.md): a lap taken by the Claude reviewer can't be told apart on the progress page. The reviews panel shows lap count and verdict only; the lap file's `reviewer` field and the run's chat line say who reviewed, which is all the spec asks. Showing it needs the shared status code (`common/scripts/amc_check.py` `_reviews`), `claude/templates/progress.html` and one more Codex lap of the plan. Revisit when the owner wants fallback laps visible on the progress page. User answer (82fd39b): "Leave it open (Recommended)" to "Fix it in this phase, or leave it open?". Decision record: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T072132Z-plan-phase-2-candidate-c6-claude-lap-on-progress-page.md

Candidates decided in the phase: C6 only (above). No undecided candidate. docs/PROPOSALS.md gained no line from this phase.

## Extra review laps

None. Laps used: plan 2 of 5, brief set 2 of 5, each build brief 1 of 5. No `## User decision` section in any lap file or gate record: every brief-stage finding was fixed and no checker note was accepted.
