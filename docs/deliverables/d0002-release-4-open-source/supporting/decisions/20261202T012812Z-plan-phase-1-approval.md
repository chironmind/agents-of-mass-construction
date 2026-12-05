---
type: log
summary: plan-phase-1-approval: the user's answer, word for word.
---

**Asked:** Approve the plan for phase 1 (personal-data) of d0002, with its three spec changes, or request changes?

**Readiness.** Codex reviewed the plan twice, 2 of 5 laps used. Lap 1: not ready, two blocking findings. First, two decision records still named your ordinary-word project in prose. Second, the email exemption was wider than the spec change allowed. Lap 2: ready, both resolved, no new finding. Raw verdict: ready. Lap 2 reviewed the fixed plan and proposal, so every fix was reviewed by Codex, not only passed by the checker. No minor finding was fixed after the last lap, none is left unfixed, and no checker note is open on the plan, the proposal or the risk report.

**What you do with this approval.** Write the private list at `~/.config/amc/leak-check-private.txt`, outside the repo and never committed, before wave 2 builds. Brief 2's test fails without it, and only you can write it. Write one entry per line:
- `never <word>` for a folder name that is an ordinary English word;
- `always <name>`, or `always <name> <folder>`, for each short name of another project.
It did not exist on 2026-12-02. Approving also accepts the plan's user-name placeholder, `user`, and the label form `project-a` to `project-z`, then `project-aa`, in sorted order.

**Risk check: 0 high, 2 medium, 4 low. Both medium mitigations are applied; you may drop either.**
- Live content and sandbox limits. Evidence: `~/.config/amc/` does not exist, so the run-time names cannot be read yet. Change: you write the private list at this stop. A `run-time names: not checked` summary fails every cleanup brief's test and the whole-repo run, even at exit 0 (candidate C5).
- Size and time. Evidence: brief 2 was the largest brief, and one cleanup scan prints 1239 hit lines. Change: brief 2 is split in two (9 briefs, 5 waves), and cleanup builders read only the summary lines and `| head`.
- Not applied: "run waves 3 and 4 in the unsandboxed session, not a read-only lap". The report's own gate found it did not match the plan, and the report's fix dropped it.

**Spec changes, applied on approval** (`docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md`):
- Change 1. Document: `spec.md`. Section: `## Constraints`, the bullet "No committed file lists the user name or the other projects' names."
  - Current text: "… The leak check's committed patterns catch any absolute home path, Claude's transcript folder names and emails other than GitHub noreply; run on this machine, it also reads the user name, the `~/Projects` folder names and the private list at run time (…). CI runs the committed patterns only."
  - Proposed text: "… The leak check's committed patterns catch any absolute home path and Claude's transcript folder names, but the placeholder users `user` and `private`, and emails other than GitHub noreply or at exactly `example.com`, `example.net`, `example.org` (reserved), `example.invalid` (test fixtures) or `example.inval` (six records' cut copies of them); run here, it also reads the user name, the `~/Projects` folder names and the private list (…). CI runs the committed patterns only."
  - Why: the Codex edition's tests, which no brief may change, hold `/home/private/…` and `example.invalid` emails.
- Change 2. Document: `spec.md`. Section: `## Constraints`, "The leak check's run-time names", the item "the names it matches".
  - Current text: "each folder name except `amc`, `amc-release`, `amc-probes` and the private list's never-flag words, plus every always-flag short name, whether or not a folder has it;"
  - Proposed text: "each folder name not starting with `.`, except `amc`, `amc-release`, `amc-probes` and the private list's never-flag words, plus every always-flag short name, whether or not a folder has it;"
  - Why: `.claude`, `.codex` and `.agents` would flag 420 tracked files.
- Change 3. Document: `docs/GLOSSARY.md`. Section: the entry **leak check**.
  - Current text: "… its committed patterns catch any absolute home path, Claude's transcript folder names and emails other than GitHub noreply; run on the owner's machine it also reads the user name and the `~/Projects` folder names at run time, never written down. …"
  - Proposed text: "… its committed patterns catch any absolute home path and Claude's transcript folder names, but the placeholder users `user` and `private`, and emails other than GitHub noreply or at the exact example domains the spec lists; run on the owner's machine it also reads the user name, the `~/Projects` folder names not starting with `.` and the private list at run time, never written down. …"
  - The spec goes from 199 to 201 lines, within its 401-line cap.

**Decided at this stage, by you:** Codex laps run under your allowance exception for the rest of d0002, until 2026-12-06 08:54 UTC. Candidate C6 is left open on the known issues list: a new record naming the never-flag project in plain prose still passes the leak check.

