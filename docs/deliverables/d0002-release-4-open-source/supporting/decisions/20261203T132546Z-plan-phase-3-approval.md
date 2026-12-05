---
type: log
summary: plan-phase-3-approval: the user's answer, word for word.
---

**Asked:** Approve phase 3's plan (leak-check rework) of d0002, with its four changes to the spec and glossary?

**Review coverage.** Codex reviewed the plan and its proposed spec and glossary changes in 2 laps of 5. Lap 1 was not ready, with two blocking findings:
- A hit in the text of a file whose own path holds a name would have printed that path. Now it prints the file's number in the tracked-file list, and the test file gains that combined case.
- The rule for a plugin outside the home folder allowed an absolute path. Now such a file is given by its path from the project root (`../…`).

Both were fixed. Lap 2 reviewed the fixes and was ready, with no new finding. Nothing changed after lap 2, so the latest fixes were reviewed by Codex, not only by the checker. No finding is open, none was left unfixed, and no extra lap was used.

Before Codex, the checker gate sent the plan back once. Brief 1 relied on reading the labels file, which auto mode had refused. It now takes the corrected text from `git grep`, with no labels-file read. No checker note is open on the plan, the proposal or the risk report.

**Risks:** 4 low, none high or medium, so no mitigation was applied:
- The new test's throwaway repos shouldn't sign commits, and should keep `TMPDIR` out of `/tmp`.
- CI pins Claude Code 2.1.333; this machine has 2.1.334.
- Brief 1 is the largest brief.
- Two tool facts rest on one probe each.

**Settled within the plan, no question for you:**
- A pattern tried by hand runs under `bash -c`, so it matches the script's GNU tools.
- If a later Claude Code's Read refuses a relative path, the subagent joins `pwd` in that call. That fallback is already in the plan.

**The four changes to approved documents, applied on approval:**
1. Spec, frontmatter `checks`, last item: `"python3 tools/leak_check.py"` → `"bash tools/leak-check.sh"`.
2. Spec, `## Checks`, the leak check's bullet: "`python3 tools/leak_check.py` — the repo's tracked files hold no personal data (the leak check)." → "`bash tools/leak-check.sh` — the repo's tracked files hold no personal data (the leak check); `python3 tools/leak_check.py` until phase leak-check-rework's plan was approved." The spec goes from 359 to 360 lines; its cap is 401.
3. Glossary, "hand-in": "For a file outside the project, such as the plugin's charter and glossaries, that phase's plan settles the form;" → "A file outside the project under the home folder, such as the plugin's charter and glossaries, it gives as `~/…`, one outside the home folder too by its path from the project root (`../…`) (d0002 phase 3 plan, `### C18: the hand-in's path form`);"
4. Glossary, "leak check": "that phase replaces it with a short committed grep script with the same rules, which also flags an other project's name written as two words or joined to the rest of a compound name (backlog B117)" → "that phase replaces it with `bash tools/leak-check.sh`, a short committed grep script with the same rules, which also flags an other project's name in its two-word form or joined form (backlog B117)".

**Approving** marks the plan approved on `amc/d0002/phase-3`, applies the four changes and commits them, with no push. Then `/amc:pbbm` runs the briefs stage: 6 briefs in 3 waves. The plan and the proposal are on the progress page. Their full text is at `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md` and `docs/deliverables/d0002-release-4-open-source/supporting/phase-3-spec-change.md`.

One line of the brief below needs correcting. Its "seen only by the checker" item lists the gate's fixes made before lap 1. Codex lap 1 read the plan with those fixes already in.

**Approval brief (word for word):**

Approval brief: phase 3 (leak-check-rework) plan of d0002, branch amc/d0002/phase-3, head bb01e34f. All documents read whole. I wrote no file.

PD = docs/deliverables/d0002-release-4-open-source/

