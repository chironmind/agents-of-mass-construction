---
type: log
summary: Pre-review gate of phase-7/spec-change: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no note is blocking. The one minor note, G1-1, goes to a fresh writer and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The orchestrator's own search of the proposal finds "question 5" in all three proposed texts (lines 33, 53 and 76), so the writer is given all three, not only the two the note names. The proposal acts on the owner's answer at the plan stop, `supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md`.

Check 1: Each change's current text occurs exactly once in the spec, as one exact substring, line breaks included. All three fall under `## Decisions`.
- Change 1: 1 occurrence, spec lines 325-328, bullet "Backlog entries in release 3".
- Change 2: 1 occurrence, spec lines 371-373, bullet "Barriers" (G6).
- Change 3: 1 occurrence, spec lines 382-384, bullet "Kept as they are".

Check 2: Applying the three replacements in memory leaves the spec at 401 lines, so the cap holds. The line counts are 4→4, 3→3 and 3→3. The longest proposed line is 98 characters, against 98 for the longest current line in the changed texts. The spec's own longest line is 320 characters, but its wrapped prose runs to about 100.

Check 3: No change touches `## Goals`, `## Non-goals` or `## Phases`. The `procedures` Phases line ("the risk questions trimmed (B32)") stays true. No change alters what a phase delivers beyond the owner's answer.

Check 4: The proposed texts match the decision record.
- The record says question 5 "Missing tools" stays, checks versions against CI's, and gives six questions. The proposed text agrees. B32's entry drops Q5, Q7 and Q8 and merges Q2 and Q4, so with Q5 kept it drops two and merges two (9 − 2 − 1 = 6).
- "Without its new version check" is kept, as the task requires.
- The grep over the spec finds hits only at lines 327-328, 371-373 and 382-383, and the three changes replace all of them. No unchanged hit disagrees, and there is no other mention of "three dropped", "question 5", "is open" or "Missing tools".
- The proposed texts do not contradict each other.

Check 5: The proposal and the plan agree.
- The plan's row 2 lists the six questions, with question 4 "Missing tools" carrying the CI sentence.
- The "Approach" bullet on B32 and the "For the owner" bullet say the same as the proposed text: two dropped, two merged, no new version check, question 5 kept.
- The plan says the changes are in `D/supporting/phase-7-spec-change.md` and applied on the plan's approval, which matches the file. It gives no change count.

Check 6: Terms ("risk question", "risk check", "spec-change proposal") match the glossaries. The spec is cited by section heading (`## Decisions` → bullet name), with line counts only as extras.

One new note, minor.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-7-spec-change.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/phase-7-spec-change.md:53,76 — The proposed texts call the kept question "risk question 5" and "question 5". Row 2 renumbers it, and after phase 7 `common/reference/risk-questions.md` holds it as question 4 (plan row 2: "4 Missing tools"). Trigger: a later reader checks the spec against the file once phase 7 has merged. Consequence: the spec's "question 5" no longer matches the file's numbering, and nothing in the text says it is today's number. Evidence: code path, plan row 2 and its B32 bullet. Origin: new in this work; the old spec text already numbered it 5 and only became stale with the renumbering. Unverified: any harm beyond a confusing cross-reference. — Name the question by its title with its number marked as today's, for example `"Missing tools" (question 5 today, question 4 from release 3)` in Change 2 and `the "Missing tools" question` in Change 3, keeping the same line counts.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): G1-1 is settled by the send-back's diff, and no new note is raised; no note is open, so the gate passes. One proposed line is 102 characters; the spec already has 22 lines over 100, and its cap counts lines, which stay at 401. The proposal goes to the reviewer's third lap with the plan.

Recheck of phase-7/spec-change, round 2.

I ran the diff and read all of it. I ran the mechanical check in memory only and wrote nothing.

- Each "Current text" block is an exact substring of spec.md and occurs once. The three Current blocks are 4, 3 and 3 lines, and the three Proposed blocks have the same counts (4, 3, 3). The diff changed no Current block.
- Applying all three changes in memory leaves spec.md at 401 lines, the same as today and at its cap.
- The longest proposed lines are 102 characters (Change 3), then 97 and 96.
- `grep` for "question 5" and "question 4" gives three hits, all allowed. Line 9 is the opening paragraph's marked old number, "question 5 before release 3". Lines 45 and 68 are inside Change 2's and Change 3's "Current text" blocks.
- All three proposed texts (Change 1 line 33, Change 2 line 53, Change 3 line 76) name the question by its title, "Missing tools", with no number.
- The proposed texts still say what the owner chose and no more: the question stays and also checks tool versions against CI's. Change 1 keeps "B32 drops two questions and merges two, without its new version check".
- The owner's decision record and plan row 2 agree with this: "Missing tools" stays (plan row 2: "4 Missing tools") with the version check added.
- I raised no new note. The title is enough to find the question in `common/reference/risk-questions.md`, which has a "Missing tools" entry and, per plan S4, one such line after the phase.

G1-1 [minor] resolved

pass
