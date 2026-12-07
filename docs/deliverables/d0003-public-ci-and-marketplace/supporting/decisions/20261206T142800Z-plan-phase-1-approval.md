---
type: log
summary: plan-phase-1-approval: the user's answer, word for word.
---

**Asked:** Approve: phase 1's plan (agent-rules) and its one glossary change, or request changes?

Review coverage: 4 of 5 Codex laps used. Last verdict (lap 4): "ready", no open findings. The fix it covered (L3-1) was reviewed by that lap; no fix came after it. No minor finding was fixed after the last lap, none was left unfixed, and no checker note is open on the plan, the proposal or the risk report.

Spec-change proposal, applied before the approval commit:
- `docs/GLOSSARY.md`, `# amc glossary`, the row **window meters**. Current: "The progress page's three usage meters: Claude's 5-hour and weekly windows, and Codex's weekly window (d0001 intake Q11)." Proposed: "The progress page's usage meters: Codex's weekly window only, from d0003's phase agent-rules (d0003 intake Q9); before it, also Claude's 5-hour and weekly windows (d0001 intake Q11)."

Risk mitigations (risk report: 0 high, 2 medium, 4 low):
- Size: one brief touched 12 files (risk report, section 5) → split into claude-usage-windows-unknown (code and tests) and claude-usage-windows-text (texts).
- Live content: `gh issue create` needs the network and your login (section 2) → row issue-route-at-merge's test asserts the command and its failure path as text only.
- Missing tools: CI runs git 2.56.1, this machine 2.43.0, and no CI runs on the phase branch since merges are local (section 4) → row test-temp-folder-in-project's proving test runs on git 2.43.0 and on the local git 2.56.1 build, and must pass on both.
- Not applied: a probe of the Artifact tool before approval (section 2). No session or agent of this run has the tool, and a probe publishes. You accept it unprobed (below); the first real design stage is the probe.

You can drop any mitigation.

Your decision during this stage: the briefs stage's missing Codex brief step is fixed in phase 1 (row codex-brief-step). One more candidate issue, that the plan sits exactly at its 300-line cap, blocks nothing and is put to you before the merge approval.

