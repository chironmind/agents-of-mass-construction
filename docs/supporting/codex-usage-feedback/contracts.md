---
type: supporting
summary: Concrete compatibility, lifecycle, question, review-budget and Sites contracts for the reviewed implementation plan.
---

# Implementation contracts

## C1 — Deliverable identity and paths

Project-wide: `amc.json`, host sidecars, `AGENTS.md`, `docs/GLOSSARY.md`,
`docs/PROPOSALS.md`, `docs/KNOWN-ISSUES.md`, `docs/supporting/amc-notes.md`, the
project lock, usage ledger and `docs/supporting/temp/` private evidence root.
`docs/supporting/executions/` stays a project-wide attempt index; new entries include
deliverable identity. Each deliverable owns its intake, spec, risk/design records,
plans/briefs/closeouts, decisions, gates, review subjects, issue candidates and handoff.
Keep `docs/supporting/handoff.md` as the project entry pointer for indexed projects;
it names the active ID and links its scoped handoff. Before replacing a legacy handoff,
copy its exact bytes to `docs/supporting/legacy-d0001-handoff.md` and link that snapshot.
Start may rewrite only the index, this project pointer and the marked AMC section of
`AGENTS.md`; every other pre-existing tracked byte remains unchanged. Record these
explicit pointer exceptions in the compatibility proof; preserve all owner text.
Project-level decisions (settings, setup, takeover, lock/recovery and starting a new
deliverable) go to `docs/supporting/project-decisions/`, distinct from legacy d0001's
`docs/supporting/decisions/`. `issues` accepts committed unchanged decisions only from
these two roots or an indexed deliverable's resolved decisions root, with existing
path/consent checks. A project issue links the actual scoped source, not a copied answer.

The committed `docs/deliverables.md` contains frontmatter `type: deliverables`, a
summary, and exactly one `amc-deliverables` JSON fence. Example:

```json
{"version":1,"active":"d0002","entries":[
  {"id":"d0001","title":"Initial delivery","layout":"legacy"},
  {"id":"d0002","title":"Next feature","layout":"nested","slug":"next-feature"}
]}
```

IDs are strictly ascending `d` plus at least four decimal digits, never reused;
Allocation uses the largest numeric ID in the committed index, any open/closed start
journal or committed start-resolution decision, plus one; abandoned IDs stay reserved.
Reject duplicate numeric IDs (including alternate zero padding), unknown versions/keys,
duplicate or missing active entries and more than one legacy entry. Legacy is first
and `d0001`. Slugs match `[a-z0-9]+(?:-[a-z0-9]+)*`, at most 64 characters, immutable.
Active is the final entry. Prior entries must be complete on main. Do not store a
mutable completion flag: a nonempty approved spec on main plus all its named phase
closeouts on main determines completion under the existing phase rule. Missing/draft
spec is not done.

No index: resolve existing records under `docs/` as implicit `d0001`, layout legacy;
read/status/resume create nothing. If no prior intake/spec exists, explicit first intake
creates nested `d0001`. If old records exist, keep that legacy context for its whole
deliverable, including its revisions; its explicit next intake registers legacy `d0001`
and creates nested `d0002` together. Corrupt/partial legacy state cannot be treated as
an empty project. Unsupported schema or missing indexed files is an error, never reset.

Nested base: `docs/deliverables/<id>-<slug>/`; fixed paths below it are `spec.md`,
`risks.md`, `design/`, `supporting/intake.md`, `supporting/decisions/`, `supporting/gates/`,
`supporting/reviews/`, `supporting/issue-candidates.md`, `supporting/handoff.md`,
`phase-<N>/plan.md`, `phase-<N>/risks.md`, `phase-<N>/closeout.md`, and wave briefs.
Do not accept arbitrary root paths in the index. Resolve within the repository and
reject symlink escape, absolute paths or traversal before reads/writes.

