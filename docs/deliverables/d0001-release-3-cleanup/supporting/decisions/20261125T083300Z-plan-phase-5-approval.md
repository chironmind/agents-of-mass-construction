---
type: log
summary: plan-phase-5-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** approve phase 5's plan (the deliverables code down to a one-commit start) and its one spec change, or request changes?

**Readiness.** Codex's review: 3 of 5 laps used. Lap 1 not ready (3 blocking), lap 2 not ready (2 new blocking; lap 1's 3 resolved), lap 3 ready (both resolved, nothing new). Raw verdict: ready. Effective readiness: ready (`readiness`: gate complete, nothing open). Every blocking fix was reviewed by a later lap, not only by the checker. Nothing is deferred, accepted or not re-reviewed; every checker note, minor ones included, was fixed (your standing decision for this deliverable). The spec-change gate has no open note.

**Risk mitigations applied** (the risk report's two medium answers; none could not be applied):
- Claude and Codex share one working tree across the Codex handoff — evidence: one checkout on the phase branch, no other worktree — change: the handoff's end now requires that Codex changed nothing in `common`, `claude` or `tools` (`git diff --stat` empty).
- Codex's change lands before rows 6 and 7, so its suite meets their effect only afterwards — evidence: 43 lines in 12 Codex files read what those rows remove, and 14 of Codex's 22 `recover` call sites were unlisted — change: the handoff names every call site by command, Codex lists each kept call that reads a `layout` key or a missing index, and row 7 names any failing Codex test.
You may drop either mitigation by requesting changes.

**The spec change** (one): `spec.md`, `## Constraints`, the Codex-in-step bullet's third sub-bullet. Current: "`claude/tests/test_takeover.py` runs Codex's transition script; a Codex test reads `REVIEW_ROOT`." Proposed: the test "runs Codex's transition script, a call from Claude into Codex's area: the Claude brief that deletes that test comes before the Codex handoff that lets Codex remove the script." Approving applies it before the plan is approved.

**Approving also accepts the plan's four choices beyond the spec's words** (section 3 of the brief below): Codex drops its hooks in one handoff; the start's overwrite guard and unmerged-brief check go, with no incident named; read-only commands work on a project with no deliverable yet; the takeover test is deleted in row 1. To change any, request changes with your words.

**Approval brief** (a fresh read-only writer's report, word for word):

Approval brief, phase 5 plan (deliverables), revision e962d107. Plan is 300 of 300 lines.

1. What phase 5 delivers
- A deliverable start becomes one git commit. Gone: the start journal, recovery, abandon, legacy hand-over and the AGENTS.md block (plan:16-23).
- Also gone from common, Claude and their texts: the host takeover, the index guards, the index hash and the legacy layout (plan:24-34).
- Codex stops its direct Lifecycle start and its other shared calls through one Codex handoff (plan:67-87).
- Not in scope: `deliverable-start`, the run lock, the intake checks, `_Core` (kept for `set_host`) and the status deliverable rows stay (plan:35-43). No brief edits the review policy, the proposals or known-issues lists, or the deliverables index (plan:65-66). Codex's own code is Codex's work.

2. The work (8 briefs, 6 waves)
- Wave 1 (rows 1 and 2 run in parallel; no shared file):
  - Row 1: make the start one commit. Journal, recover, takeover test and legacy code go; six new tests (plan:129-150).
  - Row 2: move the test fixtures to the folder-per-deliverable layout in two test files (plan:151-169).
- Wave 2, alone: row 3 writes Codex handoff 1 (plan:174-193). Codex then works on its own, only in `codex/`.
- Wave 3 (rows 4 and 5 in parallel; no shared file), after Codex's commit:
  - Row 4: remove the host takeover and the Lifecycle class (plan:203-214).
  - Row 5: remove the dead texts from the common guides and AGENTS.md (plan:215-233).
- Wave 4, row 6: remove the index guards (plan:238-244).
- Wave 5, row 7: remove the index hash and legacy layout; adds the "No deliverable yet" behaviour (plan:250-268).
- Wave 6, row 8: clean the Claude texts and run the whole-phase sweep (plan:273-288).
- Codex's change comes after waves 1 and 2 merge and before wave 3. It needs no brief changes elsewhere, a clean tree and no worktrees (plan:81-87).

3. Decisions (plan:51-64; each is now / instead / what it changes)
- Codex handoff timing: now, rows 1-3 keep the start's call to a host's `deliverable_boundary`, so Codex drops its hooks in one handoff. Instead: a handoff before wave 1. It saves one Codex round for four interim lines.
- Two safety checks go: the overwrite guard (a start replaces an intake or handoff already committed at its folder) and Claude's hook (a start proceeds despite unmerged brief markers or brief worktrees). No incident is named. The prior-deliverable check stays. Instead: keep either (about 2 and 36 lines). It decides whether the start refuses in those cases.
- No deliverable yet: now, `resolve` returns none, `context` prints `null`, `status` shows stage `intake`, and approve, mark and review-admit refuse. Instead: `resolve` raises, so read-only commands exit 1 before a first start. It decides whether read-only commands work then.
- Row 1 deletes `claude/tests/test_takeover.py` (it runs Codex's `transition`). Instead: keep it until row 4 and use a second Codex handoff. Now there is one handoff, and after wave 1 no test switches editions.
- Other: the Codex handoff is a blocker only if Codex's suite fails after rows 6 or 7; the owner then picks a fix brief or a second handoff (plan:86-87).

4. The spec change (supporting/phase-5-spec-change.md, Change 1)
- Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`, `## Constraints`, the Codex-in-step bullet, third sub-bullet.
- Current: "`claude/tests/test_takeover.py` runs Codex's transition script; a Codex test reads `REVIEW_ROOT`."
- Proposed: the test "runs Codex's transition script, a call from Claude into Codex's area: the Claude brief that deletes that test comes before the Codex handoff that lets Codex remove the script."
- Why: no Codex handoff can stop a Claude-test call into Codex, so the order must be Claude first. The `REVIEW_ROOT` clause is dropped: phase 1 removed it and `git grep` finds 0 lines.

5. Checks
- Every brief runs the spec's checks with `TMPDIR` in `~/Projects/amc-probes/<brief>/`, removed last, exit status kept (plan:117-120).
- Rows 1 and 4-8 also run the Codex suite with `PYTHONDONTWRITEBYTECODE=1`.
- Leftover searches: each brief searches its own files. Row 8 runs S1-S5 over the Claude and common areas and C1-C4 over `codex/` as commands (plan:93-116).
- Row 2's replay: 0 failures in its two test files.

6. Risk mitigations (2 medium; none could not be applied)
- Shared working tree across the Codex handoff: Claude and Codex share one tree on this branch. The plan now has Codex change nothing in `common`, `claude` or `tools` (`git diff --stat` empty, plan:177-179) and checks start and end conditions by command (plan:81-87).
- Codex's change precedes rows 6 and 7: 43 names in 12 Codex files, plus 14 unlisted `recover` call sites. The plan now gives Codex the full list of calls and pins and tells it to keep run and saved-answer recovery (plan:183-190). A failure after rows 6 or 7 is a blocker for the owner (plan:86-87).
- The 4 low answers were not applied. They are mitigation-only, for example line numbers read at base 2d72a935.

7. Review coverage
- Laps used: 3 of 5.
  - Lap 1, not ready, 3 blocking:
    - Wholesale removal of Codex's `recover` would break run and saved-answer resume. Fixed: only the host-transition part goes.
    - Wave 3 worktree check contradicted its parallel rows. Fixed: each brief allows both wave-3 worktrees.
    - Row 2 missed `ApproveCommand` fixture paths. Fixed: they are listed.
  - Lap 2, not ready, 2 blocking, both fixture gaps:
    - Status open-intake and compact tests lacked an index. Fixed.
    - `DeliverableAttribution` lacked an intake. Fixed.
  - Lap 3, ready, no findings. It reviewed every earlier blocking fix.
- Gates: plan 5 rounds, all pass. Spec change 2 rounds, pass. Risks 3 rounds, pass.
- Nothing deferred, accepted or not re-reviewed. The owner's standing decision, that every finding is fixed now, was applied.
- Readiness now: ready, `gate_complete` true, no open findings.

8. Limitations
- Counts and line numbers are read at 2d72a935. Briefs recheck them; any difference goes in `unsettled:` (plan:13-14).
- Reaches Codex only through the handoff's words: rows 4, 6 and 7 as the handoff words them (plan:86). Codex tests against common as wave 2 leaves it. Codex calls that read a `layout` key or a missing index, and any Codex test failing after row 7, go in `unsettled:` by name.
- Wave 3 starts only if Codex meets the handoff's end. If a start condition fails, a brief edits nothing and says so.
- C27 (the `state: recorded` line in `stages/intake.md`): not a known issue. It was fixed in this plan as row 5, with the intake text changed to decision-record wording (plan:221-223). Codex's own `state: recorded` at `amc_run.py:676` stays.

9. What approval permits
- The Change 1 text is applied to `spec.md`, the plan is approved, and the briefs stage may start.
- It does not approve building: no code or Codex change happens yet. It does not accept any issue. It does not authorize decision 2's removed guards beyond the plan's words.

Observations (not written to any file)
- The plan sits exactly at the 300-line cap, so any later revision needs a split or trims.
- The plan's `status` frontmatter is still `draft` and will need setting on approval.
- The wave 1 line that says Codex "drops hooks in handoff 1 while its pin stands" depends on `codex/tests/test_deliverables.py:137` staying put.

No candidate issue.

**Full reading:** `docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md` and `docs/deliverables/d0001-release-3-cleanup/supporting/phase-5-spec-change.md`, also shown on the progress page (https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia).

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