**Told, not asked:**
- Candidate C4 is still open. It proposes adding the plan's Codex sandbox probe to "Verified tool facts" in `claude/AGENTS.md`. It is not this phase's work, and I will ask you about it before the merge approval.
- Claude Code on this machine is now 2.1.334, while the spec pins CI to 2.1.333. That only matters for phase 2's CI workflow, and I'll raise it there.
- To check the sandbox facts, a writer ran a read-only `codex sandbox` probe (a command, not a Codex agent).
- I told the first writer the spec was at its 401-line cap. It is 199 lines. The later writers had the right figure.
- Two small corrections of my own are committed. A gate record began with a note Claude Code adds to hand-backs, which is not the checker's words, so it was removed. My first known-issues line for C6 failed the issues check and was reworded.
- Every record this stage wrote keeps paths repo-relative or from `~/`, and none holds the home path or the user name (checked on each commit).

**For a full reading:** `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` (300 of 300 lines) and the proposal above. Both are on the progress page: https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia

## The approval brief, word for word

Approval brief: phase 1 `personal-data`, d0002 (commit 6fcf1f86). Paths are repo-relative to `docs/deliverables/d0002-release-4-open-source/` unless they start `docs/` or `tools/`. Plan = `phase-1/plan.md`.

**1. Goals and non-goals**
- Goal (plan:13-15): the leak check `tools/leak_check.py` with tests, a rewrite of every tracked file it flags (records by folder, the backlog, four Claude edition lines), and the check passing on the whole repo. This delivers the spec's `## Phases` personal-data entry (`spec.md:116`).
- Non-goals stated in the plan: no brief lists a file under `codex/`; nothing goes to GitHub; nothing is deleted (plan:14-15). Spec non-goals still apply: no history rewrite, no GitHub steps, no marketplace work (`spec.md:27-39`).

**2. Work approved: 9 briefs in 5 waves** (plan:262-300)
- Wave 1, brief 1: build `tools/leak_check.py` and `tools/test_leak_check.py`. It has committed patterns (home path, transcript folder, email), run-time names read from a private list, and output that never shows matched text.
- Wave 2, brief 2: add `--rewrite` text rules (link to relative, home to `~`, user name to `user`, names to labels) plus rename. It reads a labels file and refuses a name with no label.
- Wave 3, brief 3: the rewrite writes the labels file under a lock and adds a link check (a link that resolved before and not after is exit 1, nothing written).
- Wave 4, five parallel briefs on disjoint files:
  - 4: `docs/supporting/codex-plugin/` (110 files).
  - 5: d0001's records (175 files).
  - 6: the codex-usage-feedback, vendor-split-codex and claude-reviewer-continuity records (152 files).
  - 7: 28 other `docs/supporting/` folders, `risk-check-data.md` and `docs/BACKLOG.md` (123 files). It also renames `run1-<project>-proposals.md` and runs `backlog.py check`.
  - 8: four Claude edition files (4 files). It also renames the test at `claude/tests/test_usage.py:456` by hand.
- Wave 5, brief 9: clean this deliverable's records and `amc-notes.md`, rerun the rewrite over what wave 4 touched, rewrite the never-flag word's prose mentions in 3 records, then run the check on the whole repo.

**3. Decisions, owner duties, and the proposal's changes**
- Placeholders (plan:173-179): home path becomes `~` (spec); user name becomes `user` (the plan proposes it, for the owner to approve); labels run `project-a` to `project-z`, then `project-aa`, in sorted order. No committed file maps a label to a project.
- The owner writes `~/.config/amc/leak-check-private.txt` at the plan stop, with approval (plan:181-185). It lists each never-flag word and each always-flag short name, with its folder where it has one. Format: `never <word>`, `always <name>` or `always <name> <folder>`. Without it brief 2's test fails and its builder reports a blocker only the owner can clear. The file did not exist on 2026-12-02 (plan:62). The plan asks for no names in chat.
- Plan decisions:
  - Private list present but projects folder not listable: exit 2, not "not checked" (plan:105-108).
  - Never-flag word is flagged only in path form; its prose mentions in this deliverable's records are rewritten by brief 9 (plan:233-244).
  - Records written after brief 9 keep paths repo-relative. The closeout adds the leak check to `checks`. A hit there is fixed by a new last-wave brief, added on the owner's "add" (plan:246-260, C2/C3).
