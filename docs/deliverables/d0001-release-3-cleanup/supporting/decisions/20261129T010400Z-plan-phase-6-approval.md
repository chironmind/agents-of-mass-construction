---
type: log
summary: plan-phase-6-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** approve phase 6's plan (scripts: one reader per record, the token report out of status, the progress page down to the usage meters, a smaller compact status), or request changes?

Approving here approves the plan as it is committed. To change anything, pick "No, keep planning" and type what to change in your own words.

The plan, for a full reading: `docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md` (294 of 300 lines; also shown on the progress page, https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia).

**Readiness.** Codex's review: 1 of 5 laps used; verdict ready, no findings. Raw verdict: ready. Effective readiness: ready (`readiness`: gate complete, nothing open). Every fix in this plan was made before that lap and rechecked by the checker: nine minor checker notes over three rounds, the unused-constant finding and the risk report's two fixes. So Codex read the plan with them in it; none was only checker-passed after the review. Nothing is deferred, accepted or not re-reviewed (your standing decision for this deliverable: every finding is fixed). There is no spec change.

**Risk mitigations applied** (the risk report: no high, one medium, five low; none could not be applied):
- Medium: Codex's change is the last step, so a failure in it shows only after the Claude briefs have merged. Evidence: Codex's tests pin names two of the briefs change, and the Codex suite (304 tests, passing today) takes about 150 s. Change: the handoff has Codex list by name each Codex test it changed or that fails, and a failure that needs a change outside `codex/` comes to you as a blocker.
- Low, applied because of your standing decision: the Claude host's lap reader keeps its own file-name pattern while the common readers move onto one shared pattern. Evidence: `claude/scripts/amc_host.py` and `common/scripts/amc_check.py` each hold the old pattern today (I ran the search). Change: the second-wave brief moves the host's reader onto the shared pattern, with a test, and a leftover search proves the old pattern gone.
You may drop either by requesting changes.

**Added beyond the spec's words** (approving accepts them; request changes to drop one):
- The unused `WINDOWS` constant in `claude/scripts/amc_host.py` is deleted. The plan's writer found it; I confirmed with a search that nothing reads it.
- The Claude host's lap reader moves onto the shared lap-file pattern (the low risk finding above).
- The compact status skips the usage step. It is item 3 of the smaller-status design you approved by hand on 2026-11-19 (`docs/supporting/status-and-bookkeeping/plan.md`), and the spec leaves only the Git-read cache out of that design.

**One item to confirm: no Git-read cache.**
- Now: none is built. Measured here, and re-run by me: `status` takes 6.0 s with the token report and 0.57 s without it. The plan expects about 0.4 s after the readers brief; that figure is a prediction, not a measurement.
- Instead: the cache from the smaller-status design, as one more brief in its own wave.
- Recommended: no cache. The spec builds it only if the re-measure shows the need, and 0.57 s shows none.

**Not re-run by me.** The compact status shrinking from 3,147 to 1,468 bytes (53% smaller) is the plan writer's measurement on a replay of phase 5's build with a wave in flight; the checker judged the method sound.

