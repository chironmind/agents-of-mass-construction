SOURCE docs/supporting/codex-usage-feedback/plan.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 b0fc63da0404c6663f82ea9175758250af10875af31b1b11767576bc70dac486
LINES 1-30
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



SOURCE docs/supporting/codex-usage-feedback/plan.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 b0fc63da0404c6663f82ea9175758250af10875af31b1b11767576bc70dac486
LINES 125-189
## P3 — Shared deliverable context and lifecycle

Owner: Codex in common. Depends on P0 amendments and P2. No independent merge before P5.

- Implement `common/scripts/amc_context.py` as the single stdlib path/identity resolver,
  used by both CLI and imported common checker. C1 defines the committed index, read-only
  legacy behavior, fixed paths, branch/worktree names and pinned context.
- Add `context`, `deliverables`, `deliverable-start`, `deliverable-resolve` and
  `deliverable-recover` commands plus C1's two host boundary hooks; resolve all shared
  stage/status/review/run-marker/decision/issue paths through that context. Read-only
  commands never initialize an index. No-index status preserves its existing shape plus
  additive identity fields; compact output exposes current deliverable and next intake.
- Update shared procedures/templates to use resolved scope paths, carry prior-context
  references, and keep RULE-16 revisions inside a deliverable. Intake's entry guard must
  accept an explicit next-deliverable request after completion; it must not return early
  merely because the last spec is `done`.
- Starting a deliverable is a checked transaction on clean `main` under the project lock.
  The prior deliverable must be complete; initial rough idea and new index entry commit
  together. Journal interrupted writes/commit receipt and resume without a duplicate ID.
  Saved pending revisions/questions/chains block start until answered or explicitly
  withdrawn. Apply C1's routing table to every intake/spec/PBBM/terminal entry path.
- Final phase closeout on main determines completion; no second manually maintained done
  flag. New intake freezes the prior ID in the index and activates the new ID. Old paths,
  approval hashes and historical closeouts remain unchanged.
- Update glossary definitions and supporting records to distinguish project context from
  deliverable authority. PROJECT-wide known issues retain scoped source decision links.
- Prove two consecutive deliverables with colliding phase/Q/brief names, legacy draft
  resume, legacy completed start, malformed index rejection, source/path escape rejection,
  interrupted initialization, stale branch/controller rejection and read-only inspection.

## P4 — Codex lifecycle adoption

Owner: Codex. Depends on P3. No independent merge before P5.

- Bind all hard-coded spec/phase/decision/design paths, controller checkpoints, revision
  dispatch, wave renewal, grant receipts, transition checks and per-brief markers to C1.
  A grant requires deliverable ID plus spec hash, host, phase scope and actual decision.
- Preserve project-level lock, usage ledger, private evidence root and execution index;
  add immutable deliverable IDs to new records. Do not relabel historical sessions.
  Resolve the worktree's pinned deliverable and compare to main before every mutation.
- Keep legacy running work compatible without rewriting its grant/records. New indexed
  context invalidates unscoped pending authorization rather than broadening its scope.
- Revise entry skills, writer/checker/builder hand-ins, handoff, project guidance, status,
  audit, visual assets and package inclusion. Generated packages contain the common resolver.
- Test PBBM's fresh threads and one-wave renew behavior through deliverable B, not just
  isolated path helpers. Switching vendor retains the active ID and all historical records.

## P5 — Claude adoption and cross-edition integration

Owner: Claude for `claude/`; Codex supplies [handoff](claude-handoff.md). Depends on P3/P4.

- Claude plans its adapter changes against C1, obtains Codex RULE-12 plan review and
  recorded maintainer approval before implementing, then has Codex review implementation.
  P5's file row is the proposed handoff inventory; Claude's approved plan may correct it.
  Codex never edits Claude source/tests. Keep this work on one branch.
- Adapt Claude host instructions/skills, project pointers, usage/audit attribution,
  progress artifact projection and design save paths. Preserve Artifact/ArtifactData,
  Claude's approval/clear behavior, Codex reviewer and model bindings.
