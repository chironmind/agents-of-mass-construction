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

## Outcome and invariants

Start one fresh independent reviewer for a subject, then resume that exact reviewer
for correction laps. First review supplies the complete relevant baseline. Later turns
supply the exact changes since the last validated review, responses to open findings,
changed checks and necessary new context. The retained baseline remains part of the
evidence; incremental delivery does not reduce the required review scope. Independence
means never authoring, checking or orchestrating that subject, with verified native
isolation and no inherited author conversation. Reviewers do not repair code themselves.

Stop at ready with no unresolved/unaccepted findings or follow-up due, or at the existing
lap/context/usage boundary. Do not repeatedly prompt for ready, switch vendors because
of a negative verdict, or keep reviewing merely to use remaining capacity. Each lap
keeps its own actual reply, verdict, findings and native turn identity. Failed attempts
never consume a completed lap. Existing subject/partition/owner-decision semantics remain.

Freshness applies to the start of a subject's reviewer session. A split child starts its
own session and receives its owned findings; siblings never share reviewer state. A
provider change, lost/unverifiable history, changed model/effort or incompatible runtime
binding starts a new session segment for the SAME subject and next lap, with a complete
scoped baseline. No budget reset or silent transfer of native history between vendors.

## Evidence sent versus evidence retained

Keep the full audit archive in committed supporting records and private native streams.
Do not recursively attach every earlier plan amendment, measurement, packet, driver,
qualification receipt and resolved review exchange to each later review.

Every initial or replacement baseline includes:

- The actual current owner authority, applicable plan/contract requirements and glossary
  terms. Supply the relevant text, not a pointer to something the tool-free reviewer
  cannot open. Attribute exact excerpts by source revision and range.
- Complete changed file bodies and the complete change diff, plus full interface bodies
  or attributed unchanged boundary context necessary to judge the subject.
- All open findings with stable IDs, original wording and owners; current dependency-gate
  dispositions and the exact evidence needed to establish those gates. Historical resolved
  exchanges remain archived unless a current claim actually depends on their contents.
- Current check results, actual provider/qualification facts and limits. Native raw logs
  stay archived; concise mechanically verified receipts expose relevant identity, controls,
  counters and hashes. A hash authenticates available evidence; it does not substitute for
  source or decision text the reviewer needs to judge.

An incremental lap includes a deterministic manifest of baseline head, previous reviewed
head, new head, file before/after hashes, added/deleted/renamed paths and any changed
requirements. Include the full commit-to-commit diff for the reviewed subject, every
open finding/response, new check results and new supporting context. The builder cannot
choose only favorable hunks. The evidence manifest covers EVERY previously delivered file
or attributed excerpt, including unchanged interfaces, contracts and supporting context
outside the implementation inventory. Record delivered revision/range/hash and current
revision/range/hash; rehash against the new candidate. Resend a complete body or complete
diff for every changed item, including boundary changes caused by another branch. Deleted
or renamed context must be explicit. A missing before-image or inability to rehash stops
continuation. Scope paths alone cannot prove that the retained evidence remains current. Unchanged source stays in the verified session history.
Changed requirements or scope must have their existing owner authority; a delta cannot
smuggle scope expansion into a correction lap. Missing necessary context stops review.

The first two laps still review the complete subject, using the verified baseline plus
all intervening deltas. From lap 3, RULE-12's findings/fix-only scope still applies. The
protocol changes delivery, not that scope. Keep an explicit reviewer-facing scope field.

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

## Work order and ownership

RC0 — Design and capability evidence (this work record only). Run finite tiny synthetic
resume probes through existing authenticated CLIs, preserve failures and counters, and
review this complete plan with the current qualified fresh-session route. These probes
are observations, not implementation review or production qualification. No session
continuation is used for formal reviews until its policy and adapter are approved and
qualified. Maintainer approval covers exact proposed common/Codex protected wording;
Claude-owned wording/adapter is handed to Claude, never edited by Codex.

