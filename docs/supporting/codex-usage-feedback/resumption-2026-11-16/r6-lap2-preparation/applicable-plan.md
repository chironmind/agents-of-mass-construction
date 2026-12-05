SOURCE: docs/supporting/codex-usage-feedback/plan.md @ 9ff7fe2a50043d8be078f63ab3652463de98768c; sha256: b0fc63da0404c6663f82ea9175758250af10875af31b1b11767576bc70dac486
LINES 1-54
---
type: plan
summary: Deliverable-scoped AMC cycles, usable Codex decisions, bounded Claude reviews and optional Sites; RULE-25 implementation plan with review outcomes recorded separately, approved by the maintainer; execution gates remain.
status: approved
---

# Deliverable cycles and Codex interaction reliability

## Authority and outcome

Source: [interview](interview.md) I1/I2 and [verified feedback](proposal.md).
Baseline: `f035770d` on `main`; Claude Code observed `2.1.322` on 2026-11-12.
Use RULE-25 plugin development, not AMC's product-stage controller on this repository.
The maintainer approves this plan after Claude Opus 5.5 / xhigh review under RULE-12.
Each implementation step names this path and its step ID in signed commits.

Deliver four outcomes:
1. Select readable answers without memorizing strings (RULE-1, RULE-5, RULE-13, RULE-18).
2. Reject oversized review requests before dispatch, with complete bounded evidence and
   explicit counting limitations (RULE-3, RULE-12, RULE-19, RULE-21, RULE-32).
3. Repeated intake/spec/delivery cycles with independent approvals and preserved project
   history (RULE-5, RULE-6, RULE-10, RULE-16, RULE-18, RULE-22, RULE-33).
4. Optional Sites progress and design in the Codex edition (RULE-28, RULE-34, RULE-37).

No product changes in project-p/project-t, automatic live-project migration, global
settings/auth changes, API-key fallback, publication, install, push or merge are included
in this planning authorization. Implementation approval will cover the steps below;
release version, installation, live owner trials and publication remain separate decisions.
Runtime Python stays stdlib-only. Claude retains its own artifacts and edition ownership.

## Decisions proposed for approval

- D1: hierarchy is project → deliverable → phase → wave → brief. One deliverable is
  active at a time; an unfinished one resumes or receives a RULE-16 revision. Parallel
  deliverables, abandonment and reopening a completed deliverable are outside this change.
- D2: new deliverables have stable IDs and nested records. Existing projects keep their
  current paths as legacy deliverable `d0001`. No history rewrite, symlink or moving files.
- D3: shared project context persists; a new deliverable asks only relevant new decisions.
  Previous execution grants never carry over. Completion means that deliverable is done.
- D4: decision IDs are separate from display labels and exact user wording. Native
  selectable choices are preferred; numbered terminal choices and explicit aliases work.
- D5: token-aware review admission supplements byte guards. Exact counts are preferred
  when the same authorized route exposes them; a tightly bounded, explicitly estimated
  fallback must pass capability qualification before use. No unqualified fit claim.
- D6: Sites is opt-in, initially owner-private, for progress and UI design. Approval stays
  in the recorded question flow. Native progress/local design remains the fallback.
- D7: common lifecycle work is integrated with both vendor adapters before it lands.
  Codex writes common/Codex; Claude writes Claude; maintainer owns charter/addenda edits.

The detailed data/transition contracts in [contracts.md](contracts.md) are part of this
plan; [review-subjects.md](review-subjects.md) fixes the review order, inputs and budgets.
[charter-proposal.md](charter-proposal.md) specifies maintainer-only amendments;
approval of implementation does not authorize an agent to edit those protected files.


LINES 190-257
## P6 — Optional Sites in the Codex edition

Owner: Codex. Depends on P4/P5 so it presents the final lifecycle.

- Implement C4 settings/provenance and a small deterministic projection of committed
  status into a Codex-owned static progress template. Do not copy Claude's artifact
  implementation. Show stages/phases/waves/reviews/risks/usage/pending question/proposals/
  known issues, active deliverable and completed history, with source revision/time.
- The owning chat invokes native Sites tools/skill; child threads and terminal controllers
  only emit presentation requests/status facts. A terminal without tools stays native.
  Keep publication out of runtime Python and never use a secret-key/raw HTTP workaround.
- Retain one project progress Site and versioned deliverable design Sites, separate from
  product deployment. Require explicit project opt-in and source allowlists. Reuse known
  Site IDs; interrupted creation/deployment resumes without duplicate Sites.
- At committed stage/wave/question boundaries update the projection once, under a single
  owning relay. A failed optional refresh preserves previous version/revision and reports
  staleness; it does not block a workflow or approve anything.
- Intake's optional design flow supports iterate, select/save or skip. Save selected
  source/assets plus Site/version/hash and user decision in the deliverable design tree;
  future edits to the Site cannot silently change that accepted snapshot.
- Test absent tools, disabled setting, stale/failed updates, resumed creation, scope-safe
  projection and portable source export. A separate owner-authorized synthetic private
  Site trial verifies actual hosting; mocks do not establish hosted acceptance.
  Until that trial passes, reject `sites` settings; an unauthorized/failed trial leaves
  hosted publication out of the release. Never project permission/recovery request details.

## P7 — Qualification, review and delivery

Owner: each vendor for its changes, other vendor for review; maintainer for acceptance.

- Execute the acceptance matrix in [risks-and-validation.md](risks-and-validation.md).
  Run all suites as separate processes and build the Codex package. Test the built/cache
  layout without access to source. Verify current host versions against P0 qualification.
