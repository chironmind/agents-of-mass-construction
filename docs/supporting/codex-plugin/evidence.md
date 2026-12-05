---
type: evidence
summary: Baseline, project-t lessons and verified versus unverified Codex capabilities informing the separate-plugin plan.
status: recorded
---

# Evidence for the Codex edition plan

Initial planning observations, 2026-11-04. No plugin implementation, live stage transition,
reviewer model call, demo restart or global installation was performed in that initial pass.
The subsequent requested Claude review is recorded separately below.

## Baseline

- AMC `main`: `a66aa4df3c6da828f5959b27de6f190b92a39170`, merged v1.4 (PR #230).
  The v1.4 handoff's older unpushed/no-PR statements are superseded by Git history.
- Installed: Codex CLI 0.166.0; Claude Code 2.1.318. Latest repository tool records
  identify Claude 2.1.317, so release-sensitive assumptions need new probes.
- Earlier in this planning pass, `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests`
  passed all 124 tests. `claude plugin validate .` passed with metadata and directory-submission
  warnings. These are baseline checks, not Codex qualification.
- Root `reference/host-claude.md` centralizes host actions; the eight skill entry points
  are thin. Shared procedures and the checker still assume Claude builders/Codex reviewers.
- `scripts/amc_check.py:validate_settings` rejects unknown top-level `amc.json` keys.
  Reviewer records and usage also use Codex-specific field/role assumptions. Adding a
  host selector to the shared settings would break the untouched Claude reader.

## Demo evidence read without changing the demo

| Record | Observation and implication |
|---|---|
| `../project-t/docs/phase-2/closeout.md` | Explains Reddit's HTTP 403, the RSS fallback and dropping unavailable comment counts, with review and user-decision references. The reason is recoverable without source code. Test this property in the Codex demo. |
| `../project-t/docs/supporting/intake.md` | Records question/answer exchanges and unsolicited UI steering. Keep such steering as requirements rather than losing it between stages. |
| `../project-t/docs/supporting/gates/phase-2/plan.md` and `../project-t/docs/supporting/reviews/phase-2/plan/lap-1.md` | Preserve checker/reviewer evidence and successive findings separately. Keep their identities and history on takeover. |
| `../project-t/docs/supporting/amc-notes.md` | Records missing risk/gate evidence, unclear pre-brief changes and incomplete builder reports, among other observed failures. Carry v1.4 fixes into the copy instead of starting from an older implementation. |
| `../project-t/AGENTS.md`, `../project-t/docs/spec.md`, `../project-t/docs/phase-2/plan.md` | Show how project guidance and compact documents expose goals, terms and settled decisions before an agent reads code. |
| `docs/supporting/v1.3-build/run2-report.md` and `docs/supporting/v1.3-build/handoff.md` | Explain rejected stage-agent orchestration, repeated checks and missing approval details. A hidden model supervisor is not an adequate fresh-context solution. |
| `docs/supporting/v1.4-build/run3-report.md` | Reports 153,667,659 summed context tokens, including about 133.3M for the session; a phase-2 briefs-to-merge session reached 501,565 tokens over 196 requests. These are recorded measurements, not measurements rerun in this planning pass. |

Paths in this table are relative to the AMC repository root. The context total counts input
across requests, including repeated/cached material. It is not unique information, a single
context-window size or a price. Different demo runs also cover different work. Use these
records to select checks, not to promise a saving before the Codex edition has been measured.
v1.4's plan-mode-clear continuation remains unproven by the earlier reports; a newly
documented setting is not an observed successful run.

## Fresh context: evidence and limits

Official [app-server documentation](https://learn.chatgpt.com/docs/app-server) exposes
`thread/start` and `turn/start`. It describes `thread/compact/start` as compaction, and
resume/fork retain prior history. It also documents a CLI connection to a local server
using `codex --remote`; availability in documentation does not prove AMC can drive the
active native UI between stages.

Local read-only protocol check:

```text
codex app-server generate-json-schema --out <temporary-directory>
schema_generation_exit: 0
relevant_methods: ['thread/compact/start', 'thread/start', 'turn/interrupt', 'turn/start']
thread_start_schema: ['v2/ThreadStartParams.json', 'v2/ThreadStartResponse.json',
                      'v2/ThreadStartedNotification.json']
```

The script searched the generated client request schema for start/clear/reset/compact
methods. It found no thread clear/reset method in that selection. Temporary schemas were
removed. No server, model turn, account query or authentication/configuration change was
needed. The active tool inventory also exposed no tool named as a thread start/reset/clear
action; that name search is not proof that every Codex host lacks such a capability.

Conclusion: a client can request a new thread through a versioned native protocol. Whether
an ordinary plugin can replace its own active chat, and whether a minimal controller can
provide the required visible one-shot flow, still need live probes. Slash commands are
user-interface commands, not automatically tools the model can invoke. Compaction is not
AMC's fresh-stage boundary.

The same docs expose `account/rateLimits/read`. The account's actual fields, supported
windows and availability to this plugin were not queried. Treat them as probe targets.

## Other primary sources consulted

- [Portable plugin packaging](https://developers.openai.com/plugins/build/plugins): root
  manifest, skills and installed resources; separate package root still needs local loading.
- [Codex skills](https://developers.openai.com/codex/skills): skill metadata and invocation
  controls. Prove actual command spelling and argument handling in the installed host.
- [Codex subagents](https://developers.openai.com/codex/subagents): delegation, model/effort
  and inherited permissions. Claude Markdown role files do not prove Codex registration.
- [CLI commands](https://learn.chatgpt.com/docs/developer-commands): user-facing fresh-chat
  and compaction commands; no claim of autonomous self-clearing follows from their presence.
- [Claude headless](https://code.claude.com/docs/en/headless) and
  [CLI reference](https://code.claude.com/docs/en/cli-reference): structured output,
  tool restrictions and authentication modes. Live subscription-compatible review and
  effective read-only behaviour remain untested for this edition.

These sources guide bounded probes. The plan does not treat documented interfaces as
proof of end-to-end operation, or treat every OpenAI host as offering the same tools.

## Requested Claude review, later on 2026-11-04

The maintainer then requested the real Claude review as a transport test. A source-backed
attempt was rejected by automatic approval review before execution. The narrower plan-only
call succeeded in 68.1 seconds using Claude Code 2.1.318, `opus` at high effort, resolved to
`claude-opus-5-5`. Only the `StructuredOutput` tool was available and invoked.

The final event supplied valid `structured_output`, session identity and token usage; a
separate event supplied five-hour and seven-day account windows. The verdict was `not ready`,
with four blocking and four minor findings. See [the review](reviews/lap-1.md),
[transport evidence](reviews/transport.md) and [author assessment](reviews/lap-1-assessment.md).
This proves plan-only review transport. File-reading reviews, failure paths and Codex
context transitions remain untested; it is not full Step 0 qualification.

## Requested revision loop, later on 2026-11-04

The maintainer requested investigation, revisions and repeated reviews to `ready`, using
Opus 5.5 with extra-high effort. [Local investigation](investigation.md) checked settings,
review metadata, historical model allowlists and nested package inventory in disposable
fixtures. Six unchanged host-layer tests passed in the package fixture.

[Lap 2](reviews/lap-2.md) resolved all eight original findings and raised two further
findings. After the scoped one-shot grant and historical-brief fixture changes,
[lap 3](reviews/lap-3.md) resolved both and returned `ready` with no findings. The exact
model `claude-opus-5-5` and effort `xhigh` were verified for both laps; their native effort
status checks used zero model tokens. See [changes.md](changes.md) for the finding-to-change
map and the per-lap transport records for prompts, timings, usage and identity evidence.

Claude received plan text and review feedback only; local source investigation was performed
by Codex. Review readiness does not claim implemented or demonstrated Codex plugin behaviour.
