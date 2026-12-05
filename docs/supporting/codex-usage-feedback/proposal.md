---
type: supporting
summary: Codex usage feedback, verified project-p examples, and proposed deliverable lifecycle and interaction changes; not an approved implementation plan.
---

# Codex usage feedback — 2026-11-12

Status: proposal for discussion. No runtime, charter, addendum, installed package or
project-p project changes are authorized by this record. The feedback establishes
the requested problems and direction; the implementation plan still needs the
other-provider review and maintainer approval required by RULE-25.

## Maintainer feedback, verbatim

```text
Have some feedback from using amc with codex:
- Can we use sites as an alternative for the Claude artifacts?
- when it asks questions it asks them with a plain text/fill whatever you want answer but expects the exact string to be return (see project-p) there must be a better way
- in project-p the Claude review was refused because the request exceed 1M tokens.
- in project-p w can't do intake or spec more than once, I think that this is an issue. Delivering the project or even the application doesn't mean it's over, it just means the first deliverable was done. This also going to affect all other project, because I focus on one deliverable at a time. Once the deliverable is complete it may mean that the application is usable but not that I won't want to ever add anything else to it. So we need to allow multiple intakes and specs and see them as per deliverable rather than for the project once and your all
```

## Findings verified against the current checkout

- Questions: project-p decision `docs/supporting/decisions/1794285308817646149.md`
  records `keep guided`; `1794286126307749012.md` records the re-prompt and accepted
  `keep-guided`. In [amc_manage.py](../../../codex/scripts/amc_manage.py), `ask`
  explicitly offers "exact option or your own words", while `execution_choice`
  accepts selected aliases but omits `keep guided`. The PBBM relay carries only a
  question ID and answer string, not a separate selected option ID.
- Review: project-p `docs/supporting/amc-notes.md` records a 2,329,382-byte bundle
  that passed AMC's 4 MB cap but produced approximately 1,061,402 tokens against
  that request's 1,000,000-token limit. [amc_review.py](../../../codex/scripts/amc_review.py)
  checks file, diff and bundle bytes; it adds prompt instructions afterwards and
  launches Claude with a structured-output schema. It does not preflight context fit.
  The saved `docs/supporting/handoff.md` records the authorized smaller retry and
  eventual successful review. This was a failed attempt, not a review verdict.
- Lifecycle: [intake.md](../../../common/reference/stages/intake.md) offers only
  continuing the existing intake or stopping. [spec.md](../../../common/reference/stages/spec.md)
  already supports revising an approved spec under RULE-16. Thus spec can repeat,
  but new deliverables do not have independent intake/spec identities. Shared
  [status](../../../common/scripts/amc_check.py) resolves one intake, one spec and
  `docs/phase-N` paths, returning `done` when that spec's phases are complete.
  Live installed-package status for project-p returned `done`, `next: null`, with
  its documentation-migration spec approved on 2026-11-12.
- Sites: the installed Sites 1.1.6 skill and exposed tools support private Sites,
  static or interactive web pages, versioned source and deployment. Current Codex
  [host guidance](../../../codex/reference/host-codex.md) instead uses native progress
  and inline approval briefs. The Claude edition has separate progress and design
  artifact workflows; Sites could serve both purposes in the Codex edition.
  Exposed tools here do not establish availability inside every CLI or worker session.

project-p evidence above was read from `~/Projects/project-p/`.
Its historical records were not changed or copied wholesale into this repository.

## Proposed behavior

### 1. A project contains successive deliverables

Adopt **project → deliverable → phase → wave → brief**. A deliverable is one approved
outcome, possibly built across several phases. Completing it leaves the project ready
for another deliverable. A working initial application is one such outcome.

- Keep project settings, vocabulary, proposals, accepted limitations and established
  architecture available across deliverables. New intake asks what changes and what
  remains applicable; it does not repeat settled setup questions without a reason.
- Give every deliverable its own intake, spec, risks, design references, phases,
  approvals, reviews and closeout. Cite intake questions with deliverable identity,
  so `Q1` and `phase-1` cannot accidentally refer to an earlier deliverable.
- Start the next deliverable through the existing intake entry point with a new
  rough idea. An unfinished intake resumes; a completed deliverable allows a new
  intake. If work is already active, distinguish resuming it, revising its scope and
  starting a different deliverable. Initially support one active deliverable at a time.
- Keep RULE-16 revisions within the current deliverable. An approved scope change
  still receives review and approval; a fresh deliverable receives fresh intake and
  spec approval. Old grants and approvals cannot authorize it.
- Report "Deliverable complete; ready for another intake" at completion. Starting
  another deliverable requires user intent, not an automatic continuation loop.
  Deferred proposals remain proposals until selected by the maintainer/user.

Candidate layout for new deliverables: `docs/deliverables/<id>-<slug>/`, containing
`spec.md`, `risks.md`, `design/`, `supporting/` and `phase-N/`. A committed index
identifies the active deliverable and locates completed ones. Existing single-spec
projects resolve as the first, legacy-layout deliverable without moving their
records or breaking links. Exact index schema is an implementation-plan decision.

Resolve paths through one shared deliverable context. Carry its ID into status,
review subjects, branches/worktrees, locks, pending questions, grants, usage records
and handoffs. Completion of old `phase-1` must never complete a new `phase-1`.
Binding approvals to both deliverable identity and spec revision is necessary even
when two specs happen to contain identical text.

### 2. Select choices without typing protocol tokens

