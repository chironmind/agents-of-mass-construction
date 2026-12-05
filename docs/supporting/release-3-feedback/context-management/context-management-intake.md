# Context management for AMC: intake proposal

**Status:** proposal for intake · **Date:** 2026-11-27
**Scope:** (1) compaction-proofing for Claude Code sessions via the AMC plugin; (2) a context steward at phase handoffs. Background on the NVIDIA paper and on Claude Code's current behaviour is included so intake can work from this file alone.

---

## TL;DR

- Claude Code manages context *for* the model. Compaction is automatic or user-triggered, and the model cannot compact itself. Hooks, MCP servers and plugins cannot edit live history.
- The NVIDIA paper's gains from model-driven context management come mostly at tight budgets (32K–64K). They are small on the most code-like benchmark, and Opus 5.5 barely uses the capability. An in-session clone for the Claude lane isn't justified yet.
- What transfers is the paper's **structure**:
  - archive originals
  - make them retrievable by tag
  - have a model write the summaries
  - let the harness decide *when*
- AMC owns every handoff, so it can apply that structure better than any in-session mechanism.
- **Proposal 1 (MVP):** make compaction survivable with a findings ledger, re-injection after compaction, and an indexed archive with retrieve. This slots into the planned AMC plugin and covers a measured Claude weakness (§1.1).
- **Proposal 2:** a fresh-context steward builds each phase's context packet from the brief, decision docs, prior findings and archive tags.
- Instrument first. Set targets after a baseline run.

---

## 1. Background

### 1.1 The paper

*Letting Models Manage Their Own Context: Where We Stand*, Devoto et al. (NVIDIA), arXiv:2611.34147.

**Setup**
- The working model manages its own context. There is no separate manager. It gets a context API in NVIDIA's NOOA harness:
  - `collapse` replaces a range of events with a summary the model writes.
  - `retrieve` fetches an archived original by tag. Originals are archived, never deleted.
- It is prompted only, with no training. The prompt adds a live usage indicator, an instruction to consider compacting only at 85% usage, and a context-pressure warning.
- **Baseline:** the harness compacts at 80% and keeps the initial instructions plus the last 10 events verbatim.
- **Benchmarks:** OfficeQA Pro v2 (90 questions over a document corpus) and MLE-bench Lite (22 Kaggle tasks).
- **Models:** GPT-6.1 Sol, Kimi K3, DeepSeek V4 Pro, Claude Opus 5.5.
- **Budgets:** 8K–512K.

**Results**

| Result | Value |
|---|---|
| GPT-6.1 Sol, OfficeQA, 32K | 21% → 56% |
| Kimi K3, OfficeQA, 32K | 41% fewer input tokens (36M vs 62M); score 43% vs 41% |
| Trend | gains are largest at tight budgets and shrink as budgets grow |
| MLE-bench Lite (most code-like) | much smaller gains, only at the tightest budgets |
| Tasks with ≥1 self-compaction | DeepSeek 53%, Kimi 45%, GPT 42%, **Opus 4%** |
| Median compression per compaction | GPT 3.7×, Kimi 2.1×, DeepSeek 1.8×, Opus 1.5× |
| Compactions later reopened | GPT 18.6%, Opus 14.1% (noisy), Kimi 6.9%, DeepSeek 3.5% |
| Opus under pressure (64K) | returns an answer in 88% of episodes |
| Without the 85% instruction | models compact early ("context anxiety"). Opus's median first compaction is at 16% of budget (128K). At ≥128K, Kimi and DeepSeek score about 8 points below baseline |

**KV-cache editing.** Suffix KV reuse (Qwen3.6-27B on SGLang) cut prefill tokens with no measurable change in accuracy. It applies to self-hosted inference only.

