---
type: log
summary: The ad-hoc scripts that measured demo run 1's token use (2026-11-02); the starting logic for `amc_check.py usage` (v1.2 step 7).
---

# Run 1 usage scripts

Used on 2026-11-02 to measure demo run 1 (project-t, AMC v1.1). Kept so step 7's `usage`
subcommand can be checked against the same figures:
- orchestrator 163M tokens;
- writers 1.32M output tokens;
- Codex about 5.7M tokens.

- `claude_usage.py <transcript dir> <rows.json>`: Claude tokens by role and model.
  Deduplicates by message id and reads subagent `.meta.json` files.
- `orch_tools.py <transcript dir>`: the orchestrator's tool calls and its context size per
  call.
- `codex_usage.py`: Codex tokens and weekly % per session for 2026-11-01/02.

The three scripts were removed in release 3; git history holds them.
