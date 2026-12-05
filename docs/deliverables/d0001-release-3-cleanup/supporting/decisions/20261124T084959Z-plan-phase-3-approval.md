---
type: log
summary: plan-phase-3-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Approve the plan for phase 3, "minors-fixed" (`docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md`), or request changes?

**Readiness.** Codex's review used 3 of 5 laps; no extra lap was asked for. Lap 1 was "ready with edits" with one blocking finding. It was fixed, and lap 2 reviewed the fix: "ready", with one new minor finding. That was fixed too, under your standing answer that minor findings are fixed now, and lap 3 reviewed that fix: "ready", no finding. The revision put to you is the one lap 3 read; only lap records were committed after it. So every fix was reviewed by Codex, not only passed by the checker. Effective readiness: ready. Nothing was deferred and nothing was accepted. The known issues list is unchanged. There is no change to the spec.

**Reviewer's verdicts.**
- Lap 1: ready with edits, one blocking finding. Row 8's required new tests (an old adoption record, a run of `readiness` that must exit 2, a triage-shaped record) all match the phase's main leftover search, which let only `assertNotIn` lines stay. So a correct build would have failed its own leftover check. Fixed: those tests go in one named test class, and the search lets only that class stay.
- Lap 2: ready. Lap 1's finding resolved. One minor finding: the plan kept, for phase 4, a sentence in `stage-common.md` → "Review lap" that limits laps from the third to blocking findings, against the lap rule this phase restores. Fixed: row 1 replaces that one sentence with the lap rule's scope (from lap 3, the earlier findings and the fix's diff).
- Lap 3: ready, no finding. It read only that fix.

**Checker notes.**
- The plan's gate ran seven rounds: three minor notes, no blocking one, all fixed and rechecked. The notes were two leftover "deferred"/"provenance" wordings the rows missed (the progress page's empty-list text, the known-issues template) and one test that row 3 must rename so its own leftover check passes.
- The risk report's gate ran two rounds: one minor note (the Codex handoff's end condition had two alternatives), fixed.
- None is open. Minor notes were fixed, not deferred, by your standing answer at intake.

**The risk check's mitigations** (both medium answers, applied; no high answer):
- Size: the script-removal brief was the largest (about 350 lines of `amc_check.py`, a 499-line test file, the Codex suite and the sweeps). It is split into the script and its tests (wave 3) and the progress page with the whole-phase sweep (wave 4). The two share the host test file, so the second half is a wave later.
- Size: row 1 rewrites about ten regions of `stage-common.md` from a 679-line model. The plan now names the model's line ranges.
- Shared resources: Codex's change could stall the briefs after it. Each Codex handoff now has one checkable end (its search returns nothing and the Codex suite passes at Codex's commit).
- Shared resources: one search would have hit Codex's own `POLICY` constant. It is narrowed to the names Codex still takes from the script.
- Shared resources: parallel builders could share a temporary folder. Each brief gets its own folder under `~/Projects/amc-probes/`.
- None was left unapplied. You may drop any of them.

**Choices the plan makes where the spec leaves room, for you to confirm.**
- The word "triage" leaves every text this phase touches, and the glossary rows "readiness policy" and "triage" go.
- `status` stops holding a stage open for unresolved findings. Per review it keeps only the lap count and last verdict, and drops its `unsettled` field.
- `AGENTS.md` → "Built with AMC" (its known-issues lines) stays as written until the backlog-and-records phase.
- The reviewer-fallback code stays for the reviewer-and-deliverables phase.
- Codex works from two handoffs in this phase, one before the script removal and one after. Codex's test fixtures need the adoption record until the script stops asking for it. The spec lets the plan order several handoffs. Each Codex change needs you to start Codex.