**Caveats (the authors')**
- The benchmarks are small.
- Context pressure was simulated by shrinking budgets.
- The authors' explanation for GPT's strength is conjecture.
- There are no coding-specific results, and multi-agent systems are not covered.

**What AMC should take from it**
- **Adopt the structure:** archive plus tags plus retrieve, model-written summaries, harness-controlled timing.
- **Don't hand timing to Claude.** With guidance, Opus rarely self-compacts. Without it, Opus compacts far too early.
- **Protect review completeness.** *My inference:* under pressure Opus tends to finish rather than manage its context, which puts reviews at risk of being cut short. Scope review sessions to fit the window, and push bulk output into subagents.
- **Look at the GPT lanes.** Model-driven management looks more promising for GPT-family models, and the paper mentions Codex's experimental context-management mode (§6).

> These figures come from my reading of the paper. Check them against the PDF before quoting them in decision docs.

### 1.2 How Claude Code manages context (docs as of Nov 2026)

**At startup it loads:**
- the system prompt and CLAUDE.md
- auto memory (the first 200 lines or 25KB)
- environment info and git status
- MCP tool *names*; schemas stay deferred and load on demand through tool search
- one-line skill descriptions; skill bodies load when used

**Compaction**
- **Automatic** as the window fills. The threshold depends on the model and can be changed with `/autocompact <tokens>`, e.g. `/autocompact 500k`.
- **Manual:** `/compact <focus>`.
- **Partial:** `/rewind`, then "Summarize from here" or "Summarize up to here".
- **The summary keeps:** intent, key concepts, files touched with key snippets, errors and their fixes, pending tasks, current work.
- **Lost:** verbatim tool output and intermediate reasoning.
- The model has no tool to trigger compaction. Open feature requests ask for one.

**What survives compaction**

| Content | After compaction |
|---|---|
| System prompt, output style | still apply |
| Project-root CLAUDE.md, unscoped rules, auto memory, plan-mode plan | re-injected from disk |
| Git status | fresh snapshot |
| Path-scoped rules (`paths:`), nested CLAUDE.md | summarized away; they reload only when a matching file is read again |
| Files read or edited | up to 5 re-read, most recently modified first; files over 5K tokens return as path references only |
| Invoked skill bodies | re-injected, capped at 5K tokens per skill and 25K in total, oldest dropped first; truncation keeps the start of the file |
| Skill listing | not re-injected |
| Context that hooks added earlier | summarized along with everything else |
| `SessionStart` hooks with matcher `compact` | they run, and their output is added to the compacted context |
| Background commands and subagents | keep running; Claude is reminded which are still running |

**Subagents**
- Each subagent runs in a fresh window and returns only its final text plus a metadata trailer.
- The `autoCompactWindow` frontmatter field (100000–1000000, Claude Code v2.1.296 or later) lowers one agent's compaction threshold.
- Subagent transcripts live at `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`.
  - Main-session compaction doesn't affect them.
  - A subagent can be resumed with `SendMessage`.
  - Transcripts are deleted after `cleanupPeriodDays` (30 days by default).

**Hooks relevant here**
- **`SessionStart`:** sources are `startup | resume | clear | compact | fork`. Its stdout is added to context, which makes it the re-injection point.
- **`PreCompact` / `PostCompact`:** matchers are `manual | auto`.
  - `PreCompact` can block compaction, with exit code 2 or `decision: block`.
  - `PostCompact` is for side effects only; the docs suggest it cannot inject context.
- **`transcript_path`:** every hook receives it. The file is written asynchronously and can lag the live conversation. `Stop` and `SubagentStop` provide `last_assistant_message`.
- **No history access:** hooks talk only through stdout, stderr, exit codes and JSON. They cannot run `/` commands or tool calls, so they cannot edit live history.

**Implications for AMC repos**
- Keep AMC-critical rules in the root CLAUDE.md. Path-scoped and nested rules drop out at compaction.
- Keep AMC skill bodies under 5K tokens, with the critical rules first.
- A brief over 5K tokens won't come back verbatim after compaction, so re-inject its essentials (Proposal 1).

---

## 2. Proposal 1: Compaction-proofing (AMC plugin MVP)

**Goal.** No AMC-critical state is lost when a Claude Code session compacts, and exact pre-compaction content stays retrievable.

**Key idea.** The agent records state incrementally in a ledger while its context is still fresh. AMC re-injects the ledger after compaction. Nothing then depends on a summary written at the model's weakest moment.

### Components

1. **Session state** (written by the orchestrator): `.amc/sessions/<session-key>/state.json`.
   - The AMC session key is passed at launch through an environment variable, which keeps parallel worktree runs separate.
   - Fields: run ID, phase, brief ID and path, one-line goal, exit criteria (e.g. the `branch-review` gate), paths of locked-decision docs, open defect IDs with one-line descriptions.
2. **Ledger** (written by the agent through an MCP tool): `.amc/sessions/<session-key>/ledger.jsonl`.
   - Entry kinds: `finding | decision | open_question | defect_status | next_step`. Each entry can carry refs (file paths, archive tags).
   - Templates gain one instruction: *record each finding and decision as you go with `amc_ledger_append`; the ledger is what survives compaction.*
3. **Re-injection hook:** `SessionStart` with matcher `compact` runs `amc-context reinject`.
   - It renders the state plus the newest ledger entries into one block, capped at about 2K tokens (tunable).
   - The block holds: run, phase and brief path; goal; exit criteria; locked decisions (paths only, marked "do not re-litigate"); open defects; findings so far; a pointer to the archive tools.
4. **Archive**
   - **`PreCompact`** (manual and auto) runs `amc-context archive`. It copies `transcript_path` and any subagent transcripts into `.amc/archive/<run>/<session>/`. It then adds one line per event to `index.jsonl`: tag `S<session>-E<n>`, type, tool, paths, timestamp, preview, size.
   - **`Stop` / `SubagentStop`** runs a final sweep, using `last_assistant_message` to cover transcript lag.
   - **Why copy:** Claude Code deletes transcripts after `cleanupPeriodDays`, so AMC needs its own copy for audit and retrieval anyway.
5. **MCP tools** (`amc-context` server)
   - `amc_ledger_append(kind, text, refs?)`
   - `amc_archive_search(query, filters?)`: keyword search over the index and content, filterable by tool, path and session
   - `amc_archive_get(tag, max_chars?)`: the equivalent of the paper's `retrieve`
6. **Metrics:** `PreCompact` and `PostCompact` log the trigger type, how full the window was at compaction, and counts.

### Acceptance

- Every ledger finding appears in the session's final output or gate report (checked by a deterministic diff).
- After a forced `/compact`:
  - the re-injected block is present;
  - `amc_archive_get` returns exact pre-compaction tool output.
- The re-inject block stays under its cap. Nothing is injected on every turn, which would add cost and break caching.

---

## 3. Proposal 2: Context steward at phase handoffs

**Goal.** Every agent session starts with a curated context packet that cites its sources. Agents no longer depend on what they rediscover or on what a generic compaction happened to keep.

**Why**
- Claude Code's compaction is task-agnostic. Anthropic notes that bad autocompacts happen when the model can't predict where the work is heading. It also notes that the model is at its weakest when compacting. The steward knows the next goal from the brief and runs with a fresh context.
- It works for both the Claude Code and Codex lanes.
- AMC's self-contained briefs already cover half of this.

**Where it runs.** An orchestrator step before each agent session (author or reviewer) and after each gate.
- It is read-only: the orchestrator assembles the inputs and writes the packet.
- Model and effort come from MODELS.md.

**Inputs** (the orchestrator assembles these deterministically)
- the target brief or template, and the phase exit criteria
- the repo's `CLAUDE.md`, `docs/technical_decisions/` and `docs/implementation_decisions/`, **excluding `superseded/`**
- prior gate outputs: findings, strictest-binds reconciliation results, open defects
- ledgers from prior sessions, and the archive index (tags and previews, not raw transcripts)
- a branch-state summary (diffstat, touched files), produced by the orchestrator

**Output.** `packet.md` with fixed sections, capped at 8K tokens to start:
1. Goal and exit criteria
2. Locked decisions, linked or quoted but never paraphrased
3. Current state: what is done and what is open
4. Findings and open defects carried forward, with archive tags
5. Relevant files, with a path and a reason for each
6. Material deliberately left out, and where to retrieve it

**Lint** (Python, before the packet is used)
- **Checks:**
  - every open defect ID is present
  - every locked-decision path the brief references is present
  - no `superseded/` paths appear
  - every tag resolves
  - the packet is under its cap
- **On failure:** rerun the steward once with the lint errors. If it fails again, fall back to the brief plus the raw lists.

**Deferred variant (2b): mid-phase "clear + packet" handoff.** When a session nears its window, end it at a safe point and start a fresh one with a steward packet. For long sessions this replaces autocompaction. Build it only if Proposal 1's metrics show losses at compaction.

---

## 4. Sequencing and metrics

**Steps**
- **Step 0, baseline:** run one full pipeline with only the archive and metrics hooks in place.
- **Step 1:** build all of Proposal 1.
- **Step 2:** add Proposal 2 at phase handoffs.
- **Step 3 (conditional):** variant 2b and the §6 options.

**Track per session and per phase**
- compactions (manual or auto), and how full the window was at the first one
- archive reopen rate: `amc_archive_get` calls after compaction divided by compactions (the paper's metric)
- redundant file re-reads after compaction
- ledger-to-output retention, target 100%
- gate defects attributed to missing context, tagged at reconciliation
- tokens per phase

Set the other targets after the baseline.

---

## 5. Risks

| Risk | Mitigation |
|---|---|
| The steward's summaries lose information | Every item cites a source; locked decisions are linked, not paraphrased; the archive is ground truth; deterministic lint |
| The transcript JSONL format is not a documented contract | Isolate the parser and test it against pinned Claude Code versions |
| Transcript lag | Sweep at `Stop` and `SubagentStop` |
| Token creep | Hard caps on the re-inject block and the packet; nothing injected on every turn |
| Idle sessions compact. A third-party report (unverified) says v2.1.299 compacts long sessions left idle near prompt-cache expiry | Sessions waiting on gates may compact; the hooks cover it |
| Version dependence (`autoCompactWindow` needs v2.1.296 or later) | Pin the Claude Code version and record it in MODELS.md |

---

## 6. Deferred options (out of scope)

- **AMC's own API loop.**
  - Implement `collapse` and `retrieve` directly, or use on-demand compaction: beta `compact-2026-09-04`, request `compaction: {type: "summarize", instructions}`. `instructions` replaces the default summarization prompt and can be up to 16,384 characters.
  - The harness decides when to compact; the model writes the summary.
  - Collapse rarely: an edit mid-history invalidates the cached prefix from that point on.
- **Codex lane trial.** Try model-driven context management there first. GPT was the paper's strongest self-manager, and the paper mentions Codex's experimental mode. Run it as a separate experiment.
- **KV-cache editing.** Self-hosted inference only, so it doesn't apply to AMC.

---

## 7. Decisions for intake (with recommendations)

1. **Where the steward runs:** an orchestrator step (recommended) or a Claude Code subagent. An orchestrator step is model-agnostic and gets deterministic inputs.
2. **State and ledger format:** JSON/JSONL plus a rendered markdown view (recommended).
3. **Archive location:** per repo at `.amc/archive/`, gitignored (recommended).
4. **Packet cap:** 8K tokens to start, then tune from the metrics.
5. **Variant 2b (mid-phase handoff):** defer until the baseline shows losses (recommended).

---

## 8. Verify before building

**Claude Code behaviour**
- `PreCompact` input fields, and whether the hook can supply custom summarization instructions. The docs read so far don't confirm the field names.
- Whether `PostCompact` can inject context or read the summary.
- Whether the session JSONL keeps pre-compaction events after compaction.
- Whether environment variables set at launch reach hooks and plugin MCP servers. The session-key scheme depends on it.

**AMC integration**
- How the orchestrator can read live context usage from a headless session. Metrics and variant 2b need it.
- Whether the Codex client can use the `amc-context` MCP tools.

**Archive design**
- A third-party analysis of an older build (v2.1.68) says Claude Code's post-compaction prompt already points the model at the raw transcript. If that's still true, the archive's value is its index and tags rather than access to the content.

---

## Sources

- Devoto et al. (NVIDIA), *Letting Models Manage Their Own Context: Where We Stand*, arXiv:2611.34147: https://arxiv.org/pdf/2611.34147
- Claude Code docs:
  - Explore the context window: https://code.claude.com/docs/en/context-window
  - Hooks guide: https://code.claude.com/docs/en/hooks-guide
  - Hooks reference: https://code.claude.com/docs/en/hooks
  - Subagents: https://code.claude.com/docs/en/sub-agents
- Anthropic, *Using Claude Code: session management and 1M context*: https://claude.com/blog/using-claude-code-session-management-and-1m-context
- Claude API:
  - Compaction on demand: https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand
  - Context editing: https://platform.claude.com/docs/en/build-with-claude/context-editing

Third-party, not verified:
- Idle compaction report (v2.1.299): https://hashout.jp/ai/12631/
- Compaction deep dive, deobfuscated v2.1.68: https://gist.github.com/sam-saffron-jarvis/9d8e291c4e696ac7948702d6c4884448
- Feature request for model-initiated compaction: https://claudeissues.com/issue/98123-feature-request-model-initiated-context-compaction-during-task-execution