The context module parses supplied source readers and derives paths; it does not import
host settings, ledgers or the common checker. The caller supplies Git/working-tree reads
through its existing host hooks, preserving archive protection and avoiding import or
effective-settings recursion. CLI and imported callers use the same module instance.
Resolver output includes `id`, `layout`, `base`, `index_hash`, all fixed scope paths,
and naming functions. Nested branches: `amc/<id>/phase-<N>` and
`amc/<id>/brief/phase-<N>/<slug>`; worktrees/run markers get the same ID component.
Legacy branches/markers retain current names. The project lock remains global and
stores the pinned deliverable; adding an ID must not allow simultaneous project runs.
New indexed transcript marker: `stage <stage> deliverable <id> [phase <N>]`; intake/spec
omit phase. The common `stage` command and both usage readers use this format. No-index
work keeps the existing marker; readers accept both and retain unknown historical
attribution where no recorded identity exists. Never infer it from a repeated phase name.

Resolve from the invocation's recorded source (working tree for inspection, committed
HEAD/main for authorization). Pin ID/index hash at start. Before writes, compare active
ID/layout with committed main and stored controller context. Old branches/worktrees
cannot read a new root and continue old work. Refuse disagreement without discarding work.
New grants bind ID + spec hash + host + phases + decision receipt. Old unscoped grants
remain readable only in no-index legacy context; creating an index revokes them.

`context --root R [--deliverable ID]` returns resolved JSON; explicit historical selection
is read-only. `deliverables --root R` lists derived states. `deliverable-start --root R
--title T --slug S --idea-file F` is the only index mutation, called by intake after
setup/preflight and acquiring the project lock. Require clean main and no other live
controller, transition or worker; verify ownership when called by an intake controller.
Current deliverable must be complete unless this is first setup.

Both hosts implement `deliverable_boundary(root, context)`, a read-only common hook
returning `{pending:[{id,kind,record,resume}],host}`. Inspect saved as well as live state:
unanswered questions, unfinished spec revisions, wave gates, active one-shot chains,
incomplete transitions and controller receipts. A completed/settled chain is not pending;
an expired setting alone grants no authority. Unknown/corrupt state or a missing hook
blocks start with an actionable diagnostic. Common-only fixtures supply an explicit stub.
Start refuses while any prior-deliverable item is unresolved. Resume its named flow and
answer, or explicitly withdraw the pending intent through a committed project decision.
The corresponding `resolve_deliverable_boundary(root, context, decision)` hook validates
the recorded withdrawal against exact pending IDs/scope, preserves original records,
marks only those items resolved and revokes associated receipts. Common exposes it as
`deliverable-resolve --root PROJECT --decision PATH`; this command never creates an
answer. It permits scoped withdrawal even when the selected host is inactive, under the
same project lock, committed-decision and exact pending-ID/scope checks. It cannot run a
stage, activate a host or grant authority. The diagnostic supplies the concrete command:
`python3 <common-root>/scripts/amc_check.py --host <pending-host-plugin-root>
deliverable-resolve --root PROJECT --decision PATH` (`--host` precedes the command and
names a plugin root). Re-run the read hook before start. No stale revision or one-shot
mode is carried into the new scope.
Host transition inspects both source and target boundary hooks before changing
active_host or any binding. Refuse pending items on either host, preserving state and
naming each item's exact settlement command: its normal answer/resume flow if active,
or the scoped withdrawal command above for either host, including an inactive target.
Use the existing `transition TARGET --source-root SOURCE --target-root TARGET_ROOT`
options to resolve both adapters; accept explicit source roots in either direction.
Validate the source manifest/host identity against recorded active_host and require its
boundary hooks. Missing/wrong adapters or unknown state refuse with the expected host,
failing root, exact corrected-root retry command and applicable saved-state recovery
route; never infer clear state from absence. After settlement both hooks must report
clear before transfer. No implicit handover of pending intent occurs. P5/A11 test both
directions with source pending, inactive-target pending and missing-source-adapter
cases: exact state retention, inactive withdrawal, explicit-root recovery and successful
takeover only after both sides are clear.

Routing applies equally to both skill entry points and the terminal controller:

