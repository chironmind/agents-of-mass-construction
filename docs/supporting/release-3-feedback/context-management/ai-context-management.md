# AI-managed context in Codex and AMC

**Research checked:** 27 November 2026  
**Markdown prepared:** 1 December 2026  
**AMC revision inspected:** `28194b4887777894cd158ce361815d849d32798b`  
**Starting paper:** [Letting Models Manage Their Own Context: Where We Stand](https://arxiv.org/pdf/2611.34147)

This document preserves the explanation and recommendations from the conversation. Product availability statements reflect the research date above. The proposed AMC design is a recommendation for evaluation, rather than an approved implementation specification.

**Yes—we can build a context-management agent for AMC, and AMC already has much of the structure it would need.** The most useful first version would choose what each worker receives, preserve the evidence behind that selection, and help reconstruct the right context when work continues.

There are two separate capabilities here:

- **Managing the information an agent works with:** selecting files, carrying decisions forward, retrieving evidence and preparing handoffs. We can build this around Codex now.
- **Rewriting the active conversation inside Codex:** replacing selected stretches of history while the same thread continues. That requires support from the Codex runtime; an ordinary subagent cannot acquire that power simply through instructions.

The research covered the paper, current OpenAI documentation, and AMC’s repository. One particularly relevant finding is that **the paper references a real experimental Codex context-management feature, but the documentation checked on the research date marks that feature as unavailable.** There is a useful path forward built on the supported interfaces described below.

## 1. What the paper actually establishes

The paper’s baseline already uses a model to write summaries. The difference is who controls the process:

| Approach | Who decides when and what to compact? |
|---|---|
| Harness-driven | Fixed rules in the software surrounding the model |
| Model-driven | The working model, using a context API |

In NVIDIA’s implementation, the model can replace selected events with a summary and later retrieve the archived originals. GPT-6.1 Sol’s OfficeQA score rises from **21% to 56% at a 32K context budget**. Benefits vary substantially by model and are smaller on the machine-learning engineering benchmark.[^1]

The evidence supports experimenting, with qualifications: the benchmarks are small, restricted windows simulate longer work, and a **separate context-manager agent was not evaluated**. That architecture remains a hypothesis we would test for AMC.[^1]

## 2. How Codex manages context

For AMC, the most relevant surface is **local Codex and its programmable runtime**. A hosted ChatGPT conversation has different extension controls, so a local Codex setting should not be assumed to control what happens there.

The word “context” covers several things that are worth distinguishing.

### A. Instructions and project guidance

Codex builds its initial instruction context from several sources. For example, it discovers `AGENTS.md` guidance from global and project locations, combining the applicable files when the run starts. This is a mechanism for consistently supplying project rules.[^2]

Skills use a more selective mechanism: the model initially sees their metadata, then loads the full instructions when the task calls for them. That is already a form of context selection.[^3]

For AMC, these mechanisms answer questions such as:

- Which workflow applies?
- What role is this worker performing?
- What files and decisions must it consult?
- What does completion mean?

They do not mean that every project document and source file is continuously present in the model’s working context. A file can be available on disk while its contents still need to be read.

### B. The active conversation and tool results

As Codex works, the active history accumulates messages, actions and returned information. Long file reads and command output can therefore consume substantial space.

Codex supports automatic compaction, with a configurable token threshold, and manual compaction through `/compact`. The CLI documentation describes the latter as replacing earlier turns with a concise summary. The public local-compaction implementation constructs replacement history using retained material and a generated summary.[^4][^5][^6]

So **AI is already involved in ordinary Codex context compression**. The distinction relevant to this question is how much discretion the working agent has over the timing, selection and recovery of material.

There is also a backend distinction. OpenAI’s Responses API supports compaction that returns an **opaque encrypted compaction item** carrying forward state. That should not be treated as an ordinary editable Markdown summary. The precise representation therefore depends on the runtime and compaction path.[^7]

A practical consequence: asking an agent to “summarise everything so far” does not necessarily free context. The runtime must actually replace or omit earlier material from subsequent model requests. Otherwise, the summary is additional text.

### C. Durable project state and memories

Information can remain available outside the active conversation:

- Source code and documentation.
- Committed specifications and decisions.
- Test results and execution records.
- Handoffs.
- Optional generated memories.

Local Codex has a separate memory system that can derive useful information from eligible previous chats. OpenAI explicitly recommends keeping required team guidance in `AGENTS.md` or checked-in documentation; memories are a supplementary recall layer. ChatGPT’s memory and local Codex’s memory are also separate systems.[^8]

For AMC, this means that an approval or accepted requirement should remain recoverable from its authoritative record. Its survival should not depend solely on whether it was included in a conversational summary.

### D. Prompt caching

Caching is another separate concern. It allows the serving system to reuse work for matching prompt prefixes; it does not decide which project facts are relevant. Changes to earlier context can affect cache reuse.[^9]

That matters when evaluating a context manager: fewer tokens in the worker’s next request do not, by themselves, demonstrate a faster or cheaper overall workflow. We also need to count the manager’s work, retrieval calls and cache effects.

## 3. Codex has already experimented with the paper’s approach

This was the most interesting product detail.

Codex release **0.153.0**, from September 2026, introduced a disabled-by-default setting named:

`features.context_management.experimental_mode`

The release described **token-budget context, history notes and a `new_context` tool** for eligible ChatGPT-authenticated sessions using the Codex backend. It excluded API-key sessions, custom providers and temporary structured threads. This is the work referenced by the paper.[^10]

However, the **official configuration reference checked on 27 November 2026** says:

> “The feature is not currently available.”

Source: OpenAI configuration reference.[^4]

My interpretation is that OpenAI has explored this direction, but **AMC should not currently depend on that switch**. Its historical presence in source and release notes is evidence of implementation work, rather than a reliable availability guarantee for an installed Codex version.

I would also avoid treating an experimental feature as the foundation of AMC’s portable methodology. We can design the common capability so that a native context-editing mechanism can be used later, when the host exposes and supports it.

## 4. AMC already manages context quite deliberately

I inspected AMC’s `main` revision **`28194b4`**. These are findings about the repository; they do not establish which revision is installed in every project.

The existing architecture already addresses much of the problem:

| Existing AMC mechanism | What it accomplishes |
|---|---|
| Fresh context at stage boundaries | Later stages reconstruct their work from committed records. |
| Fresh Codex worker contexts | Workers receive bounded inputs without automatically inheriting the parent’s full conversation. |
| Small orchestrator context | The orchestrator reads status, frontmatter and selected sections; workers return short reports. |
| Source-linked handoffs | A compact index preserves completed work, pending work and the route back to detailed records. |
| Separate native stage threads | The visible chat can continue as a relay while product work runs in separate contexts underneath. |

The shared procedures describe the stage boundaries and small orchestrator reports. The Codex host instructions explicitly use fresh-context subagents and handoffs of at most 80 lines. See [AMC session procedures](https://github.com/chironmind/agents-of-mass-construction/blob/28194b4887777894cd158ce361815d849d32798b/common/reference/session.md), [stage procedures](https://github.com/chironmind/agents-of-mass-construction/blob/28194b4887777894cd158ce361815d849d32798b/common/reference/stage-common.md), and [Codex host integration](https://github.com/chironmind/agents-of-mass-construction/blob/28194b4887777894cd158ce361815d849d32798b/codex/reference/host-codex.md).

**The opportunity is to make the selection of those inputs more adaptive.**

The backlog already has a close match: **B12, “Hand-ins 9b: each subagent gets its slice.”** Its recorded measurement says that 65% of the observed plan and specification reading occurred during the briefs stage, by brief writers and checkers; builders already read only their brief. That gives us a specific place to investigate, rather than assuming every role has the same context problem. See [AMC backlog, B12](https://github.com/chironmind/agents-of-mass-construction/blob/28194b4887777894cd158ce361815d849d32798b/docs/BACKLOG.md).

There is one important distinction within AMC: **review context has a different contract**. The shared review procedure says never to compact away source evidence. The Codex review path treats unexpected compaction or changed context as an incomplete attempt. A first context-management experiment should therefore target orchestrators and ordinary workers while preserving the reviewer’s complete scoped evidence. See [AMC review procedure](https://github.com/chironmind/agents-of-mass-construction/blob/28194b4887777894cd158ce361815d849d32798b/common/reference/stage-common.md) and [Codex review integration](https://github.com/chironmind/agents-of-mass-construction/blob/28194b4887777894cd158ce361815d849d32798b/codex/reference/host-codex.md).

## 5. What I would build for AMC

I would give AMC a **context-curation capability**: an agent that assembles and refreshes the information needed for a particular assignment.

Its responsibility would be:

> Given this deliverable, revision, stage, worker role and task, select the necessary evidence, identify what must remain explicit, and provide a reliable route to additional detail.

The following is a proposed design, rather than a claim about something the paper proved.

```mermaid
flowchart TD
    A["Canonical AMC records and source files"] --> B["Context curator"]
    B --> C["Scope, revision and coverage checks"]
    C --> D["Worker task context"]
    D --> E["Worker"]
    E -->|"Requests missing evidence"| B
    E --> F["Results and checkpoint records"]
    F --> A
```

### The curator should select evidence with provenance

Its output should be more structured than an all-purpose narrative summary.

| Part of the hand-in | Contents |
|---|---|
| Assignment | Deliverable, stage, role, exact task and completion criteria. |
| Required constraints | Scope boundaries, relevant owner decisions, applicable rules and unresolved blockers. |
| Selected evidence | Relevant specification sections, dependencies, source files and previous findings. |
| Retrieval references | Where omitted detail can be recovered if the worker needs it. |
| Provenance | Source path, section, revision or content hash, and reason for inclusion. |

This gives the worker both an immediate working set and a way to investigate uncertainty.

For example, a brief writer working on one phase might initially receive the relevant approved requirements, interfaces, dependencies and decisions. If it encounters an unexplained restriction, it can request the original decision and surrounding evidence.

That is more useful than repeatedly asking every worker to read the entire specification, then decide for itself which portions matter.

### Required information should have a deterministic minimum

I would divide the selection process into two parts.

**AMC code determines the mandatory minimum:** the current task, deliverable identity, scope, relevant authority records and any inputs required by the procedure.

**The curator chooses additional material:** related files, earlier investigations, useful examples and supporting decisions.

This gives us flexibility without making the presence of essential information depend entirely on one relevance judgement.

The checks can verify that required records are present, hashes match, references resolve and the task belongs to the intended scope. They cannot prove that the curator found every semantically relevant fact. That is why worker retrieval and evaluation remain necessary.

### Summaries should preserve the route back to originals

Some material can be condensed readily: a sequence of exploratory commands, repetitive logs or the outcome of an abandoned approach.

Other material deserves exact treatment: an acceptance criterion, an interface contract, an unresolved failure, or the scope of an approval.

I would have the curator distinguish between:

- A source excerpt.
- A factual summary of a source.
- An inference.
- An unresolved question.

The distinction should survive handoffs. “The owner approved this phase” must lead back to the actual approval and its scope. A manager’s interpretation should not become a new source of authority.

NVIDIA’s broader NOOA documentation makes a related architectural distinction between current context, chronological events and persistent state. It also supports keeping large intermediate objects outside the rendered prompt and showing bounded previews. Those are useful design ideas for AMC independently of the paper’s particular benchmark results.[^11][^12]

### The curator should reconstruct its own state

I would make the curator a short-lived role that can rebuild its view from AMC records.

A permanently running manager with an ever-growing conversation would itself need context management. Keeping its durable knowledge in the existing records gives it the same recovery properties as the rest of AMC.

It could run at meaningful boundaries:

- Before dispatching a worker.
- When the task or underlying revision changes.
- When a worker requests missing evidence.
- Before a planned context transition.
- During recovery from an interruption.

I would measure the benefit before invoking it after every tool call. Frequent selection passes could consume more time and tokens than they save.

### Existing handoffs should remain the checkpoint mechanism

The curator should help the existing writer maintain the existing scoped handoff. I would avoid introducing a second authoritative status document.

A useful handoff would continue to answer:

- What has actually completed?
- What remains unresolved?
- Which decisions still apply?
- Which records support those statements?
- What should the next worker do?

That preserves AMC’s current continuity model while improving the information used to produce it.

## 6. How much control can we give it inside Codex?

There are three realistic implementation levels.

### Level 1: A curator role using existing AMC workers

This is the smallest useful experiment.

The curator reads the assignment and candidate records, returns a bounded hand-in, and supports requests for additional evidence. The worker starts with that material using AMC’s existing fresh-context dispatch.

This can improve **what enters context** without altering Codex’s internal compaction mechanism.

It is also the easiest version to keep portable: common AMC policy determines relevance, provenance and required coverage, while each host supplies its normal worker and file-access mechanisms.

### Level 2: Integrate with Codex’s supported lifecycle controls

The Codex app-server supports creating and reading threads, triggering compaction, and appending items to model-visible history. Those interfaces allow a controller to start a fresh worker with a curated handoff or coordinate ordinary compaction. Its documented `thread/inject_items` operation appends content; it does not provide arbitrary replacement of a selected middle portion of a live thread.[^13]

Local Codex also provides useful hooks:

- `PreCompact` can run before compaction.
- `SessionStart` with source `compact` can add context before the continuation, including after automatic compaction during a turn.
- `PreModelRequest` and `PostModelRequest` are diagnostic; they cannot rewrite context.

A possible AMC integration would checkpoint task state before compaction and reload a concise, validated task index afterwards. That supplements Codex’s compaction. The availability of local hooks should not be assumed for hosted ChatGPT orchestration.[^14]

There is also a small SDK trap: `include_turns=False` only avoids returning old turns to the calling application. **The model still has the thread context.** A genuinely fresh working context requires a new thread or another verified context-transition mechanism.[^15]

For AMC, much of Level 2 is already present in its controller and stage boundaries. We would be improving the information passed through those boundaries.

### Level 3: Own the model-request loop

For full control over selected history ranges, we would need to own the event list used to construct subsequent model requests, or use a supported native API that exposes equivalent operations.

That would allow a workflow such as:

1. Identify a completed stretch of investigation.
2. Preserve its original events in an archive.
3. Replace that stretch in future requests with a summary and references.
4. Retrieve original evidence when needed.
5. Check that required constraints remain present.

This is a larger harness project. It introduces responsibilities for event ordering, tool-call/result consistency, model-specific state, recovery and token accounting.

I would not use Codex’s supplied-history resume field as a shortcut: its public protocol source explicitly marks it unstable and intended for Codex Cloud rather than general use.[^16]

**My choice for AMC would be Level 1 integrated into its existing Level 2 architecture.** That gives us a useful experiment without first replacing the runtime.

## 7. Should the worker or a separate agent make the decisions?

For AMC, I would test a shared responsibility.

| Responsibility | Proposed owner |
|---|---|
| Decide the initial relevant evidence | Context curator |
| Notice that something is missing during work | Working agent |
| Recover an original record | Retrieval mechanism, requested by either agent |
| Enforce required inputs, scope and revision checks | AMC code |
| Create a new thread or trigger supported compaction | Host controller |
| Authorise a change to project scope | Existing owner decision process |

A separate curator has one plausible advantage: it can inspect a larger set of candidate information without requiring the working agent to absorb all of it.

The worker has another: it knows the immediate problem it is trying to solve. It may recognise that a supposedly minor detail is now essential.

I would therefore preserve the worker’s ability to request more context. The curator should be a useful selector, rather than the sole judge of what the worker is permitted to know within its assignment.

## 8. How we would tell whether it improves AMC

The comparison should be against **AMC’s existing context discipline**. Fresh workers, bounded handoffs and small orchestrator reports already provide a meaningful baseline.

I would compare:

| Condition | What changes |
|---|---|
| Current AMC | Existing hand-ins and stage/wave transitions. |
| Curated hand-ins | AI-selected supporting evidence, with existing transition rules. |
| Curated hand-ins plus adaptive transitions | The same selection, with supported context renewal when useful. |

The first trial should focus on brief writers and checkers, where B12 already records repeated reading.

Success should mean reliable completion at lower total cost or effort. I would measure:

- Correctness and findings from the normal independent review.
- Missed constraints or dependencies.
- Repeated investigations.
- Incorrectly revived or forgotten decisions.
- Successful recovery of omitted evidence.
- Total tokens and elapsed time, including curator work.
- Recovery after an interruption or source change.

The evaluation should deliberately include cases that stress continuity: a superseded decision, an accepted finding, a pending question, a changed source file and a later task that needs an archived detail. A system that handles the easy case but loses those distinctions would weaken AMC.

## Recommendation

**Fold the first experiment into B12: make worker hand-ins adaptive, source-linked and recoverable.**

I would scope it to one stage, reuse the current records and handoffs, and let deterministic checks enforce the required inputs. The curator would select supporting material; workers would be able to request originals; the controller would continue to own context transitions. Reviewers would retain their existing complete-evidence contract.

That gives us a concrete question to answer: **does AI make better choices about what AMC workers need than the current fixed reading instructions, once its own overhead is included?**

If the evidence is positive, we can extend the same common policy to adaptive context renewal and, eventually, native history editing where a host supports it. That fits AMC’s aim of keeping the engineering process portable while allowing Codex and Claude to use their own runtime capabilities.

## Sources

The links below are the sources used in the original explanation. AMC links in the body are pinned to the inspected commit. Other documentation and `main` branch links may change after the research date.

[^1]: NVIDIA researchers, [Letting Models Manage Their Own Context: Where We Stand](https://arxiv.org/pdf/2611.34147), arXiv:2611.34147. See the experimental setup, results, and limitations. [Abstract and version history](https://arxiv.org/abs/2611.34147).
[^2]: OpenAI, [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
[^3]: OpenAI, [Skills — Plugins](https://developers.openai.com/plugins/concepts/skills).
[^4]: OpenAI, [Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference). Includes automatic compaction settings and the availability statement for `features.context_management.experimental_mode` observed on 27 November 2026.
[^5]: OpenAI, [Slash commands in Codex CLI](https://learn.chatgpt.com/docs/cli/slash-commands), including `/compact`.
[^6]: OpenAI Codex source, [Local compaction implementation: compact.rs](https://github.com/openai/codex/blob/main/codex-rs/core/src/compact.rs).
[^7]: OpenAI API, [Compaction](https://developers.openai.com/api/docs/guides/compaction).
[^8]: OpenAI, [Memories](https://learn.chatgpt.com/docs/customization/memories).
[^9]: OpenAI API, [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching).
[^10]: OpenAI Codex, [Release 0.153.0](https://github.com/openai/codex/releases/tag/rust-v0.153.0). Related implementation: [PR #42385 — Add experimental context management activation](https://github.com/openai/codex/pull/42385).
[^11]: NVIDIA, [Six Agent Harness Capabilities for Higher Model Performance](https://developer.nvidia.com/blog/six-agent-harness-capabilities-for-higher-model-performance/).
[^12]: NVIDIA NOOA documentation, [Prompts and context](https://github.com/NVIDIA-NeMo/labs-OO-Agents/blob/main/docs/concepts/prompts-and-context.md).
[^13]: OpenAI, [Codex App Server](https://learn.chatgpt.com/docs/app-server).
[^14]: OpenAI, [Hooks](https://learn.chatgpt.com/docs/hooks).
[^15]: OpenAI, [Codex SDK](https://learn.chatgpt.com/docs/codex-sdk), including the distinction between returned history and model context for `include_turns=False`.
[^16]: OpenAI Codex protocol source, [Thread parameters: thread.rs](https://github.com/openai/codex/blob/main/codex-rs/app-server-protocol/src/protocol/v2/thread.rs), specifically the unstable `thread/resume.history` field.
