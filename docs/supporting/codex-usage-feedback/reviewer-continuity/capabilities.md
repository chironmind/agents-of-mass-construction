---
type: supporting
summary: Actual tiny native session-resumption observations and explicit production-qualification gaps.
---

# Native continuation observations — 2026-11-13

Both transports preserved synthetic evidence after their process exited and restarted.
No product file was edited and no formal review lap was consumed. Per-turn native IDs,
prompts, results and counters are retained in the adjacent probe receipts; raw streams
remain in the ignored fixture. Normal fixture usage policy was restored after each run.
The initial sandbox-only usage refresh could not create its external empty directory;
the normal host permission flow then ran the read-only native command successfully.

Claude Code 2.1.322: three separate `claude -p` processes, the last two using the exact
first session ID with `--resume`. All used safe/restricted mode, no external tools/MCP,
claude-opus-5-5 / xhigh and the strict review reply schema on explicitly synthetic data.
The observed session was 94a5635e-8e28-4bf1-9e70-fa79e85dd918; three distinct native result
IDs were returned. The original random marker survived and virtual A changed to B.
New prompt sizes were 300, 314 and 236 UTF-8 bytes; native input counts including cache
were 3324, 3687 and 3996 tokens. Output counts were 229, 203 and 149. These observations
show why small deltas still require a retained-context check. The native model reported
the expected 1M context. See `claude-resume-probe.json` and its exact driver.

Codex app-server amc/0.167.2: two native turns, stopping the first app-server and resuming
the same thread in a new process for the second. The local generated ThreadResumeParams
schema supports explicit threadId, model, modelProvider, cwd, sandbox, approvalPolicy,
developerInstructions and config. Actual configuration disabled tools/plugins/memory;
read-only sandbox and no approval requests were verified. gpt-6.1-sol / xhigh stayed
bound. Session 01a1d6e4-9464-78f0-9563-9a4df1833f94 retained its first turn identity and
marker; prompts were 247 and 226 bytes. Native context observations were 9758 and 9896
tokens with the expected 475000 window. See `codex-resume-probe.json` and its driver.

These are capability observations, not production continuation qualification. They do
not prove admission arithmetic for arbitrary source/schema inputs, multi-request turns,
host transcript integrity, interrupted-result recovery, compaction, usage aggregation,
or larger-packet fit. RC1 must qualify those controls before formal resumed reviews.
The current product's Claude usage helper overwrites one session total; that must change
before it can correctly account for independently reported resumed invocations. No
account-quota saving or cached-token exemption from context limits is claimed.

The actual local observations agree with the official continuation interfaces consulted
during the preceding design discussion:

- https://code.claude.com/docs/en/cli-reference (`--resume`, `--continue`).
- https://learn.chatgpt.com/docs/app-server (`thread/resume`, `turn/start`).
- https://platform.claude.com/docs/en/build-with-claude/context-windows (cached and retained
  history still occupy context).

The probe launchers honor the existing current-run account allowance. They are finite,
synthetic and separately labelled; they do not establish the production routing policy
or authorize any protected-file edits.