- Represent offered choices with stable internal IDs, readable labels and descriptions.
  Use the host's selectable question options when available, with a numbered terminal
  fallback. Offer free text for explanations and change requests.
- Preserve the exact question, displayed options and user's answer. Store the selected
  option ID separately, bound to the pending question and document/scope revision.
  Where a host returns only the selected label, use a deterministic mapping tied to
  that question; do not pretend it returned a separate ID.
- Accept harmless case/spacing differences and explicitly declared aliases such as
  `keep guided`. Retain the raw wording. Do not use broad fuzzy matching for approvals:
  "approve after changing X" is a change request, not unconditional approval.
- Re-prompt only for genuine ambiguity, invalid/stale choices or changed scope.
  Preserve explicit user confirmation for permissions and authorization decisions;
  a preselected choice or an unanswered question never counts as an answer.
- Apply this contract consistently to setup, interview, approvals, recovery and wave
  continuation, using each host's available question mechanism.

### 3. Budget review context before dispatch

- Keep byte limits as resource guards, and add a model-specific input budget with
  room for output and host overhead. Assess the complete request: evidence, line
  numbering, diff, instructions and schema/tool definitions, with an explicit margin
  for hidden CLI overhead. Record the counting method and whether it is an estimate.
- Probe counting support through the actual subscription/CLI route before selecting
  an implementation. The Messages API has a documented token-count endpoint, but
  that does not establish its availability through AMC's Claude Code authentication.
  Do not silently add API credentials, billing or another evidence-upload route.
- Avoid using bytes divided by four as a fit guarantee, especially for hash-heavy
  evidence. When precise counting is unavailable, use a validated conservative bound
  and state its limitations; reject a packet whose fit cannot be established.
- Assemble bounded review inputs around the current subject. Include one canonical
  copy of duplicated evidence with a coverage/provenance map. A path or hash alone
  does not let a tool-free reviewer inspect omitted evidence. Preserve all required
  authority, changed deliverables, necessary source context and carried findings.
- If required evidence still cannot fit, split the review subject through an approved
  plan adjustment, including coverage of interactions between parts. Do not silently
  truncate, replace required evidence with unchecked summaries or raise the byte cap.
- Give context overflow a specific diagnostic. Retain failed-attempt evidence; a
  request that never yields a verdict does not consume a completed review lap.

### 4. Optional Sites for progress and design

- Add a Codex-native Sites option for a phone-readable progress page and interactive
  UI prototypes. Detect availability in the session that owns the integration; use
  native progress/local design assets when unavailable.
- Derive progress from committed AMC records. Show the active deliverable, completed
  deliverables, current activity, review coverage and pending decisions. Display the
  source revision/update time so a failed refresh cannot masquerade as current state.
- Keep approval actions in the existing recorded question flow initially. A page
  visit or prototype selection does not approve a spec, merge or execution grant.
- Save approved prototype source and its Site/version reference with the deliverable,
  so builders and reviewers have stable inputs. Native visual inspection and owner
  design acceptance remain distinct from text-only external review.
- Make hosted use an explicit project choice, initially owner-private. Publish only
  the selected presentation inputs, not whole repositories or private review logs.
  Verify version/update behavior before claiming parity with Claude ArtifactData.

## Planning, ownership and validation

Recommended implementation order: question interaction and review budget fixes;
shared deliverable lifecycle and compatibility; Sites integration using that lifecycle.
The fixes can be separately reviewed and released while lifecycle work proceeds.

The lifecycle changes shared semantics and the RULE-22 layout. The maintainer must
settle the corresponding charter wording. Sites also changes the Codex RULE-28
addendum's current native-progress-only description. This proposal changes neither.
Codex owns its adapter; Claude owns any necessary changes in `claude/`, on the same
branch from a handoff. Shared changes must pass all three suites under RULE-37.

The reviewed implementation plan should require these outcome checks:

1. `keep guided` selects the displayed guided option without a second prompt;
   conditional approvals and stale/replayed option selections cannot grant authority.
2. A synthetic hash-heavy packet below 4 MB is rejected before reviewer launch when
   it exceeds the validated context budget; counting includes assembled overhead.
3. Complete deliverable A, start B with a fresh intake/spec, finish B, and retain A's
   records and links. B cannot inherit A's approvals, completion, grants or questions.
4. Resume existing project-p-style and project-t-style layouts unchanged. Exercise
   spec revisions within one deliverable separately from starting another.
5. With Sites available, render current deliverable status and a versioned prototype;
   without it, complete the same AMC workflow using native progress. Failed refreshes
   must retain the last known revision and cannot block unrelated workflow work.

No external review has been requested for this discussion proposal. No tests were run
because this turn changes only this record. Runtime work requires a concrete plan,
Claude plan review and maintainer approval, as [AGENTS.md](../../../AGENTS.md) says:
"the other provider reviews the plan and the implementation (RULE-12), and the
maintainer approves the plan."

## Capability sources inspected

- Installed Sites skill: `~/.codex/plugins/cache/openai-curated-remote/sites/1.1.6/skills/sites/SKILL.md`;
  exposed `create_site`, `get_site`, version and deployment tool descriptions.
  Read for capability assessment; no Site was created or deployed.
- [Official Codex App Server documentation](https://learn.chatgpt.com/docs/app-server#mcp-tool-call-approvals-apps)
  documents option-bearing approval questions. Actual question-tool availability and
  response shape still need per-surface verification.
- [Anthropic token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  documents pre-request token counting with system prompts and tools. It does not
  prove an equivalent counter is exposed by the installed Claude Code review route.
