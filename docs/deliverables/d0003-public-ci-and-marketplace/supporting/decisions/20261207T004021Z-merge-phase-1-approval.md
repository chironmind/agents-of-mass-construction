---
type: log
summary: merge-phase-1-approval: the user's answer, word for word.
---

**Asked:** merge phase 1 (agent-rules) of d0003 into your local main branch? A local `git merge --no-ff amc/d0003/phase-1` only: nothing is pushed and no PR is opened.

Review coverage: no review lap exceeded the limit of 5, and no extra lap was asked for. The last Codex verdict on every subject is "ready": spec 3 laps, plan 4, brief set 3, codex-brief-step 3, four changes 2 laps each, six changes 1 lap each. No finding was left unfixed and none was accepted. The closeout gets no Codex lap: its three minor checker notes (G1-1, G1-2, G3-1) were fixed and checked by the checker only, and its gate passed in round 4. No minor checker note is open on the closeout or on any phase-1 change, brief or plan (the last round of every phase-1 gate record).

Checks on the phase branch at a715161, the last code or charter commit (all pass): `common/tests` 151 tests OK, `claude/tests` 61 OK, `tools` 27 OK, `backlog.py check` OK, `claude plugin validate claude` OK, `leak-check.sh` OK. Codex suite (`codex/tests`): 315 tests OK. One earlier Codex run failed one test ("Qualification binding changed during probes"): that test hashes the package files, and the charter rewrap was being written during that run. The rerun on the quiet tip passed. The tip, 9ed15a8, adds only a maintainer-notes line after that, and the leak and backlog checks pass on it.

Your decisions at this merge stage: candidate C4 (the plan at its 300-line cap) "Close it (Recommended)"; the plan's charter wording "Apply all four now (Recommended)", applied word for word in c95f7b0, plus a whitespace-only rewrap (038dae2).

Closeout: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md`. Its summary: "Phase 1 (agent-rules) delivered the run boundary (test TMPDIR in the project, Claude's usage windows unknown, no status-line write), conventions over existing code, intake's resemble-a-repo question, the issue route at the merge stop, the designer's files in the project and the briefs stage's Codex brief step; 11 briefs built and merged, the Codex brief approved but not built; no known issue added." The progress page shows the question with this summary. The full closeout was too large to put on the page.

Approval brief (the read-only writer's report, word for word):

Approval brief: merge phase 1 (agent-rules) of d0003 into local main. Branch `amc/d0003/phase-1` at a715161. `merge: local`: `git merge --no-ff`, nothing pushed, no PR. The branch holds 191 commits and 111 files changed (+5508/-501).

1. Goals and non-goals (spec → `## Phases`, `## Goals`, `## Non-goals`; plan → `## Approach`)
- Goals: run boundaries (test `TMPDIR` in the project, AMC's own status test fixed, setup's `statusLine` write dropped, so Claude's windows are unknown). Written conventions over existing code, and no carry-over with intake's resemble-a-repo question. The issue route at the merge stop. A Codex brief.
- Non-goals: Claude editing `codex/`; B119 and B122 as phase work (done by hand earlier); any push or PR; document checks; submitting to the directory; a code-pattern scan; any other backlog entry.

2. Work approved
- Run boundary: the common-suite status test now passes with `TMPDIR` inside a repo; two new temp-folder tests; a new `## Run boundary` in `stage-common.md`, with build.md and merge.md giving the test temp folder.
- Usage: the `statusLine` write, `amc_statusline.py` and the Claude usage readings are gone. `budget` prints Claude's windows as unknown (exit 0), and `status` reports `codex_weekly` only. The progress page keeps one Codex meter. The texts follow, and the B38 known issue is removed.
- Agents: builder, writer and scout follow conventions; a poor pattern goes on a `proposal:` line or to `docs/PROPOSALS.md`. Nothing outside the project is read but the allowed list. The scout runs no suite. Intake always asks the resemble question; the spec template has a `Resembles:` line.
- Process: the merge stage gets `## Issue route`. The briefs stage gets a Codex-brief step. The designer authors in a `<check> temp --label design` folder and ends in `unavailable:` if a call would ask the user. Glossary rows added or reworded.
- Charter (c95f7b0, then 038dae2): the plan's four wording changes applied exactly as worded, nothing else changed; 038dae2 then rewrapped `common/CHARTER.md` RULE-30 to the file's line width, whitespace and line breaks only. `claude/CHARTER.md` RULE-28 (progress page shows Codex's weekly meter) and RULE-30 (Codex's weekly window read from session files; Claude's windows not read, reported unknown). `common/CHARTER.md` RULE-28 loses "three"; RULE-30 checks the windows the edition's addendum names, unreadable ones reported unknown. By the user's word at the merge stop, "Apply all four now (Recommended)"; record `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T001128Z-merge-phase-1-charter-wording.md` (ab8c5d7).
- 11 briefs built and merged in 4 waves. Codex brief: approved, not built; Codex builds it itself after the merge, in `codex/`.

3. User decisions: spec approval; C1 "Agents' writes only"; plan approval (bc7f491) with the Artifact behaviour accepted unprobed; C2 "Fix it in phase 1"; Codex brief format "Brief template"; codex-brief gate subject "Correct the brief"; waves 1 to 4 each "Continue"; C3 fixed within scope; C4 "Close it"; C5 measured; charter wording "Apply all four now".

4. Checks: the spec's six (`common/tests`, `claude/tests`, `tools` suites; `backlog.py check`; `claude plugin validate claude`; `bash tools/leak-check.sh`), plus the Codex suite before the merge question. Results on a715161: given by the session in the question.

5. Risk mitigations: brief-1 size split and wave order done; tests on git 2.43.0 and the local 2.56.1 build done; `gh` filing kept outside tests done; designer Artifact behaviour unprobed, accepted at plan approval; CI's Claude Code 2.1.333 against local 2.1.337 unproved until the first CI run after a push, its bump scheduled for phase marketplace's release re-check.

6. Known issues: none added; the B38 line removed (e0d29de).

7. Review coverage (limit 5; none exceeded; no extra lap): spec 3 laps ready; plan 4 ready; brief set 3 ready; codex-brief-step 3 ready; test-temp-folder, claude-usage-windows-unknown, claude-usage-windows-text, issue-route-at-merge 2 each ready; six others 1 lap ready. The closeout had four gate rounds; its notes (G1-1, G1-2, G3-1) were fixed and checked by the checker only (no review lap covers a closeout). The charter commit had no review lap; it is the plan's wording, which the plan's review laps covered.

8. Open minor notes: none, in the last round of every phase-1 gate record and the closeout's.

9. What approval permits: `git merge --no-ff amc/d0003/phase-1` into local main, nothing pushed, no PR. Stays for later: Codex builds the Codex brief; the designer's Artifact probe at the first real design stage; the owner pushes main when ready; phases same-vendor-reviewer and marketplace. The charter wording is no longer left for the maintainer: it is applied.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan; confirmed by the user in chat: Merge phase 1 locally, and again put into the backlog that this was flagged
