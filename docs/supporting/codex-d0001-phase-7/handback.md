---
type: log
summary: Codex phase 7 implementation, review, checks and differences from handoff 1.
phase: 7
---

# Phase 7 Codex handback

The start checks passed on `amc/d0001/phase-7` at `a673edc38fb29915e2b6f5ff91f3ad842d41fa84`. Waves 1–3 were merged, there were no Claude brief branches, only the main checkout was listed and porcelain status was empty. The common and Codex trees matched the handoff's measurement at `9fe4c6e2`.

Claude reviewed the [Codex plan](plan.md). Its third lap returned **ready** with every finding resolved. The first signed implementation is `1d1464ac68a3e42b4734c40158cf3fca16d46a0c`, Codex tree `c323aaa682707b862c3e2c955789aed778098554`. [Plan review](reviews/plan/lap-3.md)

The host reads common's document approval brief at its new location and gives the Codex walkthrough at an approval. The operational review procedure now has its own reference. The builder reports orphaned code outside its scope and reasons for added lint suppressions. The checker checks the diff against the brief and those reasons. The writer reports a new term when the task disallows glossary additions. Guided intake releases its own run lock before the shared start and reacquires it after success. The Codex guides give installation, operation and development instructions.

[Implementation lap 1](reviews/implementation/lap-1.md) returned **ready with edits**. Signed correction `88659b69e2e486c03a0d4eec7388211f64270dff` (Codex tree `f9dbc4daf822cd77928337ffc9a06c0fca6ab1bd`) covers guided merge approvals, the relay's actual-answer requirement, lint suppression examples, and the ownership and operating limits in the development and user guides. The count reconciliation below includes this correction.

[Implementation lap 2](reviews/implementation/lap-2.md) confirmed all six fixes and requested the end checks under the corrected product hash. The handback correction at `4ca38e19` records them below. [Implementation lap 3](reviews/implementation/lap-3.md) returned **ready** with no open findings.

## Verification

- At `88659b69e2e486c03a0d4eec7388211f64270dff` the full Codex suite passed all 307 tests in 147.415 seconds with bytecode disabled and its disposable `TMPDIR` under `~/Projects/amc-probes` removed afterward. At that same commit `git status --porcelain` and `git diff --stat a673edc3..HEAD -- common claude tools` each produced empty output. The isolated `git merge-file -p` check completed cleanly with both fix-branch additions present once, byte for byte, in its output. The other suites passed again at this revision (137 common, 57 Claude and 32 tools). All 97 files in the corrected disposable package matched their manifest hashes.
- At `1d1464ac` all four suites passed in separate processes with bytecode disabled and their disposable directories under `~/Projects/amc-probes` removed afterward. The Codex suite ran 307 tests in 144.961 seconds. Common ran 137, Claude ran 57 and tools ran 32. No tests were skipped.
- At the signed implementation, the five host-layer tests passed. The existing first-intake and next-start tests passed with the shared start. In `codex/scripts/amc_run.py`, `main` enters the controller mutex, `Controller.run` calls recovery and input routing before stage dispatch, and `route_input` calls `start_deliverable`. The mutex is `amc-controller.lock`. The shared start independently acquires the common run lock and refuses a held lock.
- Built a disposable package and checked the copied bytes and manifest hashes for the host guide, both new references, shared stage-documents and common PROPOSALS. At the first implementation, package identity changed from `04e8a451c154c5bd3a7de52956c34755223b79b2eee0bb1b1b1643aea0d96403` to `7c148cf822269ba9cb47004df133b0e660ae2a7323b8205767daa57e43804925`. The corrected package identity is `da5f831c5d683f84e5d36d80f35e988b2d3cd398e66e1e60e19907e43f1f7936`. The development and README links resolve. The ordered builder report, shared verbatim hand-in, checker rules and both writer clauses were checked together.
- The backlog check returned 64 entries and zero errors. Claude plugin validation exited zero with its missing-author warning. Its separate catalog-submission checks report missing README and license files and an icon warning.
- At the signed implementation, porcelain status and the diff from the start in `common/`, `claude/` and `tools/` were empty. Every changed path is in `codex/` or this record folder.

## unsettled:

- No Codex test changed. The baseline Codex suite ran 307 tests in 147.329 seconds. Its sole failure, `test_host_layer.References.test_every_section_reference_resolves`, identified the stale Approval reference. The targeted host-layer failure count went from 1 to 0.
- Section 6's common-reference search still finds 28 lines, including the same single test fixture. The Ask reference at host-codex:37 now names stage-documents. The two continuing shared references from host-codex:93 and :301 are now host-approval:30 and host-review:95. The new intake reference is at skills/intake/SKILL:34. The visuals reference at :28 stays in place.
- The dropped-term search went from 31 lines to 29. Four lines stopped matching: original host-codex:39, :40 and :443, and visuals SKILL:43. Two new lines match: GLOSSARY:10 gives the execution-record path and host-approval:3 names the walkthrough in its summary. This accounts for all six changes in membership (31 − 4 + 2 = 29). The 12 script and six test hits stayed.
- Of the original seven named term uses, README:14 moved to README:99. Host-codex:328 moved to host-review:122 and host-codex:505 moved to host-codex:367. Visuals:132 stayed in place. The relay and visuals skill use “one-shot grant” at host-codex:305 and visuals SKILL:42, outside the dropped-term matches. The original capitalized “Execution grants” on README:202 was outside that search, and the revised scope rule is at README:74. A separate case-insensitive search across line breaks for “execution grant(s)” found four uses at the start, including GLOSSARY:19, and zero after correction.
- The spec/plan walkthrough continues at host-codex:38 and :55 and host-approval:13–17. The host guide shrank from 595 lines to 457, the README from 213 to 124 and the development guide from 26 to 25. The separate approval and review references are 31 and 130 lines. Shared counts remained 451 stage-common lines, 122 stage-documents lines, three headings in stage-documents and six risk questions.
- The second worktree was already closed at the start. The separate fix branch is still at `8e73fe94d48c78479a987b151fc9763171368c26`. The host guide is the sole overlap with its changed paths. At start and implementation, a three-way merge of disposable host-file copies completed cleanly. Both 16-line additions occur exactly once and byte for byte in the merged output, and both are absent from the phase file. Neither paragraph moved. The handoff pattern still counts 31 nonblank insertions and the diffstat counts 32 lines.

The Codex change is complete. The release checker reports phase 7 at `merge`, with all nine briefs merged. The deliverable handoff names `/amc:pbbm` to resume the Claude merge stage in a fresh session. That stage updates the closeout, reruns its checks and presents the phase merge decision to the owner. [Deliverable handoff](../../deliverables/d0001-release-3-cleanup/supporting/handoff.md)
