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

## P0 — Authority, baseline and capability qualification

Owner: Codex for records/probes; maintainer for charter/addenda. Depends on plan approval.

- Have the maintainer apply the reviewed charter/addendum amendments before steps that
  change their semantics. Preserve stable rule IDs. Do not silently interpret old layout
  rules as authorization for nested deliverables or hosted progress.
- Create a feature branch; capture baseline common/Claude/Codex suites separately,
  source hashes and baseline-generated legacy fixtures before runtime edits. Preserve
  current user work. Keep temporary/transport data under this work's ignored `dump/`.
- Verify actual question-tool schemas on the owning chat, app-server and terminal paths.
  Record whether answers contain an option ID, selected label or only free text; qualify
  mapping and interruption/resume without making real authorization decisions.
- Inspect supported Claude Code counting capabilities with tiny synthetic input through
  the existing authentication route. Do not scrape credentials or call an undocumented
  subscription endpoint. Record actual model, CLI version, counting method and limits.
- Qualify the fallback in C3 against synthetic prose, code, hex manifests, Unicode and
  structured-schema overhead and routine baseline spec/plan/brief/code packets. A failure
  or regression blocks P2; revise/re-review and obtain maintainer approval before proceeding.
  Capability evidence cannot silently select a materially different design.
- Inspect native Sites tools and installed skill in the owning surface; retain their
  actual schemas and source/version behavior. No Site creation/deployment during planning.
  Missing capability keeps P6's fallback testable and hosted qualification pending.

## P1 — Structured questions and faithful decisions

Owner: Codex. Depends on P0. Files and tests are in the table below.

- Introduce one decision normalizer/validator in `amc_questions.py`; route controller,
  terminal, PBBM, execution setup, wave and recovery choices through it. Preserve native
  host permission semantics; normal AMC options never grant host permissions.
- Implement C2's versioned question/answer envelopes and human labels. Present options
  through the host tool's `options` field, not just prose inside a free-text question.
  P1 binds implicit legacy identity; P4 invalidates pre-index pending scopes on start.
- Record raw answer, displayed options, selected ID, provenance and scope binding.
  Normalize only exact selection/labels/numbers/declared aliases. Conditional or conflicting
  free text stays a change request; silence/preselection never produces a decision.
- Keep legacy pending records resumable through their stored labels. Never mint a stronger
  authorization by translating an ambiguous old answer. Retain raw existing records.
- Prove `keep guided` completes setup once; changed scope, stale/duplicate IDs, conditional
  approvals, walkthrough, host denial and interrupted answers all behave correctly.

## P2 — Review admission and bounded evidence

Owner: Codex. Depends on P0; serialized after P1 because tests/host guidance overlap.

- Add `amc_review_budget.py`, C3's validated settings, and deterministic pre-dispatch
  admission. Assemble the exact visible request including numbered files, diff, review
  prompt and schema before budgeting. Account for reserved output and CLI overhead.
  Runtime preflight can requalify changed CLI/model bindings using finite synthetic
  probes and committed receipts; unknown/failing profiles checkpoint with a resume command.
- Keep current resource byte guards. Report measured versus estimated tokens, model,
  context/budget profile, overhead reserve and largest input contributors. Budget refusal
  creates a safe attempt record without launching the reviewer or completing a lap.
- Deduplicate identical supplied files by content with all original path/revision labels;
  canonical text remains in the packet. Do not summarize unique required evidence or drop
  changed files/diffs/findings. Generated large manifests are split upstream into reviewable
  subjects with an explicit dependency/coverage map, through the approved plan process.
  Implement split declarations, common dispatch/record admission and status accounting
  in the shared checker/procedure, including brief-set subjects; all three suites apply.
  Aggregate child/cross-part completion at the parent; refuse new laps on a split parent.
- Retain complete private raw packets and concise safe metadata. Categorize provider
  `prompt_too_long` distinctly. Retry with changed preparation gets a fresh attempt within
  the unfinished lap; unchanged overflow packets are not automatically resubmitted.
- Prove a synthetic sub-4-MB hash packet is blocked, prompts/schemas count, model changes
  invalidate qualification, required inputs survive deduplication, and failure/timeout
  streams and strict actual-model/effort/JSON validation remain intact.
  Routine previously successful/in-flight packets must remain reviewable. Verify that
  splitting a subject cannot reset laps or orphan carried findings (C3).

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

## Review and approval state

Claude returned ready on plan lap 5. On 2026-11-12 the maintainer approved the plan
saved at `91661b9b` with the answer “Approved, good to go”. [Review outcomes](review-dispositions.md) · [Approval](approval.md)

The branch `codex/deliverable-plan` contains all four implementation areas. They cover
structured questions, review packet admission, deliverable lifecycle and the optional local Sites export.
P7 remains open for qualification and owner acceptance. The maintainer deferred RC3
aggregate qualification and settlement for release 1 under B37. [Engineering handoff](resumption-2026-11-16/final-handoff.md) · [Delivery closeout and deferral](resumption-2026-11-16/delivery-closeout.md)

Implementation inventory corrections are recorded in `resumption-2026-11-15/local-inventory-correction.md`;
execution ordering follows `resumption-2026-11-15/codex-first-decision.md`. The later adopted
release-readiness policy supersedes the older blanket minor-fix wording above.
