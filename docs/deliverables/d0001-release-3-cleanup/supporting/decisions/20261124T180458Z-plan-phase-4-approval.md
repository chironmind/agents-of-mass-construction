---
type: log
summary: plan-phase-4-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Approve the plan for phase 4, "reviewer" (`docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md`), or request changes? Approving also accepts the plan's one choice beyond the spec's words: it removes the controller lock early (below).

**Readiness.** Codex's review used 2 of 5 laps; no extra lap was asked for. Lap 1 was "not ready" with two blocking findings. Both were fixed, and lap 2 reviewed the fixes: "ready", both resolved, no new finding. The revision put to you is the one lap 2 read; only lap records were committed after it. So every fix was reviewed by Codex, not only passed by the checker. Effective readiness: ready. Nothing was deferred and nothing was accepted. The known issues list is unchanged. There is no change to the spec.

**Reviewer's verdicts.**
- Lap 1: not ready, two blocking findings.
  - The plan deleted the review command's check that the "previous lap" given to it really is the lap just before, of the same subject. Your intake (step 5) says that check stays in common, always. Fixed: the brief that removes the Codex-only review code keeps the check and runs it for every lap (today it runs only when Codex's scope data is present), with three new tests: another subject's lap, an older lap, a lap whose own number is wrong.
  - The first brief's leftover search over its own files would have hit a test class that only a later brief removes, so a correct build would have failed its own check. Fixed: the first brief's search allows that class's lines; the later briefs allow none.
- Lap 2: ready. Both resolved, no new finding.

**Checker notes.**
- The plan's gate ran four rounds. Round 1: one blocking note and six minor ones. The blocking one: the plan missed two shared checks that Codex's tests depend on (the review-metadata check and the open-findings reader), so Codex's suite would have failed after its change. Fixed: both are in the Codex handoff's table, and a new search checks Codex's change. The minor ones: wrong line ranges and a count, a search pattern that also matched an unrelated file, a new sentence that tripped its own search, a test helper left with no caller, and the controller-lock choice not marked as the plan's own. All fixed. Round 2 passed; round 3 checked the risk mitigations; round 4 checked lap 1's fixes.
- The risk report's gate ran two rounds: five minor notes, fixed (stale tool versions, a summary that did not match the body, deliverable recovery and boundary resolution also losing the lock, the wrong file named for shifted line numbers, the Codex step's network and write needs).
- None is open. Minor notes were fixed, not deferred, by your standing answer at intake.

**The risk check's mitigations** (both medium answers, applied; no high answer; none left unapplied):
- Shared working tree. Claude's briefs and Codex's change use one checkout and one index on the phase branch. Change: the hand-over conditions are commands. Before writing, Codex checks that waves 1 and 2 are merged, no brief worktree or branch exists and the tree is clean. The brief after Codex checks, as its first step, that Codex's commit is in and the tree is clean, and otherwise edits nothing and reports. Every Codex suite run sets `PYTHONDONTWRITEBYTECODE=1`.
- The controller lock goes beyond the spec's words. Evidence: `common/scripts/amc_context.py:233-237` is the only use in common and Claude, and three commands take it. Change: the plan states the choice in full for you (next section).
- One figure in the risk report is now stale: it says the script-removal brief deletes about 140 lines and adds three tests; after lap 1's fix the plan says about 130 and four.

**A choice the plan makes beyond the spec, for you to decide.**
- Now: a lock file (`.git/amc-controller.lock`) stops a Claude deliverable start, recovery or boundary resolution while a Codex controller is mid-run on the same project. Only Codex takes it.
- The plan: the first wave removes that lock, so Codex can stop passing its "I hold the lock" flag in its one handoff, as the spec asks. From then until phase 5 removes that code, start, recovery and boundary resolution keep only the run lock, which still refuses a start during any run. What is lost is protection when both editions run on one project at once, the host takeover phase 5 removes.
- The alternative: keep the lock until after Codex's change. That adds a sixth brief, a second Codex handoff and a fifth wave.
- I recommend approving it: the lost case needs both editions on one project at once, which phase 5 removes anyway, and the alternative costs a second round with Codex. Checked: plan lines 43-66 and `amc_context.py:227-237`. Unchecked: whether you run both editions on one project today.

**Unverified.** Whether a second non-blocking lock on the same file is refused within one process: the plan rests it on the Linux lock manual page, because the writer's probe was refused by the permission check; it matters only if you decline. Whether a sandbox blocks Codex's network or commits: if it does, the run stops and asks you. Brief sizes and suite times are checked at the briefs stage. The plan is at its 300-line cap.

**The approval brief, word for word** (a fresh read-only writer; I checked its account of the controller-lock text against plan lines 43-66):