| State | Intake / terminal rough-idea argument | Spec request / PBBM `--revision` |
|---|---|---|
| No prior records | Explicit idea starts nested d0001; without one ask | Preserve supplied request; direct to first intake without drafting a spec |
| Open intake | Resume when no new idea; differing supplied idea uses the decision below | Preserve request as an intake change; finish intake before spec |
| Intake done, deliverable unfinished | No idea resumes the recorded next stage; differing idea uses the decision below | Draft changes follow spec normally; approved spec changes use RULE-16 |
| Deliverable complete | Explicit invocation asks for an idea if absent, then starts next deliverable after boundary checks | Refuse reopening; preserve request and point to next-deliverable intake, without reinterpreting it automatically |

A differing idea while work is unfinished produces one recorded Resume / Revise current
scope / Stop question carrying the exact new text. Resume retains it as unapplied input;
Revise appends an intake change or invokes RULE-16 for the active approved spec; Stop
preserves it and checkpoints. Never overwrite the original rough idea or discard text.
Preserved refused-revision text and unapplied ideas are committed project-level
`unapplied-input` records with `state: recorded`, not pending controller revisions or
questions. Boundary hooks exclude them; the next intake may cite the record. They do
not authorize work and cannot block the next start the routing table directs the user to.
`amc_run.py --argument` follows this routing before its done return. PBBM without a
revision still ends at done. Complete-deliverable specs cannot gain/reorder phases by
revision and accidentally inherit old phase-N closeouts. These routes require tests.

Start writes a journal in Git's common directory containing expected HEAD, allocated ID,
explicit intended paths/hashes and transaction ID. Write index and initial open intake
with verbatim rough idea; commit them together with that transaction ID. On restart,
an exact committed transaction finishes bookkeeping; matching partial work resumes;
unexpected HEAD/files stop for a decision. Never overwrite dirty records, allocate a
second ID for the same transaction or reset history. Keep journal on failure.
Project pointer updates belong in that transaction. A full phase retains existing
closeout/merge semantics; no extra deliverable closeout or new owner acceptance is inferred.
Status surfaces an open journal as a start blocker with
`deliverable-recover --transaction ID`. Recovery offers Resume as journaled / Abandon
uncommitted start / Stop and preserves the actual answer in a project decision. Resume
requires expected HEAD and file hashes, or a separately inspected reconciliation.
Abandon first copies journal-owned files and before-images unchanged into a committed
`docs/supporting/start-recovery/<transaction>/` record, then restores only proven
journal-owned pointer edits and clears only exact new files whose bytes were preserved.
Unexpected/user-modified files are left in place and must be reconciled before closing
the journal. Record the reserved ID in the committed decision; retain the closed journal.
A matching start commit already on main is completed bookkeeping, not an abandonable
transaction; never roll it back. Until recovery reaches a clean saved boundary, no new
start runs. Tests inject faults around writes, commit and journal closing.

Status keeps existing stage values; adds `deliverable` and `deliverables`. On completion
`stage: done`, `next: null` still ends the current controller invocation, while a separate
`next_deliverable: <host-prefix>intake` offers future work. The intake skill explicitly
bypasses the ordinary done-stage guard only for the user's next-deliverable invocation.
No idea supplied: ask for it; do not copy the last rough idea or automatically start work.

## C2 — Decisions and transport

New pending question: `{version:2,id,kind,question,choices,scope}`; each choice is
`{id,label,description,aliases}` with unique IDs/labels/normalized aliases. Scope binds
deliverable, spec hash when applicable, document content hashes and requested action;
unrelated record-only commits do not change that document scope. Invalid
or duplicate mappings are rejected before asking. Preserve existing permission context.

New answer: `{version:2,id,answer,selected_option_id,selection_source}`; answer is the
exact user response and selected ID is nullable. Sources are `native-id`, `label-match`,
`number-match`, `alias-match` or `free-text`. The relay asserts this provenance; it is
not host authentication. Validate pending ID and scope, then consume once. Number
mapping is permitted only when that exact numbered menu was shown.

