---
type: log
summary: Run 5 feedback on durable scratch evidence and lost Claude failure output; fixes deferred until after the demo.
status: analysed; fixes proposed
---

# Codex demo run 5: feedback and disposition

Observed 2026-11-05, while the separate project-t session was in the spec stage.
This session observes from the AMC checkout. The running project and installed package
were not changed, and no review was retried as part of this investigation.
The preparation record is retained alongside this file as `preflight.json`; it was copied
from the observer's private preparation directory, with the original retained.

## Maintainer feedback, verbatim

> I'm going to send you feedback as we go. So far, 1) You're saving scratch file into tmp/ nothing should be saved into tmp arguably everything should be saved in repo, probably under supporting, especially  if they're files that would allow another codex session to resume cleanly is something crashed. Secondly Claude review of the spec failed, the codex session didn't show the error, when I asked for more information, I got: "I’ll read the saved review log.
> • Explored
>   └ Read lap1-command.log
> FAIL Claude exited 1; no verdict recorded.
>
> That is the entire saved log (dump/amc/spec/lap1-command.log). Claude’s stderr was empty, and AMC discarded stdout on failure, so the underlying error wasn’t preserved" again the goal is tracking as much as possible, it feels like we're not following the underlying goal here

## Decision, verbatim

- Question: Should I fix these audit-trail defects in the Codex plugin now, preserving the failed attempt, or record them for changes after this demo?
- Options: Fix now; preserve the failed attempt | Record for after this demo
- Answer: Record for after this demo

This defers fixes, package refreshes and installed-cache edits. It does not turn the failed
attempt into a review verdict or authorize replaying completed gates. The building session
retains responsibility for its current stage and its existing user decisions.

## F1: resumable evidence is treated as disposable scratch

The Codex edition copied procedures that explicitly choose `mktemp` for snapshots, review
prompts and commit bodies (`codex/reference/stage-common.md`, worker stray check, review
laps, approval and commits). The host guide directs raw review bundles outside the
repository. The helper creates an automatically removed temporary reviewer working
directory. These are implementation/design choices, not merely the building session
misreading the instructions. They conflict with the maintainer's clarified requirement.

The running session has moved evidence to ignored `dump/amc/spec/`, with a scratch
manifest. This survives a process restart, but its ignored state still needs explicit
preservation during archiving; a fresh clone does not contain it. Do not describe that
workaround as satisfying the complete committed audit trail.

Required post-demo change:

- AMC-created prompts, snapshots, decision/commit bodies, helper scripts, review inputs
  and execution records belong at predictable project-local supporting paths. A fresh
  session must locate them from committed summaries without knowing a temporary pathname.
- Use a stable stage/subject/lap/attempt layout, with a manifest of paths, hashes,
  revisions and state. Preserve interrupted and failed attempts; retries get new paths.
- Save inputs before starting external work. Persist enough progress during execution
  to explain an interrupted run, not only after success.
- Keep concise, secret-safe summaries and resume instructions in committed Markdown.
  Retain raw evidence with restricted file access inside the project, and include it in
  the verified private run archive when it cannot be committed safely. Project-local
  storage does not mean committing credentials or indiscriminately loading every log
  into the next model context.
- Keep reviewer isolation while choosing a persistent working directory. Isolated
  execution and durable evidence storage are compatible requirements.

## F2: failed reviewer invocations discard the evidence needed to diagnose them

Verified in `codex/scripts/amc_review.py` and the installed copy used by the demo:

- `invoke` captures stdout/stderr in memory. A nonzero exit raises with only the exit
  code and up to 500 characters of stderr. Stdout is discarded.
- Timeout handling also discards captured output.
- The same error is used by the effort-status preflight and the actual review; the
  caller cannot tell which invocation failed.
- `main` saves reply, metadata and the actual submitted prompt only after the complete
  review succeeds. JSON/extraction failures also lack the raw response on disk.
- The orchestrator surfaced a generic failure rather than the available diagnostic
  limits and evidence paths. The user had to ask what happened.
- Related instance of the same logging pattern: `amc_rpc.AppServer` defaults its stderr
  to `DEVNULL`. Include controller failures in the logging review after the demo.

