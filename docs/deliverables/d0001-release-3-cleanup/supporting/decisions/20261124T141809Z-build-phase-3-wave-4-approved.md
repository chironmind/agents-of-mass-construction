---
type: log
summary: build-phase-3-wave-4-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 4, the last wave of phase 3, is merged into the phase branch. The progress page now shows a review's verdict only as the reviewer gave it. Its empty known-issues text now says an issue the user decided to leave open goes in docs/KNOWN-ISSUES.md, and a new test pins both changes. Codex's review: ready, no findings (1 of 5 laps used, nothing fixed after it). The checker passed it with no notes, and the brief's test plus all five checks pass. The phase-wide leftover searches are clean. The plan's allowed list missed two lines; neither needs a fix: one is an allowed line an earlier wave moved, the other an older docstring in the check script about the user's own decisions, not deferral machinery. Codex's own tests pass (289). Nothing is deferred or accepted. Approving ends the build stage. Next is phase 3's merge stage: the closeout, Codex's tests on the phase branch, then the merge question. Approve wave 4?

**Options:** Continue (Recommended) — Wave 4 is recorded as approved and this run ends. Type /clear, then /amc:pbbm, and phase 3's merge stage starts. | Stop — Nothing is approved. A handoff note is committed and the run stops; the next /amc:pbbm asks this again.

**Answer:** Continue (Recommended)

Approval brief (a fresh read-only writer, sonnet/medium, at 2fcae1d9), word for word:

Approval brief: phase 3 wave 4 (`update-the-progress-page-and-sweep-the-phase`), merged at `2fcae1d9` (brief commit `2a27e84c`, change `20d96d67`, merged as `d4071edc`).

**Built, and why**
- The progress page now shows a review's raw verdict only. Row 8 (wave 3) removed `effective_verdict`, `deferred_findings`, `accepted_findings` and `unsettled` from `status`, but the page still read them (brief `## Context`; plan.md `## Briefs`, wave 4 row).
- `claude/templates/progress.html`: `verdictText(r)` returns `r.verdict || "?"`. `verdictClass` uses `VERDICT[r.verdict]`. The empty known-issues text now says "An issue the user decided to leave open goes in docs/KNOWN-ISSUES.md." The diff is 17 lines changed in the page and 7 added in the test.
- `claude/tests/test_host_layer.py`: a new test, `test_the_progress_page_shows_the_raw_verdict_only`. It asserts the four removed names are absent and that `VERDICT[r.verdict]` and the new text are present. The gate checked that these asserts fail without the edit (gate record, lines 14-22).
- Goals: the page, its pin, and the phase's four leftover searches (S1 to S4) over the whole tree (brief `## Task`).
- Non-goals: no other file is edited, and `codex/` is read-only. A hit outside the two files is listed as `unsettled:`, not fixed (brief `## Context`).

**Decisions: the two unlisted S1 hits**
- S1 returns 56 lines against 37 allowed. The other 19 are allowed additions (`MachineryGone` 13, `test_common_layer.py` 3, `test_host_layer.py:141` and `:189`) plus one unlisted hit (gate record, lines 24-31).
- `claude/AGENTS.md:178` (`deferred_tools_record`) is the allowed `:180` moved by 2 lines. Wave 1's commit `b73b3865` shifted it. It names a Claude Code attachment, not the machinery.
- `common/scripts/amc_check.py:452` is a docstring in `issue_provenance`. It is on the user's-decision path that stays, and predates the phase (commit `71813b83`). It is not machinery, and nothing needs fixing (gate record, lines 33-39).
- The plan's allowed list should have named it. It stays as a reported `unsettled:` line, and no edit was made.

**Checks that ran**
- The brief's `test`, run by the orchestrator at `20d96d67` with `TMPDIR` under `~/Projects/amc-probes/`: `unittest discover` on `claude/tests`, `common/tests` and `tools`, then `claude plugin validate claude` and `python3 tools/backlog.py check`. All pass (gate record, line 12).
- `amc_check.py diff <brief> --base amc/d0001/phase-3`: ok (same line).
- Sweep S2, S3 and S4: clean. The only S2 hit is the allowed `assertNotIn` at `test_host_layer.py:141`. The `_readiness_` and `'unsettled'` searches and the `codex/` searches return nothing (gate record, lines 41-43).
- Codex suite: the builder ran it, 289 tests OK (review lap, `## Outcome`, line 74). The gate checker did not rerun it (gate record, line 45).

**Review**
- Gate: round 1, full read, pass, no notes, 0 of 2 send-backs.
- Review lap 1 of 5 (4 left): verdict ready, no findings, no open findings, no fix after lap 1. `readiness` reports `gate_complete` true (lap-1 `## Reply` and `## Outcome`, lines 57-75).
- Coverage: the whole diff, both touched files, the plan's leftover check and the glossary were read (gate record, line 47).

**Limitations, deferred or accepted issues**
- None. `docs/KNOWN-ISSUES.md` gains nothing (lap-1 line 72).
- One open observation: the unlisted `amc_check.py:452` hit, judged not a leftover. It has no standing as a deferred or accepted issue.

**What approving permits**
- The phase's merge stage: closeout, the Codex suite on the phase branch, then the merge question. This was the phase's last wave.

**Wording**
- The gate record says the S1 lines were reconciled by the checker. The lap outcome says S1 was checked only against the 37 allowed lines. The builder's count of the 37 was not shown, but the checker confirmed it holds.

candidate issue: none
proposal: Fix the plan's S1 allowed list for the next sweep, or reword the `issue_provenance` docstring at `common/scripts/amc_check.py:452` so the pattern stops matching. Not planned because it is outside this brief's files and is not a defect.
amc note: none

Orchestrator: the proposal is not added to docs/BACKLOG.md: the phase sweep it serves is finished and the docstring is correct.
