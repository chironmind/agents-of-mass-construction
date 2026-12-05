Applicable unchanged parent-plan context for the Astra amendment. Exact excerpts from docs/supporting/codex-usage-feedback/reviewer-continuity/plan.md at042f49e8; full source SHA256 c11274f855a0c5a11d5e09f07aff25d8f73806918596b13854685e208e114cb3. The complete current Astra candidate and all changed evidence remain supplied in full. These excerpts preserve authority, scope, start controls, budgets, ownership, review entry and required checks. Omitted sections concern unchanged native continuation/session lifecycle, previously reviewed inventory and the settled R2-I split; the Astra amendment neither changes nor relies on those omitted mechanisms. Full original source remains in the prior lap5 packet. The latest owner allowance decision supersedes historical no-reset wording for genuine new plan amendments, not session replacement or routine fixes.

SOURCE LINES 1-75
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


SOURCE LINES 130-138
If the CLI version cannot prove history, model or effort, continuation is unavailable.

Codex must start with the full production isolation controls: read-only sandbox,
network disabled, approval never, no MCP, dynamicTools=[], selectedCapabilityRoots=[],
allowProviderModelFallback=false and configured feature exclusions. Qualify supported
session/thread reads proving those controls persist through resume and process restart;
never infer persistence from the tiny probe, which omitted three start fields. Where the
resume API cannot set a field, a supported read must prove the preserved value. Otherwise
reject continuation and use a separately qualified fresh session.

SOURCE LINES 150-211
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

SOURCE LINES 275-303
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


SOURCE LINES 331-350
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
