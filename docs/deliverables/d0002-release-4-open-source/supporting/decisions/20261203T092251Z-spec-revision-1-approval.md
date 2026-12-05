---
type: log
summary: spec-revision-1-approval: the user's answer, word for word.
---

**Asked:** approve docs/deliverables/d0002-release-4-open-source/spec.md (Release 4: open source, revision 1, which adds phase 3 `leak-check-rework`), or request changes?

**Review coverage.** Codex reviewed revision 1 in 2 of the 5 allowed laps, and lap 2 reviewed the latest fix. The reviewer's last verdict was **ready**, with no findings. Lap 1 found two problems, one blocking (L1-1) and one minor (L1-2). Both were fixed in commit 0798d85d and lap 2 confirmed them resolved. No minor finding was fixed after the last lap, and you left none unfixed. No minor checker note is still open: the spec's gate (round 4) and the risk report's gate (round 4) both passed with no open note. This run's usage gate used your settings of 2026-12-03: every window may go to 100%, with no reserve.

**Risk mitigations applied** (from the two medium answers; you may drop any):
- **Live content and sandbox limits.**
  - Evidence: the prototype grep script writes a names file outside the repo and hard-codes the projects folder and the private list's path, so it can't be tested on made-up folders.
  - Change: the script keeps the names in memory and takes the folders root and the private list as arguments or variables. If it can't read the root, it skips the run-time names with a message. It also checks tracked paths. Its tests call it with `bash` and cover a missing private list and an unreadable root.
- **Size and time.**
  - Evidence: phase 3 holds seven pieces of work, and the hand-in path fix touches about eleven text files. The phase is built with the old absolute-path hand-ins.
  - Change: the script and its test file go in the first brief, and the hand-in edits are split by file group. Each brief's test runs the script on its own files.
- **Not applied at first:** records written after phase 3's last brief can't be cleaned by a brief step. Lap 1's fix (L1-1) later covered this: whoever commits any record leak-checks it first, and rewrites a home path to `~/…`.

**Approval brief** (word for word, from a read-only writer):

Approval brief, spec revision 1 of d0002 (read-only, no file written). All line numbers are `spec.md:<n>`.