Approval brief: phase 4 (`reviewer`) plan of d0001, branch `amc/d0001/phase-4`, commit 89afa1c5. `plan.md` is unchanged since f23f4119 (300 of 300 lines). I wrote no file.

**1. Goal and non-goals** (`plan.md:3, 17-34, 67-79`)
- Goal: the Codex-only review code and the `review_fallback` setting leave common's scripts, texts and tests. That covers `amc_review_policy.py`, review provenance and continuation in `amc_check.py`, `Context.branch(brief=)` and `Lifecycle`'s `controller` parameter.
- Kept in common: the four-key `validate_meta`, `REVIEWERS`, `render_lap(meta=None)`, `--reviewed`, `review-admit`, `_Core`, and the previous-lap check, unconditional (`:35-40`).
- Left for phase 5 (`deliverables`): `Lifecycle` itself, Codex's direct `start` call less `controller=True`, `context --boundary`, both boundary hooks, `cmd_review`'s inactive-deliverable guard, `AGENTS.md:217-229`, the index hash, and C24 (`:67-74`).
- Not touched: `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`, `docs/KNOWN-ISSUES.md`.

**2. Work approved: 5 briefs over 4 waves** (`:166-300`)
- Wave 1, row 1, "Remove continuation and fallback from the review texts". It edits `stage-common.md` "Review lap", the 3 review templates, `settings.md`, `AGENTS.md:10-12` and `test_common_layer.py`.
- Wave 1, row 2, "Drop the controller lock from the deliverable start". It edits `amc_context.py` and `test_deliverables.py`. `locked` loses the `controller` parameter, the flock and `fcntl`, and keeps the run lock. It adds one new test.
- Wave 2, row 3, "Write Codex handoff 1". It writes `D/phase-4/codex-handoff-1.md` only.
- Wave 3, row 4, "Remove the Codex-only review code from the check script". It touches `amc_check.py`, `amc_review_policy.py` (git rm), `defaults.json`, `test_amc_check.py` and `test_common_layer.py`. It adds four tests (a-d) and removes `SessionMetadata`.
- Wave 4, row 5, "Remove the controller and brief parameters and sweep the phase". It edits `amc_context.py` and runs the whole-tree leftover searches.
- Codex handoff (`:80-111, 199-230`): Codex works once, after waves 1 and 2 have merged, no brief is building and `git status` is clean. Wave 3 starts only when Codex's commit is on the phase branch, meets the handoff's end and `git status` is clean. The handoff is written after wave 1 and names every behaviour rows 4 and 5 remove. Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

**3. Decisions** (`:43-66, 17-34, 129-135`)
- The question for the owner (`:52-66`): the plan removes the controller flock (`.git/amc-controller.lock`) in row 2. The plan itself calls this its own choice, beyond the spec's words, pulled forward from phase 5's floor.
  - What drops: from row 2's merge in wave 1 until phase 5 removes `Lifecycle`, no `locked` caller takes the flock. The callers are `start`, `recover` and `resolve_boundary`. All three keep the run lock, and row 2's test pins both outcomes.
  - What the flock alone kept apart: a Codex controller between stages and a Claude start in another process. The plan says that needs both editions on one project at once, the host takeover phase 5 removes.
  - If the owner declines, row 2 moves after Codex's change. Wave 1 becomes row 1 alone, and Codex keeps `controller=True` through handoff 1. A second handoff is added: wave 4 is row 2 plus a new row 6 writing handoff 2, in parallel, then Codex works, then wave 5 is row 5. The briefs table gains row 6, unless Codex's own plan stops holding its lock around that start.
- Previous-lap check kept (`:246-249, 272-275`): row 4 moves `cmd_review`'s check (`amc_check.py:810-817`) out of `if 'review_scope' in meta:`, so it runs for every lap. This follows intake step 5, "Keep in common, unconditionally". `review_subject` goes. Test (d) adds three refused cases.

