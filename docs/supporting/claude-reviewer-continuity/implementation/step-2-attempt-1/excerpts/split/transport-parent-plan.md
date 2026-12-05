EXCERPT docs/supporting/codex-usage-feedback/reviewer-continuity/plan.md at ef7094d7e19096a617dedae0861316272d0d2713; full source sha256 c11274f855a0c5a11d5e09f07aff25d8f73806918596b13854685e208e114cb3; 350 lines. Verbatim quoted lines; original numbering.
QUOTED LINES 1-14
---
type: plan
summary: One independent reviewer session per subject, incremental correction turns, bounded retained context and focused evidence; new owner-requested feature under RULE-25.
status: draft
---

# Retained reviewers and focused evidence

Source: `interview.md`, especially the owner's **Let's do that**. This replaces the
unapproved ceiling-increase proposal, not the original four AMC outcomes. The new
feature's design is authorized; this detailed plan awaits independent review and
maintainer approval. Exact protected-file changes are proposed separately. No product
implementation, charter change, R0 extension or 672,000-byte work ceiling is inferred.

QUOTED LINES 76-189
## Session and lap contract

Introduce a versioned `review_session` metadata block and a durable project-local session
record, indexed by repository identity and canonical subject (including split declaration
identity and deliverable identity when C1 exists). Store the native session ID, provider,
model/effort, CLI/runtime/profile binding, independent-role exclusions, isolation proof,
baseline packet/hash/head, last validated lap/head/turn, retained-context observation and
state. Also bind a persistent native working directory outside every Git checkout, its
empty-directory/isolation proof, private runtime location and native history location.
A new Execution object or process must reattach to that exact directory and history;
creating a fresh temporary cwd is not a resume. Qualify this restart through two distinct
production Execution instances, not just two calls sharing a probe helper.

Commit only safe checkpoint metadata (opaque IDs, hashes, source heads, states and
counters). Product private prompt/reply bodies and runtime streams live under ignored
`docs/supporting/temp/amc/`. The absolute reviewer cwd, runtime and native-history paths
live in a private session record there, excluded from committed checkpoint metadata just
like existing attempt_dir/execution_record fields. The public checkpoint binds that private
record by opaque ID and content hash, without exposing machine-local paths. Native history
itself stays in native storage outside Git. This work's synthetic fixtures may use ignored
dump/; product projects do not depend on that work-only directory. Canonical completed review evidence
still follows existing committed audit rules. A clone, takeover or cleanup lacking native
history starts a fresh segment with complete evidence; metadata alone cannot resume it.
The candidate product/source identity is distinct from later checkpoint commits: allow
only verified owned audit-record changes between them; any source/context change must
enter the evidence manifest. Use existing project-level dispatch locks; no simultaneous
turns or record races.

States: new, ready-for-turn, turn-prepared, turn-running, reply-validated, lap-recorded,
closed or recovery-needed. Persist the intended prompt/hash, expected prior native turn,
lap and source identity before dispatch. Native results must identify the same session
and a new native turn/result ID. Bind the resulting lap to that ID plus packet/reply and
prior-lap hashes. Reusing a session ID is valid; reusing a native result as another lap is
not. A Codex lap binds the ordered acknowledgement/control turn IDs followed by its final
review turn ID; only the exact expected acknowledgements may intervene. No foreign turn
is ignored because it lacks a review verdict. An incomplete chunk sequence alters history
and requires a fresh segment unless a separately qualified chunk-resume procedure proves
the exact acknowledged prefix and next input. This plan does not implement chunk resume.
Old standalone metadata stays readable and is never rewritten into a synthetic chain.

Before resume, prove native history ends exactly at the last registered turn and contains
the expected baseline and ordered deltas. A saved ID alone is insufficient. Reject foreign
turns, manual conversation changes, unregistered replies, wrong roots/subjects, stale heads,
missing before-images, compaction, unexpected tools, and author/orchestrator session IDs.
Reapply and verify model, effort, tool isolation and permission controls on every resume.
Do not use a provider's ambiguous “continue most recent” option.

Claude qualification must inspect ONLY the known session's native transcript under its
version-qualified `~/.claude/projects/<native-cwd-key>/<session-id>.jsonl` location.
Bind each lap to the submitted user record and terminal assistant record's persisted IDs,
parent/message chain, prompt/reply hashes, and the stream result UUID. Qualify their actual
mapping; a stream UUID is not assumed to be a persisted history ID. Verify actual model
and effort from that resumed invocation's supported native records/control response.
A separate fresh `/effort status` process is not evidence for the resumed invocation.
If the CLI version cannot prove history, model or effort, continuation is unavailable.