This is an AMC transport/audit defect. There is no evidence here establishing the
underlying Claude error. Local authentication status, requested model/effort and a CLI
exit code are not proof of a particular network, quota, authentication or model failure.

Required post-demo change:

- Before each invocation, save its stage (`effort-status` or `review`), exact safe
  command/arguments, requested model/effort, evidence hashes, start time and paths.
- Preserve complete stdout and stderr independently as the process runs, including
  nonzero exits, malformed replies, timeouts, interruptions and launch failures.
- Record exit status/signal, end time, transport/validation result and actual provider
  identity only when observed. Preserve the response even if parsing or validation fails.
- Report a useful, secret-safe error summary and the durable evidence paths immediately.
  Never equate "no verdict" with "no evidence", and never invent a verdict on failure.
- Separate transport attempt numbers from review lap numbers; a failed first attempt
  leaves lap 1 unfinished. Reuse unchanged approved inputs and completed gates.
- Regression cases must cover stdout-only errors with empty stderr, both invocation
  stages, malformed structured output, timeout/partial output and interrupted execution,
  as well as successful validation. Verify that another session can find the failure
  and resume without replaying completed work.

## Current attempt evidence

Paths below are relative to the project-t repository. Read-only snapshot at
2026-11-05T15:58:08Z; these are observations, not a claim that the other session is frozen.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `dump/amc/spec/lap1-command.log` | 44 | `50eb8f73d570795e14914056e7a6c07a15a4558e9f67afadffaadab086296caf` |
| `dump/amc/spec/review-failure-diagnostic.md` | 3759 | `17cbd4d4f706b9b4082a4c83f829bb20cdff6186b670a4007039b99bd0d88784` |
| `dump/amc/spec/scratch-manifest.json` | 4461 | `bf1afb35d9c0b76c07700fa9db4cd53777a7edcc3e31a7d9fa63d238143f43bd` |

The command log contains only `FAIL Claude exited 1; no verdict recorded.` followed by
whitespace. No `docs/supporting/reviews/spec/lap-1.md` exists at this snapshot. The project
handoff records completed gates and mitigations, the failed attempt, requested
`claude-opus-5-5` / `xhigh`, and pending independent review/spec approval. The spec run
lock exists; the observer does not release it or infer that its owner has stopped.

Post-run preservation must include the ignored dump and its manifest, the handoff,
the existing maintainer note and any later separately captured attempts. The missing
stdout cannot be reconstructed from the saved command log. This investigation did not
search unrelated provider sessions or run a new provider request to replace lost evidence.

## Post-stop update, 2026-11-05

The maintainer reported the second failed attempt and requested post-run analysis, then
offered the still-open session for testing. Findings and proposed changes are in
[`report.md`](report.md); measured native usage is in `native-usage.json`.

The project stopped at `2af60f4106d8df0fbe5f96f62bf03ca162284596` with a clean tree and no
run lock. Both attempts left lap 1 unfinished. Attempt 2 preserved stdout/stderr with an
owner-authorized capture wrapper; the installed plugin was unchanged. Its stdout reports
`ENOTFOUND`. A subsequent read-only search confined to the two matching Claude reviewer
working directories recovered the same error for attempt 1, in native Claude session
`222f4120-d2a1-4199-901b-ac90fb7879e9` (assistant line 40; first system error at line 17).
Both native transcripts name `getaddrinfo ENOTFOUND api.anthropic.com`. This adds evidence
that was unavailable in the earlier AMC command-log snapshot; it does not reconstruct
the exact discarded stdout/stderr bytes or turn either attempt into a completed review.

A separate, synthetic observer connectivity probe succeeded at 16:21 UTC with requested
`claude-opus-5-5` / `xhigh`, the helper's isolation flags and approved sandbox escalation.
The returned model usage identifies `claude-opus-5-5`. It sent no project documents and
is not a spec review. An identical-context check in the open demo session remains useful;
the observer success alone does not establish the earlier failure's root cause.

A non-destructive checkpoint is preserved under
`~/.local/share/amc/runs/project-t/run-5-interrupted-2af60f4/`. See `archive-manifest.json`
for hashes and sources. The ignored dump, native transcripts, private AMC ledger and
exact installed package are included. No demo reset, cleanup, stage retry or plugin fix
was performed by this analysis.
