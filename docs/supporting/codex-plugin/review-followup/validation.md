---
type: log
summary: Codex suite and review-record parser probe pass; manual procedure scenarios and preserved-package checks.
status: passed; Claude implementation review ready
---

# Validation

Claude Opus 5.5 / xhigh returned `ready` in implementation lap 3. The preceding
review resolved the final plan findings; final source hashes match the relevant
implementation-review inputs (`final-verification.json`).

- `python3 -B -m unittest discover -s codex/tests`: 137 tests pass; `tests.log`.
- `python3 -B docs/supporting/codex-plugin/review-followup/probe_review_outcome.py`:
  pass. The real review CLI carries and resolves a finding from a previous lap with
  both `## Outcome` and `## User decision`. A non-resolved accepted finding stays in
  raw reviewer counts; the procedure excludes its ID from actions without claiming
  it was fixed. `outcome-probe.json` holds results; fixtures are private and synthetic.
- `git diff --check`: passes.
- `probe_review_baseline.py`: pass. A synthetic Git history reproduces the lost diff
  when an outcome append becomes the latest lap-file commit, and proves that selecting
  the lap's creation commit retains the entire minor fix. `baseline-probe.json`.
- After the implementation review fixes, the three host/reference checks pass again
  (`final-reference-checks.log`). Runtime code remains unchanged.
- `preservation.json`: all 74 installed 0.1.1 package files and all 51 original Claude
  baseline files match their recorded hashes. No installation or live-demo mutation.

## Manual procedure walkthrough

These are inspections of instructions, not a new live model qualification run.

| Case | Route in the changed procedure |
|---|---|
| Lap 2 leaves minor findings | Fresh fixer, gate, saved outcome, lap 3, reassess findings. |
| Ready without changes or notes | Finish; do not use remaining laps merely to reach five. |
| Only minor checker notes remain | Existing minor-fix step; gate and another review while budget remains. |
| Minor fixes at lap 5 | Existing checker-only completion; disclose missing Claude follow-up. |
| Blocker remains at lap 5 | Existing recorded user decision; no automatic sixth lap. |
| Accepted finding carried to an owner-requested extra lap | Keep original list and decision; exclude its ID from triggers/fixes; do not call it resolved. New regressions remain actionable. |
| Resume after a committed minor fix, before review | Reuse unchanged fix and gate; outcome points to the follow-up lap due. |
| Resume immediately after lap k+1, before its outcome | Setup and the build fixing marker collect standing accept-as-is and leave-unfixed decisions from all subject laps; the older decision still excludes the carried ID. |
| Outcome append followed by next review | Use the lap's creation commit for document diffs, so the fix remains visible. Commit outcomes immediately before merges, questions, dispatch or another builder's stray check. |
| Owner edits at approval | Existing writer/gate/re-ask route, review only on request. |
| RULE-16 correction | Existing rule unchanged; does not start a lap. |
| Guided approval | Fresh read-only reader prepares bounded brief for current revision; record it with the question. |
| No-stop approval | No additional reader or unseen approval brief. |
| Walkthrough in chat/controller | Explain bounded sections through a reader; include explanation in visible question flow; await a real approval answer. |
| Walkthrough selected without a named section | Reader explains each section briefly in document order, without any file writes, including normal writer side-note files. |
| Walkthrough followed by approval/edit/stop | Stage decision record for approval, include with edit gate, or checkpoint at stop. |

The change is procedural Markdown. Automated tests check the existing parser and
structural contracts, not whether future model sessions follow every instruction.
Run 6 remains on its unchanged installed package; the new presentation still needs
demonstration after the next package update.
