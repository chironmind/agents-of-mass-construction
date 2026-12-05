---
type: closeout
summary: Phase 1 (personal-data) delivered tools/leak_check.py with its rewrite mode and cleaned every tracked file it flagged (whole repo 3388 files, 0 hits); 9 briefs in 5 waves, no extra lap; five known issues, and the user's merge-stage answer adds phase 3 to fix phase 1's code (merging phase 1 awaits its own approval).
phase: 1
---

# Phase 1 closeout

Shorthand: `SD/` = `docs/deliverables/d0002-release-4-open-source/supporting/`; a decision record is `SD/decisions/<id>.md`, a lap file `SD/reviews/phase-1/...`, a gate record `SD/gates/phase-1/...`. A hash is a commit on `amc/d0002/phase-1`. Ids: `L<k>-<n>` review finding of lap k, `G<r>-<n>` checker note of gate round r. Laps used by each brief are of 5 allowed. The phase's end state: the whole repo passes the leak check (3388 files, 0 hits; main had 6,141 hit lines), the six checks pass (common/tests 137, claude/tests 57, tools 48, `tools/backlog.py check` 89 entries 0 errors, `claude plugin validate claude` with warnings only, `tools/leak_check.py` 3396 files 0 hits), `codex/` is untouched.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md

- **Built:** `tools/leak_check.py` and `tools/test_leak_check.py` (19 tests): committed patterns (home path, transcript folder, email), run-time names from the private list (user name, other projects' folders, never-flag and always-flag names, matched ignoring case), output that never shows matched text, exit 0, 1 or 2. Build commit `db7b894a`, fix `50c99d9c`.
- **Why:** The spec's lasting leak check, which every later brief's test runs and CI will run (spec → `## Goals`, `## Constraints`).
- **Findings that changed something:**
  - Briefs stage: gate G1-1 (blocking, the `test` ended in a removal), fixed, resolved in gate round 2 of `SD/gates/phase-1/brief/build-the-leak-check.md`.
  - L1-1 (blocking): a private-list error printed a path holding a project name or the home path. Fixed in `50c99d9c`: errors name no path for an explicit list, a fixed `~/` path for the default; gate round 2 resolved.
  - L1-2 (minor): tests took the expected email domains from the code. Fixed in `50c99d9c`: the tests list the six domains themselves.
  - Change approved by the user, candidate C10 (`bf5f76d5`, `SD/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md`): an explicit `--private-list FILE` that is missing or unreadable is exit 2; a missing default stays committed-patterns-only. Built in `50c99d9c`; plan and brief changed (gates `phase-1/plan` rounds 6-7, `phase-1/brief/build-the-leak-check` round 4).
  - Gate (2 rounds) raised no note; its answer on speed: the whole-repo run takes 7.0 s against the plan's 2.1 s, no limit in plan or spec.
  - Lap 2 ready (2 laps).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md

- **Built:** `--rewrite` and `--labels` in `tools/leak_check.py`: rules 1-5 (link to relative path, home to `~`, user name to `user`, names to labels), rule 6 rename by `git mv`, a labels file it only reads, the rescan; `tools/test_leak_rewrite.py` (15 tests, synthetic temp git repo). Build commit `9b90513a`; fixes `b1d22933`, `7d6e414d`.
- **Why:** The cleanup briefs need an in-place rewrite that keeps every record and link; a hand rewrite of 568 files is not reliable.
- **Findings that changed something:**
  - Briefs stage: gate G1-1 (blocking, the `test` passed before the build) and G1-2 (minor, `rm` inside the `test`), both resolved in round 2.
  - L1-1 (blocking): an absolute PATH became a `~` path git cannot select, so a rewrite could exit 0 with hits left. Fixed in `b1d22933`: each PATH made repo-relative first.
  - L1-2 (blocking): rule 1 broke a link to a file rule 6 renames. Fixed in `b1d22933`.
  - L1-3 (minor) with gate note G1-1 (the same defect): a home path followed by `.`, `-` or `_` was not rewritten. Fixed in `b1d22933`.
  - L2-1 (blocking): rules 2-5 relabelled a relative link rule 1 had settled. Fixed in `7d6e414d`; lap 3 ready (3 laps).
- **Findings the user chose to leave unfixed:** no review finding. Three candidate issues (C11, C12, C13) the user left open; see `## Known issues`.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md

- **Built:** the rewrite writes the labels file itself (`project-a`, `project-b`, ... in `sorted()` order, temp file then `os.link` or `os.replace` under an `flock`) and refuses, exit 1 with nothing written, a rewrite that breaks a relative markdown link; prints `labels:` and `links:` summaries; tests replace brief 2's no-label case. Build commit `ae66217b`; fixes `7c8ac57b`, `c56dfc8f`, `dcc467a9`.
- **Why:** Waves 4 and 5 run the rewrite in parallel, so one label per name must be kept without a hand-written file, and the spec asks every rewrite brief to check links before and after.
- **Findings that changed something:**
  - Briefs stage: gate G1-1 (a "no label reused" line contradicted the shared folder label) and G1-2 (exit 2 for an unwritable labels folder or lock), both minor, resolved in round 2; candidate C7 fixed within scope through G1-2.
  - L1-1 (blocking): a link to a folder that untracked files keep was reported broken. Fixed in `7c8ac57b`.
  - L1-2 (minor): labels went out in lower-case order, not `sorted()` of the names. Fixed in `c56dfc8f`.
  - L2-1 (minor): names sharing a folder's label were labelled after the independent ones. Fixed in `dcc467a9`; lap 3 ready (3 laps).
- **Findings the user chose to leave unfixed:** no review finding. Candidate C14 left open; see `## Known issues`.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md

- **Built:** the rewrite over `docs/supporting/codex-plugin/` (110 files at the plan's base), commit `b07fa780`; one whole two-word name replaced by its label in `59bc25c7`.
- **Why:** Records stay, rewritten in place (spec → `## Goals`); this folder was the largest area (1239 hit lines).
- **Findings that changed something:**
  - Briefs stage: gate G1-1 (blocking, `TMPDIR` inside the repo) resolved; briefs lap L1-1 (minor, the link-preservation test compared nothing), fixed by a per-file link comparison against the base tree in every cleanup brief; candidate C8 fixed within scope.
  - Build gate (2 rounds) and lap 1: no finding; the one two-word leftover was fixed by the scripted-fix answer below (`59bc25c7`), lap 2 ready (2 laps).
  - The gate and Codex read a generated swap list and a sample, not every file (user's answer, `SD/decisions/20261202T175022Z-build-phase-1-bulk-rewrites-swap-list-and-sample.md`).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md

- **Built:** the rewrite over d0001's records (175 files, 491 hit lines at the base), commit `5af05a09`; two lines fixed in `6d4f3263`.
- **Why:** As the codex-plugin records; 149 of its files were gate records quoting `read:` paths with the home path.
- **Findings that changed something:**
  - Briefs stage: gate G1-1 (blocking, the `test` passed before the build), G1-2, G1-3, G1-4 (minor), all resolved in round 2; briefs lap L1-1 resolved in round 3.
  - Build gate G1-1 (minor, round 1 incomplete, reran as round 2): two lines read a label then a name's second word. Fixed in `6d4f3263` by the scripted-fix answer; round 3 resolved. Laps 1 and 2 ready (2 laps).
  - The gate and Codex read the swap list and a sample (same answer as above).
- **Findings the user chose to leave unfixed:** none. Gate round 1's cut-off name pieces in this record became candidate C15, fixed in wave 5.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md

- **Built:** the rewrite over `docs/supporting/codex-usage-feedback/`, `vendor-split-codex/` and `claude-reviewer-continuity/` (152 files at the base), commit `c1c7cbe5`; leftovers fixed in `7f7abfc0` and `44bab23f`.
- **Why:** As the codex-plugin records.
- **Findings that changed something:**
  - Briefs stage: gate G1-1 (raised minor, set blocking by the orchestrator, the `test` passed before the build) resolved in round 2.
  - Build gate G1-1 (minor): 342 places read a label plus a name's second word. Fixed in `7f7abfc0` (scripted-fix answer below); round 2 resolved.
  - L2-1 (blocking): 10 leftovers behind line-number prefixes. Fixed in `44bab23f`, gate round 3; lap 3 ready (3 laps).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md

- **Built:** the rewrite over 28 other `docs/supporting/` folders, `docs/supporting/risk-check-data.md` and `docs/BACKLOG.md` (123 files at the base), with the one file rename of rule 6 and `python3 tools/backlog.py check` passing, commit `8d830955`; leftovers fixed in `197b94ca`, `cb1c5f4f`.
- **Why:** As the codex-plugin records; the backlog's quotes keep their cited sources rewritten alike.
- **Findings that changed something:**
  - Briefs stage: gate G1-1 (a backlog-diff step the plan does not name) and G1-2 (`TMPDIR` not a folder per run), both minor, resolved in round 2; briefs lap L1-2 resolved by dropping the backlog-diff step.
  - Build gate (4 rounds; round 1 incomplete, reran as round 2): G1-1 (three label-plus-second-word lines), G2-1 (compound names keep a tail), G2-2 (five whole two-word names), all minor, fixed in `197b94ca`; G3-1 (two names collapsed to one label on one line), fixed in `cb1c5f4f`, round 4 resolved.
  - L1-1 (minor): a summary line implied the wrong project for a label. Fixed in `197b94ca`; laps 2 and 3 ready (3 laps).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-four-claude-edition-lines.md

- **Built:** the rewrite on `claude/AGENTS.md`, `claude/scripts/amc_host.py`, `claude/tests/test_host_layer.py` and `claude/tests/test_usage.py` (the spec's four lines), and the by-hand rename of the one test the rewrite misses; commit `8efa662d`.
- **Why:** The spec names these four lines in the Claude edition; they are plugin code, not records.
- **Findings that changed something:** briefs stage: gate G1-1 (minor, the `test` did not run the spec's checks) resolved in round 2. The name-matching change below also reached this brief. Build gate round 1 pass with no note; lap 1 ready, no finding (1 lap).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-1/wave-5/clean-this-deliverables-records-and-check-the-whole-repo.md

- **Built:** the rewrite over this deliverable's records, `docs/supporting/`, d0001's records and the backlog; the never-flag word replaced by its label in the records that named it; two-word leftovers, compound tails and cut-off name pieces replaced by script (labels read from the labels file at run time); then `python3 tools/leak_check.py` on the whole repo, exit 0 with `run-time names: read`. Commits `06f977eb`, hand edits `efb379d1`, fix `33b9fd0d`.
- **Why:** The spec's phase end: the check passes on the whole repo, so the public snapshot holds no personal data (spec → `## Phases`).
- **Findings that changed something:**
  - Briefs stage: the orchestrator's note O1-1 (the rewrite ran before the scans, so they passed on the unbuilt tree), fixed in round 2; candidate C9 fixed within scope. Two changes approved by the user (see `## Changes to the approved documents`): the leftover step (`5715bd44`) and four hand edits (`d6c66576`).
  - The `test` first failed on 4 made-up example paths quoted in wave 2's records (candidate C17); the user allowed 4 hand edits and a fresh builder made them in `efb379d1`.
  - Build gate: round 1 incomplete (reads missing, no note), round 2 and round 3 pass, no note. L1-1 (minor): a placeholder still followed by a project name's second word. Fixed in `33b9fd0d`, gate round 3; lap 2 ready (2 laps).
  - Two checker replies quoted name pieces or the flagged placeholder path; the session cleaned those two gate rounds with the rewrite before committing and noted each edit in its round.
- **Findings the user chose to leave unfixed:** none.

## Before this phase

- Spec stage, 3 Codex laps (under the user's one-run allowance exception, `SD/decisions/20261201T230234Z-spec-codex-allowance-exception.md`): lap 1 not ready, L1-1 (exemption rule for ordinary-word folder names), L1-2 (leak check start), L1-3 (CodeQL owner), all blocking, fixed in `36caf5a8` with four user decisions; lap 2 ready with edits, L2-1 (minor, before-slash example missing), fixed in `84b69c2f`; lap 3 ready, no finding. Lap files `SD/reviews/spec/lap-1.md` to `lap-3.md`. Nothing left unfixed.
- Spec gate (`SD/gates/spec.md`, 6 rounds at the spec stage): G1-1 to G1-5 minor and G4-1 minor, all fixed. Spec risk report gate (`SD/gates/spec/risks.md`, 2 rounds): G1-1 blocking (the report named another project), G1-2, G1-3 minor, all fixed. Two medium risks, mitigations applied (`16898381`).
- User decisions at the spec stage: private list kept outside the repo (answer "Private list", `SD/decisions/20261201T232058Z-spec-leak-check-private-list.md`); leak check built first, each cleanup brief tests its own files, the whole repo at the phase's end (answer "Own area, then whole", `...232219Z-spec-leak-check-start.md`); CodeQL dropped (`...232241Z-spec-codeql-dropped.md`); the `codex/` constraint scoped to this deliverable after two clarifying questions (`...232717Z-spec-codex-constraint-scoped.md`); candidate C1, never-flag words flagged in path form (`...233339Z-spec-candidate-c1-path-form.md`); spec approved (`...234205Z-spec-approval.md`).
- Plan stage: 2 laps (L1-1 blocking, never-flag word left in two decision records, fixed in `c699dec4`; L1-2 blocking, email exemption wider than the proposal, fixed in `c699dec4`, `657934df`; lap 2 ready). Plan gate 7 rounds, spec-change gate 2, risk report gate 2; every note fixed. Risk check: 2 medium mitigations applied (private list written at the plan stop, brief 2 split in two). Briefs stage: 2 laps (L1-1, L1-2 minor, fixed; lap 2 ready; `SD/reviews/phase-1/briefs/`).
- User decisions at the plan stop: Codex allowance exception extended to the rest of d0002 until 2026-12-06 08:54 UTC (answer "Rest of d0002", `SD/decisions/20261202T002255Z-plan-phase-1-codex-allowance-rest-of-d0002.md`); candidate C6 left open (`...005506Z-plan-phase-1-candidate-c6-leave-open.md`); plan approved with its spec-change proposal, the user-name placeholder `user` and the label form `project-a` to `project-z`, then `project-aa` (`...012812Z-plan-phase-1-approval.md`). The private list was written outside the repo.

## Changes to the approved documents

- Spec-change proposal approved with the plan (`SD/phase-1-spec-change.md`): change 1 (spec → `## Constraints`: placeholder users `user` and `private` and the example email domains are not flagged), change 2 (run-time names skip folders starting with `.`), change 3 (`docs/GLOSSARY.md` → leak check, the same). Small corrections of `docs/GLOSSARY.md` at plan gate 1: new terms labels file and rewrite mode (`291b3a80`).
- Name matching ignores case (briefs stage, `3763e6a8`, `SD/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md`). The user first answered with doubts ("if our solution is case sensitive then it's a bad solution", and that one `AGENTS.md` line on personal data might be the easiest solution), then chose "Ignore case + list". Changed: spec → `## Constraints`, the plan, briefs 1 and 8; the private list written outside the repo.
- Candidate C10 (wave 1, `bf5f76d5`): the plan's private-list bullet and tests, and brief 1.
- Wave 4 (`6f7616de`, `5715bd44`): the scripted fix of two-word leftovers in each wave-4 brief (`SD/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md`; answer "Scripted fix per brief"), then wave 5's brief gains the leftover step and its test check (`SD/decisions/20261202T183405Z-build-phase-1-wave-5-brief-name-leftover-step.md`).
- Wave 5 (`d6c66576`): the brief allows exactly 4 hand edits of made-up example paths (`SD/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md`; answer "Allow the 4 edits"). Their text is changed to a neutral name placeholder, or a stated "full stop" after the placeholder user.
- Merge stage (`6ebd5ffb`): `python3 tools/leak_check.py` appended to the spec's frontmatter `checks` and its `## Checks` bullet, a small correction approved with the spec. Gate round 7 of `SD/gates/spec.md` passed it (`95684527`). Made; the spec's checks are now six commands.

## Decisions at the stops and the merge

- Wave stops: waves 1 to 4 approved or continued (`SD/decisions/20261202T114840Z-build-phase-1-wave-1-approved.md`, `20261202T122746Z-build-phase-1-wave-2-continue.md`, `20261202T132901Z-build-phase-1-wave-3-approved.md`, `20261202T193528Z-build-phase-1-wave-4-approved.md`); wave 5, answer "Continue" (`20261203T003236Z-build-phase-1-wave-5-stop.md`).
- Wave 4 (user answers): bulk rewrites read by swap list plus sample (`20261202T175022Z-...`); the two-word leftovers fixed by script per brief and the tool's two-word gap put on the backlog with priority Next (`20261202T182911Z-build-phase-1-backlog-two-word-gap-priority.md`; candidate C16).
- Merge stage, in the user's words ("We need a new phase that is to fix all the bad quality code that was introduced in phase 1, let's leave phase 2 to do what it is going and we'll have a phase 3 to fix all of this", `20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`): the answer adds a phase 3 (through `/amc:spec`) to fix phase 1's code and keeps phase 2 as it is. It does not approve the merge: merging phase 1 awaits its own approval at this merge stop, still to be asked. Before it the user had said "a grep followed by some rules would be able to do the same and be more reliable"; a 17-line grep script matched the 1,150-line Python check line for line (measured at the merge stage).
- Phase 3 also takes everything new that d0002 added to the backlog or known issues ("Let's add anything and everything new that made it to the backlog or into known issues to this new ohase", `20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md`): the two-word-names entry and the five known issues below. The marketplace entry ("Both plugins ready for the marketplace") stays its own deliverable, roadmap item 2 (answer "Keep it separate", `20261203T051934Z-merge-phase-1-marketplace-stays-separate.md`).
- Candidate C4 goes to phase 3 (answer "Phase 3 adds it", `20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md`): the `/amc:spec` change adds the Codex read-only sandbox probe to `claude/AGENTS.md` → "Verified tool facts". Not yet made.
- Candidate C18 (AMC's hand-ins give subagents absolute paths, so gate and review records can quote the home path) goes to phase 3 (answer "Phase 3 fixes it (Recommended)", `20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md`, `231cb04c`): the same `/amc:spec` change gives repo-relative paths in the hand-in and tells subagents to keep paths out of records. Not yet made.
- Not yet made: the `/amc:spec` change that adds phase 3 (with C4's probe and C18's hand-in fix).

## Known issues

Five lines added to `docs/KNOWN-ISSUES.md`, each by the user's recorded decision; none fixed in this phase. Phase 3 takes all five (decision `20261203T051651Z-...`).

- C6 (never-flag word in plain prose passes the check, here and in CI), `SD/decisions/20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md`. In practice: a new record naming that project in prose is not flagged; recovery is brief 9's step by hand. Revisit when people outside the owner's sessions write records.
- C11 (rewrite with a tracked file missing from disk renames partway, exit 2), `SD/decisions/20261202T120935Z-build-phase-1-c11-missing-file-left-open.md`. The user first asked whether the check was over-engineering, then chose "Leave it open". In practice: no planned run can hit it; recovery is `git checkout` of the touched files.
- C12 (absolute PATH through a symlinked folder may exit 0 with hits left; unverified), `SD/decisions/20261202T121722Z-build-phase-1-c12-symlinked-path-left-open.md`. In practice: pass repo-relative PATHs, as every cleanup brief did.
- C13 (second run relabels a link to a top-level file named after a project), `SD/decisions/20261202T122357Z-build-phase-1-c13-second-run-top-level-link-left-open.md`. In practice: no top-level file here has such a name.
- C14 (percent-encoded link target counted as not resolving), `SD/decisions/20261202T124734Z-build-phase-1-c14-percent-encoded-link-left-open-scoped.md` (the first record, `...124700Z-...`, lacks the `Scope:` line). In practice: no tracked link has one; fix the file by hand after the rescan.

Candidates decided in the phase (`SD/issue-candidates.md`), none undecided:

- C1: fixed within scope, path form (`SD/decisions/20261201T233339Z-spec-candidate-c1-path-form.md`).
- C2, C3: fixed within scope in the plan (paths repo-relative in later records; the check added to `checks` in `6ebd5ffb`); no decision needed.
- C4: phase 3 adds it (`SD/decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md`).
- C5, C7, C8, C9: fixed within scope (risk mitigation `85d939eb`; gate round of each brief); no decision needed.
- C6, C11, C12, C13, C14: left open, the five known issues above.
- C10: fix now (`SD/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md`), built in `50c99d9c`.
- C15: fixed within scope by wave 5's change (`SD/decisions/20261202T183405Z-build-phase-1-wave-5-brief-name-leftover-step.md`).
- C16: the tool's two-word gap, a backlog entry with priority Next (`SD/decisions/20261202T182911Z-build-phase-1-backlog-two-word-gap-priority.md`); phase 3 takes it.
- C17: fixed within scope; its four hand edits by `SD/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md`.
- C18: phase 3 fixes it (`SD/decisions/20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md`, `231cb04c`); not yet made.

## Extra review laps

None. The most laps any subject used is 3 of 5 (the spec, waves 2 and 3, and two wave-4 briefs). No lap was asked beyond the limit.