**1. Goals served** (PD spec.md:20-30 `## Goals`, :242-249 `## Phases`)
- Replace phase 1's 562-line `tools/leak_check.py` and its tests with a short committed grep script and one small test file.
- Add an AGENTS.md line keeping paths and personal data out, plus B117's name forms.
- Remove 5 known-issue lines (C11-C14 fixed, C6 covered), add the sandbox fact (C4), and put repo-relative paths in the hand-in (C18).
- Non-goals: the GitHub steps stay by hand; the plan-mode lines of host-claude*.md and the `codex/` texts stay untouched.

**2. Work approved** (6 briefs, 3 waves; plan.md:242-269)
- Wave 1, brief 1 `add-the-grep-leak-check`: `tools/leak-check.sh` and `tools/test_leak_grep.py` (new); removes `## B117` from `docs/BACKLOG.md`; rewrites one joined name on line 66 of a phase-1 gate brief record.
- Wave 2, brief 2 `remove-the-python-leak-check`: deletes `tools/leak_check.py`, `tools/test_leak_check.py` and `tools/test_leak_rewrite.py`; CI step runs the new script; removes 4 KNOWN-ISSUES lines (C11-C14).
- Wave 2, brief 3 `give-repo-relative-paths-in-the-common-procedures`: `common/reference/stage-common.md` and `common/reference/stages/build.md`.
- Wave 2, brief 4 `give-repo-relative-paths-in-the-agent-files`: the five `claude/agents/amc-*.md` files and `claude/tests/test_host_layer.py`.
- Wave 3, brief 5 `give-repo-relative-paths-in-the-intake-host-file`: `claude/reference/host-claude-intake.md` and `claude/tests/test_host_layer.py`.
- Wave 3, brief 6 `add-the-agents-line-and-the-sandbox-fact`: `AGENTS.md`, `docs/KNOWN-ISSUES.md` (drops the C6 line) and `claude/AGENTS.md` (Codex sandbox fact).
- Wave order: waves exist because files are shared. Briefs 4 and 5 share the test file; briefs 2 and 6 share KNOWN-ISSUES (plan.md:249-258).

**3. Important decisions** (plan.md)
- Script form (:61-66): `bash tools/leak-check.sh [PATH ...]` from the repo root, starting `#!/bin/bash`. It uses `git grep -P` with several patterns, because GNU grep -P takes only one pattern (F1, :19-22). Rule 4's line-break form is one awk pass (:99). It writes no file and keeps names in a pipe.
- Env vars (:63-64): `LEAK_CHECK_PROJECTS` (default `~/Projects`) and `LEAK_CHECK_PRIVATE` (default `~/.config/amc/leak-check-private.txt`).
- Rules (:67-92): the same rules as the Python check, plus B117's two-word form (:83-87) and joined form (:88-92).
- Output (:93-105): one line per hit, sorted and unique, never the matched text: `<path>:<line>`. A hit in a flagged path prints `git ls-files:<n>` and `git ls-files:<n>:<line>`, never the path. Then `leak check: <h> hits; run-time names: read|skipped, no private list|skipped, folders root unreadable`. Exit 0 with no hit, 1 with hits.
- C19 (:106-107): an untracked PATH prints `leak check: argument <k> is not tracked` and exits 2 before any scan.
- Path form, C18 (:153-166):
  - a file in the project is given from the project root; a brief's worktree is `<worktree-root>/phase-<N>-<S>`;
  - a file outside the project under home is given as `~/…`;
  - a file outside both is given as `../…`, never absolute;
  - a subagent joins `pwd` only inside a file-tool call, and writes no absolute path anywhere.
- Under `codex/` (:228-233): nothing changes. The Codex texts matching C18 stay as Codex's own change. The Codex suite runs on the phase branch before the merge question.
- Removed (:144-149): the Python check, its 2 test files, rewrite mode, 4 known-issue lines, the C6 line, B117 from the backlog.
- Unchanged (:174-182): `<plugin-root>` and `<common-root>` stay in session.md; the plan-mode lines stay.
- Phase records (:217-220): until brief 1 merges, leak-check records with the Python script; after that, with the bash one.