Normalize Unicode whitespace, case and only declared aliases. Never strip arbitrary
punctuation, match substrings, infer "yes" across unrelated choices, or ignore conditions.
For every authorizing kind, an ID is accepted only when the raw answer normalizes
exactly to that choice's ID, displayed label/number or declared alias. Any other text,
including `after changing X`, is deterministically a change request with no authorizing
selection, even if an ID accompanies it. Do not run a semantic-consent classifier.
Display labels are
short (e.g. "Keep guided"); descriptions explain scope. Keep all option descriptions in
the record even when the native tool has a compact layout. No default submission.

`amc_ask_user` accepts structured choices for new callers; legacy string arrays convert
to per-question IDs and exact label mappings. The relay uses selectable `options` when
available, and falls back to numbered text only when no usable choice tool exists.
Option limits never silently drop a choice; use a supported alternate presentation.
Legacy `{id,answer}` and pending records stay readable through exact stored mappings.
Never upgrade an ambiguous old answer into an approval or reuse another question's ID.
Before P3 exists, P1 records implicit legacy `d0001` and `index_hash: null` (or null
deliverable before initial setup); P4 adopts the shared resolver. Creating an index
invalidates all earlier pending scopes, v1 and v2 alike, without rewriting their answers.

Persist the raw answer and selected meaning before actions; replay returns the stored
receipt rather than running the action again. Scope changed while waiting means no action,
retain the answer, and ask against the new scope. Host permissions retain their separate
host adapter and exact requested permissions, not generic execution-mode authorization.

## C3 — Review admission

New host setting `review_budget` is a closed object: profile version, reviewer model,
context window, visible-input budget, output reserve, host reserve, safety margin and
count mode. Validate positive integers and total <= context window. Shipped defaults
contain candidate profile parameters, not a claim that a CLI version is qualified.
Qualification receipts bind actual CLI version, model, profile hash, package identity,
counter method and execution evidence. Changing any binding requires requalification.
Counts never alter review subject, provider, required evidence or review-lap accounting.

Prefer a supported exact counter from the already-authorized CLI route if P0 establishes
one. Treat API-only token counting as unavailable without separate authorization. Count
the serialized visible prompt and schema, reserve hidden host/tool context and output,
and retain method/version/input digest in the attempt. Provider counts remain authoritative.

Fallback profile for P0 qualification: estimate one token per UTF-8 byte for the full
visible prompt plus schema; reserve 128,000 output tokens, 100,000 host tokens and
100,000 safety tokens. Candidate visible budget is window minus those reserves: 672,000
estimated tokens/bytes for the recorded 1,000,000-token window. This admits the successful
361,671-byte planning packet while rejecting the original 2,329,382-byte overflow packet.
Use this candidate only with a verified context window >= 1,000,000 tokens.
These are deliberately conservative estimates, not a tokenizer theorem or guaranteed fit.
The effective visible budget is window-output-host-safety; there is no extra 200,000 cap.
P0 records successful-packet sizes alongside that arithmetic. Smaller/unknown
windows need a reviewed qualified profile; do not assume all Claude models have 1M context.
P0 compares estimates with actual synthetic request usage, including high-entropy text,
and records the qualified version. A measured underestimate blocks this fallback.

Runtime requalification is part of `amc_preflight.py --review-budget --root PROJECT`.
When a binding changes, preflight runs the same finite synthetic qualification set via
the already-authorized CLI route, subject to the usage gate. This bootstrap uses fixed
tiny inputs (each <=8 KiB), no project data and no normal review admission recursion.
It measures native input usage including cache counters without double-counting, retains
the baseline host/schema overhead and verifies the configured reserves and model window.
Actual window evidence must be present; an unknown window does not pass. Commit a safe
execution record and receipt referencing the private probe streams; success resumes the
original unfinished lap with its subject/findings/budget unchanged. Failure checkpoints
with `Review profile unqualified` and that exact preflight resume command. A normal CLI
upgrade therefore needs a new receipt, not a new AMC release. Do not retry indefinitely.