P2 prerequisite — The maintainer may approve the exact I inventory map and amendment by
digest as a separate recorded decision, independently of RC-plan readiness or adoption of
reviewer continuity. No continuation feature or new lap is implied by that approval.
Once that inventory amendment is approved, finish existing R2-I using the CURRENT qualified fresh-session route
and its original two remaining laps. Measure the complete next packet before any I fix.
No RC product implementation precedes P2 settlement; no RC runtime bytes enter the I
candidate. If continuity is adopted, the serial order is P2 settlement, RC1–RC3 settlement,
then P3–P7: P3 starts only after both its original aggregate gate and RC settlement.
P3 pins the settled RC source as its baseline. Its later subjects review all new bytes,
rebased bytes and interactions with RC under their original scopes; earlier RC verdicts
never certify later P3–P7 changes. No parallel or interleaved implementation lineage is
allowed. `review-schedule.diff` is the exact proposed schedule change; approval of RC
adoption binds its digest and applies it to `review-subjects.md`, so fresh contexts enforce
the same RC-before-P3 gate. An inventory-only approval does not activate that patch.
The existing I work driver's schedule check must preserve the original bound schedule
and verify the exact approved patch result plus actual RC adoption decision; it must not
simply disable its checksum check. This audit-only authority adaptation stays in the
retained I work driver and is supplied in full to I lap 2 under the unchanged allowance.
If continuity is deferred, only the independent inventory amendment may proceed;
P3–P7 then follow the original gates. Restarting RC after that deferral requires an
updated reviewed plan explicitly ordering it after the settled intervening work. If focused evidence cannot fit,
save work and request one concrete revised proposal; do not start RC1 to evade this gate.

RC1 — Shared contract and Codex edition, after P2 is settled, reviewed-plan approval and
required maintainer rule adoption. Pin the settled P2 source as RC1's baseline and review
all RC changes as RC-code; earlier A/B/I verdicts never cover new RC bytes. Add `codex/scripts/amc_review_session.py` for deterministic
session state/chain and context admission. Adapt both native transports and recording,
preflight/recovery/status, usage accounting, host procedure and review templates. Common
validation recognizes the new metadata chain but preserves old standalone records.
New native-turn/chain requirements apply to continued laps only. Existing fresh Claude
host records remain compliant while RC2 is pending; common adoption does not retroactively
require identity fields the current host cannot emit. Continuation is disabled per host
until its adapter qualifies. No new user setting: reuse is the default only for a matching
qualified safe session; otherwise retain current qualified fresh-review behavior. Existing
defaults/settings schema stay unchanged.
Missing host support must diagnose unavailable continuation and retain safe fresh-review
behavior, not declare a legacy record verified. Run all three suites separately.

RC2 — Claude-owned adoption. Supply an exact common API/metadata/transport handoff.
Claude plans its adapter, obtains independent plan review and maintainer approval, then
implements and independently reviews its changes. Preserve existing Claude offerings
and host permission semantics. No common landing before both editions adapt and pass.

RC3 — Cross-host qualification and current-work adoption. Exercise both transports and
both host validation paths, replacement segments, provider switches, collisions and
recovery. Test built Codex package without source checkout. Current work does not need a continuation bridge to finish P2. Any subsequent work-record
continuation driver and ledger helper is itself part of RC-code and must be independently
ready before formal use. Until then use the existing qualified fresh route; unavailable
continuation must not block otherwise qualified fresh reviews or consume a completed lap.

## Bounded implementation inventory

Codex/shared RC1: new `codex/scripts/amc_review_session.py` and
`codex/tests/test_review_sessions.py`; existing `codex/scripts/amc_review.py`,
`amc_review_codex.py`, `amc_review_budget.py`, `amc_preflight.py`, `amc_usage.py`,
`amc_state.py`, `amc_package.py`, `amc_host.py`, `amc_rpc.py`; `codex/reference/host-codex.md`, `codex/README.md`,
`codex/tests/test_review_budget.py`, `test_evidence.py`, `test_review_policy.py`,
`test_iteration.py`, `test_shared_runtime.py`, `test_host_layer.py`; `common/scripts/amc_check.py`,
`common/reference/stage-common.md`, `common/templates/review-document.md`,
`review-change.md`, `review-briefs.md`, `common/GLOSSARY.md`, and
`common/tests/test_amc_check.py`, `test_common_layer.py`. Shared reply JSON schema stays
unchanged; native/session lineage belongs to metadata, not model-supplied verdicts.
Changes outside this inventory require a reviewed plan correction before implementation.

Protected wording only after exact maintainer authority: `common/CHARTER.md` RULE-3/12
and `codex/CHARTER.md` RULE-3/12. Proposed Claude-owned handoff inventory:
`claude/CHARTER.md`, `claude/reference/host-claude.md`, `claude/scripts/amc_host.py`,
`claude/tests/test_host_layer.py`, `test_usage.py`; Claude may propose its own transport
module in its separately reviewed adapter plan. This is not permission for Codex edits.
This work's records and drivers live under `reviewer-continuity/`; private probes under
the existing ignored dump/fixture. No product import of work-record helpers. If used, the new work-only
`reviewer-continuity/continuing_review.py` and `continuing_ledger.py` are explicitly in
RC-code, including distinct (session, native turn) keys, restart and failed-attempt tests.
They must not rewrite legacy ledger entries or reset any original subject allowance.

## Review subjects and entry gates