- Both hosts consume common context/status. Require takeover tests in both directions
  with legacy and nested projects: source or inactive-target pending state and a missing
  source adapter refuse without changing state. Test scoped inactive withdrawal, explicit
  source-root recovery and success only when both hooks are clear (C1). Preserve old links.
- Run all three suites independently. Integration must not disable old tests or silently
  skip cross-edition tests. Required changes outside listed files update this plan first.



SOURCE docs/supporting/codex-usage-feedback/plan.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 b0fc63da0404c6663f82ea9175758250af10875af31b1b11767576bc70dac486
LINES 216-257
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



SOURCE docs/supporting/codex-usage-feedback/contracts.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 b3e0527c839577f443b11c7ee2e122e23e1811b683476a7a839f458b4f74ec77
LINES 1-172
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



SOURCE docs/supporting/deliverables-claude/plan.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 5b74263e5cff9a2828c4f21bca7f35a8e10ae420edaa5d4867e2e574e7d8bb52
LINES 34-50
## Decisions (yours; the recommended defaults stood with step 0's approval)

1. **Who runs Codex's review.** Your open Codex session, from a request you paste.
   Nothing is launched from here. Done this way for the plan lap. The alternative, this
   edition's own `codex-review` route, needs a 7-session self-test in this repo first.
2. **How many laps.** My recommendation, not a rule of yours: one lap for the plan and
   one for the implementation, a further lap only if you ask for it, and findings triaged
   under the readiness policy you adopted (blockers and regressions fixed, everything
   else to `docs/KNOWN-ISSUES.md`). After lap 1 came back not ready you asked for a second
   plan lap, which is requested in `review/plan-lap-2-request.md`.
3. **Reviewer self-test after the change.** This plan must change the reviewer script
   (finding 1 below), which invalidates its development self-test (12 Codex threads last
   time). Recommended: rerun it once, after the implementation review, not before.
4. **Not part of this plan:** the reviews of Codex's own changes that the approved
   schedule put before P5 (R3, R4, R6) and were deferred, RC3, and the final integration
   review. I will bring those to you separately, with their cost, after P5.



SOURCE docs/supporting/deliverables-claude/plan.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 5b74263e5cff9a2828c4f21bca7f35a8e10ae420edaa5d4867e2e574e7d8bb52
LINES 79-139
### 1. Boundary hooks (`claude/scripts/amc_host.py`)

`deliverable_boundary(root, context)` is read-only and returns
`{"host": "claude", "pending": [...]}`, each item `{id, kind, record, resume}`.

What this edition saves outside committed stage records, and so reports:

| Saved state | Kind | Settled by |
|---|---|---|
| A brief's run marker under `<git common>/amc-runs/**` whose state is not `merged`, or a Git worktree on a brief branch (lap 1, Q1) | `brief-recovery` | `/amc:pbbm` (not withdrawable, as in Codex's hook) |
| A reviewer attempt with an unfinished `recording.json` | `review-recording` | rerunning the record command it holds (not withdrawable) |
| A reviewer attempt whose processes are alive | `review-running` | waiting for it to stop (not withdrawable) |
| A reviewer attempt that holds a result not yet recorded: state `validated`, a dead attempt with a persisted final completion, or `recovery-needed` | `review-result` | importing and recording it (dispatching that lap again prints `import`, with no model call); for `recovery-needed`, the owner's decision the host file already requires (not withdrawable) |
| Any other unfinished attempt, shown dead and without a result | `review-attempt` | withdrawal, or dispatching that lap again |

