---
type: log
summary: plan-phase-2-approval: the user's answer, word for word.
---

**Asked:** Approve: phase 2's plan (same-vendor-reviewer: the Claude reviewer as Codex's fallback and as a setting), or request changes?

Review coverage: 2 of 5 Codex laps used. Last verdict (lap 2): "ready", no open findings. The fix it covered (each brief's leftover check scoped to its own removals) was reviewed by that lap; no change to the plan came after it. No minor finding was fixed after the last lap, none was left unfixed, and no checker note is open on the plan or the risk report. Your charter wording was applied after lap 2 (`claude/CHARTER.md` and the test that pins it, word for word from the plan's text; Claude tests 61, OK); Codex did not review that commit.

Risk mitigations (risk report: 0 high, 1 medium, 3 low):
- The Claude reviewer is read-only by its tool list only: it gets Write and Bash, and plugin subagents ignore `permissionMode`, while Codex laps run in a read-only sandbox (risk report, section 2) → row reviewer-agent's test pins that the agent's `tools` line has no Edit and that its text names the reply file as its only write; row claude-lap-metadata's tests use a fixture shaped like a real subagent transcript (new lookup 6).
- Not applied: a check by the session of the checkout after each Claude lap (same section). The risk report's own gate dropped it: the plan adds no guard without an incident behind it, and none is known.
- Low answers are not applied, by the procedure.

You can drop any mitigation.

Your decisions during this stage:
- The progress page does not show which reviewer took a lap: left open, one known-issues line (decision `20261207T072132Z-plan-phase-2-candidate-c6-claude-lap-on-progress-page.md`).
- The charter wording: applied now, before the briefs (decision `20261207T090208Z-plan-phase-2-charter-wording.md`, commit 20a1e6c).

