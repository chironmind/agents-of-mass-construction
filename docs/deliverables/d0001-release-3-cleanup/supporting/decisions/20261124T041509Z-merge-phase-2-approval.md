---
type: log
summary: merge-phase-2-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Merge phase 2 of d0001 (`charter`) into `main`, by a local merge?

Readiness: Codex reviewed the plan (3 of 5 laps), the brief set (4 of 5) and every change of the phase in the build stage (one lap each; the lean charter two). Every last verdict was ready, effective readiness is ready, and no lap went past the limit of 5. Not re-reviewed: the brief set's last minor finding (L4-1), fixed in place after lap 4; the checker notes fixed in the build, which passed the checker only. The closeout has no Codex lap, because the merge stage has none. Its gate passed in round 3: round 1 incomplete (the checker left out the plan, the briefs, the charter and the glossaries), round 2 a full read with 6 minor notes, all fixed by your standing answer, round 3 a recheck, pass. Send-backs: 0 of 2.

Checks on the phase branch at `62dcd9cd` (the closeout's commit) all pass: common 156 tests OK, claude 64 OK, tools 32 OK, `claude plugin validate claude` passed with warnings (1 manifest warning, 1 plugin directory warning), `backlog.py check` 61 entries with 0 errors, and the Codex suite 299 tests OK (157 s). The same results at `e31de61e`, before the closeout. `issues --base main`: ok.

Limitations: nothing is deferred under the policy, and the known issues list gains nothing. Accepted by you individually: one checker note, in wave 2, when you kept the records tree. So `session.md` → Setup still lists the legacy handoff, the review-policy record, `start-recovery/` and "legacy d0001 stays above" until the later phases that remove that code remove each line. Left as they are, neither deferred nor accepted:
- The backlog's Touches lines are no longer checked (your plan-stop answer), so they may go stale.
- `review_fallback` and the legacy layout are still in common; phase `reviewer-and-deliverables` removes them.
- Three older known-issues lines may be stale after this phase's charter and glossary rewrites (the legacy paths, the old charter's acceptance wording, the blocker wording). Phase `backlog-and-records` settles every line.
- The closeout's own headings keep the running release's rule ids, from its template; this branch's template has none.

B17 closes with this merge, as you answered at the plan stop; phase `backlog-and-records` changes its status in the backlog.

Merge: `local`. `main` (`6412db28`) is the branch's merge base. The branch changes 208 files (+6,785/−1,453), 115 of them outside `docs/` (+1,013/−1,364). The review-policy record is the same on both. No mitigation applies at this stage. The closeout is on the progress page: `docs/deliverables/d0001-release-3-cleanup/phase-2/closeout.md`.

Approving records your answer and merges `amc/d0001/phase-2` into `main` with `--no-ff` ("merge phase 2: approved by user") in the fresh context. Phase 3's plan stage (`minors-fixed`) follows. Declining changes nothing.

The approval brief, word for word:

APPROVAL BRIEF: d0001 phase 2 (`charter`), merge question. Document: D/phase-2/closeout.md at 62dcd9cd (152 lines, read whole). D = docs/deliverables/d0001-release-3-cleanup. Read-only; nothing written.

GOALS / NON-GOALS (D/phase-2/plan.md summary + `## Approach`; D/spec.md `## Phases`, `charter`)
- Goal: lean charter (31 rules from 1) and Claude addendum, in the wording the owner approved; rule ids and the two citation tests removed; both plugin glossaries fixed to match; `tools/backlog.py check` still passing.
- Non-goals (plan `### Leftover checks`, closeout.md:147): ids stay in both charters, host-layer test pins, backlog Touches lines and closed entries, `docs/KNOWN-ISSUES.md` (1 id), `tools/test_backlog.py`; deferral machinery (phase `minors-fixed`), `review_fallback`/legacy layout (`reviewer-and-deliverables`), known-issues lines (`backlog-and-records`).

WORK APPROVED (12 briefs, 3 waves + Codex handoff; closeout.md:11-113)
- Wave 1 (4): deleted `CharterCitations` from the common and Claude tests (:13); stopped the backlog Touches check (`_check_touches`, `sections_of`; :21); ids out of AGENTS.md, CLAUDE.md, claude/AGENTS.md (:29); wrote `phase-2/codex-handoff-1.md` (:37).
- Wave 2 (1): `common/CHARTER.md` (190 lines, 31 rules) and `claude/CHARTER.md` (40 lines); records tree moved to `common/reference/session.md` → `## Setup` (:45).
- Wave 3 (7): ids out of common reference texts, common scripts/templates/tests, checker/host file and test, Claude's other agents/skills/templates, Claude scripts and tests, backlog and docs files; both plugin glossaries reworded (:53-105).
- Codex's change (d845adfd, 5f75bf6d, 455c4eec; :109): its citation test stays for its addendum only; demo profile removed; `exclude_archives` kept default-off.

