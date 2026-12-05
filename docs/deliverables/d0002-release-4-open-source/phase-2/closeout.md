---
type: closeout
summary: Phase 2 (open-source-files) added 10 new files (README, MIT licence, code owners, security policy, contributing guide, code of conduct, two issue forms, PR checklist, CI workflow); 4 briefs in 2 waves, no extra lap, no finding left unfixed; one known issue (private vulnerability reporting off until a by-hand step); the merge stage added one line to the spec's phase 3.
phase: 2
---

# Phase 2 closeout

Shorthand: `SD/` = `docs/deliverables/d0002-release-4-open-source/supporting/`; a decision record is `SD/decisions/<id>.md`, a lap file `SD/reviews/phase-2/...`, a gate record `SD/gates/phase-2/...`. A hash is a commit on `amc/d0002/phase-2`. Ids: `L<k>-<n>` review finding of lap k, `G<r>-<n>` checker note of gate round r. Every brief's test runs `python3 tools/leak_check.py <its files>` and needs the exact count line; no existing file or code changed in the briefs.

## docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-licence-code-owners-security-policy-and-code-of-conduct.md

- **Built:** `LICENSE` (MIT, sha256 `12a40d65…e74`, the licence text of the archive tag), `CODEOWNERS` (the one rule `* @ChironMind`), `SECURITY.md` (report through GitHub's private vulnerability reporting, never a public issue; supported: the latest release), `CODE_OF_CONDUCT.md` (Contributor Covenant 3.0 with three edits, 89 lines, sha256 `7ad24dcd…6d0`, reports through private vulnerability reporting or GitHub's report-abuse form). Merged by `f8f318ba`.
- **Why:** the spec's open-source files for the public repo (spec → `## Goals`, `## Decisions`); no email may be committed, so the reporting means is GitHub's.
- **Findings that changed something:** none. Gate round 1 passed with no note; Codex lap 1 ready with no finding.
- **Findings the user chose to leave unfixed:** none. The code-of-conduct version and reporting channel were offered to the user at the plan stop and kept (see Plan approval below). Private vulnerability reporting is off on today's repo: known issue below.

## docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md

- **Built:** `.github/ISSUE_TEMPLATE/bug_report.yml` (label `bug`), `.github/ISSUE_TEMPLATE/feature_request.yml` (label `enhancement`), `.github/PULL_REQUEST_TEMPLATE.md` (what and why, linked issue, four checklist lines). Merged by `99481e5d`.
- **Why:** the spec's two issue forms and PR checklist (intake Q9: the owner decides what goes in; an accepted idea becomes a backlog entry).
- **Findings that changed something:** at the brief stage the tests changed three times (below, briefs set). After the build: none. Gate round 1 was incomplete (`148491ef`: it had not read all three files); round 2 (`07be31a8`) passed with no note; Codex lap 1 ready with no finding.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md

- **Built:** `.github/workflows/ci.yml`: name `CI`; runs on push to `main` and on every pull request; read-only permissions, no secrets; one job `checks` on `ubuntu-24.04`; 11 steps (checkout v7, setup-node v7 with Node 24, `TMPDIR=$RUNNER_TEMP`, `npm install -g` of Claude Code 2.1.333 and Codex 0.172.0, then the four unittest suites, the backlog check, the plugin validation and the leak check, each with `if: ${{ !cancelled() }}`). Merged by `abc0ff69`.
- **Why:** the spec's CI, a check outside PRs can be required to pass (the job name `checks` is the status check the branch rule names); the plan's runner-like run passed all seven checks in 150 s. The spec's `## Checks` keeps `codex/tests` out of `checks` and in CI from this phase, so the workflow runs seven commands.
- **Findings that changed something:** none after the build. Gate round 1 incomplete (`e980a39b`: `docs/GLOSSARY.md` not read), round 2 (`95cefa03`) passed; Codex lap 1 ready with no finding.
- **Findings the user chose to leave unfixed:** none. The workflow's first hosted run is unverified: the plan puts a draft PR with one passing `checks` run in the release's by-hand plan, before the branch rule requires `checks`. No known-issue line was made for it.

## docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md

- **Built:** `README.md` (64 lines: slogan `Builder of worlds, devourer of tokens`, what AMC is, how a deliverable runs, needs, install and first run for both editions, the eight `/amc:` commands, `$amc:intake`, licence and links) and `CONTRIBUTING.md` (23 lines: issues and PRs welcome, the owner decides, accepted work is rebuilt through AMC's process, each edition's area, checks per the workflow and `AGENTS.md` → `## Commands`). Merged by `5e5aef3c`.
- **Why:** the spec's README and the contributing decision (intake Q9); the plugin validation's `README_MISSING` and `LICENSE_MISSING` go away with `LICENSE`.
- **Findings that changed something:** L1-1 (minor, `README.md:6`): the introduction gave the Claude edition's roles (Claude builds, Codex reviews) as all of AMC's. Fixed in `cc351ed0` by naming each edition's roles; gate round 2 (`d943c1f9`) and Codex lap 2 resolved it. At the brief stage, G1-1 and G1-2 (below, briefs set).
- **Findings the user chose to leave unfixed:** none.

## Before this phase

Not phase 1; nothing to report.

## User decisions, in order (words in the commit bodies and decision records)

- **Plan approval (`e68bc1bc`, record `09676702`).** The user approved the plan in plan mode (answer: "Implement the following plan:", carrying the approval brief). Terms: 2 of 5 plan laps used, both findings fixed, 0 high, 0 medium, 4 low, 2 none risks, no mitigation, no spec change. Choices offered and kept: Covenant 3.0 with GitHub's reporting channel (the owner could choose 2.1 or another channel); CI installs Codex though no check needs it, as the spec's phase line says. Approval permits the briefs stage only; nothing goes to GitHub. The two open issues (C19, C20) were put off to the merge stage, as the approval said.
- **Briefs approval (`c5d2a722`, "briefs phase 2: approved after review").** The commit has no question or answer text; the record is the commit. 4 of 5 briefs laps used, last verdict ready, no gate note open.
- **Wave 1 approval (`906b0ce4`).** "Continue (Recommended)": the three briefs' tests and the six checks pass on the merged branch; each brief used 1 of 5 laps, ready with no finding. Wave 2 started in a fresh context.
- **Wave 2 approval (`c5ba0c4d`).** "Continue (Recommended)": README and `CONTRIBUTING.md` merged, tests and six checks pass, checker passed both rounds, lap 1 one minor finding fixed, lap 2 ready, 2 of 5 laps used, nothing open. The build stage ended; `/amc:pbbm` runs the merge stage.
- **C19 (`4f4d009a`, record `SD/decisions/20261203T122223Z-merge-phase-2-candidate-c19-phase-3-covers-untracked-paths.md`).** Asked what to do about the leak check passing on a path git does not track (`0 files, 0 hits`, exit 0, reproduced that day). Answer: "Phase 3 covers it (Recommended)". Terms: one line is added to phase 3's grep-script design in the spec, committed as a change the user approved (the spec edit is in `3208a2d1`, the answer in `4f4d009a`), no known-issue line.
- **C20 (`4ff9ff1e`, record `SD/decisions/20261203T122223Z-merge-phase-2-candidate-c20-vulnerability-reporting-open-until-by-hand-step.md`).** Asked what to do about private vulnerability reporting being off on today's repo while `SECURITY.md` and the code of conduct point to it. Answer: "Leave open until by-hand step (Recommended)". Terms: a known-issue line that names the by-hand step; the line is removed when the step turns it on for the public repo before the first push.
- No `## User decision` section exists in any phase 2 lap file or gate record: the user chose no extra lap or attempt, accepted no finding or checker note, and left no finding unfixed in the review stages.

## Changes to the approved documents