**4. Spec-change proposal** (PD supporting/phase-3-spec-change.md; applied only on approval)
- Change 1: spec.md frontmatter `checks`, last item `"python3 tools/leak_check.py"` becomes `"bash tools/leak-check.sh"`. Line count unchanged.
- Change 2: spec.md `## Checks`, the leak check bullet. The command becomes `bash tools/leak-check.sh`, adding a line "`python3 tools/leak_check.py` until phase leak-check-rework's plan was approved". The spec goes from 359 to 360 lines (cap 401).
- Change 3: `docs/GLOSSARY.md`, `hand-in` entry. Current text: "For a file outside the project, such as the plugin's charter and glossaries, that phase's plan settles the form;". Proposed text: "A file outside the project under the home folder, such as the plugin's charter and glossaries, it gives as `~/…`, one outside the home folder too by its path from the project root (`../…`) (d0002 phase 3 plan, `### C18: the hand-in's path form`);".
- Change 4: `docs/GLOSSARY.md`, `leak check` entry. Current text: "that phase replaces it with a short committed grep script with the same rules, which also flags an other project's name written as two words or joined to the rest of a compound name (backlog B117)". Proposed text: "that phase replaces it with `bash tools/leak-check.sh`, a short committed grep script with the same rules, which also flags an other project's name in its two-word form or joined form (backlog B117)".
- Nothing was shortened. Plan.md:240 says the new glossary terms `two-word form` and `joined form` are already in the working tree; that is the plan's own statement, not a proposal change.

**5. Checks**
- Today (spec.md:6): common, claude and tools unittest discovers, `python3 tools/backlog.py check`, `claude plugin validate claude`, `python3 tools/leak_check.py`. After: the last item is `bash tools/leak-check.sh`.
- Briefs 2-6 each run `bash tools/leak-check.sh <files they change and keep>`. It must exit 0 and end `leak check: 0 hits; run-time names: read` (plan.md:202). Hand-tried patterns run under `bash -c` or `/usr/bin/grep` (C22).
- Brief 1 (:205-207): the new test file passes; line 1 is `#!/bin/bash`; a run with an empty `TMPDIR` leaves it empty and `git status --porcelain` unchanged; the whole repo passes; `## B117` is gone; `backlog.py check` passes.
- Brief 1's test file has 9 cases (:113-133): acceptance examples, B117 forms, run-time names, committed patterns, a name in a path, no private list, no folders root, an untracked PATH, and combined path+content.
- Brief 2 (:208-209): the 3 files are gone; ci.yml has `bash tools/leak-check.sh` and no `leak_check`; KNOWN-ISSUES has 6 entries; the leftover search below.
- Leftover search: `git grep -n -e leak_check.py -e test_leak_check -e test_leak_rewrite -e leak-check-labels` lists only GLOSSARY.md and records under `docs/deliverables/` (:224-227).
- Briefs 3-5 (:210-211): no removed "absolute" phrases left in their files, the new form's words present, and the common suite (3) or Claude suite (4, 5) passes.
- Brief 6 (:212-213): the line, the `tools/` row and the sandbox bullet are present; KNOWN-ISSUES has 5 entries and no C6 line.

**6. Mitigations** (risks.md:7-9: high 0, medium 0, low 4, none applied; all answers low or none)
- Not applied because the report left them as suggestions and the plan was not changed for them. The report's own mitigations: §2 (low), §4 (low), §5 (low), §6 (low); §1 and §3 are none.
- §2, git signing and TMPDIR (:36-39): the test file stages with `git add` only, or commits with `-c commit.gpgsign=false`; its docstring says to run it with `TMPDIR` under `~/Projects/amc-probes/`.
- §4, CI's Claude Code pin is 2.1.333, here 2.1.334 (:60-61): bump the pin in brief 2, or read the first CI run before the merge. A failure is a rework, not a block.
- §5, brief 1's size (:71-72): none needed; split the test file from the script at brief stage if it is too large.
- §6, tool facts (:85-89): no brief tests the F6 fallback (Read accepting a relative path). If Read refuses one, the subagent joins `pwd`; re-probe at the next release.

