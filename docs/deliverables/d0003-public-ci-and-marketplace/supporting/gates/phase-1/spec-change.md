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