- **Spec, phase leak-check-rework (merge stage, C19; spec edit in `3208a2d1`, user approval in `4f4d009a`, gate round 8 of `SD/gates/spec.md`, pass, send-backs 0 of 2).** In `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints`, the grep script's design gained: "it never passes silently on a path git does not track: it fails or says so in its output", with the decision record cited by path. The user approved it (C19 answer above). The checker found the words match the approved line, no other meaning changed (one re-wrapped line), no home path, name or email, spec 359 lines within its cap of 401.
- **Plan and briefs:** the plan changed only by minor fixes after lap 1 (`25ea53f2`), below. No spec change was proposed by the plan.
- **Proposals list:** one line added, 2026-12-03: pin the CI workflow's actions by commit SHA, not by major tag (not asked for by the spec or intake).

## Known issues

- **Added by this phase:** one line in `docs/KNOWN-ISSUES.md` (C20, commits `4ff9ff1e` and `cd14d324`, dated 2026-12-03), decision record `SD/decisions/20261203T122223Z-merge-phase-2-candidate-c20-vulnerability-reporting-open-until-by-hand-step.md`. In practice: until the release's by-hand step turns private vulnerability reporting on for the public repo (before the first push), `SECURITY.md` and the code of conduct point to a channel that does not exist, so there is no private way to report. The line is removed when the step is done. The second commit rewrote the line's issue part to quote the decision record's words, after `issues --base main` failed on it.
- **C19:** decided, not a known issue: phase 3 covers it through the spec line above; no line was added. Until phase 3 replaces `tools/leak_check.py`, the script still passes an untracked path; phase 2's tests assert the file count to work around it.
- **C20:** decided, left open as the known issue above.
- No other candidate of this phase is undecided.

## Extra review laps

None. Every subject stayed within the limit of 5 laps; the user chose no lap beyond it.

## Review coverage

All reviews by Codex (lap files under `SD/reviews/phase-2/`). A lap counts as one review.

| Subject | Laps | Last verdict |
|---|---|---|
| plan | 2 | ready (lap 1 ready with edits: L1-1 PR checkbox wording, L1-2 draft-PR item in the by-hand plan; both fixed in `eef9e683`, resolved at lap 2) |
| briefs, as a set | 4 | ready (lap 1 not ready: L1-1, L1-2, L1-3 blocking, tests too weak; lap 2 not ready: L1-2 not resolved; laps 3 and 4 ready) |
| add-the-licence-code-owners-security-policy-and-code-of-conduct | 1 | ready |
| add-the-issue-forms-and-pr-checklist | 1 | ready |
| add-the-ci-workflow | 1 | ready |
| write-the-readme-and-contributing-guide | 2 | ready (lap 1 ready with edits: L1-1) |

Pre-review gates: the plan passed round 1 and round 2; the risk report passed round 2 after G1-1 (minor: the tool-facts date in section 6 was the first block's only), fixed. The spec gate round 8 passed (above).

### Findings that changed something at the plan and briefs stages

- **Plan:** L1-1 and L1-2, fixed in `eef9e683`, as in the table. The risk report's G1-1 fixed in `78e094c5`'s round.
- **Briefs set:** lap 1's three blocking findings were test weaknesses: L1-1 the CI brief's test accepted a workflow with no checkout, Node or `TMPDIR` step; L1-2 the issue-forms brief's test accepted forms of one markdown element; L1-3 the README brief's test accepted an empty `CONTRIBUTING.md` and no install commands. Fixed in `6463e5b6`, `784a6eb5`, `8afb6218`; L1-1 and L1-3 resolved at lap 2. L1-2 was not resolved at lap 2 (labels and notices unchecked), fixed again in `d27f8fa0`, resolved at lap 3. Gate minor notes fixed with them: the CI brief's G1-1 and the issue-forms brief's G1-1 (both cited the plan by line numbers), the README brief's G1-1 (the test's scratch folder was never created) and G1-2 (an instruction relied on a file outside `depends_on`). The issue-forms brief's G3-1 (the test rejected an apostrophe anywhere in the PR template) was fixed in `d572e426` after lap 3 and checked by lap 4.
- **Left unfixed by the user at any stage:** none.

## Candidate issues recorded by AMC runs (not decided here)

AMC notes were added in `7bdd4b14`, `ae5ad59f` and `4f4d009a` (the builder's placeholder report; the builder removed the test's probe folder); they are in the project's AMC notes, not repeated here.
