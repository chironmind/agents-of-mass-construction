---
type: log
summary: "Pre-review gate of phase-3/wave-3/risk-questions-ci-pin: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: bf3b464
- Send-backs: 0 of 2, revision: draft

I found nothing wrong in the change.

- **Frontmatter:** `risk-questions.md` now has `claude_code: 2.1.337`, `codex: 0.174.0` and `reviewed: 2026-12-07`. The `type` and `summary` lines and the key set are unchanged. The date satisfies the brief's date pattern.
- **CI pin:** line 26 of `ci.yml` is now `npm install -g @anthropic-ai/claude-code@2.1.337 @openai/codex@0.174.0`. Only that line changed, and the old pins no longer appear in the file.
- **Questions:** all six are untouched. I found nothing newly known or fixed in the brief's context or the plan's lookups that would call for a change. The brief allows leaving them as they are, but it asks the builder to say so in its final message, which I did not see.
- **Other files with the old versions:** I did not search the repo, because that would go beyond the files I was told to read. The brief already excludes `claude/AGENTS.md`, `docs/PROPOSALS.md` and `docs/GLOSSARY.md`. The glossary does mention 2.1.317 and 0.166.0 as the state at d0003's start, and the brief says to leave that.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-3-risk-questions-ci-pin/.github/workflows/ci.yml, .git/amc-worktrees/d0003/phase-3-risk-questions-ci-pin/common/reference/risk-questions.md

pass
