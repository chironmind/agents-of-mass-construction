---
type: log
summary: "Pre-review gate of phase-3/risks: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md (also read: ~/Projects/amc-release/common/templates/risks.md; and, for the repo-claim check, parts of claude/AGENTS.md, .github/workflows/ci.yml, claude/tests/test_usage.py, tools/leak-check.sh)

notes:
R1-1 [minor] risks.md section 6 (Tool facts), the Evidence's claim "the Layout row in `claude/AGENTS.md` says five agents, which brief 1 edits" — it holds for the released copy but not for the repo. The repo's `claude/AGENTS.md` line 23 already lists six agents (`amc-reviewer` included), and `claude/agents/` holds six files. The plan's brief 1 edits Layout rows only for `README.md` and `icon.png`, so the "which brief 1 edits" part is wrong for the Layout row. The repo's stale spot is the 2026-11-06 tool fact (line 202: "8 skills, 5 agents"), which the plan's row 6 re-checks. Change: cite that fact instead of the Layout row, and drop the claim that brief 1 edits the agent count.
R1-2 [minor] risks.md section 6 — "its latest Claude Code checks are 2.1.328 (2026-11-19) and Codex 0.172.0 (2026-12-03)" is taken from the released copy and understates the repo. The repo's `claude/AGENTS.md` line 276 has a "Checked 2026-12-07 with Claude Code 2.1.337" block, which the plan's test `test_the_tool_facts_name_the_reviewer` also pins. Facts checked at 2.1.337 therefore exist already, and the report's list of what is stale is partly out of date. Change: restate the latest-check dates from the repo's file and narrow the stale-fact list to the facts older than 2.1.337.
Checked and holding: the tool versions (Claude Code 2.1.337, Codex 0.174.0), CI's pins (2.1.333 and 0.172.0), `permissions: contents: read`, `commit.gpgsign` true here, the icon's sha256 and size, `docs/supporting/temp/` exists, `.git` 43 MB, fixture setup in `test_usage.py`, and the `grep -P --text` scan in the leak check. The frontmatter counts (0 high, 1 medium, 4 low) match the sections, and the report follows the template. No mitigation hands the session work or leaves a lookup-able fact to the user. The risk-4 identity gap (a bare clone does not copy repo-local config) is code-path sound; I did not run it.