RC-plan: new requested feature's plan, five default completed laps, reviewed by RULE-3.
This is not a fresh allocation for R0 or R2. RC-code: scoped RC1 implementation, five
completed laps. RC-integration: RC2/RC3 shared boundary and integration changes with separate author-vendor
verdicts: `RC-integration/codex` reviews Codex-authored bytes, preferred reviewer Claude,
five completed laps; `RC-integration/claude` reviews Claude-authored bytes, preferred
reviewer Codex, five completed laps. These canonical subjects and their ledgers are
unrelated to the original P3–P5 RI subject or its provider budgets. Each route may use only RULE-3's existing usage fallback and independent reviewer;
counts remain separate and both required verdicts must pass. These are predeclared subject
budgets, not additional RC-code laps or a reset of exhausted findings. Each packet contains
the complete relevant shared interfaces and the other side's evidence needed for its verdict; Claude's adapter plan/code have their own predeclared subjects in its
approved plan, never reset by splitting. All scopes include necessary full interfaces,
tests and actual qualification. All three suites pass before implementation review.

Before coding any subject, produce its complete first-review estimate and a full-cycle
risk forecast. The entry gate is the next complete required packet: before each repair,
remeasure with all current required findings and planned growth; before dispatch, measure
the exact complete serialization. Existing 600,000-byte work ceiling including 12,000
transport reserve applies. Later growth is an explicit risk, not authorization to enlarge
a cap, discard required context, add laps or silently partition. If it does not fit,
prepare a concrete approved split or stop. RC-code and RC-integration are not assumed
to fit merely because named here. No full-cycle guarantee is claimed.

The current plan review uses a focused packet: this plan/authority/proposed wording,
actual capability observations, relevant current implementation interfaces, rules and
existing review scope. Archive historical R0/amendment exchanges; they are not requirements
of this new feature. Native identity/controls and prior RC-plan findings remain required.

## Explicit amendment for the unfinished R2-I review

The concrete `r2-i-focused-inventory.json` accounts for every original entry input and
adds the records needed for the six current findings. A recorded maintainer decision must explicitly
approve that exact inventory map and amendment by digest, either alongside this plan or
as a separate decision independent of RC-plan readiness and feature adoption. It changes evidence selection, not I's
behavioral scope, owned findings, lap allowance or entry/dispatch gates. Include the map,
actual approval record and required current evidence in I lap 2. No I repair or dispatch
occurs before this approval and a fitting complete pre-repair estimate.

Retain every original product/interface source body, complete imported fixture helper,
all six I findings verbatim, current C3/partition/owner authority, A/B gate evidence and
B's checked-only minor-fix disclosure, current checks/native qualification and complete I
diff. Retain the work driver `p2/review_r2_i_claude.py` and its
`p2/r2-i-native-qualification.json` proof because finding 6 owns their correction. The
historically inaccurate proof remains visibly uncorrected until that I repair; do not use
it as current route-qualification evidence. Use the actual B post-cap qualification for
that purpose, refreshed against the exact current package binding before dispatch.

I laps 2 and 3 use fresh qualified sessions; no retained-reviewer capability is assumed.
Lap 2 reviews the complete I subject; lap 3 follows the existing findings/fix-only rule.
R2-I remains 1/3 beforehand, parent 7/9. All six findings remain I-owned, A/B verdicts
and R0 11/11 unchanged. RC-plan review judges this inventory/delivery amendment only; it
cannot resolve I findings or grant another R0/R2 lap. RC-code starts on settled P2 source
afterwards, and its complete diff includes every resulting RC change to earlier reviewed
A/B/I files. No separate branch or premature local bridge is needed.

## Required checks and delivery limits

Tests must cover: same-session distinct native turns; wrong subject/provider/root/head;
author contamination; unknown native history and unexpected tools; stale package/model;
complete delta coverage including rename/delete and changes to previously delivered external interfaces; missing requirements; duplicate/late
results; interruption before send, after provider completion and before canonical record;
resume after process restart; failed-turn replacement; missing archive; compaction and
context exhaustion with a tiny new message; cached/uncached input counters; no duplicate
usage charge; provider switch without new laps; split ownership/shared quotas; and old
metadata unchanged. Native finite probes must verify the actual controls/counters rather
than rely on mocks. At least one staged baseline followed by a fix must be measured
through each production continuation adapter before claiming that route qualified.

Engineering checks, independent review, shared landing and owner acceptance remain
separate. No installation, publication, push, merge, live-project migration, API-key
fallback or account reset is included. The November 13 run-scoped 100% quota allowance
expired at 2026-11-14T00:00:00Z and is historical only. `resume-2026-11-14.json` records
resumption after account reset under NORMAL measured provider policy, with no scoped
override. This applies to I lap-2 admission/routing and all current RC work. Actual
exhaustion selects an independently qualified permitted fallback or saves unfinished work.
