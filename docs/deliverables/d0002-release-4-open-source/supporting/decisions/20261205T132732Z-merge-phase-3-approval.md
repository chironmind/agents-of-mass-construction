---
type: log
summary: merge-phase-3-approval: the user's answer, word for word.
---

**Asked:** Approve merging phase 3 (leak-check-rework) of d0002 into your local main branch? A local `git merge --no-ff` only: nothing is pushed and no PR is opened (the spec's `merge: local`, your intake answer "Local git merge (Recommended)"). It is the spec's last phase.

**Review coverage.** Codex reviewed every subject and each last verdict was ready. The plan took 2 laps of 5 and the brief set 3 of 5. Of the six changes, the grep leak check took 3 laps (lap 2 was the extra lap you allowed "with sources", within the limit) and the agent files took 2; each last fix was reviewed by Codex. The other four took 1 lap each, ready with no finding. No extra lap past the limit was used. The only limitation left open is the one you chose: a tracked path holding a newline makes the leak check stop with "the scan failed". Later small corrections were checked by the gate only: two count fixes in briefs, one format fix in the known issues list, and today's glossary correction (the spec gate's round 9 passed with no notes). The closeout has no Codex lap. Its gate passed at round 2, after its three minor notes were fixed: a wrong count in its summary, a fifth field in each brief entry, and the missing spec-stage decisions, including the one that removed the known issue about project-folder words written in plain prose. No checker note is open on the closeout or on any of the six changes.

**Checks at `0fb3cfdf`, all passing:**
- common tests: 137 OK
- Claude edition tests: 59 OK
- tools tests: 27 OK
- backlog check: 88 entries, 0 errors
- `claude plugin validate claude`: passed, with the same two warnings as phase 2's merge (no author, no icon in the manifest)
- leak check (`bash tools/leak-check.sh`): 0 hits, run-time names read

**Your answer at this stage:** the glossary's "leak check" and "hand-in" entries still described the state before this phase: "Fix it now (Recommended)". They now describe the merged state, as a small correction.

**Approving** merges `amc/d0002/phase-3` (133 commits) into main locally with `git merge --no-ff`. Nothing is pushed. Phase 3 is the last phase in the spec, so d0002's phases are then all done; the by-hand GitHub release steps remain, outside AMC. The progress page could not be updated in this session (its data tool is not loaded). The closeout is at `docs/deliverables/d0002-release-4-open-source/phase-3/closeout.md`; its summary: "Phase 3 (leak-check-rework) delivered bash tools/leak-check.sh with its test, repo-relative hand-in paths in the common procedures, agent files and intake host file, the AGENTS.md line and the Codex sandbox fact; one known issue added, five removed; a small glossary correction at the merge stage (C28); user answers on findings and candidates, none leaving a finding unfixed except C27."

**Approval brief (word for word):**

Approval brief: merge `amc/d0002/phase-3` into `main` (local, `git merge --no-ff`, no push). All paths are repo-relative; D = `docs/deliverables/d0002-release-4-open-source`.

1. Goals and non-goals (`D/spec.md` → `## Goals` and `## Non-goals`)
- Goals:
  - Replace phase 1's code with a short grep script (`tools/leak-check.sh`) that has the same rules, plus one test file under `tools/`. It runs in the checks and CI.
  - Add an `AGENTS.md` line that keeps paths and personal data out.
  - Fix B117 and the known issues C11 to C14, and cover C6 with that line.
  - Add the Codex read-only sandbox fact (C4).
  - Give subagents repo-relative paths (C18).
- Non-goals:
  - Marketplace readiness (B116).
  - Any change to phase 2 (open-source-files).
  - Git-history rewrite and the by-hand GitHub steps.

2. The work (`D/phase-3/closeout.md` lines 11-58)
- Brief 1, grep leak check: `tools/leak-check.sh` (80 lines) and `tools/test_leak_grep.py` (16 tests). It adds the two-word and joined forms (B117) and exit 2 for an untracked PATH (C19). Whole repo: 0 hits.
- Brief 2, agent files: the five `claude/agents/amc-*.md` files give repo-relative paths, and a test in `claude/tests/test_host_layer.py` pins them.
- Brief 3, common procedures: `common/reference/stage-common.md` and `common/reference/stages/build.md` give the repo-relative path form.
- Brief 4, remove the Python check: deletes `tools/leak_check.py` and its two test files, points the CI step at `bash tools/leak-check.sh`, and removes the C11 to C14 known-issue lines.
- Brief 5, `AGENTS.md` line and sandbox fact: adds the `AGENTS.md` command and line, adds the sandbox fact to `claude/AGENTS.md`, and removes the C6 line.
- Brief 6, intake host file: `claude/reference/host-claude-intake.md` gives repo-relative paths, and a test pins them.

3. User decisions (`D/phase-3/closeout.md` lines 79-93)
- Spec revision 1 request, unsolicited: add a phase 3 for phase 1's code quality.
- C6: "AGENTS.md line covers it (Recommended)".
- Test file: "One small test file (Recommended)".
- Plan approved through plan mode's dialog ("Implement the following plan:").
- C26, joined-name case: "Fix it now (Recommended)".
- Wave 1 lap 1 (missing context): "Lap 2 with sources (Recommended)".
- C27, tracked path with a newline: "Leave it open (Recommended)".
- Wave 1 stop: "Continue (Recommended)".
- Review reading scope: "Sources, rest of phase 3 (Recommended)".
- Wave 2 stop and wave 3 stop: "Continue (Recommended)".
- C28, glossary wording, at this merge stage: "Fix it now (Recommended)".
- Answered at earlier merge stops: C4 "Phase 3 adds it (Recommended)", C18 "Phase 3 fixes it (Recommended)", C19 "Phase 3 covers it (Recommended)".
- No extra Codex lap beyond the limit of 5 was chosen.

