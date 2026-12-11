---
type: log
summary: Pre-review gate of phase-1/spec-change: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

Checks I made on the draft, which has one change (Change 1):
- **Current text:** it matches the **window meters** row of `docs/GLOSSARY.md` under `# amc glossary` word for word.
- **Citations:** the draft cites the plan and spec by section heading, not by line numbers.
- **Plan need:** the plan's `### Rows` row 2 (progress-page-codex-meter) leaves the progress page one meter, Codex's weekly window. Row 1 makes Claude's windows unknown. The old row text, "three usage meters", would contradict both.
- **Spec allowance:** the spec's `## Decisions` → `### Run boundaries` and `## Constraints` allow the change. The spec's `## Constraints` bullet says "the phase changes the glossary entries".
- **Cited intake questions:** Q9 (the `statusLine` write dropped) and Q11 (the original row's cite) both match the spec's own cites.
- **Spec scope:** the change touches no goals, non-goals or phases. It is a glossary wording change only.
- **Glossary terms:** the proposed text uses no term other than as the three glossaries define it.

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

Checks run:
- Change 1 is untouched: the diff only adds lines after it (42 insertions, no deletions).
- The current text of Change 2 and Change 3 matches `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` word for word, in `## Constraints` and in `## Decisions` → `### Run boundaries`.
- Neither change edits the spec's goals, non-goals or phases.
- The plan needs both. Row 3 of `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` and its `### Open` section route the designer's `/tmp` writes through them. The agent file (`claude/agents/amc-designer.md`, its save step and rules), `claude/reference/host-claude.md` → "Scratch" and `claude/AGENTS.md` → "Verified tool facts" confirm the designer writes under the scratchpad and that a project cannot move it.
- Every citation uses a section heading, not line numbers.

notes:
G2-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md:21 — Change 2 reverses part of an owner decision, not just a wording. The spec's constraint says "nothing under `/tmp`, Claude Code's scratchpad included (intake Q8, Q9)". Change 2 adds "but the designer's Artifact files in that scratchpad", and Change 3 adds an exception to the run-boundary bullet. The owner decided at intake that the scratchpad is inside the boundary, so the user must see this as an exception to Q8 and Q9 at the plan's approval. The user's other decision, `…/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md`, only excludes Claude Code's and Codex's own files; the designer is an AMC agent, so that decision does not cover it. It is not blocking: it only proposes text, the user decides at approval, and the plan's `### Open` says what happens if refused. A second effect: the spec's Goals bullet ("stays inside its project and out of `/tmp`, test runs included (B16)") stays unqualified. After approval it contradicts the new exception, and these changes may not touch goals. Evidence: code path (comparing the spec's constraint and goal with Change 2's proposed text). Origin: new in this work. What to change: add one sentence to Change 2's Why saying that this narrows the owner's Q8/Q9 decision, so the approval question names it as a reversal. Also say there that the Goals bullet keeps its wording and is read with the exception.

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, claude/agents/amc-designer.md, claude/AGENTS.md, claude/reference/host-claude.md

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

G2-1 [minor] resolved. Change 2's Why now says the change narrows the owner's Q8/Q9 decision. It says the approval question names it as a reversal, that the later decision covers only Claude Code's and Codex's own files, and that the designer is an AMC agent. It also says the Goals bullet keeps its wording and is read with the exception.

Checks:
- Current texts: the spec's constraint bullet (the spec's `## Constraints`) and its `### Run boundaries` bullet are word for word. The Goals quote ("stays inside its project and out of `/tmp`…") matches. Change 1's current text matches `docs/GLOSSARY.md`, the window meters row.
- Goals, non-goals and phases: no change touches them.
- The diff changed one line (Change 2's Why) and nothing else in the file.

New note:
G3-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md:21 — The added sentence "Claude Code's docs say a publish from a project file raises no extra prompt" claims more than the plan's `### Lookups` records, and it does not itself mark the fact as documented, not probed. The plan says the docs page "Artifacts" → "When Claude Code asks before publishing" gives no extra prompt only for a file Claude can read without approval, and only outside plan mode, runtime capabilities, public shares and scheduled turns. The plan ends that line "Documented, not probed". The spec-change drops those limits. The "not probed" earlier in the same Why covers only the tool reading into and publishing from a project folder, not this docs fact. A reader at approval could take the publish side as settled. Evidence: code path (comparing plan lines 43-47 with Change 2's Why). Origin: new in this fix. What to change: in that sentence add "(documented, not probed)" and the limit "for a file Claude can read without approval, outside plan mode, runtime capabilities, public shares and scheduled turns".

