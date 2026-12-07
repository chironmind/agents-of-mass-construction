---
type: log
summary: Pre-review gate of phase-1/closeout: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md, ~/Projects/amc-release/common/templates/closeout.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-1/, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-4/, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/reviews/phase-1/, docs/deliverables/d0003-public-ci-and-marketplace/supporting/reviews/spec/, docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-1/, docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/spec/, docs/deliverables/d0003-public-ci-and-marketplace/supporting/issue-candidates.md, docs/KNOWN-ISSUES.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/, docs/PROPOSALS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, git log main..amc/d0003/phase-1, git log main -- spec glossary risks, git log -p KNOWN-ISSUES

Checks 1 and 2 are clean. Check 3 has one note (G1-1), and I found one other omission (G1-2).

**Check 1.** I read all 12 decision records and matched each against the closeout.
- C1, C2, C4, the Codex brief format, the gate subject, the public-CI stop and the wave approvals each match the closeout's issue, location and quoted answer.
- The spec approval and plan approval records also match the closeout's terms.
- No line was added to `docs/KNOWN-ISSUES.md`. The only change is the removal of the B38 line, in e0d29de and bb85c46, as the closeout says.
- No candidate is undecided. C3 and C5 record "no decision" with a stated reason, and the closeout reports them as such.
- `docs/PROPOSALS.md` and both charters are untouched on the phase branch.
- No `## User decision` section exists in any lap file or gate record.

**Check 2.** Every brief's gate record ends in pass, and each gate ran the spec's six checks.
- The brief-set gates are all pass. The Codex brief's gate is pass in round 2.
- Every lap file ends ready, or has a later lap that resolves it: the briefs set (3 laps), plan (4), spec (3), codex-brief-step (3), and the others (1 or 2).
- No lap used more than 5, and nothing required stays open without a recorded user decision.

**Check 3.**
- **Artifact behaviour:** covered. The plan-approval decision record lists it as "Not applied ... You accept it unprobed (below); the first real design stage is the probe". The closeout's standing, accepted at the plan approval, is right. The decision record also says what is unprobed. The closeout does not repeat it.
- **CI's Claude Code pin:** the closeout's standing is incomplete. See G1-1.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md:120 — The closeout says CI's Claude Code 2.1.333 against 2.1.337 "stays unproved until the first CI run after the owner pushes main" and files it as "open by the user's acceptance". The records give it a further standing that the closeout leaves out. The spec approval record (20261206T052623Z-spec-approval.md), under "Risk mitigations applied (you may drop any)", says "Change: the release re-check bumps the pin", with "Not applied: none". The spec's `## Constraints` and `risks.md` say the same, so the bump is scheduled in phase marketplace's release re-check. The plan's `### Open` and the plan-approval brief only say "unproved until the first CI run", and the user accepted that only through "Implement the following plan:". Evidence: code path (the records named above). Origin: new in this work, a misreport by omission. — Reword line 120: the pin mismatch is unproved until the first CI run after the push, and its bump is scheduled for phase marketplace's release re-check by the spec approval's accepted mitigation. Cite the spec approval record and the plan approval (bc7f491).
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md:22, :64, :78, :92 — "Findings that changed something" leaves out fixes the lap files record, so the entries do not hold every finding that changed something. Evidence: code path.
- Brief-set lap 1's L1-3 outcome says the `test` of intake-resemble-question (6607120), designer-files-in-project (15f24d4) and codex-brief (e735e48) now requires its new class by name (the `-k` run exits 0 when the class is missing). The closeout names L1-3 only for run-boundary-procedures and issue-route-at-merge.
- The gate note on claude-usage-windows-unknown (a Claude-role record's `readings` holds only the windows read, fixed in ad170e7 and resolved at gate round 3) is missing from that entry.
Origin: new in this work. — Add those fixes to the four entries.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of the gate's notes

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved

Both notes check out against the records.

G1-1: line 120 now says the pin mismatch is unproved until the first CI run after the push. It says the bump is scheduled for phase marketplace's release re-check, by the mitigation "the release re-check bumps the pin" that the spec approval accepted ("Not applied: none"). It cites the spec approval record and the plan approval (bc7f491). That matches the spec approval at lines 24, 98 and 99.

G1-2: all four entries now carry the missing fixes.
- intake-resemble-question names L1-3 and 6607120.
- designer-files-in-project names L1-3 and 15f24d4.
- codex-brief names L1-3 and e735e48.
- claude-usage-windows-unknown names the gate round 3 `readings` fix (ad170e7), resolved at that round.
The lap-1 outcome and the gate record show the same fixes at the same commits. The two L1-3 entries the closeout already had (run-boundary-procedures and issue-route-at-merge) are unchanged.

No new notes.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T001128Z-merge-phase-1-charter-wording.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md

The changed lines state the decision, its answer, c95f7b0 and ab8c5d7 correctly. The four changes, the answer "Apply all four now (Recommended)" and the "changing nothing else" scope all match the decision record and the c95f7b0 message. No other closeout line contradicts them. The one gap is that 038dae2 is not recorded.

notes:
G3-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md:111 — The new entry records c95f7b0 and says the writer changed nothing else. It does not mention 038dae2, a later merge-stage commit that rewrapped one `common/CHARTER.md` RULE-30 line (whitespace only). Both closeout line 9 and this entry give c95f7b0 as the only charter-touching commit. So a reader who runs `git log` on the charter finds a second commit that the closeout never names. The section's own form records such corrections: c48fc7b and 9d32088 each have a "Small correction" entry. Evidence: code path, `git show --stat 038dae2` (common/CHARTER.md, 3 insertions and 2 deletions). Origin: new in this work. — Add a clause to the entry, or a "Small correction at the merge stage (038dae2)" bullet, saying that 038dae2 rewrapped `common/CHARTER.md` RULE-30 to the file's line width with whitespace and line breaks only. Line 9 can cite it too.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits

G3-1 [minor] resolved

Line 9 now cites 038dae2 as a later whitespace-only rewrap of a `common/CHARTER.md` RULE-30 line. A new "Small correction at the merge stage (038dae2)" bullet at line 112 records it. `git log main..HEAD` on the two charters lists only c95f7b0 and 038dae2, so the closeout now names both.

pass