OWNER ANSWERS (closeout.md:126-135; decisions in D/supporting/decisions/)
- Minor findings fixed now: 20261122T175241Z-intake-minor-findings-fixed-now.md.
- Stop Touches check now: 20261123T202646Z-plan-phase-2-touches-check.md. Close B17 at this merge: ...202841Z-plan-phase-2-b17-one-charter-sitting.md.
- Plan approved ("Implement the following plan:"): ...205435Z-plan-phase-2-approval.md. Briefs approved by the session, no user answer (:130).
- Wave 1 continue: ...225223Z-build-phase-2-wave-1-approved.md. G1-1 "Keep the tree": ...20261124T002049Z-build-phase-2-g1-1-keep-the-tree.md.
- Wave 2 "Approve both files" word for word, five drafting choices shown: ...004453Z-build-phase-2-wave-2-approved.md.
- Wait for Codex ("Stop"): ...020525Z-build-phase-2-wait-for-codex-handoff.md. Wave 3 continue: ...031827Z-build-phase-2-wave-3-approved.md.
- Inside wave 3 (:55): three commit-message formats renamed to `small correction:` / `change approved by user:`; "Each step names the charter rule it serves." dropped.

CHECKS (session, phase branch at e31de61e; before the closeout, only the closeout, its gate record and one AMC note changed after)
- `python3 -m unittest discover -s common/tests` 156 OK; `-s claude/tests` 64 OK; `-s tools` 32 OK.
- `claude plugin validate claude`: "Validation passed with warnings" (manifest warning, plugin directory warning), exit 0.
- `python3 tools/backlog.py check`: 61 entries, 0 errors. Codex `-s codex/tests`: 299 OK in 157 s.
- Rerun at 62dcd9cd in progress; the session adds its result. `issues --base main`: ok. The closeout itself cites only the e56e4168 results (:148).

MITIGATIONS APPLIED (D/phase-2/risks.md; closeout.md:121)
- Medium (size/time): split into 12 briefs; charter builder reports its rule-by-rule table, read by the gate (98e8e9f7).
- Low (tool facts, sandbox): not applied, none needed. Low (shared resources): the "unique `<dir>` per brief" mitigation is not named in the closeout as applied (it lists "shared resources" under not applied); I did not find it in the plan with grep `unique`. See doubt 1.

LIMITATIONS
- Policy-deferred: none. `docs/KNOWN-ISSUES.md` gained no line (:144).
- Owner-accepted: wave-2 gate G1-1 (minor, kept tree), by the user's answer, kept unfixed, no known-issues line (:49). Consequence: `session.md` → `## Setup` keeps `legacy-d0001-handoff.md`, `review-policy.md`, `start-recovery/` and "legacy d0001 stays above" until the later phases that remove that code remove each with its line.
- Not deferrals, user decision: Touches lines go unchecked and may go stale (:25). Scheduled work: C18 `review_fallback`/legacy layout (:95). Three old known-issues lines may be stale (R3 L2-3, L1-3, Implementation L1-8), left to `backlog-and-records` (:144).
- Expected consequence: the Codex suite had 1 expected failure from wave 2 until Codex's commit (:47); Codex now green.

REVIEW COVERAGE
- Plan: gate 8 rounds, review 3 of 5 laps, last ready. Brief set: 4 of 5 laps, last ready; L4-1 (minor) fixed in place, not re-reviewed (:123). Wave laps: 1 of 5 each, ready; wave 2 charter 2 of 5, lap 2 ready (:124).
- Fixes after a lap's read: handoff-1 brief L4-1 style fixes not re-reviewed; Codex's own plan lap 5 minor "not re-reviewed as a plan lap" (:111, records not in inputs).
- Closeout: gate round 3 pass after round 2 (6 minors, 0 blocking) fixed; those six fixes passed the checker only, no reviewer lap (the merge stage has none).
- Several first checker rounds were incomplete and rerun fresh (:31, :47, :55, :63).

APPROVAL PERMITS
- `git switch main`, `git merge --no-ff amc/d0001/phase-2` with message `merge phase 2: approved by user`. Closes B17 (status change is `backlog-and-records`'). Next: plan of phase 3 (`minors-fixed`). It does not approve any deferral or other limitation, and does not change the plugin release.

doubt: closeout.md:121 says the "shared resources" low risk was not applied, but the risk report (risks.md, "Mitigation: in the plan's 'Every brief' note, state that `<dir>` is unique per brief") asks for a plan change; grep for `unique` in plan.md finds nothing. Unverified whether the plan says it another way; low impact (per-brief TMPDIR already named).
doubt: closeout.md:148 gives checks at e56e4168 only, while the session ran e31de61e; the 62dcd9cd rerun result should be added to the question.
doubt: the "approved after review" briefs answer is a session approval, not a user answer (closeout.md:130, 145); matches the gate's check.
candidate issue: wave-3 closeout lists "RULE-16"-style names in its own headings (`## Changes under RULE-16`, closeout.md:137) while the lean charter renumbers rules; the running release-2 template requires it — D/phase-2/closeout.md:137 — leave to release 3's closeout template (C20 already covers) — reproduced; existing limitation; recovery: none needed, already C20.

The brief's doubts and candidate, checked (`supporting/issue-candidates.md` → C21): the shared-resources answer is low, and low mitigations are never applied, so "not applied" is right; the rerun at `62dcd9cd` is given above; the briefs approval is the session's, with no question asked; the candidate is the same as C20.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