- Proposal `supporting/phase-1-spec-change.md`, 3 changes:
  - Change 1: `spec.md` → `## Constraints`, bullet "No committed file lists the user name…". The committed patterns now leave alone the placeholder users `user` and `private`, and the email domains `example.com`, `.net`, `.org`, `example.invalid` and `example.inval` (:8-44). Reason: the `codex/` fixtures cannot be changed.
  - Change 2: same section, the "names it matches" item. Folders starting with `.` are skipped (:46-70). Reason: `.claude`, `.codex` and `.agents` would flag 420 files.
  - Change 3: `docs/GLOSSARY.md`, the **leak check** entry. It carries the same two changes and names the private list (:72-88).
- If any change is refused, the plan comes back (plan:197-198).

**4. Exact checks**
- Spec `checks` (`spec.md:6`):
  - `python3 -m unittest discover -s common/tests`
  - `python3 -m unittest discover -s claude/tests`
  - `python3 -m unittest discover -s tools`
  - `python3 tools/backlog.py check`
  - `claude plugin validate claude`
  - The leak check is not in `checks` during this phase. The closeout adds `python3 tools/leak_check.py` (`spec.md:142-148`; plan:253).
- Leak check runs per brief (plan:166-168, 207-210, 224-244):
  - Briefs 1-3: their own tests. Briefs 2 and 3 also run `python3 tools/leak_check.py tools`, expecting exit 0 and `run-time names: read`.
  - Briefs 4-8: the rewrite exits 0 with `links: … 0 broken`. Then `python3 tools/leak_check.py <its paths>` exits 0 with `run-time names: read`, and the spec's `checks` pass. A "not checked" summary fails even at exit 0.
  - Brief 7 adds `backlog.py check`. Brief 8 adds a `git grep` for the old test name returning nothing.
  - Brief 9: the same on its paths, a read-only count of the never-flag step equal to 0, then `python3 tools/leak_check.py` with no path on the whole repo: exit 0 and `run-time names: read`.

**5. Mitigations** (commit `85d939eb`)
- Applied, risk 2 (live content and sandbox limits). Evidence: no private list exists yet (plan:62). Change: the owner writes it at the plan stop, and a "not checked" summary fails the cleanup tests and the whole-repo run (candidate C5).
- Applied, risk 5 (size and time). Evidence: the biggest brief has 1239 hit lines. Change: brief 2 split into two (9 briefs), and cleanup builders read only the summary lines plus `| head`.
- Not applied: "run waves 3 and 4 in the unsandboxed session". The gate found it did not match the plan and the report's fix dropped it. Low answers' mitigations were not applied.

**6. Accepted limitations**
- C6, `docs/KNOWN-ISSUES.md` (last line): after the cleanup, a new record naming the never-flag project in plain prose still passes the check, here and in CI. It was left open by the owner (`supporting/decisions/20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md`). Revisit when outside contributors write records. Recovery: rerun brief 9's step by hand.
- C2, C3 and C5 are settled in the plan. C4 is not accepted: it is open and still to be put to the owner before the merge approval. It proposes adding the Codex read-only sandbox probe to `claude/AGENTS.md` → "Verified tool facts" at closeout (`supporting/issue-candidates.md` → `## C4`, lines ~44-52).
- Owner decision at this stage: the Codex allowance exception covers the rest of d0002, until the window resets on 2026-12-06 08:54 UTC (`supporting/decisions/20261202T002255Z-plan-phase-1-codex-allowance-rest-of-d0002.md`).

**7. Review coverage**
- Codex used 2 of 5 laps.
  - Lap 1 (`supporting/reviews/phase-1/plan/lap-1.md:54-67`): not ready, 2 blocking.
  - Lap 2 (`lap-2.md:66-77`): ready, both resolved, no new finding. It reviewed the fixed documents.
- Gates, all pass:
  - Plan, round 4, nothing open (`supporting/gates/phase-1/plan.md:101-130`).
  - Spec change, round 2 (`supporting/gates/phase-1/spec-change.md:22-37`).
  - Risks, round 2 (`supporting/gates/phase-1/risks.md:33-46`).
- The plan's frontmatter still says `status: draft`. The plan is 300 lines, at its cap.

**8. What approval permits**
- The proposal is applied to `spec.md` → `## Constraints` (Changes 1 and 2, adding 2 lines: 199 to 201) and to `docs/GLOSSARY.md` → **leak check** (Change 3, same line count).
- The plan is then approved. The owner must write the private list at the same time.
- Briefs then run, starting with wave 1 (brief 1 alone). Wave 4's cleanup then rewrites about 568 files in place.
- Nothing goes to GitHub, and `codex/` is not touched.

**Observations (nothing written, per the read-only rule):** none outside C4. No limitation or AMC problem found beyond the candidates above. candidate issue: none new.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** User has approved your plan