notes:
G2-1 [minor] resolved
G3-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md:21 — the added docs fact omits the plan's limits and is not marked documented, not probed — add "(documented, not probed)" and the plan's limits to that sentence

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

Change 1 holds and G3-1 is resolved. I found one new minor note and no blocking note.

- **G3-1:** The fix removes the sentence the note was about. It sat in Change 2's "Why", and Change 2 no longer exists. Nothing in the file asks for "(documented, not probed)" or the plan's limits any more.
- **Change 1 against the glossary:** The "Current text" row matches the `window meters` row at line 57 of `docs/GLOSSARY.md` word for word. The proposed row is unchanged by the fix.
- **Spec goals, non-goals and phases:** No change left in the file touches them. Change 1 edits only the glossary.
- **References to withdrawn changes in the file:** None. The file now holds Change 1 alone.
- **Breakage in what the fix touched:** The fix only deletes Change 2 and Change 3, so nothing in the file depends on them.

G3-1 [minor] resolved

G4-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:42 — unverified, new in this work. With Changes 2 and 3 withdrawn, the spec's run-boundary constraint still reads "nothing under `/tmp`, Claude Code's scratchpad included". The plan's working-tree edit appears to drop the "spec-change `## Change 2`, `## Change 3`" reference in brief 3 and to move the designer's Artifact files into the project. I only grepped part of the plan, so I did not confirm that nothing there still contradicts the spec. The plan's `### Open` section and its designer rows are what I did not read in full. — Have the plan gate or the next review confirm that the plan carries no leftover exception wording or reference to Change 2 or Change 3.

notes:
G3-1 [minor] resolved
G4-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:42 — unverified, new in this work. Changes 2 and 3 are withdrawn, so the plan must carry no leftover designer `/tmp` exception wording or reference to those changes. The plan's working-tree edit appears to remove them, but I did not read the plan in full — confirm in the plan gate or next review.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 2

G4-1 [minor] resolved

Evidence:
- The fix's diff for the proposal file (`git diff f0b31b2 -- docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md`) is empty, as expected.
- I read the plan in full, in its working-tree revision, and searched it for `/tmp`, "change 2", "change 3", "changes 2", "designer" and "exception".
- The plan has no reference to Change 2 or Change 3 of the proposal.
- The plan has no wording of a designer `/tmp` exception. Every `/tmp` mention forbids use:
  - Row 3 (plan.md:101) says "nothing under `/tmp`, the host's scratch folder included".
  - Row 10 (plan.md:184) says "nothing under `/tmp`, the scratchpad directory Claude Code names included". It also moves the designer's Artifact files into a `<check> temp --label design` project folder, and plan.md:190 says "no agent uses the scratchpad".
  - Row 10's proposed edit to the test_host_layer.py docstring removes "except the designer's Artifact files" (plan.md:191-192).
- The other `/tmp` hits are not exceptions:
  - plan.md:78 is a dated fact from B16.
  - plan.md:136 is a pin on an existing test line.
- Against the spec, the plan matches:
  - spec.md:34 says nothing under `/tmp`, test runs included.
  - spec.md:76 says nothing under `/tmp`, Claude Code's scratchpad included, with no designer exception.
  - spec.md:210 is the one line outside those two. It concerns Codex's `/tmp` use, and I did not read its context.

No new notes. No blocking note is open.

pass
