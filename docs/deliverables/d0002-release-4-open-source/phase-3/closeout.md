---
type: closeout
summary: Phase 3 (leak-check-rework) delivered bash tools/leak-check.sh with its test, repo-relative hand-in paths in the common procedures, agent files and intake host file, the AGENTS.md line and the Codex sandbox fact; one known issue added, five removed; a small glossary correction at the merge stage (C28); user answers on findings and candidates, none leaving a finding unfixed except C27.
phase: 3
---

# Phase 3 closeout

Briefs: 6 in 3 waves, all merged into `amc/d0002/phase-3`. Codex laps are of 5; no extra lap beyond the limit was used. Decision records are under `docs/deliverables/d0002-release-4-open-source/supporting/decisions/`, written below as `decisions/<file>`.

## docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md

- **Built:** `tools/leak-check.sh` (80 lines, `git grep -P` and one awk pass) and `tools/test_leak_grep.py` (16 tests); `## B117` removed from `docs/BACKLOG.md`; one joined name rewritten in one line of a phase 1 gate record (`supporting/gates/phase-1/brief/clean-the-four-claude-edition-lines.md`), in memory, never printed. Adds the two-word and joined forms (B117), exit 2 "argument <k> is not tracked" for an untracked PATH (C19), and exit 2 "the scan failed" when a file cannot be read. Whole repo: 0 hits. Main commit `32f21e17`.
- **Why:** replaces the 562-line Python check with a short committed script (plan `### The grep script (brief 1)`); C19 and B117 are in its scope.
- **Findings that changed something:**
  - C26 (not a finding; the user's "Fix it now"): a joined name counts only where the text's own case changes; fixed in `55a7bd85`.
  - G2-1 (gate round 2, blocking: `exfReport` not flagged for a listed name ending in a capital under that rule): fixed in `b47317e0`, resolved round 3.
  - L1-1 (Codex lap 1, blocking: the prompt's reading scope lacked the plan's rules and the old check): no code change; lap 2 read the cited sources by the user's answer.
  - L2-1 (lap 2, blocking: a failed file read reported as a clean scan): fixed in `46b91f8d`, now exit 2 with no summary; test added.
  - L2-2 (lap 2, minor: CRLF defeats the line-break form): fixed in `46b91f8d`; test added.
- **Findings the user chose to leave unfixed:** candidate C27, a tracked path holding a newline makes the scan stop with exit 2, never a silent pass; one known-issues line (below).

## docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-agent-files.md

- **Built:** the five `claude/agents/amc-*.md` files drop "absolute" from their task lines and gain one `Paths` sentence (repo-relative, `~/…`, `../…`, a file tool gets `pwd` joined in that call only, no absolute path written); `claude/tests/test_host_layer.py` gains a test pinning both. Main commit `9860d726`.
- **Why:** C18, the hand-in gives repo-relative paths (plan `### C18: the hand-in's path form`).
- **Findings that changed something:**
  - G1-1 (gate round 1, minor: no blank line before the builder's Paths sentence): fixed in `4265e3b5`, resolved round 3.
  - L1-1 (Codex lap 1, blocking: the builder's step-1 `cd <worktree> &&` makes `pwd` the worktree, so a joined path doubles the prefix): fixed in `4265e3b5`; gate round 3 found it still in conflict with "every Bash command", so send-back 1 of 2 fixed it in `999ad868` (the first `pwd` is step 1's one exception); round 4 pass.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md

- **Built:** `common/reference/stage-common.md` (Documents bullet, Hand-in with a path-form paragraph, Pre-review gate step 2) and `common/reference/stages/build.md` (Waves step 2) give the repo-relative form and the keep-paths-out rule. Commit `353a89b5`.
- **Why:** C18, same as the agent files.
- **Findings that changed something:** none.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md

- **Built:** `tools/leak_check.py`, `tools/test_leak_check.py` and `tools/test_leak_rewrite.py` deleted; the CI step "Leak check" runs `bash tools/leak-check.sh`; the four 2026-12-02 rewrite-mode known-issues lines (C11 to C14) removed. Commit `c58a0b50`.
- **Why:** the grep script replaces the Python check; rewrite mode and its four limitations leave with it.
- **Findings that changed something:** none in the build. Its test failed on a correct build after wave 1 added the C27 known-issues line; fixed by a small correction to the brief (`daa1788c`, below).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact.md

- **Built:** `AGENTS.md` gains the `bash tools/leak-check.sh` command, the keep-paths-and-personal-data-out line and the `tools/` row text; the C6 known-issues line is removed; `claude/AGENTS.md` → `## Verified tool facts` gains the Codex read-only sandbox fact (Codex CLI 0.172.0, not re-probed inside a `codex exec -s read-only` lap). Commit `a43c3bb7`.
- **Why:** C6 (the check passes an ordinary-word folder name in prose, so the line is what keeps it out) and C4 (`decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md`).
- **Findings that changed something:** none. Its entry count was corrected before the build by `1d71ed03` (below).
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/give-repo-relative-paths-in-the-intake-host-file.md

- **Built:** `claude/reference/host-claude-intake.md` gives the designer's `create` task the intake record's path from the project root and its `save` task the output folder `<deliverable-root>/design/`; `claude/tests/test_host_layer.py` gains a test pinning both. Commit `1f2d0350`.
- **Why:** C18.
- **Findings that changed something:** none.
- **Findings the user chose to leave unfixed:** none.

## Review coverage of the plan and the briefs

- Plan: Codex 2 of 5. Lap 1 not ready: L1-1 (blocking: a content hit in a file whose path holds a name could print the path; now `git ls-files:<n>:<line>`, a ninth test case) and L1-2 (blocking: C21's outside-home form allowed an absolute path; now `../…`), fixed in `a40e12cc` and `bffb9c4a`. Lap 2 ready, reviewing the fixes. Gates: plan 3 rounds (G1-1 blocking, brief 1 relied on a refused labels-file read, fixed before round 2; G1-2 to G1-4 minor), risks 3, spec-change 2.
- Briefs: Codex 3 of 5. Lap 1 not ready: L1-1 (blocking: brief 1's `git grep -n` would print the private line; now an in-memory substitution) and L1-2 (minor: no binary-file case), fixed in `1985d9dc` and `e407f1f1`. Lap 2 ready. Lap 3 ready on the minor fix `05ab721a`. Brief gates, notes all resolved:
  - brief 1, 4 rounds: G1-1 to G1-4 minor, G2-1 blocking (a wrong expected hit in the private-list case), G3-1 minor.
  - brief 2, 3 rounds: G1-1 minor. Brief 3, 2 rounds: G1-1 blocking (line breaks defeat the test's string checks), G1-2 and G1-3 minor.
  - brief 4, 3 rounds: G1-1, G1-2, G2-1 minor. Brief 5, 3 rounds: G1-1, G2-1 minor. Brief 6, 3 rounds: G1-1 minor.
  - Rounds after the first on briefs 2 and 6 also rechecked the small corrections below.
  - Per brief (build laps and gates):
    - add-the-grep-leak-check (brief 1): Codex 3 of 5 (lap 1 not ready, lap 2 not ready, lap 3 ready). The last fix `46b91f8d` was reviewed in lap 3. Gate 4 rounds: round 1 incomplete, round 2 one blocking note, rounds 3 and 4 pass.
    - give-repo-relative-paths-in-the-agent-files (brief 2): Codex 2 of 5 (lap 1 not ready, lap 2 ready). The last fix `999ad868` was reviewed in lap 2. Gate 4 rounds (round 1 incomplete, round 2 open G1-1).
    - give-repo-relative-paths-in-the-common-procedures (brief 3): Codex 1 of 5, ready with no findings; no fix after it. Gate: round 1 pass.
    - remove-the-python-leak-check (brief 4): Codex 1 of 5, ready with no findings; no fix after it. Gate: round 1 pass.
    - add-the-agents-line-and-the-sandbox-fact (brief 5): Codex 1 of 5, ready with no findings; no fix after it. Gate: round 1 pass.
    - give-repo-relative-paths-in-the-intake-host-file (brief 6): Codex 1 of 5, ready with no findings; no fix after it. Gate: round 1 pass.
- The briefs were approved after review with no user stop (`8240916f`, status draft to approved).

## User decisions

- Spec revision 1 request, unsolicited: add a phase 3 for phase 1's code quality taking the new backlog and known-issues items, phase 2 unchanged, and fix AMC's hand-ins passing absolute paths too (`decisions/20261203T075955Z-spec-revision-1-request.md`).
- Spec, C6. "AGENTS.md line covers it (Recommended)": the check keeps its path-form rule, the AGENTS.md line covers an ordinary-word name in prose, and the C6 known-issues line is removed (`decisions/20261203T080835Z-spec-c6-agents-line-covers-it.md`).
- Spec, grep script's proof. "One small test file (Recommended)": one test file under `tools/` runs the script on made-up folders (`decisions/20261203T081239Z-spec-grep-script-one-test-file.md`).
- Spec revision 1 approval, through plan mode's dialog, confirmed in chat "Approve": `decisions/20261203T092251Z-spec-revision-1-approval.md`.
- Phase 3 created at phase 1's merge stop: the user's answer put a new phase for phase 1's code quality (`decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`), and everything new on the backlog or in known issues goes into it (`decisions/20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md`).
- Carried out here, put to the user at earlier merge stops: C4, "Phase 3 adds it (Recommended)" (`decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md`); C18, "Phase 3 fixes it (Recommended)" (`decisions/20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md`); C19, "Phase 3 covers it (Recommended)" (`decisions/20261203T122223Z-merge-phase-2-candidate-c19-phase-3-covers-untracked-paths.md`).
- Plan stop, approved through plan mode's approval dialog (answer "Implement the following plan:") with its four changes to the spec and glossary, risks 4 low with no mitigation, Codex 2 of 5 laps with every fix reviewed, no finding left unfixed: `decisions/20261203T132546Z-plan-phase-3-approval.md`.
- Candidate C26, joined name case. "Fix it now (Recommended)": a fresh builder makes the text's own case decide a join, then the brief goes through its checks and review again: `decisions/20261203T143654Z-build-phase-3-candidate-c26-joined-name-case.md`.
- Wave 1 lap 1, missing context. "Lap 2 with sources (Recommended)": the same code reviewed again with the plan's two cited sections and the old check's cited lines added to Codex's reading; an extra lap used inside the limit (lap 2 of 5): `decisions/20261203T145440Z-build-phase-3-lap-1-missing-context.md`; also in `docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-3/wave-1/add-the-grep-leak-check/lap-1.md` → `## User decision`.
- Candidate C27, newline path. "Leave it open (Recommended)": one known-issues line, revisit when a tracked path with a newline appears: `decisions/20261203T151102Z-build-phase-3-candidate-c27-newline-path.md`, and its scoped copy `decisions/20261203T151136Z-build-phase-3-candidate-c27-newline-path-scoped.md`, which the line links.
- Wave 1 stop. "Continue (Recommended)": `decisions/20261203T151522Z-build-phase-3-wave-1-approved.md`. Terms: Codex ready at lap 3 of 5; a joined name counts only where the text's own case changes; the newline path is left open.
- Review reading scope. "Sources, rest of phase 3 (Recommended)": every remaining lap (waves 2 and 3) also lets Codex read the plan and spec line ranges its brief's Context cites: `decisions/20261203T152824Z-build-phase-3-review-sources-rest-of-phase-3.md`.
- Wave 2 stop. "Continue (Recommended)": `decisions/20261203T153750Z-build-phase-3-wave-2-continue.md`. Terms: Codex laps 1, 1 and 2 of 5; two briefs' counts corrected for C27; all six checks pass.
- Wave 3 stop. "Continue (Recommended)": `decisions/20261203T154643Z-build-phase-3-wave-3-approved.md`. Terms: both briefs passed their gate at round 1 and Codex lap 1 with no findings; all six checks pass; no candidate issues.
- Merge stage, candidate C28, glossary wording. "Fix it now (Recommended)": a fresh writer rewords the `hand-in` and `leak check` entries of `docs/GLOSSARY.md` to the merged state, as a small correction checked by the gate: `decisions/20261205T114724Z-merge-phase-3-candidate-c28-glossary-wording.md`.
- Apart from C27, no finding or checker note was accepted as left unfixed; none is open. No extra Codex lap beyond 5 was chosen.

## Before this phase

None (phase 3).

## Changes to the approved documents

- `f70126c5` (plan approval): spec `checks` last item `python3 tools/leak_check.py` to `bash tools/leak-check.sh`; spec `## Checks` bullet names the new command and says the Python one stood until the plan was approved (359 to 360 lines); glossary `hand-in` gives `~/…` and `../…` forms; glossary `leak check` names `bash tools/leak-check.sh` and the two-word and joined forms; plan status draft to approved. The glossary terms `two-word form` and `joined form` were already present, as the plan says.
- `8240916f`: the six briefs' status draft to approved, after review; no content change.
- `daa1788c` (small correction): brief `wave-2/remove-the-python-leak-check` counts the C27 known-issues line (11 entries in 28 lines now, 7 in 20 after; the kept-entry list gains the newline entry). The plan's `### Each brief's test` keeps the planning-time counts; the briefs carry the corrected ones.
- `1d71ed03` (small correction): brief `wave-3/add-the-agents-line-and-the-sandbox-fact` leaves 6 entries, names both 2026-12-03 entries that stay; test count 6.
- `24fb42fd`: blank line before the newline-path entry in `docs/KNOWN-ISSUES.md`; format only, no entry's text changes.
- `32f21e17` (brief 1's own file list): one line of a phase 1 gate record rewritten for a joined name.
- `f9f1c0fa` (small correction, merge stage, candidate C28): `docs/GLOSSARY.md` entries `hand-in` and `leak check` describe the merged state (repo-relative paths now, `bash tools/leak-check.sh` as the check, the old forms kept as history); no meaning change, citations kept. Gated in round 9 on `spec` (`f1ea81e7`): pass, no notes. Decision: `decisions/20261205T114724Z-merge-phase-3-candidate-c28-glossary-wording.md`.
- `d9cb39b5` (the stopped closeout run's work in progress) and `446721a1` (this draft's own commit) are not decisions and not changes to an approved document.

## Known issues

Added (1), by the user's answer "Leave it open":
- 2026-12-03, a tracked path with a newline makes the leak check stop with "the scan failed" (exit 2) instead of checking it; none of 3480 tracked paths has one; it fails loudly; the script is at its 80-line limit; revisit when such a path appears or rename it. Added in `b7674007`, reworded to link its record in `988c6ad6`. Decision: `decisions/20261203T151136Z-build-phase-3-candidate-c27-newline-path-scoped.md`.

Removed (5):
- The four 2026-12-02 rewrite-mode lines (C11 missing file, C12 symlinked path, C13 second run, C14 percent-encoded link): by brief `wave-2/remove-the-python-leak-check` in `c58a0b50`; the rewrite mode they name is deleted. Their records: `decisions/20261202T120935Z-build-phase-1-c11-missing-file-left-open.md`, `decisions/20261202T121722Z-build-phase-1-c12-symlinked-path-left-open.md`, `decisions/20261202T122357Z-build-phase-1-c13-second-run-top-level-link-left-open.md`, `decisions/20261202T124734Z-build-phase-1-c14-percent-encoded-link-left-open-scoped.md`.
- The 2026-12-02 line on an ordinary-word folder name in prose (C6): by brief `wave-3/add-the-agents-line-and-the-sandbox-fact` in `a43c3bb7`; AGENTS.md now carries the line that keeps it out. The check still passes such a prose name; the AGENTS.md line is the cover. Decision behind the removal: the user's answer "AGENTS.md line covers it (Recommended)", `decisions/20261203T080835Z-spec-c6-agents-line-covers-it.md`. Earlier record, kept as history (answer "Leave it open"): `decisions/20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md`.

`docs/KNOWN-ISSUES.md` has 6 entries; the other five are unchanged (the 2026-12-03 vulnerability-reporting line from phase 2 and four older ones).

Candidates decided or carried out in this phase (`docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md`):
- C4: done, brief 6 (sandbox fact).
- C18: done, briefs 3, 4 and 5 (hand-in paths).
- C19: done, brief 1 (untracked PATH exits 2); no known-issues line.
- C21: fixed within scope in the plan (`../…` after L1-2).
- C22: fixed within scope (a pattern tried by hand runs under `bash -c` or `/usr/bin/grep`).
- C23: covered by the plan's `pwd` fallback, no change; no brief tests the Read-accepts-relative-path fact.
- C24: fixed within scope (brief 1's exit 2 and brief 2's removal; records staged before their check meanwhile).
- C25: fixed within scope (brief 1 keeps the four removed names out of its files; its `test` greps for them).
- C26: fixed within scope, the user's "Fix it now".
- C27: left open by the user; the known issue above.
- C28: fixed within scope, the user's "Fix it now" (`f9f1c0fa`, the glossary correction above); no known-issues line.

## Extra review laps

None beyond the limit. Wave 1 used laps 1 to 3 of 5, lap 2 by the user's answer above, within the limit.
