---
type: plan
summary: Superseded initial Codex host proposal; retained to explain the scope correction recorded in intake.md.
status: superseded
---

# Codex host for AMC

Superseded by [plan.md](plan.md). The maintainer subsequently chose independent plugins
first, saved-boundary takeover, and automatic stage transitions after spec approval.
The proposal below is retained as history; its pending questions are now answered in
[intake.md](intake.md). It is not implementation authority.

Drafted 2026-11-04 against `main` at `a66aa4df3c6da828f5959b27de6f190b92a39170`.
Planning only. No implementation or charter change is approved by this document.
The maintainer requested this Codex-authored plan; the repo's usual Claude-authored
planning route is not evidence that this draft has had an independent review.

## Confirmed direction and proposed scope

- Claude hosts and builds: Codex reviews. Codex hosts and builds: Claude reviews.
  This applies to documents, brief sets and code changes, with the same review rules.
- Keep one source for stage procedures, templates, schemas and deterministic checks.
  Keep separate host entry points, role instructions and host actions.
- Retain v1.4's visible session orchestration. Do not restore the removed stage-agent
  layer to obtain fresh contexts; that approach was rejected after demo run 2.
- Proposed first target: local Linux Codex CLI, all eight entry points, existing Git
  workflow, committed decisions, checks, review laps, usage reporting and resume.
- Proposed UI scope: progress and self-contained approvals in chat; optional design
  creation unavailable initially. Existing saved `docs/design/` remains a valid input.
  This scope awaits the answer to Q1 below.
- Proposed stage boundary: commit, release the run lock, end the stage, then use a
  verified native fresh-chat handoff. A manual handoff is the proposed fallback, pending
  Q2. Compaction is not evidence of a fresh context. No automated runner is included yet.
- Preserve existing Claude projects and historical review records. For the first slice,
  switching an in-flight project between hosts is outside scope: reject a mismatch with
  a useful message; never reinterpret approved brief models automatically.
- Public directory submission, a new MCP service, risk-question trimming and unrelated
  fixes remain outside this work. Use a new disposable fixture, not a demo restart.

## What was verified in this planning pass

- v1.4 is merged, PR #230, at the baseline above. Its handoff's unpushed/no-PR statements
  are stale; the Git history is the evidence for current state.
- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests`: 124 tests pass.
- `claude plugin validate .`: passes. Warnings include author/context metadata and the
  expected directory-submission omissions (README, licence and icon).
- Installed executables: Codex CLI 0.166.0 and Claude Code 2.1.318. The repo's latest
  risk/tool records name Claude 2.1.317, so the relevant facts require a release recheck.
- `reference/host-claude.md` has the host actions; eight thin skills select that host.
  Intake and settings procedures have moved into `reference/`.
- User decisions now have explicit question/options/answer recording rules in
  `reference/stage-common.md`. Spec and plan review inputs now include risk evidence.
- No live Codex installation, Claude review, stage-clear probe or end-to-end demo was
  run in this pass. v1.4's plan-mode clear remains explicitly unverified.

## Remaining coupling to remove

| Evidence | Consequence for a second host |
|---|---|
| `reference/session.md`, Codex preflight and project setup | Failure messages, usage setup, page text and mandatory pointer-file handling still assume Claude. |
| `reference/stage-common.md`, Codex lap | Uses `--codex-session`, `--codex-laps` and Codex-specific review labels. |
| `scripts/amc_check.py`, `load_settings`, `render_lap`, `_stage`, `cmd_budget` | Root Claude defaults, Codex-only lap identity, Claude command spelling and provider/role conflation. |
| `templates/brief.md`, `templates/project-agents.md` | Claude model aliases, plugin description and continuation instructions remain in shared templates. |
| `reference/stages/intake.md`, `reference/settings.md` | Design offers name Claude artifacts even when the host cannot provide them. |
| `tests/test_host_layer.py` | Checks one host and eight Claude entry points; it does not prove two-host portability. |
| `demo/audit.py` and usage readers | Context-source analysis is Claude-specific; Codex runs are currently treated as review sessions. |

The extraction is useful groundwork, not a guarantee that this port only adds files.
Make these shared changes explicitly and protect existing Claude behaviour with fixtures.

## Step 0: resolve runtime and packaging contracts (RULE-20, RULE-30)

Run small synthetic probes after this plan is authorised. Keep their prompts, results,
versions and conclusions under `docs/supporting/codex-plugin/probes/`, replacing scratch
paths with `<review-dir>`. Do not install into or change the owner's global configuration
as a side effect of a fixture. Record the exact supported invocation for each contract.

1. **Package:** prove Codex can load host-specific skills from a shared-root package via
   `.codex-plugin/plugin.json`, without exposing the Claude entry points. Check discovery,
   invocation spelling, argument capture, explicit-only invocation and resource paths
   from the installed cache, outside this source checkout.
   The proposed `codex/skills/` path is a probe target, not a verified manifest feature.
   Official portable packages use root `skills/`; migration documentation also discusses
   custom directories. Do not settle this difference by assumption.
2. **Package fallback:** if separate skill directories are unsupported, amend the package
   step to produce a self-contained Codex bundle: root `plugin.json`, Codex `skills/` and
   copies of the shared core from this checkout. A stdlib packaging script may generate
   these copies; never maintain a second handwritten core or use paths outside the installed
   package. Record that failed probe and review the concrete bundle layout before building it.
3. **Subagents:** prove fresh-context writer/checker/builder/scout dispatch, explicit model
   and effort, available concurrency, follow-up to a finished agent and lifecycle cleanup.
   Verify the host can give each builder the AMC-created worktree, and record inherited
   sandbox behaviour. The plugin must explicitly request delegation.
4. **Questions and continuation:** exercise a choice, a free-text answer, settings with
   multiple stops, and the exact answer record. Test in normal execution mode. If a
   structured question tool is unavailable, ordinary chat must stop and wait for an answer.
   Check native stage handoff and plugin availability in the resulting fresh context.
5. **Claude reviewer:** check authentication without printing account details, then review
   a synthetic document and change using `claude -p`, JSON output and the existing schema.
   Verify the envelope's `structured_output`, session id, model, usage and error handling.
   Restrict actual tools, not only auto-approval rules. Test Read-only access with supplied
   diff files, excluding edits, shell execution, unsolicited hooks and MCP actions.
   Prefer the installed safe/restricted modes if the probe confirms subscription auth and
   the required reads still work. Do not substitute `--bare` blindly: it changes auth.
6. **Usage:** capture sanitized fixture events for Codex orchestration and children, and
   Claude review. Establish available rate-limit windows and timestamps; token totals alone
   cannot supply account percentages. Verify worktree attribution and repeated events.

Exit: a recorded, tested contract for the chosen package, roles, review transport and
continuation. If the approved scope requires an automatic handoff and none is available,
return with the evidence and a runner design; do not silently substitute manual work.

## Step 1: maintainer charter decision and common terminology (RULE-1, RULE-3, RULE-14)

- Prepare exact current/proposed charter wording for the maintainer; only the maintainer
  changes the charter. Preserve rule ids.
- RULE-1 names the selected host; RULE-3 requires the other provider as reviewer, stopping
  if it is unavailable. No same-provider review fallback.
- Update dependent reviewer references in RULE-6 to RULE-12, RULE-16 to RULE-18 and RULE-29;
  clarify host-specific models (31), usage (32), progress (28), design (34), project files
  (35), stage handoff (27/33), and the obsolete host/reviewer exclusions.
- Agree the development/review route in RULE-25 and `AGENTS.md` for this Codex-authored work.
  Proposed route: Claude reviews this draft and Codex-built changes, then maintainer approval.
- Update `GLOSSARY.md`: host, reviewer, lap, finding and affected terms. Preserve historical
  records as written; neutralise current procedures instead of renaming old audit files.

Exit: recorded maintainer decisions; no procedure instructs the wrong provider to review.

## Step 2: host selection, commands and defaults (RULE-8, RULE-21, RULE-31, RULE-35)

- Add a validated project host selector; missing host in an old project means Claude.
  Entry points select their host explicitly before initial setup and verify it against the
  project setting on resume. The reviewer is derived from host, not independently selectable.
- Add Codex defaults for worker models/efforts and the Claude reviewer model/effort, using
  Step 0's supported values. Keep current Claude defaults and user overrides compatible.
  Do not translate Sonnet/Opus names into guessed OpenAI equivalents.
- Update `scripts/amc_check.py` settings validation, default selection and command rendering.
  Status retains host-neutral stage identifiers and returns a usable command for that host.
  Existing Claude `next` values and old settings must still work.
- Extend host actions to cover command spelling/check invocation and setup-file selection.
  Codex uses project `AGENTS.md`; it needs no invented `CODEX.md` or duplicate pointer to
  itself. Preserve existing project instructions and the existing append-or-leave question.
- Make brief placeholders host-neutral and project guidance accurately describe the chosen
  workflow. Inspect every hard-coded continuation in intake, spec, stops and handoffs.

Exit: fixtures for both hosts, legacy settings, invalid models and a mismatched entry point.

## Step 3: reviewer identity and Claude transport (RULE-3, RULE-12, RULE-17, RULE-18)

- Generalise current procedures from Codex lap/preflight to reviewer lap/preflight.
  Keep the existing finding schema, stable ids, lap limits and minor-fix rules.
- Add explicit reviewer identity and session metadata to new lap records. Read legacy
  `codex_session` records and accept existing CLI callers without rewriting old evidence.
- Add a small stdlib Claude review adapter if needed to invoke the verified command,
  supply the schema, extract `structured_output`, and return normalized reply/metadata.
  Preserve a redacted prompt/reply record and enough transport metadata to diagnose failure.
- Materialize required Git diffs deterministically for a Read-only reviewer; record their
  base/head revisions and original file names. A prompt requiring a shell command must be
  adapted to the supplied evidence, not left impossible for the reviewer to follow.
- A timeout, authentication failure, refused read, missing structured result, transport error
  or schema failure blocks the lap. It never becomes `ready` or a fallback self-review.
- Verify successful and failing reviews leave both the project checkout and worktree
  unchanged. Managed host policy still applies; document the tested boundary precisely.

Exit: successful document/code reviews, carried findings across two laps, and failure fixtures.

## Step 4: Codex entry points and host instructions (RULE-1, RULE-2, RULE-27, RULE-33)

- Add `reference/host-codex.md`, implementing every action the shared procedures require.
- Add eight Codex entry points under the layout established by Step 0; each has a name,
  description, explicit invocation policy, package-root resolution and the correct procedure.
  Intake preserves supplied text/file contents; spec preserves revision-request semantics.
- Add Codex writer/checker/builder/scout instructions. Supply them as focused subagent tasks;
  do not assume Claude Markdown agents or plugin-local TOML agents are automatically loaded.
  Use native custom-agent registration only if Step 0 establishes an installation need.
- Keep the session visible, pass bounded hand-ins and prohibited reads, and use fresh agents
  for fixes. Queue ready tasks within actual concurrency; budget the batch actually started.
  All builds retain the shared phase-branch/worktree workflow and stray/diff checks.
- Follow the Q2 handoff decision. Record pending work and next invocation durably before
  releasing the lock. User approval is separate from choosing to clear or start a new chat.
- Follow the Q1 UI decision. With the proposed scope, report progress in chat and put the
  material needed for approval in the question. Check design capability before making an
  offer; keep existing saved designs usable without calling Claude artifact tools.

Exit: all entry points resolve to the intended host; no Claude tool instructions reach Codex.

## Step 5: usage and audit attribution (RULE-21, RULE-32)

- Separate provider from role: Codex workers consume Codex windows; Claude reviews consume
  Claude windows. Remove the assumption that `--role` means Claude and a lap means Codex.
- Attribute Codex parent/child sessions by stage, role and model; attribute Claude sessions
  by review subject/lap. Include AMC worktrees and avoid counting cumulative tokens twice.
- Use verified readings, timestamp freshness and measured/default estimates. If a window
  cannot be read, preserve the current explicit `unknown` warning/continue policy unless the
  maintainer changes it. Do not invent percentages from token counts or require an otherwise
  idle interactive Claude session solely to keep its status line alive.
- Update status/progress consumers compatibly. Preserve raw transcript archiving for both
  hosts; label `demo/audit.py`'s Claude-specific context-source estimate accurately. Codex
  token attribution must work before claiming that its deeper context-source audit is supported.

Exit: both directions charge the correct provider and retained transcripts reproduce totals.

## Step 6: package and compatibility qualification (RULE-20, RULE-30)

- Implement only the package layout proven in Step 0. A local marketplace is an install
  mechanism, not public publication; document install, refresh and removal.
- Expand `tests/test_host_layer.py` to resolve each host's section references and each
  entry point's package resources. Cover both the source and the installed/copied layout.
- Test old Claude settings/status/laps, Codex defaults/models, reviewer metadata, command
  rendering, provider-aware budgets, structured-result failures and snapshot boundaries.
- Run the full unittest suite and Claude manifest validation; inspect the loaded Claude
  inventory (eight commands, five agents) and installed Codex inventory independently.
- Update `AGENTS.md`, `reference/risk-questions.md`, the proposal's disposition and install
  documentation with actual versions and probes. An unchecked fact stays marked unverified.

Exit: both plugin loads work; the Codex copy works when this source checkout is unavailable.

## Step 7: one complete acceptance run (RULE-9, RULE-10, RULE-18, RULE-27, RULE-33)

- In a disposable local repository, run intake, spec and one phase with two independent
  briefs plus a dependent brief. Use local merge and inexpensive synthetic inputs.
- Exercise a real Claude blocking finding, its fix, the minor-fix route, and recorded user
  approvals. Verify every review names the provider, session and reviewed evidence.
- Interrupt during build, preserve uncommitted work, resume from records/markers, and
  confirm completed work is not repeated. Check usage-stop save/resume with fixtures.
- Prove fresh-context boundaries using the agreed handoff; run checks on the merged phase.
- In a fresh session, answer an unannounced "why was this done?" question from committed
  records and explain a glossary term. Maintainer judges the result.
- Retain review prompts/replies and failures; finish the handoff with exact state and next
  command. Tests, reviewer approval, maintainer acceptance and merge permission remain distinct.

## Implementation order and review

Steps 0 and 1 settle contracts and authority before implementation. Then 2, 3, 4 and 5;
finish with 6 and 7. These steps share `amc_check.py` and common procedures, so serialize
their edits. Commit messages cite this plan and the step. Have Claude review the draft
and the implemented changes under the agreed lap rules before maintainer acceptance.

## Interview and outstanding scope answers

Maintainer's request, word for word:
> ok, claude moved some things around and did some ground work for you, so do you want to double check and come up with a plan for this work. And you're right when Claude builds Codex reviews, and when Codex builds claude reviews.

Q1, asked:
> For the first Codex version, should it target the local Linux CLI with progress and approvals in chat, leaving the optional design step and a separate progress page for later?

Options, exactly: `CLI workflow first (Recommended)`; `Include a progress page and design workflow`.
Answer: pending. The CLI-first scope above is a proposal, not an accepted answer.

Q2, asked:
> Codex documents /clear and /new, but I haven’t verified an automatic fresh-context handoff between stages. If there is no native option, which should the plan target?

Options, exactly: `Manual stage handoff initially (Recommended)`; `Include an automatic stage runner`.
Answer: pending. No manual handoff or automatic runner has been approved.

## Sources checked

- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins): portable
  root layout, compatibility manifests, local marketplaces and installed-cache behaviour.
- [OpenAI Claude-plugin migration](https://developers.openai.com/plugins/guides/submit-claude-plugin):
  custom skill directories and agent/artifact conversion; local loading still needs the probe.
- [Codex skills](https://developers.openai.com/codex/skills): required metadata, explicit
  invocation and `agents/openai.yaml` invocation policy.
- [Codex subagents](https://developers.openai.com/codex/subagents): delegation, model selection,
  custom-agent locations and inherited permissions.
- [Codex CLI commands](https://learn.chatgpt.com/docs/developer-commands): `/clear` and `/new`
  create fresh chats; `/compact` summarizes. No automatic AMC handoff was established.
- [Claude headless](https://code.claude.com/docs/en/headless) and
  [CLI reference](https://code.claude.com/docs/en/cli-reference): structured result envelope,
  tool restrictions and authentication distinctions; flags also inspected in installed help.