The last two rows are told apart by the evidence `inspect` already uses (live processes,
a persisted final completion, a final reply in Codex's rollout), read without saving
anything, never by the last manifest state alone. If that evidence cannot be read, the
attempt is a `review-result` (lap 1, P1-2). A brief that is approved but not started has
no marker and no worktree, and is not reported.

A malformed marker or manifest raises, so unknown state refuses. The hook does not look
at the run lock: `deliverable-start` and `transition` hold it themselves while they call
the hook, and a lock held by another run already refuses both.

What this edition does not save, stated in the host file so nobody infers it: an approval
asked in plan mode's dialog (the document stays `draft` and is asked again), the progress
page's pending question, and the stop handoff (a committed record both hosts read).

`resolve_deliverable_boundary(root, context, decision)` mirrors Codex's checks: exact
keys, `host == "claude"`, the context pin, `action == "withdraw"`, unique IDs that are all
currently pending and withdrawable. Only `review-attempt` items are withdrawable. It
writes `withdrawn.json` beside the attempt's manifest (decision record, pin, time); the
manifest is left byte-for-byte. A withdrawn attempt is then final, as `replaceable` is,
for the hook and for every reviewer entry point that could import, record or recover it
(lap 1, Q3). Withdrawal never makes a lap that has a completed result dispatchable again.
It grants nothing and activates nothing.

Limitation, listed in `docs/KNOWN-ISSUES.md` with step 1: RC2 gives `recovery-needed` no
command that settles it; the owner decides. Such an attempt therefore blocks the next
deliverable and a takeover until then. This plan adds no way to discard a result, because
that would change RC2's guarantee and needs your decision.

### 2. Reviewer route (`amc_codex_review.py`, `amc_host.py`)

- The reviews folder comes from the shared resolver (`core.deliverable_context` /
  `core.require_current_context`), replacing the fixed `REVIEWS` path and the literal
  `/docs/supporting/reviews/` check on `--out`.
- The ordinary review scope that `admit` builds carries the deliverable's ID for a nested
  deliverable, taken from the resolved current context before the dispatch is sealed, so
  the shared `validate_review_scope` accepts the recording. The split admission's own
  binding is kept and the scope of a project without an index is unchanged. Admission,
  recovery and recording all compare that binding, not only the folder (lap 1, P1-1).
- Attempts live in `docs/supporting/temp/amc-claude/` for the legacy layout (unchanged)
  and `docs/supporting/temp/amc-claude/<id>/` for a nested one, the same pattern as
  `amc-runs/<id>`.
- Session IDs that must never be reused (`forbidden_ids`) and the usage reader's
  `isolated_attempts` scan every deliverable's reviews and attempts, not only the active one.
- The qualification receipt stays project-wide. The script's bytes change, so each
  project reruns `codex-qualify` once, which is what the route already requires.



SOURCE docs/supporting/deliverables-claude/plan.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 5b74263e5cff9a2828c4f21bca7f35a8e10ae420edaa5d4867e2e574e7d8bb52
LINES 183-200
## Steps and their checks

| Step | Work | Check |
|---|---|---|
| 0 | Save and commit this plan; Codex reviews it; triage; your approval recorded | Reviewed plan approved |
| 1 | Hooks (design 1) | New `Boundary` tests; the four failing Codex takeover tests pass unchanged. Withdrawal is refused for a validated result, a persisted final completion and an unpersisted final reply, admits no new call for that lap, and leaves import and recovery available; an eligible withdrawal is tested separately; RC2's recovery tests are kept |
| 2 | Reviewer route (design 2) | A nested lap recorded through the Claude recording wrapper and the shared scope validation, asserting the recorded ID; the same subject and lap in two deliverables; the no-index case unchanged; wrong `--out` refused. No live model call |
| 3 | Host file, entry points, roles, templates (design 3) | Existing host-file and reference tests, extended |
| 4 | Usage and audit (design 4) | Both marker formats; legacy output unchanged |
| 5 | Progress page (design 5) | Page test with legacy, nested and absent fields |
| 6 | Demo restart (design 6) | Restart tests |
| 7 | Charter addendum (design 7) | Reverse-apply check of the full approved patch |
| 8 | `test_takeover.py`: both directions, legacy and nested; pending on the source, pending on the inactive target, missing adapter, withdrawal, success only when both are clear | Drives Codex's real `transition` command, never mocked |
| 9 | All three suites as separate processes; hand-back note to Codex (H1, H2, package rebuild and smoke) | Counts recorded |
| 10 | Codex's implementation review (R5), triage; then decision 3 | Recorded |

Each step is one signed commit naming this plan and its step, made only after step 0's
approval. Nothing is pushed, merged or installed. `codex/` is never edited; tests run it.


SOURCE docs/supporting/deliverables-claude/codex-handback.md @ 17ccc3aab2843079b5e21b30562746b77a804284; sha256 6e427e4ae43b542a9e79176a49b046614444db8babbedf6aa473d1d61b1c016e
LINES 61-125
## For you

**H3 is the one blocker (review I1-1) and comes first.** Added 2026-11-16, after your
implementation lap 1; the triage is
[review/implementation-lap-1-triage.md](review/implementation-lap-1-triage.md).

0. **H3. Honour `--source-root` when Codex is the source.** `transition` asks its own
   installation whatever source is named (`codex/scripts/amc_manage.py:371`), so
   `transition claude --source-root <anything>` succeeds. C1: explicit source roots in
   either direction, the manifest and host identity checked against the recorded active
   host, the boundary hooks required.
   - **Acceptance.** Two tests in `claude/tests/test_takeover.py` fail at `9833bc63` and
     must pass unedited:
     `test_a_missing_or_wrong_codex_source_refuses_and_the_right_root_recovers` and
     `test_a_nested_deliverables_missing_or_wrong_source_refuses_in_either_direction`.
   - **What they require**, with Codex active and a source root named: a root that does
     not exist refuses and the output names that root; the Claude installation named as
     the Codex source refuses and the output names that root; a Codex installation
     without the hooks refuses with `codex boundary unavailable` and
     `Host lacks deliverable_boundary`. Each refusal exits 1, leaves no `amc-run.lock`,
     and leaves the commit, the tree, the active host, everything under `amc-runs` and the
     attempts, and the bytes of every `amc-*.json` in the Git common directory as they
     were. `--source-root <the Codex root>` then succeeds.
   - **Assumed, tell me if wrong:** with Codex active and no `--source-root`, the command
     still uses its own installation. The tests' `to_claude()` relies on it. If you decide
     a Codex source must always be named, say so and I change that helper.
   - **The fixture** for "without the hooks" is the real `plugin.json` and
     `defaults.json`, a `scripts/amc_host.py` holding only `COMMAND_PREFIX`, and a sibling
     `common` link. If your check reads more from a source root, say which files and I
     extend the fixture; the assertions stay.
   - Also new and passing today: your pending revision
     (`amc-controller.json` with `state: saved` and an unfinished `revision`, as
     `codex/tests/test_deliverables.py` builds it) refuses a takeover as the inactive
     target and as the source, and is withdrawn through your host with `host: codex`.
   - I1-2 is deferred to `docs/KNOWN-ISSUES.md`, as you asked.
1. **H1.** Add `revision` (HEAD) to `project_status`. The page reads `s.revision` and shows
   `Revision <first 12 characters>` beside the update time; without the field it shows the
   time only. Step 5 is not complete against the approved wording until this lands.
2. **H2.** `common/reference/stage-common.md:579` still names
   `docs/supporting/phase-<N>-spec-change.md`; the checker expects the deliverable's path.
3. **The package.** Rebuild the portable Codex package and rerun `package-smoke.py`.
4. **The implementation review (R5).** Done once: your
   [review/implementation-lap-1.md](review/implementation-lap-1.md), `60b4c764`. The
   maintainer decides whether H3's correction gets a further lap.

At `9833bc63` the Claude suite is 137 tests with 135 passing; the two failures are H3's
acceptance tests. Nothing under `common/` or `codex/` changed, so those suites stand as
you measured them at `84c2d9bf` (142 and 275).

## Known limits and one departure from the plan

- A Claude reviewer attempt left in `recovery-needed` blocks the next deliverable and a
  takeover until the owner decides; no command settles it. It is in `docs/KNOWN-ISSUES.md`.
- Step 5's committed test is static. The page's script was also run by hand under Node
  against real `status` output: no index, a second deliverable, every field absent, and
  done with an interrupted start and a revision. The plan had said "page test".
- The reviewer script's bytes changed, so RC2's native qualification (N1 to N7) no longer
  covers the source. The plan's decision 3 reruns it once, after R5, if the maintainer
  agrees then. Each project also reruns `codex-qualify` once, as the route requires.

## Still open from your handover

RC3, the integration review (RI), the deferred reviews of your own changes (R3, R4, R6)
and live cross-edition qualification. None of them is started, and each goes to the
maintainer separately with its cost.
