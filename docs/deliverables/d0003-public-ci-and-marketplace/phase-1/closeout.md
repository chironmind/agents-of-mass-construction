---
type: closeout
summary: Phase 1 (agent-rules) delivered the run boundary (test TMPDIR in the project, Claude's usage windows unknown, no status-line write), conventions over existing code, intake's resemble-a-repo question, the issue route at the merge stop, the designer's files in the project and the briefs stage's Codex brief step; 11 briefs built and merged, the Codex brief approved but not built; no known issue added.
phase: 1
---

# Phase 1 closeout

Every brief below passed the pre-review gate and Codex review within the 5-lap limit; none needed an extra lap. The user left no finding unfixed anywhere in the phase. No `## User decision` section exists in any lap file or gate record (`supporting/reviews/`, `supporting/gates/`); every user decision below is from a commit body or a decision record. `docs/PROPOSALS.md` is unchanged by the phase. The plan's `### Wording for the maintainer` (charter RULE-28 and RULE-30 in `common/CHARTER.md` and `claude/CHARTER.md`) was applied at the merge stage, at the maintainer's word, in c95f7b0 (decision record `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T001128Z-merge-phase-1-charter-wording.md`, ab8c5d7); 038dae2 later rewrapped one `common/CHARTER.md` RULE-30 line, whitespace only.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/test-temp-folder-in-project.md

- **Built:** `common/tests/test_amc_check.py`: the "No repository yet" status test sets `GIT_CEILING_DIRECTORIES` so it passes with `TMPDIR` inside a repo and in CI; two new TempCommand tests (a temp folder missing its `.gitignore` gets one; a worktree's temp folder passes `git check-ignore`). `tools/test_backlog.py` and `AGENTS.md` → "Commands" now say to run each suite with `TMPDIR` set to a `<check> temp` folder. Proved on git 2.43.0 and on the local git 2.56.1 build (the risk report's mitigation).
- **Why:** run boundary (spec → `### Run boundaries`, B16): AMC's own suite failed with `TMPDIR` in the project, and every later brief needs the common suite to pass.
- **Findings that changed something:** brief gate round 1: G1-1 (the test ended in `rm -rf`, which the gate refuses), G1-2 (the test passed once item 1 alone was done), G1-3, G1-4 (minor): fixed in the brief. Lap 1 L1-1 (minor, confirmed regression in test isolation: the ceiling patch outlived the test and restored stale `AMC_*` overrides) and gate note G2-1 (the same problem): fixed with a `with` block around the test body; lap 2 resolved it.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md

- **Built:** setup's `statusLine` write and Claude's usage readings are gone. `claude/scripts/amc_statusline.py` and its test deleted; `claude/scripts/amc_host.py` drops the snapshot reads and the Claude maxima; `budget` prints `unknown: claude_five_hour (not read); claude_weekly (not read)` (Claude's windows unknown, exit 0, ledger still appended); `status` reports `codex_weekly` only; `claude/defaults.json` loses the three unread keys.
- **Why:** intake Q9 (user: "I'm thinking 3 as users may not want an open source plugin to do this to their session"): the spec reads it as dropping the write; it also fixes B38 (the status line following the last checkout).
- **Findings that changed something:** brief gate G1-1, G1-2 (minor) and lap 1 of the brief set L1-2 (the leftover check against the tests that assert removed names are gone): fixed in the brief. Lap 1 L1-1 (minor): a suffix on the partial-fit `budget` output could never print; removed, lap 2 resolved it. Brief gate round 3's note (a Claude-role record's `readings` holds only the windows read) fixed in ad170e7 and resolved at that round.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md

- **Built:** `claude/templates/progress.html` `WINDOWS` keeps `codex_weekly` only; `claude/tests/test_host_layer.py` asserts both Claude labels are gone and checks the `WINDOWS` line directly.
- **Why:** with Claude's windows unknown, a meter for them shows nothing true (spec → `## Phases`, agent-rules).
- **Findings that changed something:** gate G1-1 (wrong line ranges in the brief) fixed; brief-set lap 1 L1-2 (assertions only needed the two labels) and L1-4 (minor: run all six spec checks) and lap 2 L2-2 (the test command passed without removing either meter; a direct `WINDOWS` check added) fixed in the brief. The build's lap 1: no findings.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md

- **Built:** `common/reference/stage-common.md` → `## Run boundary` (agents', scripts' and tests' writes stay in the project, nothing under `/tmp`; every test run and check sets `TMPDIR` to the test temp folder; the outside-project reads list; installed tools allowed); `build.md` → "Waves" and `merge.md` → "Checks on the phase branch" give the temp folder; new `RunBoundary` tests in `common/tests/test_common_layer.py`.
- **Why:** run boundary (B16; spec → `### Run boundaries`, with the user's scope for candidate C1: agents' writes only).
- **Findings that changed something:** gate G1-1, G1-2 (the reads list omitted the `statusLine` read) and brief-set lap 1 L1-1 (blocking: the reads list conflicted with the briefs that need those reads; this brief now carries the plan's full list as the authoritative one) and L1-3 (blocking: `-k RunBoundary` exits 0 when the class is missing; the test now requires the class by name): fixed in the brief. The build's lap 1: no findings.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/plugin-glossary-terms.md

- **Built:** `common/GLOSSARY.md`: "usage gate" (the usage windows the edition's addendum names, any unreadable reported unknown) and "maintainer notes" (the issue route offers them) reworded; new rows "run boundary", "test temp folder", "issue route", "Codex brief".
- **Why:** the plan's glossary row; the other briefs use these terms.
- **Findings that changed something:** gate G1-1 (the test asserted a few tokens per row) and brief-set lap 1 L1-1 (the "run boundary" row defers to the authoritative reads list): fixed in the brief. The build's lap 1: no findings.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md

- **Built:** `claude/reference/host-claude.md` → "Usage" (Claude's windows unknown, nothing written; once per run a notice when the user's `statusLine` names `amc_statusline.py`; AMC changes neither the key nor `~/.claude/amc-usage.json`); `common/reference/session.md`, `claude/AGENTS.md` → "Layout", `claude/GLOSSARY.md` ("status line" entry), `CLAUDE.md` lose their status-line mentions; the B38 known issue is removed from `docs/KNOWN-ISSUES.md`.
- **Why:** the texts must match row 1's code; B38 no longer exists once the script and the write are gone.
- **Findings that changed something:** gate G1-1 (blocking: apostrophes broke the shell-quoted test), G1-2, G1-3 (minor), brief-set lap 1 L1-2 (leftover check): fixed in the brief. Gate note G1-1 on the build (a second blank line left in `docs/KNOWN-ISSUES.md`): fixed; lap 2 reviewed the fix, no findings.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md

- **Built:** `claude/agents/amc-builder.md`, `amc-writer.md`, `amc-scout.md`: `TMPDIR` is the test temp folder the task gives; follow the spec, guide files, linters and checks, existing code is to fit with, not copy; a poor pattern goes on a `proposal:` line (builder) or to `docs/PROPOSALS.md` (writer); nothing outside the project is read or run but installed tools and what the task gives; the scout runs no suite. `common/reference/stages/build.md` sends each `proposal:` line to `docs/PROPOSALS.md`.
- **Why:** no carry-over (B85; spec → `### No carry-over`, intake Q10) and the run boundary.
- **Findings that changed something:** gate G1-1 to G1-3 (minor: the test asserted too little, a writer assertion could already pass, a pinned test not named): fixed in the brief. The build's lap 1: no findings.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md

- **Built:** `common/reference/stages/intake.md` → "The interview" always asks once whether the project should resemble an existing repo, and reads only a repo the answer names; `common/templates/spec.md` `## Decisions` has `- Resembles: <repo by path, or none> (intake Q<n>)`; `common/tests/test_common_layer.py` pins both.
- **Why:** no carry-over (B85, intake Q10, Q11).
- **Findings that changed something:** gate G1-1 to G1-3 (minor: unasserted items, wrong line numbers, "interview record" for the defined "intake record"): fixed in the brief. Brief-set lap 1 L1-3 (blocking: the `-k` run exits 0 when the class is missing): the `test` now requires its new class by name (6607120). The build's lap 1: no findings.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md

- **Built:** `common/reference/stages/briefs.md`: in AMC's own repo (`common/CHARTER.md` starts with `# AMC charter`) the "Draft" step also drafts the phase's Codex brief beside the briefs, outside the table, as `<deliverable-root>/phase-<N>/codex-brief.md`; its gate subject is `phase-<N>/brief/codex-brief`, its frontmatter is checked against the Codex edition's model list, it is approved with the set, and "Finishing" waits for it to be approved.
- **Why:** candidate C2: the briefs stage had no such step, so a phase's Codex brief existed only because a plan said so. The user chose to fix it in phase 1.
- **Findings that changed something:** brief gate G1-1 (blocking: an assert required the word "Inputs" inside the section), G1-2, G1-3 and gate round 2's G2-1 (minor): fixed. Build lap 1 (not ready): L1-1, L1-2 (blocking) and gate notes G1-1, G1-2 (the approval question names a Codex brief other projects lack; the gate subject unnamed): fixed. Lap 2 (not ready): L2-1 (blocking: "Finishing" checked that the file exists, not that it is approved) fixed; L1-2 settled by the user's decision (below). Lap 3 ready.
- **Findings the user chose to leave unfixed:** none. The user decided L1-2 by correcting the brief, not by accepting it: asked "How should L1-2 be settled?", answer "Correct the brief (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T203459Z-build-phase-1-codex-brief-gate-subject.md`, commit df154b7): the brief's clause became "its gate subject is `phase-<N>/brief/codex-brief`". The options not taken were a new subject `phase-<N>/codex-brief` (touching `stage-common.md`) and accepting it with a known-issues line.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/designer-files-in-project.md

- **Built:** `claude/agents/amc-designer.md`: each task gives a project folder (`<check> temp --label design`) that the designer authors in, `read`s into (`out_dir`) and publishes from; nothing under `/tmp`, the scratchpad included; a call that would ask the user is neither answered nor routed around and ends in `unavailable: <call and message>`. `claude/reference/host-claude-intake.md` → "Design" gives each designer that folder and records `unavailable:`; `claude/reference/host-claude.md` → "Scratch": no agent uses the scratchpad; `DesignerFilesInProject` tests.
- **Why:** run boundary (B16): the designer was the one agent still writing under the scratchpad.
- **Findings that changed something:** gate G1-1, G1-2 (minor: unasserted items; line numbers that wave 3 shifts) fixed in the brief; brief-set lap 1 L1-3 (blocking: the `-k` run exits 0 when the class is missing; the `test` now requires its new class by name, 15f24d4); brief-set lap 2 L2-1 (blocking: the leftover check and the required negative asserts contradicted) fixed. The build's gate round 1 was incomplete and raised no notes; round 2 passed; lap 1: no findings.
- **Findings the user chose to leave unfixed:** none. The Artifact behaviour is unprobed by the user's plan approval (see Changes to the approved documents, plan approval); the first design stage is the probe.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/issue-route-at-merge.md

- **Built:** `common/reference/stages/merge.md`: new `## Issue route` (runs only with `merge` in `stops`): the phase's new maintainer notes are offered once (file none, all or some); in AMC's own repo each picked note becomes a backlog entry on the phase branch; in another project a writer drafts each as a GitHub issue with none of the project's names, paths or people, shown word for word in the merge question, and after the merge `gh issue create -R chironmind/agents-of-mass-construction … -l bug` files it. A phase-branch commit after all checks passed reruns them all, and `checks` run on main after the issue route's commit (candidate C3). Tests assert text only; none runs `gh`.
- **Why:** issue route (B80; spec → `### Issue route`, intake Q7).
- **Findings that changed something:** gate G1-1 to G1-5 (minor) fixed in the brief; brief-set lap 1 L1-3 (the test command passes with the class missing) fixed. The build's gate note G1-1 (the "Merge" section never pointed to the filing steps) fixed; lap 2 reviewed it, no findings.
- **Findings the user chose to leave unfixed:** none

## docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md

- **Built:** not built. Codex builds it itself once phase 1 merges: `status: approved`, `model: gpt-6.1-sol`, `effort: medium`, files under `codex/`. It covers the run boundary, the reads list and conventions over existing code in Codex's agent files (its builder's `proposal:` line, its scout running no suite) and its host's "Ask" and builder hand-in carrying the pick question and the test temp folder; the `AgentRules` class is its test. Claude did not edit `codex/`.
- **Why:** each phase has a Codex brief so the two editions differ on main by at most one phase (spec → `### Phases and Codex's half`; intake Q3, Q4).
- **Findings that changed something:** gate G1-1 to G1-4 (minor: a wrong line range in `amc-scout.md`, a `rm` step, a wrong paragraph reference, unasserted items): fixed. Brief-set lap 1 L1-3 (blocking: the `-k` run exits 0 when the class is missing): its `test` now requires its new class by name (e735e48). Its format was the user's decision (below).
- **Findings the user chose to leave unfixed:** none

## Before this phase

- **Spec stage.** Three Codex laps of 5, no extra lap. Lap 1 not ready: L1-1 (blocking: the run-boundary rule forbade reading AMC's own files and the inputs the owner allowed) and L1-2 (minor: the risk report's advice to split briefs conflicted with their shared files), both fixed, lap 2 ready; lap 3 reviewed the fix of gate note G4-1 and was ready. The spec's gate took 5 rounds (G1-1 to G1-6 and G4-1, all minor, fixed); the risk report's gate 3 rounds (G1-1 to G1-3, G2-1, minor, fixed). Risk report: two medium sections, both mitigated in the spec. The user approved it ("Approve the spec", spec approval record `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T052623Z-spec-approval.md`, commit d546356), which confirmed the spec's reading of intake Q9 as option 3 (drop the `statusLine` write; Claude's windows always unknown) and accepted the applied mitigations; none dropped.
- **Candidate C1 (the run boundary's scope).** Asked at spec gate round 4 whether Claude Code's and Codex's own writes count; the user answered "Agents' writes only (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md`). Fixed within scope in the spec and `docs/GLOSSARY.md`; the plan scopes the rule the same way. Resolved.
- **Public CI fixed by hand.** The plan stage found neither fix done; the user answered "I thought we were going to go through it together, so yes stop but let's get to the bottom of this" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T080115Z-plan-phase-1-public-ci-not-fixed.md`, commit 2e49e5b). Then, on main: B119 fixed by Codex (a024b72, from the handover in a4aff03; the cause was git 2.54's default maintenance strategy having no gc task, reproduced on a local git 2.56.1, and the user chose "Build git 2.56.1 and run it"); B122: the user chose a PR test, then re-registering the workflow (20743c3, no effect), and the cause was Actions waiting to be enabled on the Actions tab, which the user did (4a20c3a); PR #1's check then passed. 2714f9e removed both backlog entries and planned the deliverable's six entries.

## Changes to the approved documents

- **Plan approval.** `plan phase 1: approved by user` (bc7f491), by plan mode's dialog, answer "Implement the following plan:". Terms: the plan, its one glossary change (below), the risk mitigations (size split of brief 1; `gh` text-only tests; row 1's proof on both gits; none dropped), and the unprobed Artifact behaviour for the designer, accepted ("the first real design stage is the probe"). Plan review: 4 Codex laps of 5; lap 1 not ready (L1-1 to L1-4 blocking, L1-5 minor), lap 2 ready with edits (L2-1), lap 3 not ready (L3-1 blocking: "read nothing outside the project" forbade installed tools), lap 4 ready; all fixed.
- **Spec change (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md`, one change, applied at the plan approval):** `docs/GLOSSARY.md` row "window meters": now "The progress page's usage meters: Codex's weekly window only, from d0003's phase agent-rules (d0003 intake Q9); before it, also Claude's 5-hour and weekly windows (d0001 intake Q11)." Two earlier proposed changes (the designer's `/tmp` exception) were withdrawn after lap 1's L1-1. `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` and `docs/deliverables/d0003-public-ci-and-marketplace/risks.md` are unchanged since the spec approval.
- **Small correction at the plan gate (c48fc7b):** the row "test temp folder" added to `docs/GLOSSARY.md`; a term the plan introduced and the gate found undefined.
- **Small correction at the briefs stage (9d32088):** the plan's `### Lines that stay` lets a row's own tests keep the removed names they assert gone (lap 1 L1-2); two bullets and two paragraphs joined to stay at the 300-line cap.
- **Codex brief format (decision 20261206T144315Z):** asked which format the Codex brief takes; answer "Brief template (Recommended)": `type: brief`, wave 1, a Codex model and effort, `codex/` files and a `codex/tests` command; its gate checks the frontmatter against the Codex edition's model list.
- **Approved change to a brief (df154b7):** codex-brief-step's gate-subject clause corrected, see its entry.
- **Wave approvals** (each "Continue (Recommended)"): wave 1 (1f49e5b), wave 2 (067331f), wave 3 (978a3c5), wave 4 to the merge stage (332b059). No wave reported a candidate issue.
- **Merge stage:** the user's answer on C4 (65baadb), below. Candidate C5 was measured, not asked.
- **Charter wording (c95f7b0):** asked how to handle the plan's `### Wording for the maintainer` (charter RULE-28 and RULE-30 in `claude/CHARTER.md` and `common/CHARTER.md`), not yet applied; answer "Apply all four now (Recommended)": a writer put the plan's exact wording into both charters, changing nothing else (decision record `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T001128Z-merge-phase-1-charter-wording.md`, commit ab8c5d7).
- **Small correction at the merge stage (038dae2):** rewrapped `common/CHARTER.md` RULE-30 to the file's line width (c95f7b0 left one 147-character line; the file's others are at most 98); whitespace and line breaks only.

## Known issues

- **Added by the phase to `docs/KNOWN-ISSUES.md`:** none.
- **Removed:** the 2026-11-20 B38 line (the user status line follows the last checkout that ran AMC, `claude/scripts/amc_statusline.py` `--install`), by claude-usage-windows-text (e0d29de): the script and the `statusLine` write no longer exist, so it is resolved by the phase. The second commit (bb85c46) only removed a stray blank line left by that deletion.
- **C2** (the briefs stage had no Codex-brief step): resolved. Fixed within scope in row codex-brief-step; the user chose "Fix it in phase 1 (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T134746Z-plan-phase-1-candidate-c2-codex-brief-step.md`).
- **C3** (the issue route's commit on main ran no checks): resolved. Fixed within scope in row issue-route-at-merge (`checks` rerun on main after that commit); no decision record, no question asked. Untested in another project; worth revisiting when the issue route is first used there.
- **C4** (the plan sat at exactly 300 lines): resolved by the user's answer at the merge stage, "Close it (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T232833Z-merge-phase-1-candidate-c4-plan-at-cap.md`, commit 65baadb): every brief is merged and an approved plan is not edited again. No known-issues line.
- **C5** (`codex/tests` untested with `TMPDIR` inside the repo): resolved by measurement, no decision record: 315 tests OK with `TMPDIR` in a `<check> temp` folder, on git 2.43.0 and on the local git 2.56.1 build, about 2.5 minutes each.
- **Not issues but open by the user's acceptance:** the designer's Artifact behaviour is unprobed (plan approval); CI's Claude Code 2.1.333 against this machine's 2.1.337 is unproved until the first CI run after the owner pushes main; its bump is scheduled for phase marketplace's release re-check, by the mitigation "the release re-check bumps the pin" that the spec approval accepted (spec approval record `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T052623Z-spec-approval.md` → "Risk mitigations applied"; none dropped). The plan approval (bc7f491) accepted only the "unproved" part.
- **Maintainer note:** `docs/supporting/amc-notes.md` gained one line at the merge stage (00c53cd): the session had no Artifact or ArtifactData tools and used the claude-artifacts MCP tools for the progress page. It is a note for the maintainer, not a known issue.

## Extra review laps

none. The most laps any subject used: plan 4, codex-brief-step 3, brief set 3, spec 3; the limit of 5 was never exceeded.