**1. Goals and non-goals**
- Goals: no personal data in tracked files (home path, user name, non-noreply email, other projects' names) (:15-16). Every record kept, rewritten in place, links working (:17). A lasting leak check in checks and CI (:18-19). Open-source files at the root and `.github/` (:20-22). CI on every PR and push to main (:23). Files ready for the by-hand GitHub steps (:24-25).
- New goals in this revision:
  - Replace phase 1's bad-quality leak check with a short grep script plus one small test file (:26-32).
  - Take B117 and C11-C14, with C6 covered by an `AGENTS.md` line (:33-38).
  - Record Codex's sandbox probe as C4 (:39-40).
  - Give hand-ins repo-relative paths as C18 (:41-43).
- Non-goals:
  - No history rewrite (:47).
  - The GitHub steps stay by hand (:48-50).
  - Marketplace readiness stays its own deliverable (B116, roadmap item 2) (:51-56).
  - No change to phase 2 (:57-58).
  - No change to how the editions install (:59).
  - No dropped records (:60).

**2. The three phases (:221-249)**
- `personal-data` (:223-233): the leak check with tests, and the rewrite of every flagged tracked file (567 files) and four Claude edition lines. It ends with the check passing on the whole repo. Already merged.
- `open-source-files` (:234-239): README, licence, code owners, SECURITY, CONTRIBUTING, CODE_OF_CONDUCT, issue and PR templates, and a CI workflow. CI runs the four suites, the backlog check, plugin validation and the leak check. It installs `claude-code@2.1.333` and `codex@0.172.0` from npm.
- `leak-check-rework` (:240-249): new in this revision. It delivers:
  - the grep script and its one test file, in `checks` and CI, replacing `tools/leak_check.py` and its tests;
  - the `AGENTS.md` line;
  - B117's name forms;
  - the five known-issue lines removed;
  - the C4 sandbox fact;
  - C18's repo-relative hand-in paths.
  It builds after phase 2 has merged.
- What changed: phase 3 added. Phase 2 left as it was (:57-58, :234-239). The hand-in path fix added as C18 (:41-43, :176-201). Detail on the hand-in fix:
  - It covers the `common/` Documents bullet and Hand-in, the build Waves step, five agent files and the intake host file (:184-190).
  - The session entry-point lines stay (:192-195).
  - Files outside the project, in the release, are left to phase 3's plan (:196-200).

**3. Important decisions** (intake questions are Q-numbers; record names abbreviated, all under `supporting/decisions/`)
- Personal data scope: intake Q1 (:285). Fresh public repo, history stays private: Q2 (:289-291). Every record rewritten, none dropped: Q3 (:292).
- MIT licence, holder ChironMind: Q4 (:293). Other projects' names go, short names too: Q5 (:294-295). README for both editions: Q6, Q8 (:296-298).
- Directory readiness is a later deliverable: Q7, Q16 (:299-300). Security policy, contributing guide and covenant: Q9 (:301-304). CI returns: Q10 (:305).
- Lasting leak check: Q11 (:306). Private list kept outside the repo: `20261201T232058Z-spec-leak-check-private-list` (:307-309).
- Never-flag word still flagged as a path segment: `20261201T233339Z-spec-candidate-c1-path-form` (:310-312). Leak check starts on each brief's own files, then the whole repo: `20261201T232219Z-spec-leak-check-start` (:313-316).
- Branch rules, no CodeQL: Q12 and `20261201T232241Z-spec-codeql-dropped` (:317-320). No `codex/` files in briefs: `20261201T232717Z-spec-codex-constraint-scoped` (:321-323). GitHub steps by hand: Q13 (:324-325).
- Local merge after approval: Q15 (:329-330).
- This revision:
  - Phase 3 added for phase 1's code quality: `…T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality` (:331-335).
  - Phase 3 takes B117, C6, C11-C14: `…T051651Z-…-takes-new-backlog-and-known-issues` (:336-338).
  - C6 is covered by the `AGENTS.md` line: `…T080835Z-spec-c6-agents-line-covers-it` (:339-342).
  - One test file under `tools/`: `…T081239Z-spec-grep-script-one-test-file` (:343-346).
  - Marketplace stays separate: `…T051934Z-…-marketplace-stays-separate` (:347-348).
  - C4: `…T053645Z-…-candidate-c4-…` (:349-351). C18: `…T054653Z-…-candidate-c18-…` (:352-354).
  - One `/amc:spec` change right after the phase 1 merge: `…T062850Z-…-spec-change-first-after-merge` (:355-357).
- The revision request itself is commit d9b87330 and record `20261203T075955Z-spec-revision-1-request`.

**4. Frontmatter, word for word (:6-8)**
- `checks: ["python3 -m unittest discover -s common/tests", "python3 -m unittest discover -s claude/tests", "python3 -m unittest discover -s tools", "python3 tools/backlog.py check", "claude plugin validate claude", "python3 tools/leak_check.py"]`
- `doc_checks: []`
- `merge: local`
- The last check changes in phase 3 only. The plan proposes the grep script's command in a spec change approved with that plan (:268-278).

**5. Risk mitigations** (risks.md: 0 high, 2 medium, 3 low; applied in 4f912acc)
- Medium, live content and sandbox limits (risks.md §2).
  - Evidence: the prototype writes a names file outside the repo and hard-codes `~/Projects` and the private list path, so it cannot be tested on made-up folders.
  - Change: the script keeps names in memory, begins with `#!/bin/bash`, takes the folders root and private list as arguments or variables, and skips run-time names with a message if the root is unreadable. It also checks tracked paths. Tests call it with `bash` and cover the private list absent and the root unreadable (:144-160).
- Medium, size and time (risks.md §5).
  - Evidence: seven pieces of work, about eleven text files touched by C18, and the phase builds with the old absolute-path hand-in.
  - Change: the script and its test file go in the first brief, C18 edits are split by file group, and each brief's test runs the script on its own files (:246-249, :217-218).
- Could not be applied (4f912acc body): records written after the last brief cannot be cleaned by a brief step.
  - Later covered by lap 1's fix L1-1 (0798d85d) at :202-219. Whoever commits any gate, review, decision, closeout or handoff record leak-checks it first, with the check of the branch it is committed to.
  - A home path is rewritten to `~/…` with the edit noted. Briefs still run the script on their own files, and cleanup is never left to the merge stop.
- Low risks (secrets, missing tools, tool facts) were not asked for. See item 9.

**6. Accepted limitations**
- Added by this deliverable: C6 (:339-342, the plain word in prose passes the check) and C11, C12, C13, C14 (all rewrite mode or its link check, in `tools/leak_check.py`). They are lines 5-9 in `docs/KNOWN-ISSUES.md`, accepted by the owner in phase 1.
- Phase 3 removes all five lines (:167-172, :243-244). C11-C14 are fixed because rewrite mode leaves with `tools/leak_check.py`. C6 is covered by the `AGENTS.md` line, not fixed in the check.
- Relies on: nothing else.

**7. Review coverage**
- Laps used: 2 of 5.
- Lap 1 (Codex): not ready.
  - L1-1, blocking: the cleanup of records written after the last brief was incomplete. Fixed in 0798d85d.
  - L1-2, minor: B117's compound boundary was undefined. Fixed in 0798d85d.
- Lap 2 (Codex): ready, no new findings, both earlier ones RESOLVED. The follow-up review is complete.
- The latest fix was reviewed in lap 2. It reviewed 7c802ef5, which differs from 0798d85d only in the lap-1 record, so the spec is the same.
- Gate of the spec, round 4 (recheck): pass, no open note. Gate of the risk report, round 4: pass, no open note. Open minor checker notes: none.

**8. What approval permits**
- Approval moves to the plan stage (`/amc:plan`).
- Phase 1 (`personal-data`) is merged. Phase 2 (`open-source-files`) is planned first, because phase 3 builds only after phase 2 has merged (:245).
- Phase 3 is planned last. Its plan proposes the `checks` change in a spec change approved with that plan (:268-278).

**9. Observations**
- The spec still says `status: draft` (:4). Approval should change that.
- :326 says "Two phases" and then names the third. Not wrong, but it reads oddly.
- Risk 3 (low): the risk report asks for a test that the script's output never contains the matched name, only `file:line`. The spec's test list (:153-160) does not name it. The plan could add it.
- Risk 6 (low): the report asks the plan to re-probe the Codex sandbox on 0.172.0 before recording C4, and to re-run plugin validation after the README lands. :173-175 says only "one release only". The plan should carry both. C4 is a thin basis.
- Risk 4 (low): the plan for phase 2 should say whether it pins `claude-code` 2.1.334 or 2.1.333. The machine now runs 2.1.334; :238 and :129 say 2.1.333.
- Proposals, known issues, AMC notes: none to record. No `candidate issue:` lines.

**Options:** plan mode's approval dialog (its labels do not reach the session); then, in chat, because the dialog may have been accepted by auto mode: approve — reply "approve" | request changes — ask for changes

**Answer:** dialog: User has approved your plan; confirmed by the user in chat: Approve