Before P2 lands, admission must pass representative baseline spec, plan,
brief-set and code packets built from synthetic fixtures using the old assembler.
Compare recorded real packet sizes/shapes locally; do not upload live-project
contents for this test. Prove safe admission of routine previously successful
packets under a qualified route, including an in-flight subject. Historical
success does not override verified context limits or configured reserves. Classify
the recorded near-window project-p retries and original overflow as unsafe for
unsplit dispatch under the retained reserves, and demonstrate their preserved
in-flight partition path using synthetic evidence. Such a refusal must retain the
original subject, completed laps, findings and exact resume information. It consumes
no completed lap. Before dispatching a split, require the existing explicit parent,
child, cross-part and finding-ownership declaration and its owner approval; total
allocations cannot exceed the parent's remaining budget without explicit added-lap
authority. The compatibility gate fails if routine safe packets regress, required
unique evidence is lost, a subject silently restarts, or the preserved partition
path cannot be demonstrated. Provider-specific qualification remains mandatory;
there is no automatic cap increase or reserve reduction.

If neither counter nor fallback is qualified, stop before review with a specific
unsupported-profile diagnostic. Do not weaken the profile automatically. Even admitted
requests can hit provider limits; retain the exact failure and require new preparation
before retry. Feedback from real usage may motivate a reviewed profile change.

All resource guards still apply. Admission includes instructions/schema/line numbers,
not only evidence files. Refusal reports method, totals, budget, largest contributors,
and required reduction. No completed lap/false reviewer verdict is recorded. Deduplication
stores one full canonical text plus aliases; omitted unique evidence cannot be replaced
by a hash or reference that the tool-free reviewer cannot open. The preplanned subjects
and their timing/budgets are in `review-subjects.md`. A later split requires a recorded
user decision naming parent, children, each starting lap, allocated remaining quota and
every carried finding ID's single owning child. Resolved/accepted history is preserved.
Children plus their cross-part subject share the parent's remaining completed-lap budget;
their allocations cannot sum above it without explicit additional-lap authorization.
Cross-part review is a RULE-12 `change` for code, `document` for document splits and
`brief set` for brief-set splits, with its allocation recorded before dispatch. It checks integration
of the parts and cannot erase another child's open finding. Invalid or exhausted
allocations block dispatch; regression tests cover split after lap 2 and no orphaned IDs.
P2 adds a shared committed split declaration linked to the user decision: parent subject,
completed parent laps, each child/cross-part subject type, starting lap, allocated quota
and owned finding IDs. Common admission and `cmd_review` validate it before dispatch or
recording; the Codex wrapper still calls the common command. Both editions use that check.
`_reviews` reports last effective lap = starting_lap + completed_child_laps - 1, alongside
completed_child_laps, allocation, child_remaining and shared_parent_remaining; an unstarted
child has no last lap. Unsplit legacy subjects keep their existing output. Counting
completed siblings consumes the shared parent budget even if a local filename starts at
lap 3. The shared stage procedure uses these budget fields, never directory length alone.
A declared parent reports `status: split`, shared_parent_remaining, all child/cross-part
statuses and a derived aggregate_verdict plus gate_complete. Preserve its historical
laps/verdict unchanged as history, not as the current stage gate. Required child and
cross-part reviews must each finish under RULE-12: every finding settled and no follow-up
due. Settled means reviewer-resolved, explicitly accepted, or fixed with passing required
checks after the child's quota or shared remainder is exhausted. A blocking finding uses
that last path only after the user's recorded apply-fix choice. A checked fix while both
budgets permit another lap still requires that lap; checker success cannot replace it.
For each exhausted-budget fix, child and parent status report its ID, fix commit, check
evidence and `not re-reviewed: lap limit reached`; retain that disclosure in the outcome
and any approval question. Do not label such a fix reviewer-resolved or accepted, alter
the reviewer's verdict, or waive any still-required child/cross-part review. An explicitly
authorized extra lap makes its follow-up due again until completed. Only when every
required review has finished is gate_complete true and aggregate_verdict ready; accepted
findings retain their decisions and original reviewer verdicts. Missing,
unstarted, blocked or follow-up-due reviews keep gate_complete false and aggregate_verdict
not ready; otherwise unaccepted minor findings yield ready with edits and a false gate.
The stage gate consumes this aggregate, including cross-part completion; it cannot pass
on one ready child or remain blocked solely by the parent's pre-split verdict. Once a
split is declared, common admission and `cmd_review` refuse any new parent lap at both
dispatch and recording, so only declared allocations consume the shared remainder.
Common tests cover brief-set splitting after lap 2, correct child/parent status, an
unstarted cross-part review, aggregate completion after all required reviews settle,
accepted findings/follow-up rules, direct-parent dispatch/record refusal and refusal
beyond either the child quota or shared remainder. Exhausted-quota/shared-remainder cases
complete after checked minor fixes (or blocking fixes with the recorded apply-fix choice),
report not-re-reviewed coverage and preserve verdicts; missing checks/decisions or required
cross-part reviews still block, and a newly authorized follow-up must complete.