**7. Limitations and issues**
- Removed: KNOWN-ISSUES lines C11-C14 (brief 2) and the C6 line (brief 6); 10 entries now, 6 after brief 2, 5 after brief 6 (gate round 1).
- Added: none. The Codex sandbox fact (C4) joins `claude/AGENTS.md` → `## Verified tool facts`, probed on 0.172.0 but not inside a `codex exec -s read-only` lap (:37-41).
- C4: settled by plan, brief 6.
- C19: covered by the untracked-PATH exit 2 (:106-107).
- C21 (a file outside both project and home): settled within scope as `../…`, never absolute. First settled as "the path the task gives" in gate 2, then changed by lap-1 finding L1-2 (commit a40e12cc).
- C22 (Claude Code Bash tool runs ugrep/bfs): settled by the `bash -c` or `/usr/bin/grep` hand-check rule (:204).
- Candidates C6, C11-C14, C18 are taken as above.
- Plan's own stated limits: the script ignores unknown private-list lines, where the Python check exited 2 (:109-111); and the C21/F6 facts were measured once on 2.1.334.

**8. Review coverage**
- Laps used: 2 of 5.
- Lap 1 (not ready; reviews/phase-3/plan/lap-1.md:50-65): 2 blocking findings.
  - L1-1: a content hit in a file whose path also hits could disclose a private name. Fixed in a40e12cc (new case 9; output `git ls-files:<n>:<line>`).
  - L1-2: C21's form allowed an absolute path, contradicting the rule. Fixed in a40e12cc (`../…`) and bffb9c4a (proposal Change 3).
- Lap 2 (ready; lap-2.md:51-75): L1-1 and L1-2 resolved, no new findings, no open findings. It reviewed the plan, the proposal and the risk report at 0cc221eb. No fix after it.
- Reviewed by Codex: all fixes (a40e12cc, bffb9c4a).
- Seen only by the checker: the gate-round-1 changes (G1-1 to G1-4 on the plan; G1-1 to G1-4 on risks), made before lap 1.
- Gate rounds:
  - plan: 3. Round 1 raised 4 notes (G1-1 blocking, 3 minor), 0 open after round 2; round 3 (fix of lap 1) passed with L1-1 and L1-2 resolved. All 4 round-1 notes resolved.
  - spec-change: 2, both pass; round 2 resolved L1-2.
  - risks: 3, all pass. Round 1 raised 4 minor notes, resolved in round 2; round 3 found nothing new.
- No checker note is open in the last round of any record.
- Commits on the stage: 16 in `git log main..HEAD`, last bb01e34f.

**9. What approval permits**
- The plan's status goes from draft (plan.md:5) to approved.
- Changes 1 and 2 are applied to spec.md and Changes 3 and 4 to `docs/GLOSSARY.md`. The glossary terms `two-word form` and `joined form` stay.
- The next stage is build: wave 1 (brief 1), then waves 2 and 3, on `amc/d0002/phase-3`.

**10. Observations (not written)**
- AMC notes: the gate-1 checker's `read:` lines in gates/phase-3 use `./…` repo-relative paths while the spec's form is plain repo-relative; a trivial inconsistency, not a problem.
- AMC notes: the leak-check script has no unit test for the C18 `../…` form; the briefs' tests only check phrases (risk report §6 says so). Worth a proposals-list line: "a test that the agent text allows a file tool to receive a joined absolute path in-call only".
- The plan drops the Python check's "other lines are refused with exit 2" guard for the private list (:109-111). That is the plan's own recorded choice, not a new gap.
- candidate issue: the script's hand-in path form rests on F6 (Read accepting a repo-relative path), measured once on Claude Code 2.1.334 — plan.md:42-46 — no brief tests it — worth re-probing at the next Claude Code release; trigger: a later Claude Code refuses relative paths in Read; impact: subagents fall back to joining `pwd` per the plan, a minor change; evidence: unverified beyond one probe; origin: new functionality; recovery: the plan's `pwd` fallback.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