**Approval brief** (a fresh read-only writer's report, word for word):

## 1. What this phase delivers
- Goals served: "status stops computing the token report on every call"; every script part meets the keep-test (here: duplicated readers merged) [spec → `## Goals`].
- Delivers: one reader per record in the common checks, including the progress page's known-issue "fix when" bug; the Claude host without usage by deliverable; the page cut to the window meters; a smaller compact status and stage marker; one Codex handoff last [plan → Approach, lines 18-37; spec → `## Phases`, `scripts`].
- Spec non-goals that bear on it: no Git-read cache unless the re-measure shows the need; no backlog entry not named in the spec; no new barrier scripts; no compatibility with old record shapes [spec → `## Non-goals`; `## Decisions` → "No compatibility with earlier releases"].
- The plan itself leaves out: the single shared atomic write (the status line imports nothing from AMC and common cannot import from `claude/`) [plan → Wave 1 row 1, lines 181-187]; a compact trim to only the keys a text names (backlog entry keeps every other key) [plan → The compact form, lines 66-68].
- The plan leaves the Codex edition's own matching changes to Codex's plan, after the handoff [plan → Wave 3, lines 279-282].

## 2. The work approved (5 briefs, 3 waves) [plan → Briefs, lines 287-294]
- Wave 1, run in parallel (no shared file) [plan → Wave 1, lines 164-167]:
  - Merge the duplicated readers in the common checks: one known-issue line reader (fixes "fix when"), one lap-file pattern and lap lister, one run-lock writer, one Git helper, shared constants. Files: `common/scripts/amc_check.py`, `common/tests/test_amc_check.py`, `common/tests/test_deliverables.py`.
  - Take usage by deliverable and the token report out of the Claude host's status: status reads only the usage windows; the unused `WINDOWS` constant goes. Files: `claude/scripts/amc_host.py`, `claude/tests/test_usage.py`.
  - Show only the window meters on the progress page. Files: `claude/templates/progress.html`, `claude/reference/host-claude.md`, `claude/tests/test_host_layer.py`.
- Wave 2, alone: trim the compact status and the stage marker, compact status skips the usage hook, and the Claude host's lap reader uses the shared lap pattern. Files: the common checks and their two test files, `claude/scripts/amc_host.py`, `claude/tests/test_usage.py` [plan → Wave 2, lines 234-261].
- Wave 3, alone: write Codex handoff 1 and run the phase's leftover searches. File: `docs/deliverables/d0001-release-3-cleanup/phase-6/codex-handoff-1.md` [plan → Wave 3, lines 263-285].

## 3. Progress page [plan → User interface, lines 148-161]
- "Token use" becomes "Usage windows": only the three meters (Claude 5-hour, Claude weekly, Codex weekly); the tables "Claude, by stage and role" and "Codex, by review lap" go.
- Known issues: "fix when" now ends at the fifth part; the decision path is no longer shown. Everything else unchanged, 30 s refresh kept.

## 4. Decisions in the plan
- No Git-read cache: the re-measure (this repo; three runs each) found the status takes 5.97-6.04 s with the Claude host and 0.57-0.58 s without, so the token report is about 5.4 s of 6.0 s; the shared lap lister cuts Git calls 487 to 311 (0.52 to 0.33 s). The spec sets no threshold, so "no need" is the plan's judgement [plan → Approach, lines 38-55].
- Compact keys: `deliverable` is `{id, title}`, `deliverables` rows `{id, title, complete}`, every other key kept; this is the hand-approved design of the smaller status (backlog entry B10's plan) and the intake answer. Measured 3,147 to 1,468 bytes (53%; intake said about 40%) [plan → lines 56-70].
- Usage by deliverable goes: intake answer "The split by deliverable goes"; token report on demand: spec decision [plan → lines 28-33].
- A five-part known-issues line is not parsed: spec "No compatibility with earlier releases"; all 64 current lines have six parts [plan → lines 71-75].
- Codex handoff is last, with no Claude brief after it [plan → lines 102-107].

## 5. For the owner at this stop [plan → lines 71-79]
- Nothing is asked except one item to confirm.
- To confirm, no Git-read cache:
  - Now: no cache is built; the shared lap lister gives about 0.4 s status without the token report.
  - Instead: the cache from the smaller-status plan as one more brief after the readers brief.
  - Changes: one more brief and wave, and fewer Git calls than the 311 the readers brief leaves.
- Told (added beyond the spec's words):
  - The unused `WINDOWS` constant is deleted: your standing "fix every finding now" answer.
  - The Claude host's lap reader moves onto the shared lap pattern: a risk-report finding fixed now under the same answer. It makes `lap-0.md` and `lap-01.md` stop counting there.
  - Compact status skips the usage hook: part of the smaller-status design you approved.
- Settled, not asked:
  - Compact keys: the approved design and your intake answer.
  - A five-part known-issues line is not parsed: the spec's no-compatibility decision, and the plan found all 64 lines have six parts.

## 6. Checks
- Each brief and the merge [spec → `## Checks`]:
  - `python3 -m unittest discover -s common/tests`
  - `python3 -m unittest discover -s claude/tests`
  - `python3 -m unittest discover -s tools`
  - `claude plugin validate claude`
  - `python3 tools/backlog.py check`
- Codex suite (briefs 1 and 4, and Codex's end condition): `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`; `TMPDIR` goes under `~/Projects/amc-probes/<brief>/`, removed after [plan → Checks, lines 138-142].
- Leftover check: each brief's searches S1-S5 for removed names return only the lines the plan keeps; the handoff brief runs all five over the whole phase [plan → Leftover check, lines 120-137].

## 7. Risks and mitigations [risks → front matter]
- 0 high, 1 medium, 5 low.
- Medium, Codex's change is the last step, found only after the Claude briefs merge [risks → `## 7. Shared resources`]: the Codex suite takes about 150 s and a failure can force a blocker. Change: Codex lists by name each Codex test it changed or that fails against `common`; a failure needing a change outside `codex/` is a blocker for the owner, with no fix wave after Codex [plan → Wave 3, lines 269-274].
- Low, the Claude host's lap reader differs from the shared pattern [risks → `## Further findings`, `_lap_sessions`]: it counted `lap-0.md` and `lap-01.md`, which the new shared pattern ignores. Change: it uses the shared pattern in wave 2, with a test [plan → Wave 2, lines 245-247, 258-260]. Applied because of your standing answer, though low.
- The unused constant, a candidate issue: only its definition exists, no reader. Change: deleted in the host brief [plan → Wave 1 row 2, lines 209-211].

## 8. Review coverage
- Checker, plan: 4 rounds. Round 1, seven minor notes plus the unused constant; round 2, one (the compact usage hook had no brief); round 3, one (no search for the old lap pattern); round 4, pass. All fixed and rechecked [gate record → each `## Round`].
- Checker, risk report: round 1 six minor notes, round 2 pass [gate record].
- Codex's review: lap 1 of 5, verdict ready, no findings; 4 laps left. It reviewed the final plan revision (the one with every fix, last changed in the round-3 fix), so the latest fixes were reviewed by Codex too [review → `## Reply`, `## Outcome (2026-11-29)`].
- Nothing deferred or accepted.

## 9. What approval permits
- The plan becomes approved; the briefs stage drafts the five briefs; the build runs wave by wave with a stop after each wave; the merge is its own stop.
- Approval does not start the build, merge anything, change Codex's code, or build the Git-read cache (unless you pick the alternative in section 5).

## Does not match
- Nothing found. The plan (294 of 300 lines), the gate counts, the risk levels and the review outcome agree with the records. One note: the risk report's mitigation said to add the host files to brief 4; the plan did, and brief 4 now touches five files, so a split into its own row is possible if the briefs stage finds it too big [risks → `## Further findings`; plan → Briefs].

Observations (no files written): none beyond the above; no candidate issue, no AMC problem found.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