- External implementation reviews follow RULE-12: initial complete subject, at most five
  completed laps; from lap 3 only carried findings and fix diff. Fix minor findings too;
  follow-up laps are required while capacity remains. Preserve failed attempts separately.
  The subject table fixes reviews before dependent work, including P3–P5 integration;
  further partitioning requires a recorded amendment with C3's shared remaining budget.
- Keep interview, approved plan revision, raw prompt/reply, actual reviewer model/effort,
  dispositions, commands/results and final handoff under this work record. Safe records
  are signed commits; transport scratch stays ignored. No retrospective approvals.
- Owner acceptance demonstrates questions, synthetic large-packet rejection and two
  deliverables on an isolated fixture; then separately authorized live trials on project-p/project-t. Passing suites or external review is not owner acceptance.
- Deliver exact commit/package hash, constraints and commands for adoption. Do not install,
  publish, push, merge or reset live project state without the corresponding authorization.

## Files, order and proving checks

The table is the bounded implementation inventory, not permission for this planning turn.
Paths are repository-relative. `*` below means existing members in that named directory,
not arbitrary new files. New files are named explicitly. Overlapping steps run serially.

| Step | Owner; dependencies | Allowed implementation files | Proving checks |
|---|---|---|---|
| P0 | Maintainer/Codex; plan approval | Maintainer only: `common/CHARTER.md`, `codex/CHARTER.md`, `claude/CHARTER.md`; Codex: this work record and its ignored `dump/` | Baseline suites; capability/ownership snapshots |
| P1 | Codex; P0 | `codex/scripts/amc_questions.py` (new), `amc_manage.py`, `amc_run.py`, `amc_pbbm.py`; `codex/reference/host-codex.md`; `codex/tests/test_questions.py` (new), `test_runtime.py`, `test_pbbm.py`, `test_iteration.py` | C2 interaction/replay/permission tests; Codex suite |
| P2 | Codex/common; P0/P1 | `common/scripts/amc_check.py`, `common/reference/stage-common.md`, `common/tests/test_amc_check.py`, `test_common_layer.py`; `codex/scripts/amc_review_budget.py` (new), `amc_review.py`, `amc_state.py`, `amc_preflight.py`; `codex/codex-defaults.json`; `codex/reference/host-codex.md`; `codex/tests/test_review_budget.py` (new), `test_runtime.py`, `test_evidence.py`, `test_iteration.py` | C3 packet/metadata/failure/split-status tests; all three suites |
| P3 | Codex/common; P0/P2 | `AGENTS.md` (hook contract); `common/scripts/amc_context.py` (new), `amc_check.py`; `common/GLOSSARY.md`; `common/reference/session.md`, `stage-common.md`, `settings.md`, `stages/*.md`; `common/templates/*.md`; `common/tests/test_deliverables.py` (new), `fixture_host/scripts/amc_host.py` (new), `test_amc_check.py`, `test_common_layer.py` | C1 lifecycle/transaction/path tests; common suite |
| P4 | Codex; P3 | `codex/scripts/amc_{core,paths,host,state,manage,run,pbbm,evidence,review,usage,audit,assets,preflight,package}.py`; `codex/scripts/amc_questions.py`, `amc_review_session.py`; `codex/skills/*/SKILL.md`; `codex/agents/*.md`; `codex/reference/host-codex.md`, `visuals.md`; `codex/templates/*.md`; `codex/GLOSSARY.md`, `README.md`; `codex/tests/test_{runtime,pbbm,evidence,iteration,shared_runtime,host_layer}.py`; `codex/tests/test_deliverables.py` (new) | PBBM B cycle; grant/transition/package tests |
| P5 | Claude; P3/P4 | `claude/scripts/amc_host.py`, `amc_statusline.py`; `claude/demo/audit.py`, `restart.py`; `claude/skills/*/SKILL.md`; `claude/agents/*.md`; `claude/reference/host-claude.md`; `claude/templates/*`; `claude/GLOSSARY.md`, `README.md`; `claude/tests/test_{host_layer,audit,usage,restart,amc_statusline}.py` | Claude suite; both takeover directions; all suites |
| P6 | Codex; P4/P5 | `codex/scripts/amc_sites.py` (new), `amc_state.py`, `amc_run.py`, `amc_pbbm.py`, `amc_assets.py`; `codex/codex-defaults.json`; `codex/templates/progress.html` (new); `codex/reference/sites.md` (new), `host-codex.md`, `visuals.md`, `offerings.md`; `codex/skills/visuals/SKILL.md`; `codex/GLOSSARY.md`, `README.md`; `codex/tests/test_sites.py` (new), `test_pbbm.py`, `test_iteration.py`, `test_host_layer.py` | Projection/export/fallback/resume tests; optional hosted trial |
| P7 | Both vendors; P1–P6 | This work record; `codex/README.md`; Claude's own validation records/README; packaging/version files only after a separate version decision | Three suites; package/cache fixture; external review; owner trial |

Every step may add its own reviewed evidence and dispositions under this work record;
Claude keeps its execution records under `docs/supporting/deliverables-claude/`.
No parallel waves are proposed because the existing shared files/tests overlap.


SOURCE: docs/supporting/codex-usage-feedback/contracts.md @ 9ff7fe2a50043d8be078f63ab3652463de98768c; sha256: b3e0527c839577f443b11c7ee2e122e23e1811b683476a7a839f458b4f74ec77
LINES 1-211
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


LINES 327-376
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