## C4 — Sites ownership and data

Host sidecar adds closed `presentation` settings: progress `native|sites` (default native)
and design `local|sites` (default local); the existing design `off|ask` setting still gates
design. Store Site bindings/provenance in a dedicated closed `site_bindings` sidecar
key, separate from transition role/brief `bindings`: project progress ID and deliverable
design IDs, version, URL, source hash/revision and update time, without credentials.
Host transition preserves `site_bindings` unchanged and never treats it as role settings.
The project records the user opt-in and exact presentation scope before any hosted write.

Hosted publication is release-gated by a recorded, separately owner-authorized synthetic
private-Site trial that verifies actual access, source export, version/update and resume
behavior. Until it passes, settings validation rejects `sites` for either presentation
setting; release behavior is native progress, local design and portable export only.
An absent, unauthorized or failed trial removes hosted publication from this release,
with that qualification gap disclosed for maintainer release/acceptance decisions.
The isolated trial calls native tools directly with synthetic content; it does not need
to enable a live project's `sites` setting. Its receipt binds tested tool/skill versions;
a changed unqualified surface falls back until qualified again. Tool presence is not proof.

Owning relay detects available native tools and follows the installed Sites skill.
No tool names hard-coded into a Python network client. If missing, use native progress
and local design and record the limitation once. An already-bound Site preserves its
audience; only explicit user direction changes access. New Sites start owner-private.

Progress payload is an allowlisted projection of committed status and summaries under
the project's recorded presentation opt-in. Only validated `stage`, `approval` and `wave`
questions, their displayed options and approval briefs may appear after RULE-17 redaction.
Permission, recovery and unknown kinds render only `host decision pending`; never include
their commands, request JSON, paths or options. Host adapters classify these kinds before
projection; model-supplied labels cannot downgrade a host permission/recovery question.
Never upload raw transcripts, review bundles,
credentials, arbitrary repository files or private temp paths. One updater processes
the latest source revision in order; stale updates cannot replace a newer projection.
Keep Site source in a separate ignored checkout; it must not push the product repository.
Native returned IDs/versions and uncertain creation/deployment receipts are retained for
resume. No automatic duplicate creation, access change or schedule.

PBBM's relay receives a versioned presentation event containing a source revision and
bounded projection; it returns a non-authoritative presentation result. Questions and
their answers retain C2 correlation. Unavailable/failed presentation never supplies an
answer or changes controller completion. Update only at committed stage/wave boundaries
or a committed pending question, not each command/token. The page labels its snapshot.

Design may use a separate Site per deliverable, reusing its binding across iterations.
Save the accepted source/assets locally with content hashes, Site/version, user decision
and inspection record under scoped `design/`. A hosted version must have an exportable
source snapshot; inability to retrieve it blocks selection/save, not the option to skip.
Supply bounded textual choices to the external reviewer and identify binary inspection
limits. Actual hosting and visual owner acceptance are separate qualification outcomes.