4. Checks (`D/spec.md` frontmatter `checks`, run at `0fb3cfdf` on 2026-12-05, all exit 0)
- `python3 -m unittest discover -s common/tests`: 137 tests OK.
- `python3 -m unittest discover -s claude/tests`: 59 OK.
- `python3 -m unittest discover -s tools`: 27 OK.
- `python3 tools/backlog.py check`: 88 entries, 0 errors.
- `claude plugin validate claude`: passed, with the same two warnings as phase 2's merge (no author, no icon).
- `bash tools/leak-check.sh`: 0 hits; run-time names read.
- No checker note is open on the closeout or on any of the six changes.

5. Mitigations
- None. The risk report had 4 low answers (§2, §4, §5, §6) and none high or medium. None were applied, and the plan did not change for them (`D/supporting/decisions/20261203T132546Z-plan-phase-3-approval.md` lines 16 and 90-91; `D/supporting/gates/phase-3/risks.md`).

6. Accepted limitations (`docs/KNOWN-ISSUES.md`; `D/phase-3/closeout.md` lines 111-120)
- Added (1): 2026-12-03, a tracked path with a newline makes the leak check stop with "the scan failed" (exit 2). It fails loudly. None of the 3480 tracked paths has one. Added in `b7674007` and reworded in `988c6ad6`. This is accepted by the user ("Leave it open").
- Removed (5):
  - The C11, C12, C13 and C14 rewrite-mode lines, removed with the deleted Python check (`c58a0b50`).
  - The C6 line, removed in `a43c3bb7`. The check still passes an ordinary-word folder name in prose, and the `AGENTS.md` line is the cover.
- `docs/KNOWN-ISSUES.md` ends with 6 entries; the other 5 are unchanged.

7. Review coverage (`D/phase-3/closeout.md` lines 60-75 and 135-137)
- Plan: Codex 2 of 5. Lap 1 was not ready (2 blocking findings, fixed in `a40e12cc` and `bffb9c4a`). Lap 2 was ready and reviewed those fixes. Plan gates: 3 rounds.
- Briefs: Codex 3 of 5 (lap 1 not ready, laps 2 and 3 ready). Lap 3 reviewed the last fix, `05ab721a`.
- Each change:
  - Brief 1: 3 of 5 (not ready, not ready, ready). The last fix `46b91f8d` was reviewed in lap 3. Gate: 4 rounds, passed.
  - Brief 2: 2 of 5 (not ready, ready). The last fix `999ad868` was reviewed in lap 2. Gate: 4 rounds, passed.
  - Briefs 3, 4, 5 and 6: 1 of 5 each, ready with no findings, no fix after. Gate: round 1 pass each.
- Every last fix was reviewed by Codex, not only gate-checked.
- The later small corrections were gate-checked only:
  - `daa1788c` and `1d71ed03`: count corrections in the briefs.
  - `24fb42fd`: a format-only change.
  - `f9f1c0fa`: the glossary correction (round 9 of `D/supporting/gates/spec.md` passed with no notes).
- The closeout gate (`D/supporting/gates/phase-3/closeout.md`) passed in round 2. Round 1 notes G1-1 to G1-3 were resolved.
- Findings left unfixed: only C27, which the user chose to leave open.

8. What approval permits
- The merge brings these files into main, outside the records:
  - `.github/workflows/ci.yml`, `AGENTS.md`, `claude/AGENTS.md`
  - the five `claude/agents/amc-*.md` files, `claude/reference/host-claude-intake.md`, `claude/tests/test_host_layer.py`
  - `common/reference/stage-common.md`, `common/reference/stages/build.md`
  - `docs/BACKLOG.md` (B117 removed), `docs/GLOSSARY.md`, `docs/KNOWN-ISSUES.md`, `docs/supporting/amc-notes.md` (+5 lines)
  - `tools/leak-check.sh` and `tools/test_leak_grep.py` added; `tools/leak_check.py`, `tools/test_leak_check.py` and `tools/test_leak_rewrite.py` deleted
- Net across the 21 files outside `docs/deliverables`: +342/-1199 lines, in 133 commits.
- Phase 3 is the last phase. The spec's `phases` are [personal-data, open-source-files, leak-check-rework]. After the merge, the by-hand GitHub release steps remain (`D/spec.md` → `## Non-goals`: after the last phase merges), and B116 marketplace readiness stays a separate deliverable.

observation: `docs/supporting/amc-notes.md` already holds 5 phase 3 entries that the merge brings in. They cover `review-change.md` having no slot for a standing decision and no private-name warning, its "Read only" list missing a brief's inputs, a known-issues line making a later brief's test stale, and the `read:` check passing a file the checker did not open. No new entry is needed.
observation: the closeout says an extra review lap by the user's answer (lap 2 of 5) was used inside the limit; no action needed.

candidate issue: none new.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan; confirmed by the user in chat: merge phase 3 locally
