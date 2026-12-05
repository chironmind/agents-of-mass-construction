---
type: log
summary: merge-phase-7-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Merge phase 7 (`procedures`) of d0001, "Release 3: a clean and lean AMC", into `main`, by a local merge?

**Readiness.** Codex reviewed the plan (3 of 5 laps: "not ready", then "ready" twice), the brief set (1 of 5, "ready") and each of the nine changes (1 of 5 each, "ready"; the cut of the guides had 2). Every subject's last verdict is "ready"; effective readiness is ready, and no lap went past the limit. The plan's one blocking finding (the source note of the two new backlog entries) was fixed and reviewed again by the plan's later laps. The one finding on a change (minor, on the cut of the guides) was fixed and reviewed by that change's second lap. Corrections to approved briefs during the build and the closeout's own fixes passed the checker only.

**Checks on the phase branch** at `fbc28927` (the closeout's commit), all exit 0, the checkout clean before and after:
- common: 137 tests OK
- Claude: 57 tests OK
- tools: 32 tests OK
- `claude plugin validate claude`: passed with warnings
- `backlog.py check`: 64 entries, 0 errors
- the Codex suite: 307 tests OK (147 s). Before Codex's change it had one failure, the Codex host file's reference to the moved "Approval" section, which you chose to have Codex fix ("Codex adapts").

`issues --base main` prints ok (run in the closeout's gate).

**Limitations.**
- Deferred under the policy: nothing. The known issues list gains no line.
- Accepted by you individually: nothing in this phase.
- Told to you at the plan stop, not accepted as a risk: the trimmed risk questions no longer ask about shared resources or about terms and licences.
- Left for the last phase by your answer ("Last phase takes it"): removing the lap renderer's path for laps without metadata. Until then that compatibility code stays, with the Codex tests that still call it.
- Codex's matching change (two product commits, 11 files under `codex/`, +297/-344) is Codex's own work from the handoff, reviewed by Claude in Codex's own process: 3 laps on its plan and 3 on its implementation, both ending "ready". This run neither built nor reviewed it. Its gate checker read Codex's plan, laps and handback and confirmed the handback's line references on the branch, and the Codex suite passes. Codex changed nothing in `common/`, `claude/` or `tools/`.
- For you to do: eight probe folders from this phase's gate runs are still under `~/Projects/amc-probes/` (the removal step was refused). The separate branch `fix/codex-review-approval-handoff` stays unmerged, two commits ahead of `main`; Codex checked that it still merges cleanly into the Codex host file.

**Mitigation** (the plan's risk check: 0 high, 1 medium, applied at the plan stage; none left unapplied):
- The risk: the second Codex worktree's branch and this phase's Codex change both edit the Codex host file. Evidence: that branch adds two 16-line paragraphs to the file Codex was to split and cut. The change: the handoff has Codex run a diff of that file against the branch before editing it, and you were asked at the plan stop whether the worktree could stay open. You answered "Close it first", and the session closed it at your word. It held: Codex's three-way merge check kept both paragraphs intact, once each.

**Two corrections to the brief below.**
- Its section 6 says "Claude plan review". Codex reviewed this run's plan, brief set and changes; Claude reviewed Codex's own plan and implementation.
- Its section 3 says you closed the second worktree yourself. The session closed it, at your word ("Yes, please close the work tree and I'll run codex").

Its section 6 also says Codex's later record commits "passed the checker only". By Codex's handback, Claude's second implementation lap confirmed Codex's correction and the third came after the handback's end checks; this run's checker read those records, not Codex's code.

**Merge.** `local`. `main` is the branch's merge base and has not moved since the phase branched. The branch holds 165 commits and changes 117 files (+5,668/-759), 39 of them outside `docs/` (+712/-736). The review-policy record is the same on both. Nothing is pushed. The closeout is on the progress page: `docs/deliverables/d0001-release-3-cleanup/phase-7/closeout.md`.

Approving records your answer and merges `amc/d0001/phase-7` into `main` with `--no-ff` ("merge phase 7: approved by user") in the fresh context. The plan stage of phase 8 (`backlog-and-records`, the last phase) follows. Declining changes nothing.

The approval brief, word for word:

Approval brief: phase 7 (procedures) of "Release 3: a clean and lean AMC". Branch amc/d0001/phase-7 at fbc28927. Closeout: D/phase-7/closeout.md. D = docs/deliverables/d0001-release-3-cleanup.

1. Goals and non-goals
- Goal: split the long shared stage text and the Claude host file by when each part is read, trim the risk questions, make small text fixes, write the barrier sentences and two habits, drop setup steps for older projects, and cut the guides to instruction (spec.md → Phases; spec.md → Goals). Codex's edition is cleaned in step.
- Not to do (spec.md → Non-goals): no new scripts for the barriers (they become backlog entries); no compatibility with earlier releases; no thinning of written records; no building of backlog entries the spec does not name.

2. The work approved (closeout.md:18-88, 133-141)
- Split by when read: the Approval, Risk check and Spec-change proposal sections moved into a new `stage-documents.md` (about 25 references repointed). The Claude host file is split into stop and intake files. A build wave no longer reads them. [closeout:20,44]
- Risk questions cut from nine to six. The "Missing tools" question stays and now also checks tool versions against CI. [closeout:28]
- Small text fixes and older-project setup steps removed. The intake lock sentence is reworded. [closeout:52]
- Barrier sentences and both habits written into the plan, brief, spec and build procedures, the templates, the builder, the checker and the writer. Two new backlog entries (B63, B64) hold the script halves. [closeout:36,60,68]
- Guides (AGENTS.md, claude/AGENTS.md, CLAUDE.md, both PROPOSALS files) cut to instruction. [closeout:76]
- Codex handoff 1 written. [closeout:84]
- Codex's matching change: new approval and review references, host guide 595 to 457 lines, README 213 to 124, builder/checker/writer match, intake releases its own run lock. No Codex test changed. [closeout:137; handback.md:30]

3. Decisions you gave in this phase (closeout:106-118)
- Standing: every finding and checker note is fixed, minor ones included.
- The change to stop Codex tests calling `render_lap`'s no-metadata path goes to the last phase ("Last phase takes it").
- Keep the "Missing tools" question, with versions.
- Close the second worktree before Codex starts; you closed it yourself.
- Approved the plan with its three spec changes, and waves 1 to 4 ("Continue").
- Work folder: back to ~/Projects/amc.
- Codex suite failure: "Codex adapts".

4. Checks, run at fbc28927 after the closeout was committed
- common suite: 137 tests, OK.
- claude suite: 57 tests, OK.
- tools suite: 32 tests, OK.
- `claude plugin validate claude`: passed with warnings.
- backlog check: 64 entries, 0 errors.
- Codex suite (bytecode off): 307 tests, OK, 146.822 s. Before Codex's change it had one failure (`test_every_section_reference_resolves`, `host-codex.md:37`). The closeout states no Codex result of its own [closeout:16]. The spec requires every suite to pass before merge [spec.md → Constraints].
- `docs/supporting/review-policy.md` has the same bytes on main and the phase branch.

5. Mitigations, deferrals, acceptances
- Deferred under the policy: none. Accepted by you: none. No known issue added to KNOWN-ISSUES.md [closeout:11,121-123].
- Told, not accepted: the trim drops "Shared resources" and "Terms and licences", which led to a change in 2 of 12 past reports each [closeout:31].
- Not done work, by your answer: removing `render_lap`'s no-metadata path (C37) is for the last phase's plan. The consequence is dead compatibility code and Codex tests that still call it [closeout:127].
- For you to do: eight of nine probe folders remain under ~/Projects/amc-probes/ (all but `write-codex-handoff-1-and-sweep-the-phase`). The gate's removal step was refused, so deleting them is yours [closeout:14,131].
- Branch `fix/codex-review-approval-handoff` is still unmerged at 8e73fe94. It adds two 16-line paragraphs to the Codex host guide; Codex's merge check was clean [closeout:118; handback:35].
- Known limitation: `claude plugin validate claude --profile directory` fails on a missing README and LICENSE. It is a packaging note for the maintainer, not a spec check [closeout:130].

6. Review coverage and laps (limit 5 each)
- Claude plan review: 3 laps (lap 1 not ready, one blocking finding; laps 2 and 3 ready). Brief set: 1 lap, ready. Each change: 1 lap, ready, except the guides cut, which had 2 (one minor, fixed, lap 2 ready) [closeout:146].
- Codex's plan: 3 laps (6 minor, 1 minor, then ready). Codex's implementation: 3 laps (6 minor, 1 minor, then ready); all fixed [closeout:138-139].
- Closeout gate: 5 rounds. Rounds 1 and 2 on the first draft (5 minor, then pass). Round 3 on the redraft (incomplete; 1 minor). Round 4 (3 minor). Round 5 (recheck): all settled, pass. [gate record]
- Reviewed after the last fixes: the guides fix and Codex's fixes had a reviewer lap. The closeout's own fixes (rounds 3 and 4) and the later Codex record commits passed the checker only. No reviewer lap covers them, and none is required for a closeout.
- No extra laps beyond 5.

7. What approval permits
- Spec merge is `local`: `git switch main`, then `git merge --no-ff amc/d0001/phase-7` (165 commits; main has nothing the phase lacks). Nothing is pushed and no pull request is opened.
- Next: the phase `backlog-and-records`. It reduces the backlog tool to check and list, removes section tracking and record codes, and settles the remaining known-issues lines. It takes the `render_lap` change with its own Codex handoff (spec.md → Phases).

Discrepancies: closeout.md:9 says 161 commits at 0fcc90c5, but the branch now has 165 at fbc28927 (later closeout commits). closeout.md:11 says round 4's "recheck to follow", but the gate record holds round 5 as a pass. closeout.md:15 gives the Codex suite as 147.415 s at 88659b69; this session's run took 146.822 s. These are not contradictions in substance.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
