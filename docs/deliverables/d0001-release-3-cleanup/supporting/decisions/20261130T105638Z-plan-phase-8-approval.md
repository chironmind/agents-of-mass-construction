---
type: log
summary: plan-phase-8-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Approve the plan for phase 8 (backlog-and-records), the last phase of release 3, or request changes?

**Readiness.** Codex reviewed the plan three times, 3 of 5 laps used, no extra lap asked for. Lap 1: not ready, three blocking findings. Lap 2: ready, all three resolved, no new finding. Lap 3: ready, no finding, on the changes from your seven answers at this plan stop. Raw verdict: ready. Effective readiness: ready; nothing is open, deferred or accepted. Every fix was reviewed by Codex itself, not only passed by the checker, and every change to the plan since its draft has been reviewed by Codex.

**Risk check.** No high or medium risk (five low), so no fix was applied to the plan and there is none for you to drop. The report names two optional edits that are not applied; say so if you want either: (a) the plain `git rm '<folder>/*.py'` form for the record-code deletion, in case a builder's shell refuses the piped form (a scout's probe ran both forms without refusal); (b) one sentence that the Codex suite is judged by its exit status and final "OK", because a passing run prints "FAIL synthetic failure".

**No spec change.** The plan has no spec-change proposal.

**Told, not asked** (besides the plan's own "Told" list, in point 3 of the brief):
- The split of the record code rests on commit history (Claude's co-author line, and which other folders the commits touch). It is not proof of who wrote the two folders now given to Codex.
- One call of mine: a writer kept one known-issues line as stale (a Codex controller saved with no pin can block the next start). I read Codex's code, judged it still live, and had it moved into Codex's twenty. The checker agreed, and Codex's laps 2 and 3 read the plan with that move in it.
- One record left as it was: the risk report cites the plan's lines as they stood before the review fixes. It is the record of that check and was not rewritten.
- One note for AMC's own backlog, written this stage: nothing in the Claude edition reads which edition is running a project.

**For a full reading:** `docs/deliverables/d0001-release-3-cleanup/phase-8/plan.md` (290 of 300 lines). It is on the progress page: https://claude.ai/artifact/DBHhpqsK1Egj6HxRxfN6ia

## The approval brief, word for word

(A read-only writer prepared it. I checked it against its sources and had the same writer correct three points once: the count of checker notes, one garbled "Told" item, and what runs before the merge question. This is the corrected text.)

APPROVAL BRIEF (corrected): phase 8 plan, "backlog-and-records" (d0001, last phase), plan.md at c34eb5df (text last changed 05ce90f6), 290 of 300 lines

1. Delivers [spec.md:133]: backlog tool cut to `check` and `list`; finished entries and section tracking out of docs/BACKLOG.md; this intake's entry changes made; record code out of docs/supporting/; every known-issues line fixed or put to the owner. Does not [plan.md "No brief changes"]: touch the review policy, deliverables.md or handoff.md (release 2 reads them). Memory has no row. No UI change (`ui: no`). The progress-page fix is not done; it becomes a Later entry.

2. Work approved: 9 briefs, 4 waves [plan.md "Waves"]
- W1 row 1: backlog.py keeps only `check` and `list`; its tests are trimmed.
- W1 row 2: one `git rm` of the 3 record-code files in `v1.2-build/`.
- W1 row 3: AGENTS.md, CLAUDE.md and GLOSSARY.md stop naming the removed commands.
- W1 row 9: one phrase in the project template, "each blocker" becomes "each blocking finding".
- W2 row 4: removes 26 finished entries (the old review's tidy list included) and the Approved-at, Commits and Touches fields; edits the two templates and PROPOSALS.md. Check afterwards: 38 entries.
- W3 row 5: adds 6 entries (4 practices, the "every user decision links a record" gap, the station name); rewrites 3 old entries' "Now:" lines. Check afterwards: 44 entries.
- W3 row 6: writes Codex handoff 1.
- W4 row 7: known-issues sweep. W4 row 8: lap metadata becomes required in `render_lap`.
Codex's part [row 6; "Codex in step"]: starts after waves 1-3 merge, clean tree, no brief branches. It gets: (a) one scripted `git rm` of 222 record `.py` files in its five record folders (79 of them are the two folders you assigned to it); (b) pass lap metadata at 3 test call sites (test_review_sessions.py :491, :513, :570), or drop a test that only covers the no-metadata path; (c) fix 20 known-issues lines in step, or show them gone. Wave 4 starts at Codex's commit. It writes only in `codex/` and those folders. A call kept, a line unfixed, or a failure needing a change outside `codex/` goes in `unsettled:` as a blocker for you.

3. Your seven answers as applied [gate plan.md "User decision"]:
- Close the old review's tidy list entry; row 4 removes it.
- Rewrite the 3 old entries' "Now:" lines; all stay open.
- Record code split by who wrote it: Claude removes 3 in `v1.2-build/`; Codex removes 79 in `claude-reviewer-continuity/` and `review-readiness/`.
- Codex fixes its 20 minor known-issues lines in step; one it reports unfixed stays and goes to the merge question; no backlog entry.
- Remove the 10 lines about what kept records say; the records stay as written.
- Keep your own 4 lines byte for byte.
- Station name: a Later backlog entry; its known-issues line is removed.
Told at this approval [plan.md "Told"]: new practice and gap entries are Later priority; all other statuses and priorities are kept; the intake gets an entry copied to a file (row 3: AGENTS.md says to copy an entry's text out of the backlog into a file, then run intake on it); the entry on a clear after each wave (B11, orchestrator context) loses its "Shared with" item, whose entries are all done and which names the removed `drift` command; the entry on a prioritised project list with a one-page plan summary (B58) and the entry on overlap tracking and a release line (B60) get their tracking sentences reworded to say release 3 removed the tracking (row 4); the entry on Codex's charter still describing the host takeover (B62) stays open because no decision of the spec names it; the entries on configurable hard-coded values (B31), a dense agent-only document format (B33) and a SessionStart hook on /clear (B35) stay as they are; the glossary's "compact status" entry cites "(B10)", which row 4 removes, so it becomes "(d0001 intake Q14)"; known-issues line 25 ("blocker" read as one question per blocking finding) is fixed in one sentence of the project AGENTS.md template and its copy, and the charter and glossary keep "the blockers left", which you are asked about at the lap limit.

4. Decisions the plan makes unasked:
- New entries are B65-B70, open, priority Later, Plan none, dated 2026-11-22 (the intake date), except the station name, dated 2026-11-30. Quotes are your option labels or typed words [plan.md "New entries"].
- The 28 stale known-issues lines go on evidence at HEAD: searches finding a name, file or code path gone, and code reading; behaviours were not re-run. Lines whose effect the code can still produce stay and go to Codex.
- A line Codex reports unfixed stays and goes to the merge question. A line reported fixed or gone is removed with its carried copy. Lines left: 4 to 24.
- Order: handoff after waves 1-3; then Codex; then row 8 (metadata required) and row 7 after Codex's commit, so row 8 removes only what Codex stopped calling.

5. Checks [plan.md "Checks"; spec.md "## Checks"]: every brief runs the spec's 5 checks (common, claude and tools suites, `claude plugin validate claude`, `backlog.py check`), TMPDIR under ~/Projects/amc-probes/<title>/, and ends with its leftover searches. Row 8 also runs the Codex suite with PYTHONDONTWRITEBYTECODE=1. Row 7 runs release 2's `amc_check.py issues --base main` and checks kept lines byte for byte against main. Codex's end condition [row 6]: Codex suite passes, porcelain empty, no diff in common/claude/tools, record-code count 0. Before the merge question [spec.md "## Constraints", "## Checks"]: the Codex suite is not among the spec's checks; the session runs it on the phase branch and gives its result in the question. On a failure the session asks you (a blocker); you choose a fix brief for a regression in `common/`, or Codex's adaptation on the phase branch from a Codex handoff, reviewed as Codex's own work.

6. Mitigations: none applied (no high or medium risk; 5 low) [risks.md]. Optional, not applied: (a) the direct `git rm '<folder>/*.py'` form for row 2 and Codex's removal, in case the `xargs` form is refused; (b) one sentence that the Codex suite is judged by exit status and a final "OK", since passing runs print "FAIL synthetic failure".

7. Limits and risks: nothing is deferred or accepted; this stage added no known-issues line [triage.md]. Stated open or unverified:
- The vendor split rests on commit history, not proven.
- The four kept lines' behaviours were read, not re-tested.
- The station-name cause is untested; no suite opens the page.
- A builder's permissions may refuse row 2's form (unverified); a refusal goes to you.
- C42 (a lap admitted twice across editions) is unverified and outside this phase; the disposition sends it to an AMC-notes line. C43 is folded into Codex's 20.
- Tool facts were not re-probed on the newer versions.

8. Review: plan gate 8 rounds, 3 passes (rounds 3, 6, 8); 12 notes (G1-1 to G1-8, G2-1, G4-1, G5-1, G7-1), all fixed (the risk report's own gate had its 8 notes fixed too). Reviewer laps 3 of 5: lap 1 not ready (3 blocking, all fixed); lap 2 ready, the three resolved; lap 3 ready, no finding. Lap 3 reviewed your seven answers as applied and the one corrected phrase, so the latest changes were reviewed by Codex, not only checked. Nothing deferred or accepted; the plan text is unchanged since lap 3.

9. Approval permits: the next stage only, writing and reviewing the briefs for these 9 rows; nothing builds until then. The plan becomes approved and changes only through AMC's commands.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