Codex must start with the full production isolation controls: read-only sandbox,
network disabled, approval never, no MCP, dynamicTools=[], selectedCapabilityRoots=[],
allowProviderModelFallback=false and configured feature exclusions. Qualify supported
session/thread reads proving those controls persist through resume and process restart;
never infer persistence from the tiny probe, which omitted three start fields. Where the
resume API cannot set a field, a supported read must prove the preserved value. Otherwise
reject continuation and use a separately qualified fresh session.

An interrupted turn is not blindly resent. Inspect the exact saved native session:
if the expected turn completed with matching request and valid structured reply, register
it once; if still running, attach/wait; if history proves it never started, dispatch once;
otherwise enter recovery-needed. A validated-but-unrecorded reply is imported without
another model call. A failed/partial turn that altered history starts a fresh segment
with the next unfinished lap and carried findings after a new fitting baseline. Preserve
every failed attempt and explain the replacement. No automatic compaction: it can remove
required source. Stop before the context threshold and prepare a complete replacement
baseline; if that cannot fit, use the existing explicit partition/owner-decision path.

## Two budgets, qualified separately

Keep each provider's existing per-packet byte/resource cap. This cap applies to the
complete LAP, aggregating all acknowledgement chunks and framing plus its transport
reserve. It is not a lifetime session-byte cap; lifetime bytes are diagnostic only.
The independent context guard accounts for all retained history. A packet may comprise several
acknowledgement chunks; its aggregate still counts. A small resumed message is not an
independent fresh context and cannot be admitted using its byte count alone.

Before each model turn, require an actual supported observation giving a conservative
upper bound on retained native context, then add the exact serialized new input's
qualified estimate plus the unchanged output/host/safety reserves. Do not use lifetime
cumulative billed input as context, omit cached tokens or double-count reasoning already
included in output. Account for repeated tool/schema/system framing through the qualified
method. Unknown, inconsistent or stale counters stop continuation. Stale means not bound to
the verified final native turn and history head, not simply old in wall-clock time.
Counter observations must also match the exact transport/model/profile binding. The prior native
input plus all outputs generated after that observation may be used only after a finite
probe establishes it as an upper bound for the exact transport/model/counter version.

Qualify initial and resumed paths, including process restart, cache reads and multiple
native requests within one turn. A changed binding invalidates the receipt. Record
message bytes, retained-context estimate, native observed context and output separately.
No fixed savings promise: native billing/account behavior is measured, not inferred from
small messages or cache hits. Usage bookkeeping becomes per-native-turn idempotent:
For the observed Claude version, `result.usage` is per invocation (including its
`iterations`, when present); accumulate it exactly once keyed by session/result ID.
`result.modelUsage` is cumulative across the session: use monotonic differences only
when qualified, or ignore it for accumulation. Deduplicate assistant streaming snapshots
by native message ID and never use intermediate `output_tokens` as final output. The
probe's 4-token snapshot versus 229-token final result illustrates this distinction.
Codex cumulative totals use monotonic deduplication. Qualify multi-iteration accounting
without adding both iteration subtotals and their containing aggregate. Failed and probe turns retain attribution.

Context loss or an unqualified continuation may fall back to a fresh complete segment
under the same provider if that fresh path remains qualified. A provider switch still
requires the existing usage-only fallback reason. Return to the preferred provider only
at a completed-lap boundary and with a full replacement baseline; do not transplant
the other provider's session or change the subject's remaining allowance.

OMITTED LINES 15-75 (4318 bytes, sha256 c7c285b191ec3f77e04e8d59cfb8b8e8953e9df77115920a84de3fa61db6a478): quoted in the other child
OMITTED LINES 190-303 (8909 bytes, sha256 ff10142aa48b995472de55f1135d0077a0fe6fbd736ae26eeb95fd408bcf6dbe): quoted in the other child
OMITTED LINES 304-330 (1981 bytes, sha256 3ac2f9767e011016dfac741f2b09450ecf662cf326f57843c805f25dafcd0e88): quoted in the other child
OMITTED LINES 331-350 (1572 bytes, sha256 5a69d5760ac587acb7c07c6712702dabb06a1f6f3b9874374ad010ffa569e647): quoted in the other child