**What I got wrong, and fixed before Codex's first lap.** I wrote the first draft's hand-in so the writer could not see the supporting folder. That kept out the seven exploration reports, which the spec's "Inputs" decision makes inputs to each plan. A later writer reconciled the plan with the four that bear on this phase. Two more passes followed from that: one completed the list of Codex texts with deferral lines, and one added the second handoff. Codex's three laps all read the corrected plan. Separately, the plan sits exactly at its 300-line cap after twelve blocks were re-wrapped to about 116 columns. The gate's checker found it readable and called for no split. It is about the same size in characters as phase 2's approved plan.

**The approval brief, word for word** (a fresh read-only writer; I checked its plan line references for the five choices, row 8's test class and the table):

Approval brief: phase 3 `minors-fixed` plan (plan.md at 3d36919d, branch amc/d0001/phase-3). Source line refs are plan.md unless stated.

**Goals** (:3, :17-30, spec Phases :119)
- The deferral machinery leaves common's scripts, tests and texts, the Claude agents, templates and guide, and the progress page. That covers the adoption check, triage records, the `readiness` command and `status`'s effective-readiness fields.
- Release 3's review rule and lap rule are written back: every finding fixed, a lap for every fix, from lap 3 only earlier findings plus the fix's diff, and a bookkeeping change causes no lap. A finding stays open only by the user's recorded decision plus a known-issues line.
- **Non-goals** (:54-65): Codex-only review code (`amc_review_policy.py`, the receipt check) stays for `reviewer-and-deliverables`. `AGENTS.md:258-259`, `docs/BACKLOG.md`, the `claude-review-readiness/` folder name, the candidate-issue format and release 2's files (`docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`, `docs/KNOWN-ISSUES.md`) stay.

**Waves and briefs** (:123-300, 10 briefs, 4 waves)
- W1, rows 1-5 in parallel: 1 Restore the review rule in stage-common; 2 Remove deferral from the stage files; 3 Remove deferral from the agents and the build stage; 4 Remove deferral from the templates; 5 Remove deferral from the glossary and the Claude guide.
- W2: 6 Remove the adoption check and readiness.md; 7 Write Codex handoff 1. Codex then makes its first change.
- W3: 8 Remove the readiness code from the check script (runs the Codex suite); 9 Write Codex handoff 2. Codex then makes its second change.
- W4: 10 Update the progress page and sweep the phase (S1-S4 over the whole tree).

**Important decisions** (checked against the plan; all five hold)
- (a) Yes (:50-51): "triage" leaves every text this phase touches, and the glossary rows "readiness policy" and "triage" go (row 5, :185-187).
- (b) Yes (:210-212, :246, :251-254, :282-283): `status` keeps per review only `laps` and `verdict`, holds no stage for open findings, and drops `unsettled`. Row 8 pins it with a new test (:263-268). The Codex handoff states the same.
- (c) Yes (:59-61): `AGENTS.md:258-259` stays for `backlog-and-records`. S1 lists `AGENTS.md:258, 259` as kept lines (:99).
- (d) Yes (:54-58, :222-223): the reviewer-fallback code stays, including `stage-common.md` "Review lap" step 1's fallback route. Only the lap-3 scope sentence is replaced.
- (e) Yes (:66-80, :206, :269): two handoffs. Handoff 1 comes before row 8 and handoff 2 after it, because the fixtures that commit an adoption record are needed until row 8 lands.
- Other: the model wording is `git show f7e6c6cb^:<path>`, adapted and never copied, and the charter wins where they differ (:31-36). Row 8 makes the new tests one class, `MachineryGone` (:268). Row 3 renames one checker test so its own leftover check can pass (:169-172). Each builder gets its own TMPDIR folder (:112-115).

**Checks**
- The spec's `checks` (spec.md:6): `python3 -m unittest discover -s common/tests`; `... -s claude/tests`; `... -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`. Every brief runs them (:112).
- Row 8 also runs `python3 -m unittest discover -s codex/tests`. The session runs the Codex suite on the phase branch before the merge question (:116-117).
- S1, `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption"` over common, claude, tools, `AGENTS.md`, `CLAUDE.md`, docs/templates and docs/GLOSSARY.md (:94-101). It returns 530 lines now, and only the 37 listed kept lines plus `assertNotIn` lines and `MachineryGone` may remain.
- S2 (:102-107): the removed names, matched with `-w`, over common, claude, tools and the two guides return nothing. Over `codex/` it returns 8 lines now and nothing after Codex's first change.
- S3 (:108-109): `check.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)` over `codex/` returns 8 lines in 5 files now and 0 after Codex's first change.
- S4 (:110-111): adoption fixtures over `codex/` return 39 lines in 11 files now, 16 in 8 after Codex's first change, and 0 after its second.

**Risk mitigations** (risks.md :63-114; commit b40c6f09)
- Size, row 8 (risk: the largest brief, about 350 lines of `amc_check.py` plus a 499-line test file, the Codex suite and the sweeps): applied by splitting it into row 8 (script and tests) and row 10 (progress page and sweep), :118-121, :278-279. Deviation: the two share `claude/tests/test_host_layer.py` because it reads `amc_check.ORIGINS`, so row 10 is in wave 4 and not wave 3. The commit message calls it "row 9" because it predates the handoff-2 renumbering.
- Size, row 1 (about ten regions, 679-line model): applied by naming the model's line ranges in the row (:130-150, :121).
- Shared, Codex stall (risk: row 8 cannot start until Codex's change is committed): applied with a checkable end, S3 empty and the Codex suite passing, before row 8 (:207-209).
- Shared, S2 false hits (risk: Codex's own `POLICY` constant would hit): applied by narrowing S2's `codex/` part to the names Codex still takes from the script (:103-107).
- Shared, TMPDIR (risk: two builders share a folder): applied with one folder per brief (:112-114).
- Low answers: only the sandbox mitigation was applied (the same TMPDIR statement in each brief's `test`, :114-115). None of the high or medium mitigations was left unapplied. The tool-facts mitigation, the maintainer's re-check at release, is not a plan change.

**Policy-deferred limitations and accepted risks**
- None. Triage.md, lap-2's Outcome and every gate Disposition say nothing is deferred or accepted, and `docs/KNOWN-ISSUES.md` gains nothing.

**Review coverage** (3 of 5 laps used, 2 left)
- Lap 1: raw verdict "ready with edits". L1-1 BLOCKING: S1 contradicted row 8's new tests. Fixed in 633c23c9, and lap 2 reported it RESOLVED.
- Lap 2: raw verdict "ready". L2-1 MINOR: the kept lap-3 "unresolved-blocker/fix scope" sentence. Fixed now under the owner's standing answer in 3d36919d, and lap 3 reported it RESOLVED.
- Lap 3: raw verdict "ready", no findings, follow-up complete. Every fix was reviewed by a later lap, and nothing changed after 3d36919d.
- Pre-review gate: plan, 7 rounds. G1-1, G1-2, G5-1 and L2-1 were fixed now, and rounds 2, 3, 4, 6 and 7 passed with no note open. Risk report: 2 rounds, G1-1 fixed, pass.
- Disclosure: the first draft was written without the seven exploration reports (the writer was kept out of the supporting folder). A later revision before lap 1 reconciled the plan with four of them, and Codex reviewed that revision. Two further writer passes completed row 7's Codex list and added handoff 2. The plan sits exactly at its 300-line cap after a re-wrap of twelve blocks to about 116 columns, which gate round 4 found readable with no split called for.

**What approval permits**
- Only the briefs stage of phase 3 on branch `amc/d0001/phase-3`: writing the 10 briefs. It does not permit building, the Codex handoffs or a merge. Those need their own stages, and Codex's changes need the user to start Codex.

candidate issue: none.

**To read the whole document.** `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md` (300 lines, status draft). It is also on the progress page, https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia.

**How to answer.**
- Approving sets the plan to approved and commits it as `plan phase 3: approved by user`. The next command is `/amc:pbbm`, which writes the 10 briefs.
- To change anything, including dropping a mitigation or one of the choices above, choose "No, keep planning" and type the change in your own words. It goes to a fresh writer, and this question is asked again.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