Approval brief (the read-only writer's report, word for word):

APPROVAL BRIEF: phase 2 (same-vendor-reviewer) plan, d0003. Plan at commit 4bed956, branch head 20a1e6c. Read-only; nothing written.

1. GOAL / NON-GOALS
- Goal (spec → `## Phases`): the Claude reviewer takes a lap when Codex cannot run or the usage gate stops it, or every lap by a setting. It is a role in the settings file on Opus at xhigh. The phase also has a Codex brief (plan.md:13-15, plan.md:30-37).
- Left out: the progress page does not show which reviewer took a lap (plan.md:258-262). The Codex edition is edited only through its own brief (plan.md:235-254). No new glossary term (plan.md:15). Prompts and the usage report are unchanged (plan.md:76-78). There is no session-side check for stray writes (plan.md:79-81). Codex's own breakage goes to a Codex handoff, not this brief (plan.md:253).

2. WORK APPROVED (plan.md:266-292)
- Wave 1, three briefs in parallel, sharing no file:
  - reviewer-wording: Claude glossary "Codex" row, new "Claude reviewer" row, opening paragraph of `AGENTS.md`, progress page labels ("Reviews", "No review laps yet."), tests.
  - reviewer-settings: `validate_settings` gains `claude_reviewer` and `roles.reviewer`; `claude/defaults.json`; new `claude/tests/test_settings.py`.
  - claude-lap-metadata: new `claude-meta` command, `reviewer` added to `BUDGET_ROLES`, tests.
- Wave 2, reviewer-agent: new `claude/agents/amc-reviewer.md`, host-claude "Subagent", `claude/AGENTS.md` Layout, tests.
- Wave 3, review-lap-fallback (largest brief): host-claude "Review lap", "Usage" and "Settings"; `session.md` "Reviewer preflight"; `stage-common.md` "Usage gate"; Layout and "Verified tool facts" in `claude/AGENTS.md`; the `ReviewLap` tests.
- Codex brief (`phase-2/codex-brief.md`, wave 1, `codex/` only, plan.md:235-254): keeps what already exists (Codex fallback on a Claude usage stop or quota refusal, `review_fallback`, `reviewer_fallback`). It must add:
  - a Codex-reviewer-every-lap choice in `amc-codex.json` and in Codex's settings questions, never `amc.json`'s `review_fallback`;
  - Claude unable to run as a trigger (which failures count is Codex's to settle in its plan);
  - no reading of `claude_reviewer` or `roles.reviewer`;
  - any `codex/CHARTER.md` wording goes to the maintainer.
  Its test command must require a new class by name.

3. DECISIONS WHERE THE SPEC WAS OPEN
- Setting: `claude_reviewer` in `amc.json`, `fallback` (default) or `always`. The new name is needed because `review_fallback` is pinned as an unknown key (plan.md:30, plan.md:96-98). `roles.reviewer` defaults to opus/xhigh.
- "Codex cannot run" means one of three things (plan.md:33-36): the preflight fails (`codex --version` or `codex login status`), then every lap of the run goes to Claude; `budget --codex-laps 1` prints `stop:`; or the lap's `codex exec` exits non-zero. An invalid reply or metadata stays a blocker, not a trigger.
- Order of reasons: `setting: always` first (the Codex preflight and budget are then not run). Under `fallback`, the first reason that holds is recorded: preflight, then usage stop, then exec failure.
- Preflight change (plan.md:38-42): `session.md` "Reviewer preflight" stops the run only when the host names no other reviewer for the failure. The Codex host names none, so Codex runs stop as before.
- Recording a Claude lap: one chat line, `Claude reviewer takes lap <k> of <subject>: <reason>`. The lap file already supports `reviewer: claude` and similar fields (`amc_check.py:647-671`), so no common code change. The summary starts `Claude reviewer (<reason>): `. New `claude-meta` reads the subagent transcript for model and effort, and fails rather than guesses.
- Usage gate: `budget --role reviewer --count 1` prints `unknown: claude_five_hour …`, exit 0, and appends its ledger record (plan.md:61-65).
- Read-only by the agent's `tools` line only (`Read, Glob, Grep, Bash, Write`), because plugin subagents ignore `permissionMode` (plan.md:79-81, lookup 2).
- Settings questions: asked through the host's "Settings", with two questions and the default marked (Recommended) (plan.md:67-75).

4. CHECKS
- The six spec checks run on every brief (spec `## Checks`): common, claude and tools suites; `backlog.py check`; `claude plugin validate claude`; `bash tools/leak-check.sh`. `doc_checks` is none. The Codex suite runs on the phase branch before the merge question.
- Every brief's test names its new class and fails when the class is missing; no test ends in `rm` (plan.md:167-168).
- Leftover `git grep -n -i` per brief, scoped to its own removals (plan.md:187-204):
  - reviewer-wording: "fallback reviewer" (`claude/GLOSSARY.md`), "no other reviewer" (`AGENTS.md`), "Codex reviews" and "No Codex review laps" (`progress.html`).
  - review-lap-fallback: "fallback reviewer" and "no settings of its own".
  - Rows 2-4 run none.
  - Allowed exceptions: `codex/CHARTER.md`; the default-reviewer summaries in `README.md`, `plugin.json` and the opening paragraphs; wave-3-owned occurrences until it lands; and the charter's old addendum text, now applied, so the charter and `ADDENDUM` exceptions in the list at plan.md:202-203 are likely stale. I did not check this.

5. RISK MITIGATIONS (risks.md; commit 1e13cd4)
- Medium, read-only by text only (risks.md:24-36): the reviewer has Write and Bash, while the checker has `Read, Bash` and Codex laps are sandboxed. Applied: a row 4 test that the `tools` line has no `Edit` and the text names `$P.json` as its only write (plan.md:148-150). A session-side `git status` check was dropped at the risk gate as a minor note, because it contradicted the plan's "no incident" choice (gates/phase-2/risks.md:12).
- Low, transcript layout is proved only by fixtures: applied, a `claude-meta` fixture copied in shape from a real transcript with made-up ids (plan.md:135-138, new lookup 6).
- Not applied, all marked "low" or "none" by the report:
  - Tests that avoid depending on the installed Claude Code, because CI pins 2.1.333 and the layout was seen on 2.1.337. The brief text does not say this explicitly.
  - Splitting row 5's brief: only if it outgrows one subagent.
  - Re-probing `codex login status` exit behaviour on 0.174.0 before the preflight text names it.
  - A dated `claude-meta` layout fact in "Verified tool facts". Plan.md:161 adds only "a dated entry with lookup 1", so confirm whether it also gives the transcript layout.
  - Rereading shifted line numbers in wave 3: this one is stated at plan.md:17-18.
  The commit body says "None left unapplied", which these items contradict unless they are treated as optional.

6. ACCEPTED LIMITATION
- `docs/KNOWN-ISSUES.md:18`: a Claude lap looks like a Codex lap on the progress page (laps and verdict only). The lap file's `reviewer` field and the chat line say who reviewed. Owner left it open (the 20261207T072132Z decision). Fixing it needs the shared status code, the page, and one more Codex lap of the plan.

7. REVIEW COVERAGE
- Codex plan review: 2 of 5 laps used.
  - Lap 1: not ready, one blocking finding, L1-1 (lap-1.md:45-64). Wave 1's retained "No fallback reviewer" and "no settings of its own" text would trip the global leftover check. Fixed in 4bed956 by scoping each brief's check (gate round 4, pass). Only checker-verified at that point; lap 2 then reviewed it.
  - Lap 2: ready, no findings; L1-1 resolved (lap-2.md:49-72). Reviewed commit 41df79c.
- The last plan fix (4bed956) was reviewed by Codex in lap 2.
- Commit 20a1e6c (applying the addendum to `claude/CHARTER.md` and the `ADDENDUM` test constant) came after lap 2 and was not reviewed by Codex. It was a verbatim application, with the Claude suite at 61 tests OK per the commit.
- Gate on the plan, 4 rounds (gates/phase-2/plan.md):
  - Round 1 (line 6): one blocking note, G1-1, that a failed preflight would stop the run before any fallback. Two minor: G1-2 (role lists), G1-3 (line-number citations).
  - Round 2 (line 36): pass, all three resolved.
  - Round 3 (line 58): pass, risk mitigations.
  - Round 4 (line 89): pass, L1-1 resolved.
- Gate on the risk report, 2 rounds (gates/phase-2/risks.md): round 1 had one minor note, G1-1; round 2 passed.
- No checker notes are open on either gate.

8. OWNER'S OTHER DECISION
- The charter addendum wording: apply now (the 20261207T090208Z decision). It was applied word for word in 20a1e6c, which changed `claude/CHARTER.md` (the RULE-2 entry puts the Claude reviewer on Opus; the RULE-3, RULE-12 entry names the Claude reviewer as Codex's fallback and as a setting) and replaced the `ADDENDUM` constant in `claude/tests/test_host_layer.py` (plan.md:206-233).

9. WHAT APPROVAL PERMITS
- The briefs stage (`common/reference/stages/briefs.md`). It writes the five Claude briefs in waves 1 to 3, plus `phase-2/codex-brief.md`, each with a test that fails before the build and a new class named. Approval does not build anything. The build runs after the briefs are checked and reviewed.
- Candidate for plan or brief writers: the plan's "Lines that stay" bullets about the maintainer's edit (plan.md:202-203) now describe an addendum that has already been applied.

PROPOSALS/KNOWN-ISSUES/NOTES line (not written): `- 2026-12-07 — plan.md:202-203 and plan.md:211-212 still treat the addendum as unapplied after 20a1e6c; briefs would carry stale exceptions — not planned, reconcile at the briefs stage.`

(Session notes on the brief. Item 4 and its last line: checked: after 20a1e6c, `git grep -i 'fallback reviewer'` finds the phrase in neither `claude/CHARTER.md` nor the `ADDENDUM` constant, so the plan's "until the maintainer's edit is applied" exception, worded as a condition, now matches nothing; no brief carries a hit from it, and the plan is unchanged. Item 5's "not applied" list: those are the report's low answers, which the procedure does not apply; "None left unapplied" in 1e13cd4 referred to the high and medium ones. The low "transcript layout" item the brief lists as applied came in through the medium answer's mitigation.)

Documents for a full reading: `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md` (and its risk report, `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/risks.md`).

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