Approval brief (the read-only writer's report, word for word):

Approval brief: d0003 phase 1 plan (agent-rules), commit 1c7b343. Plan status is draft; the proposal is applied only on approval.

1. DELIVERS
- Serves the spec goals: agents' writes stay in the project and out of `/tmp`, test runs included (B16); conventions over existing code, no carry-over unless intake names a repo to resemble (B85); AMC problems reach the maintainer at the merge stop (B80); the Codex brief written for the phase (plan.md:219-227).
- Respects the non-goals: no push, no Codex-area edits (Codex builds from the Codex brief), no document checks. Claude's usage windows are not read because AMC no longer writes `statusLine` (plan.md:80-95).
- 11 briefs in 4 waves, plus a Codex brief written at the briefs stage (plan.md:219-227).

2. WORK APPROVED (plan.md:286-300)
- Wave 1: test-temp-folder-in-project. It fixes the "No repository yet" test with `GIT_CEILING_DIRECTORIES`, adds TempCommand asserts, and updates tools/test_backlog.py:3 and AGENTS.md "Commands" (plan.md:115-126).
- Wave 2: claude-usage-windows-unknown. It deletes amc_statusline.py and its test, drops the snapshot reads and the Claude maxima. `budget` prints "unknown" for Claude's windows; `status` reports `codex_weekly` only (plan.md:80-95).
- Wave 2: progress-page-codex-meter. progress.html keeps one Codex meter (plan.md:96-97).
- Wave 2: run-boundary-procedures. A new "Run boundary" section in stage-common.md; build.md and merge.md set the test temp folder (plan.md:98-110).
- Wave 2: plugin-glossary-terms. Updates "usage gate" and "maintainer notes"; adds "run boundary", "test temp folder", "issue route" and "Codex brief" (plan.md:111-114).
- Wave 3: claude-usage-windows-text. Updates host-claude.md "Usage" with a once-per-run notice about the user's old `statusLine` key, session.md, claude/AGENTS.md, claude/GLOSSARY.md, CLAUDE.md, and removes the B38 entry from KNOWN-ISSUES (plan.md:167-182).
- Wave 3: agents-follow-conventions. Builder, writer and scout follow conventions; a poor pattern goes on a `proposal:` line or to PROPOSALS.md; the scout runs no suite (plan.md:127-139).
- Wave 3: intake-resemble-question. Intake always asks about a repo to resemble; the spec template gets a `Resembles:` line (plan.md:140-143).
- Wave 3: codex-brief-step. The briefs stage drafts the Codex brief in AMC's own repo (plan.md:196-201).
- Wave 4: issue-route-at-merge. A new "Issue route" in merge.md: backlog entries in AMC's own repo, `gh issue create` drafts to the public repo from other projects, and a recheck of all checks after any commit (plan.md:144-166).
- Wave 4: designer-files-in-project. The designer authors and publishes from a project temp folder and ends a refused call in `unavailable:` (plan.md:183-195).

3. DECISIONS THE SPEC LEFT OPEN, AND WHAT THE USER ACCEPTS
- "AMC's own repo" is detected by `common/CHARTER.md` starting with `# AMC charter`; a clone or fork counts (plan.md:59-60).
- The outside-project reads list and installed tools are permitted; a git 2.56.1 build is allowed only to the test-temp-folder-in-project brief, writing in the test temp folder (plan.md:61-71).
- The issue route runs only with `merge` in `stops`; otherwise the notes stay in the maintainer notes (plan.md:73-74).
- The scout runs no suites (plan.md:75-76).
- Candidate C2, decided by the user: fix the missing Codex-brief step in phase 1 (row 11).
- Candidate C3 (the issue route's commit on main ran no checks) is fixed in row 8 by rerunning `checks` on main (plan.md:158-159). No decision is recorded for C3 yet ("Decision: none yet" in issue-candidates.md).
- FOR THE USER TO ACCEPT, unprobed (plan.md:244-248): Artifact behaviour for row 10.
  - Whether a `read` into a project folder asks the user, and whether that prompt reaches the user from the designer.
  - Whether quickstart's instructions author in a given folder.
  - Only documented: a publish from a project file raises no extra prompt. Worst case is a design stage with no published page, not a stopped run.
- Also unproved until the first CI run after the owner pushes main: Claude Code 2.1.333 on CI against 2.1.337 here (plan.md:250-252).

4. SPEC-CHANGE PROPOSAL (one change)
- Change 1: `docs/GLOSSARY.md`, table row "window meters".
  - Current: "The progress page's three usage meters: Claude's 5-hour and weekly windows, and Codex's weekly window (d0001 intake Q11)."
  - Proposed: "The progress page's usage meters: Codex's weekly window only, from d0003's phase agent-rules (d0003 intake Q9); before it, also Claude's 5-hour and weekly windows (d0001 intake Q11)."

5. CHECKS
- Spec `checks`: `python3 -m unittest discover -s common/tests`, `-s claude/tests`, `-s tools`, `python3 tools/backlog.py check`, `claude plugin validate claude`, `bash tools/leak-check.sh`.
- Every brief also runs the leftover check over `common claude codex tools docs AGENTS.md CLAUDE.md`, which may return only the listed "Lines that stay" (plan.md:203-217).
- Extra proof:
  - Row 5 runs the common suite with `TMPDIR` set to a `<check> temp` folder on git 2.43.0 and on the local git 2.56.1 build; the builder reports both results (plan.md:122-126).
  - Rows 1, 2, 3, 4, 6, 7, 8, 9, 10 and 11 each have a proving test that fails before the change (`python3 -c` checks or asserts in test_common_layer.py and test_host_layer.py).
  - Row 8's tests assert text only; no test runs `gh` or needs network.

6. MITIGATIONS (risk report: 0 high, 2 medium, 4 low)
- Applied, medium section 4 (git 2.43.0 here against 2.56.1 on CI), commit 5b48c5e.
  - Evidence: the unchanged common suite fails the "No repository yet" test on 2.56.1 with `TMPDIR` in the project.
  - Change: row 5 now proves on both gits, uses only `GIT_CEILING_DIRECTORIES` and `git check-ignore`, and the "Open" section records the CI caveat.
- Applied, section 5 (size), commit 67472ca: the large brief is split into claude-usage-windows-unknown and claude-usage-windows-text.
- Applied, section 2 (live content), gh part, commit 67472ca: row 8's test asserts the `gh issue create` line and the failure path as text only.
- Not applied: a pre-approval Artifact probe (section 2, medium; commit 67472ca). No session or agent here has the Artifact tool and a probe publishes. It is recorded as documented-not-probed in "Open", for the user to accept. The first real design stage is the probe.
- Section 1 notes the issue-route test should use synthetic notes. Sections 3 and 6 need no change.

7. ACCEPTED LIMITATIONS: none added to KNOWN-ISSUES. Row 9 removes the B38 entry because row 1 fixes it.

8. REVIEW COVERAGE
- 4 of 5 laps used. The last verdict, lap 4, is "ready" with no open findings.
- The only fix after lap 3 was L3-1, which lap 4 reviewed and marked RESOLVED. No fix came after lap 4.
- Gates, last round of each: plan round 8 pass; spec-change round 5 pass; risks round 4 pass.
- No minor findings are outstanding and no checker notes are open.
- Two earlier cautions, neither blocking:
  - The plan gate did not open the spec when checking the L3-1 fix.
  - The risks gate did not check the claim "B119 fixed and removed from the backlog".

9. APPROVAL PERMITS
- The Change 1 proposal is applied to `docs/GLOSSARY.md`.
- The plan is approved, including the accepted unprobed Artifact behaviour.
- The briefs stage follows: 11 briefs in 4 waves plus the Codex brief for phase 1.

10. TEXT THE MAINTAINER APPLIES BY HAND, before the merge (plan.md:229-240)
- claude/CHARTER.md RULE-28: "…the three usage windows' meters." becomes "…Codex's weekly window's meter."
- claude/CHARTER.md RULE-30: replace the status-line sentence with "Codex's weekly window is read from Codex's session files. Claude's 5-hour and weekly windows are not read, since AMC writes nothing to the user's Claude Code settings: the usage gate reports them as unknown."
- common/CHARTER.md RULE-28: drop "three" from "the meters of the three usage windows the addendum names".
- common/CHARTER.md RULE-30: "checks the usage windows of both providers against the settings;" becomes "checks the usage windows its edition's addendum names against the settings, reporting any it cannot read as unknown;". Recommended; without it the addendum contradicts the charter.

(Session note on the brief's C3 line: its record now reads "Decision: none: fixed within scope, no question asked", commit 0baf701.)

Documents for a full reading: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` and `docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md`.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
