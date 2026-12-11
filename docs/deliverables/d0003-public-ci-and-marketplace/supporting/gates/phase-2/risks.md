---
type: log
summary: "Pre-review gate of phase-2/risks: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/risks.md:34-37 — The `## 2` mitigation has row 5's host text make the orchestrator session run `git -C <dir> status --porcelain` after each Claude lap and treat any change beyond the reply file as a blocker. That assigns new work to the session. It also contradicts the plan's "Read-only by text" bullet ("No stray check: no incident"), which is a deliberate choice under charter RULE-23, and the report gives no incident for overriding it. Evidence: the plan's `### Design` "Read-only by text" bullet; the report's own `## 2` text, which says only that a Claude reviewer with `Write` and `Bash` *can* write, not that one ever did. Checked: the other evidence in the report holds. `ci.yml` line 26 pins Claude Code 2.1.333 and Codex 0.172.0. `claude/agents/amc-checker.md` has `tools: Read, Bash`. Installed versions are 2.1.337, 0.174.0 and git 2.43.0. `git diff --stat 13c86f5 HEAD` over `claude`, `common` and `codex` is empty. `test_host_layer.py` has 408 lines and `host-claude.md` 216. The newest subagent transcript's first assistant record has top-level `effort` and `message.model`. The frontmatter counts (high 0, medium 1, low 3) match the six sections, and all six questions are answered. What to change: drop the `git status` sentence and keep the two other mitigations (the `tools` line test and the fixture shape). Or keep it and say plainly that it is a recommended addition the plan did not choose, so the plan writer can drop it at approval. Origin: new in this work.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of the risk report

G1-1 [minor] resolved. The diff removes the `git status --porcelain` sentence and its test requirement from the `## 2` mitigation. It keeps the `tools`-line test (no `Edit`, `$P.json` as the only write) and the real-shape fixture for row 3's `claude-meta` tests. No session-side check remains, so the report no longer conflicts with the plan's "Read-only by text" bullet ("No stray check: no incident"). The diff touches only that hunk, so the frontmatter counts and the other sections are unchanged. No new note.

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md (Design "Read-only by text" bullet only)

pass
