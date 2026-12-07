---
type: proposals
summary: amc's proposals list: ideas nobody has agreed to build, one dated line each.
---

# amc proposals

One line per idea: `- YYYY-MM-DD — idea — why it is not planned`.
- 2026-12-03 — pin the CI workflow's actions by commit SHA, not by major tag — supply-chain hardening for the public repo; neither the spec nor intake asks for it
- 2026-12-07 — `claude/AGENTS.md` → "At each new Claude Code or Codex release" step 1 also names CI's version pins (`.github/workflows/ci.yml` "Install the CLIs") — d0003 phase 3's briefs writer saw the procedure leave them out; phase 3 bumps them by hand (row 5) and no step asks for it again
- 2026-12-07 — refresh the tool versions `codex/AGENTS.md` and `codex/reference/host-codex.md` name (Codex 0.166.0, Claude Code 2.1.319) — d0003 phase 3's briefs writer saw them behind the installed 0.174.0 and 2.1.337; the Codex edition's area, for Codex to plan
- 2026-12-07 — the build stage could start each builder with the Agent tool's `isolation: worktree` and the setting `worktree.baseRef: "head"` (docs `worktrees.md` → "Choose the base branch"), not `git worktree add` — d0003 phase 3's tool-facts re-check found the setting on Claude Code 2.1.337; it branches from the session's `HEAD`, never a named branch, and AMC names each brief's branch and worktree path itself
