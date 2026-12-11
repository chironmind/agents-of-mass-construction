---
type: log
summary: Pre-review gate of phase-3/closeout: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/closeout.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/plugin-manifest-readme.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/install-route-texts.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/issue-candidates.md, docs/KNOWN-ISSUES.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133000Z-plan-phase-3-candidate-c7-plugin-path-after-update.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133122Z-plan-phase-3-candidate-c8-ci-codex-pin.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T165639Z-merge-phase-3-candidate-c12-scratchpad-path.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/reviews/phase-3/, docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/phase-3/, docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md (also, as the task allows: the other decision records the phase-3 commits name, and the git log and git show output for the phase branch)

Extra checks:
1. The C12 record matches the known-issues line: the issue (the "Scratch" path form), where it is (claude/reference/host-claude.md → "Scratch"), and the user's answer "Leave it open (Recommended)", which is an explicit choice to leave it open and in scope. The commit body of c68d095 repeats the same Question and Answer. The line the phase added to docs/KNOWN-ISSUES.md is the only change to that file.
2. No candidate in issue-candidates.md is undecided. C7 to C12 each carry a disposition: C7, C8, C11 and C12 name decision records, and C9 and C10 are closed or fixed without a question.
3. No required regression stays open without a recorded user decision.
4. Two claims are not backed by the inputs (G1-1 and G1-2 below). The user decisions, lap counts, finding ids and approval answers I compared (the plan, briefs-stage, build and merge answers, the lap and gate records, and the decision records) match the commits, decision records and lap and gate files. No lap or gate record holds a `## User decision` section, as the closeout says.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/closeout.md:27 — The release-script "Built" field says the brief added "New glossary row 'release script' in docs/GLOSSARY.md". Evidence (code path): commit 7700f80, the brief's only build commit, touches only tools/release_package.py and tools/test_release_package.py. The row came in at the plan stage in 8c3d8e7 ("plan phase 3: gate 1 on phase-3/plan, pass"), which changed docs/GLOSSARY.md by 1 line. The brief's files are those two tools files and it cites the row as already existing. Origin: new in this closeout. — Remove the glossary sentence from this entry, or say that the plan stage added the row.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/closeout.md:48 — The tool-facts-recheck "Built" field says "Test `ReviewLapFallback.test_the_tool_facts_are_rechecked_at_phase_3` and an extended existing test. Three lines added to `docs/PROPOSALS.md`". Both claims fail against the commits (code path). (a) The existing `test_the_tool_facts_name_the_reviewer` was not changed. The brief says it stays as it is, the gate round 1 says it is unchanged, and the diff of ed12cd4 and c6f6a22 only adds to the new method. (b) The brief's own commit ed12cd4 added one line to docs/PROPOSALS.md, as its message says ("one proposal") and as the wave-3 approval text says ("One idea went to the proposals list"). The other two lines (the CI pins in the release procedure; the stale versions in `codex/AGENTS.md` and `host-codex.md`) came from commit 2a6e81d's neighbour 2a2eb8b ("briefs phase 3: AMC note and proposals from the briefs stage"). Origin: new in this closeout. — Drop "and an extended existing test". Say the brief added one PROPOSALS.md line (the Agent-tool worktrees idea), and that the briefs stage added the other two.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of the checker's notes

G1-1 [minor] resolved. The diff removes the "New glossary row 'release script'" sentence from the release-script entry, so the entry no longer claims the brief added the row.
G1-2 [minor] resolved. The diff drops "and an extended existing test". Both new PROPOSALS.md claims match the commits. `git show ed12cd4 -- docs/PROPOSALS.md` adds one line, the Agent-tool worktree idea with `worktree.baseRef: "head"`. `git show 2a2eb8b -- docs/PROPOSALS.md` adds two lines: the CI pins in the release procedure, and the stale versions in `codex/AGENTS.md` and `host-codex.md`. The new text names 2a2eb8b as the briefs-stage commit, which is correct. I did not re-run `git diff ed12cd4^ c6f6a22 -- claude/tests/test_host_layer.py`. I relied on the round-1 record for the claim that the existing test is unchanged, and on the removal of that claim from the closeout.
The diff changes only those two "Built" lines in docs/deliverables/d0003-public-ci-and-marketplace/phase-3/closeout.md. No new notes.
pass