**4. Checks** (`:129-162`)
- Each brief runs the spec's five checks. They are `unittest` on `common/tests`, `claude/tests` and `tools`, then `claude plugin validate claude`, then `python3 tools/backlog.py check`. `TMPDIR` is `~/Projects/amc-probes/<kebab-name>/`, outside the worktree, removed after.
- Rows 2, 4 and 5 also run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`. The same flag applies to handoff 1's end and to the session's run before the merge question.
- Leftover searches S1-S5 (S1 and S2 are `git grep` over A = `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`):
  - S1 (removed names): 80 lines in 7 files now. After row 4 only `amc_context.py:256` and `docs/GLOSSARY.md:14`; after row 5 only `docs/GLOSSARY.md:14`.
  - S2 (fallback, continuation and similar terms): 73 lines in 19 files now, 12 lines in 9 files after the phase.
  - S3 (Codex calls into removed shared code): 16 lines in 7 files now, 0 after Codex.
  - S4 (`review_fallback` in `codex/`): 9 lines in 5 files now, afterwards only lines Codex's plan names.
  - S5 (`validate_meta` and `read_open_findings` in `codex/`): 10 lines in 3 files now, afterwards only lines Codex's plan names, and none in `codex/tests`.
  - Row 5 runs S1 and S2 over the whole tree and S3-S5 over `codex/`. Row 5 also asserts with `inspect.signature` that `Context.branch`, `Lifecycle.start` and `Lifecycle.boundary` have no `brief` or `controller` parameter.

**5. Mitigations** (`risks.md`, commit dd9ac002; both applied, none left unapplied)
- `## 7. Shared resources` (medium). Evidence: Claude briefs and Codex share one working tree and index. Change: the start and wave-3 conditions are now commands (`git worktree list`, `git branch --list 'amc/d0001/brief/*'`, brief records at `status: merged`, `git status --porcelain`). Codex runs the start check before it writes, row 4 runs the wave-3 check as its first step and reports `unsettled:` on failure, handoff 1's end requires a clean tree and a commit on the phase branch, and every Codex suite run carries `PYTHONDONTWRITEBYTECODE=1`.
- `## Further findings (medium)`, row 2's flock removal. Evidence: `amc_context.py:233-237` is the only flock user in common and claude, and `recover` and `resolve_boundary` lose it too. Change: the owner text at `plan.md:52-66` now states what drops, from when, which callers, and the decline path.
- The 4 low risks (sandbox limits, size and time, tool facts, line numbers at `861aafe4`) have mitigations that live in `risks.md` itself. Examples: stop and ask if Codex cannot start or commit, and split row 4 at the briefs stage if its brief exceeds 150 lines.

**6. Limitations**
- Policy-deferred or accepted: none. `triage.md` has an empty findings list, and nothing is added to `KNOWN-ISSUES.md`.
- Unverified: the claim that a second `LOCK_NB` flock on another open of the file is refused even in one process (`plan.md:62-64`). The mitigation writer's probe was refused by the permission check. The plan words it as resting on flock(2). Gate round 3 judged that wording accurate and said the claim only matters on the decline path.
- Unverified in `risks.md`: whether a sandbox blocks the Codex session's network, or its writes and commits in `codex/` and the branch's `.git`. The suite timings and the 150-line fit of the briefs were not measured. Both the writer and the checker note this.
- Row 4's size is "about 130 lines" removed, with four new tests. The risk report says 140 and three, from before lap 1's fix.
- Inferred by me: the plan is at its 300-line cap, so any further edit needs a split or tightening.

**7. Review coverage**
- Plan gate: 4 rounds. Round 1 gave 1 blocking and 6 minor notes (G1-1 to G1-7), all fixed. Rounds 2 and 3 passed with no new note, and round 4 passed. No note is open.
- Risk report gate: 2 rounds. Round 1 gave 5 minor notes, all fixed, and round 2 passed.
- Codex: 2 laps used of 5. Lap 1 reviewed the plan as of dd9ac002. Its raw verdict was not ready, with 2 blocking findings: L1-1 (the previous-lap check was deleted) and L1-2 (row 1's leftover allowances). Lap 2 reviewed f23f4119. Its raw verdict was ready, with L1-1 and L1-2 both RESOLVED and no new finding.
- The latest fixes (f23f4119) were reviewed by lap 2 and gate round 4. Nothing after f23f4119 changed the plan. Effective readiness is ready, `gate_complete` true.

**8. What approval permits**
- Approving the plan lets the session move on to the briefs stage and then the build. The next stages named are the briefs (writing row 1 to 5's briefs) and the build, then the merge.
- Still needing the owner: the answer on the flock removal (accept, or decline, which restructures to 5 waves and 6 rows). The plan stop is where this is asked.
- The plan puts a stop on the owner at each wave and at the merge. The session runs the Codex suite on the phase branch before the merge question.
- Inferred, not stated in the plan: the plan does not itself list wave stops or merge approvals, so I take these from the project's stages (`AGENTS.md`, build stage) rather than the plan text.
- A fail of any start or wave-3 condition stops the work and goes in `unsettled:`; the session asks the owner and does not work around it.

candidate issue: none.

**To read the whole document.** `docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md` (300 lines, status draft). It is also on the progress page, https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia.

**How to answer.**
- To approve, with the controller lock removed early: in the terminal, "Yes, clear context …". The approval is committed and the briefs stage starts in a fresh context.
- To keep the controller lock until after Codex's change, or to change anything else: choose "No, keep planning" and type the change in your own words. It goes to a fresh writer, and this question is asked again.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
