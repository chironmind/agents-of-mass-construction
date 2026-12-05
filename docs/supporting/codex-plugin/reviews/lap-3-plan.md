---
type: plan
summary: Draft independent Codex plugin, durable shared records and automatic stage transitions; compare demos before extracting common code.
status: draft
---

# Independent Codex edition of AMC

Revised 2026-11-04 against `main` at `a66aa4df3c6da828f5959b27de6f190b92a39170`.
Scope comes from [intake.md](intake.md); findings and probe limits are in
[evidence.md](evidence.md). This replaces [plan-initial.md](plan-initial.md).
Planning only; implementation approval is pending. Review history, exact input snapshots
and findings are in `reviews/`; revisions are mapped in [changes.md](changes.md).

## Purpose and agreed scope

AMC supplies the documentation and context discipline that a developer may lack time to
maintain manually. Decisions must survive a new conversation, a different model and a
vendor change. Common work must leave comparable, queryable records. Identical host
features, interfaces and implementation are not requirements.

- Create a separate Codex plugin by copying and adapting the current Claude plugin.
  Leave the existing Claude plugin, its charter and its tests unchanged.
- Claude builds, Codex reviews; Codex builds, Claude reviews, for documents and code.
- Support guided stage stops and one-shot execution after explicit spec approval.
  Both modes start every stage with fresh context reconstructed from committed records.
- Support vendor takeover at clean stage boundaries and saved usage stops. Taking over
  a running builder or an unfinished brief worktree is outside this iteration (Q3).
- Preserve shared document conventions and decision history from the outset. Extract
  shared implementation only after the maintainer has demonstrated both editions.
- Inventory OpenAI capabilities now; choose optional additions after the core demo (Q4).
  Do not recreate Claude artifacts or design tools. Saved project designs remain inputs.
- Local Linux use first. Keep the package relocatable for later marketplace/open-source
  distribution. Publishing, licensing choices, a common-core refactor and AMC building
  itself are later work, not hidden steps in this implementation.

## Proposed package boundary

The existing repository root stays the Claude plugin root. Add a self-contained `codex/`:

```text
codex/
  plugin.json
  CHARTER.md, GLOSSARY.md, defaults.json
  skills/<command>/SKILL.md
  agents/                         focused role instructions; loading proved in Step 0
  reference/host-codex.md
  reference/session.md, stage-common.md, settings.md, stages/, risk-questions.md
  templates/, schemas/, scripts/, tests/
  demo/                           only helpers required for Codex runs and comparison
```

Everything needed at runtime stays inside that root. No symlinks to the parent, shared
runtime imports, global policy edits or generated common-core packaging layer.
Copy only relevant plugin material, with the source revision recorded; do not copy Git
metadata, historical run archives or unrelated supporting records. The package may retain
the AMC name because the two hosts install separate roots; actual discovery is a probe.
Put installation and Codex development instructions inside `codex/`. Its charter needs
maintainer-approved wording; the original charter remains authoritative for the original
plugin. Proposed rule adaptations are reviewed before this separate edition is built.
The nested layout passed a local stub inventory check; Step 0 also tests installation.
If installed discovery conflicts, stop and propose a separate sibling checkout/package
root, leaving the Claude root intact; do not silently relocate either edition.

## Record compatibility and takeover contract (RULE-14, RULE-18, RULE-22, RULE-33)

Keep existing paths, frontmatter meanings, phase/wave order, document limits, stable finding
ids, review history, approval evidence and commit-to-brief links. Keep the interview verbatim,
including unsolicited steering and corrections. Separate product requirements and decisions
from host execution details. Store enough current state to resume without conversation logs.

The existing Claude reader rejects unknown `amc.json` keys. Do not add a provider key and
call that compatible. Step 0 tests candidate records; Steps 3–4 prove complete interchange:

- Keep shared `amc.json` valid for both readers; put Codex-only settings in `amc-codex.json`.
- The Codex edition supplies one deterministic transition command for either direction,
  executable without a source-host model call. The user selects the target; the command
  uses its recorded role/model/effort settings or explicit overrides, never guessed model
  equivalences. Record the bindings used, including when source-host quota is exhausted.
- Under the common run lock, verify the supported checkpoint and spec/phase revisions,
  then prepare target-compatible `amc.json`, unstarted brief model/effort fields and AMC's
  project-guidance section. Retain historical model names in validation allowlists; never
  rewrite merged briefs or product decisions. Record authority and before/after bindings.
- Commit `docs/supporting/handoff.md` with source/target host, plugin versions, pre-transition
  commit, completed/remaining work, changed files and next native command. Its commit is
  the new checkpoint. Preserve the prior handoff in Git history. Validate the target's
  settings/status and clean state, then release the lock; a failed transition cannot launch
  a stage and leaves an explicit recovery record, without discarding user work.
- For Codex-to-Claude, this command prepares the existing branch/documents/markers and
  emits the normal Claude stage command. Claude need not interpret the Codex sidecar or
  a new resume protocol; its native stage-clear prompts remain. Incoming Codex resumes
  the same common state. Product-scope changes still follow RULE-16.
- Preserve old Codex review records as Codex's; new Claude reviews identify Claude. The
  next review uses the provider opposite the active builder. Do not rerun completed work
  merely because the host changed, or count a historical review as a new review. Keep the
  JSON reply schema unchanged; add identity to Markdown frontmatter (`reviewer`,
  `claude_session`) and its body. Existing readers accept those keys; verify full resume.
  Switching hosts does not waive opposite-provider review or its availability/usage gate.
- A transferable checkpoint has no active workers, a coherent committed state, a released
  run lock and an unambiguous next action. A saved usage stop with an unfinished brief
  worktree remains resumable by its original host, but is not a cross-host checkpoint yet.
  Save that work and explain the remaining boundary; never discard or reset it to switch.
- Read relevant document summaries first, then only the records needed for the next action.
  A cold-session explanation of a decision must not require ingesting the source tree.

Bidirectional takeover is an acceptance requirement, not an assumed benefit of Markdown.
If existing readers cannot consume a proposed format, change the Codex format/transition
design. Do not modify the Claude plugin to make the test pass.

## Execution modes (RULE-4, RULE-13, RULE-16, RULE-27, RULE-33)

| Mode | User interaction | Context transition |
|---|---|---|
| Guided | Stop at each stage; existing configurable approval stops still apply. | Save a handoff; start a verified fresh chat, automatically or by the user opening a new session with the supplied command. Continuing in the same chat does not qualify. |
| One-shot | Interview, review and approve the spec, then run the remaining authorised stages/phases. | Save and start a fresh stage automatically; no routine clear/continue questions. |

The spec defines phases (RULE-6); each later plan splits one phase into waves (RULE-7).
One-shot spec approval records a grant: approved spec revision, authorised phases, local
merge policy and the user's chosen stops. Its Codex-only settings overlay supplies effective
`stops: []`, waiving routine plan, brief-set, wave and merge approvals while preserving
reviews/checks. Shared `amc.json.stops` stays unchanged. Before each stage, validate the
grant against the current spec and phase. Completion, spec change, guided-mode selection
or host takeover deactivates it, immediately restoring the shared stops; an interrupted
one-shot resumes only after revalidating that same grant. Never carry it to Claude implicitly.
A subset or different merge policy must be explicitly approved; publishing is never implied.
Both modes still stop for scope changes, blockers, usage and dirty-work conflicts. Spec
changes require spec review/approval again. Silence or elapsed time never means approval.

Starting a fresh thread through app-server is documented and exists in the installed
0.166.0 schema. Direct self-clearing from a plugin has not been proved. A fresh worker
inside an ever-growing parent conversation does not meet the stage-context requirement.
Use the simplest verified native transition first. If the host cannot perform it from a
plugin, use a small deterministic local controller around supported Codex sessions. It
passes a checkpoint and bounded instructions, streams visible progress and surfaces user
decisions. It must not become a second model orchestrator or hide work in background stages.
Prove the selected path before implementing the remainder. Manual continuation alone does
not satisfy one-shot mode; compaction/resume/fork are not evidence of fresh context.
One-shot invokes the same `pbbm` phase chain as guided execution, repeating it only for
authorised spec phases. The transition controller supplies fresh sessions to that chain;
it does not implement a second set of stage procedures.

## Step 0: prove contracts and settle edition rules (RULE-20, RULE-21, RULE-30)

After approval of the probe work, use disposable local repositories and bounded prompts.
Record commands, prompts, sanitized replies, exact versions and failed attempts under
`docs/supporting/codex-plugin/probes/`; replace scratch paths with `<review-dir>`.

1. **Packaging:** use a disposable minimal plugin with one inert skill to prove loading,
   arguments, explicit-only use and installed-cache paths without its source path. Put
   that stub under a temporary Claude-plugin copy and test validation/install/inventory
   isolation. All eight real commands are qualified in Step 4, after they exist.
2. **Fresh stages:** test any model-callable native transition first. Otherwise test a
   minimal native session/app-server controller: separate thread ids, no previous-stage
   message history or private sentinel, correct plugin/project instructions and bounded
   checkpoint input. Observe actual requests/history, not just a model's claim to forget.
   Test progress visibility, a pending user question, interruption and the next stage.
3. **Roles:** prove writer/checker/builder/scout dispatch, explicit model/effort selection,
   bounded hand-ins, concurrency, worktree cwd, follow-up and cleanup. Explicitly request
   delegation in the Codex instructions; do not assume Claude agent files register roles.
4. **Claude review:** verify subscription-compatible `claude -p` structured replies,
   session identity, usage and read-only evidence access with a synthetic document/diff.
   Check actual tools and customizations, not just auto-approval flags. Do not assume
   `--bare` retains the current authentication route. No auth secrets enter records.
5. **Interchange:** hand-author candidate settings, sidecar, handoff, provider-tagged reviews
   and both unstarted and merged briefs with Codex model/effort values. Check the unchanged
   Claude validators/status reader with target roles and historical allowlist entries;
   resolve any rejection at the design gate without rewriting merged briefs. No completed
   Codex edition is required here. Define target preparation
   from those results; prove actual cross-edition resume in Steps 3–4. In-flight worktree
   takeover remains excluded.
6. **Usage:** inspect available Codex rate-limit readings and parent/child events, plus
   Claude reviewer usage. Document missing windows and freshness. Do not infer account
   percentages from token counts or require an idle Claude chat to supply telemetry.

Prepare exact Codex charter wording for the maintainer, retaining rule ids where meanings
carry over. Cover roles/reviewer (1/3 and dependent rules), approval/one-shot (4/13/33),
fresh context (27), progress (28), models (31), usage (32), optional design (34), project
guidance (35), development review (25), and the original host exclusions. The user's role
decision is settled; the wording must accurately encode it without changing the root charter.

Exit: bounded probe evidence, a concrete continuation/transition design and exact proposed
Codex rule wording. Before Step 1, Claude reviews those outputs and the maintainer approves
the resulting implementation scope, even if the probes pass. Probe approval alone is not
build approval. This is one concrete design gate, not repeated permission at each later step.

## Step 1: create the independent package (RULE-1, RULE-14, RULE-21)

Copy the baseline into the agreed boundary, including its existing fixes and relevant
tests. Add the manifest, approved edition rules, installation instructions and origin
revision. Adapt paths and command spelling in the copy only. Preserve all eight commands
(intake, spec, plan, briefs, build, merge, pbbm, settings) and their stage semantics.
Check root Claude file hashes against the baseline. The package must work without parent
files or machine-specific paths; installation/refresh/removal must not change global policy.

## Step 2: adapt orchestration and review (RULE-2, RULE-9, RULE-11, RULE-12)

- Implement Codex host actions and role instructions using Step 0's verified interfaces.
  Retain small orchestrator context, focused writers/builders, pre-review checks, bounded
  fix loops, stable findings and the v1.4 full-check/recheck distinction.
- Implement Claude review transport in the copy. Keep the existing finding schema;
  validate the structured result, preserve prompt/reply and carry findings between laps.
  Record provider, model, session and reviewed base/head revisions honestly.
- Supply precomputed diffs to a Read-only reviewer when required. Missing/refused output,
  schema errors, failed authentication and transport failures never count as a passing lap.
  Stop if the opposite provider is unavailable; there is no self-review fallback.
- Keep AMC-created worktrees based on the phase branch, file-scope checks, per-brief tests,
  integration checks and merge ordering. Budget only the batch actually dispatched.
- Adapt project `AGENTS.md` guidance without replacing the owner's instructions. Retain
  existing `CLAUDE.md` pointers on takeover; Codex needs no invented `CODEX.md`.
- Preserve shared product documents and legacy evidence; implement the proved host-binding
  transition and the Codex settings file, including the recorded takeover authority.

Exit: documents and code traverse Codex build/check and Claude review; records explain the
result in the same places as the original plugin without attributing Claude work to Codex.

## Step 3: implement stage transitions, resume and usage (RULE-27, RULE-32, RULE-33)

Implement both modes using the contract from Step 0. A controller, if required, uses Python
stdlib and supported native process/protocol interfaces; keep lifecycle choices deterministic.
It must carry host approvals and questions to the user rather than answer them on their
behalf. Use normal sandbox/approval policy; never bypass it to achieve unattended execution.

Before transitioning, persist results and authorization, verify state, stop workers and
hand off the lock so two stages cannot run concurrently. Release/reacquire and revalidate
where necessary. A crash between save and launch must resume from the saved checkpoint
without repeating committed stage work. Preserve dirty files on within-host interruption.
Prove both directions of cross-host takeover at the supported saved boundaries.

Attribute usage by provider, role, model and stage: Codex now orchestrates/builds, Claude
reviews. Avoid cumulative-event double counting and retain transcripts outside committed
records with their existing secret protections. Use available account readings, timestamps
and explicit unknowns. Preserve the current warn-once/continue policy for unknown windows
unless the maintainer changes it; distinguish an unknown reading from an actual usage stop.
Do not claim Claude's detailed context-source estimates exist for Codex until measured.
The unchanged Claude usage reader is provider-specific; do not promise that it attributes
the earlier Codex-host period correctly. Preserve provenance and use the Codex audit for
combined reporting, with any unsupported historical attribution explicitly unknown.

Exit: an approved spec can reach local completion without routine stage prompts, every
stage has fresh context, and a cold session can resume supported saved work from records.

## Step 4: qualify the core and document host offerings (RULE-20, RULE-29, RULE-30)

Use the copied/adapted test suite and focused integration fixtures for the new contracts:
package relocation; malformed/refused reviews; two-lap finding carryover; recorded approval;
fresh-stage history; pending question; interrupted transition; dirty-work preservation;
provider attribution; unknown/stale readings; saved-stop takeover in both directions;
one-shot grant expiry, same-grant resume and unchanged shared stops after mode/host changes.
Retain failed probe evidence. Record versions and remaining unsupported behaviours in the
Codex edition's instructions and risk questions; leave Claude's release records untouched.

Re-run the unchanged root suite and Claude manifest/inventory checks after adding the
package, as regression evidence. Verify the installed Codex command inventory independently.
Inventory native OpenAI offerings, host availability and possible AMC uses in a short
document. Image generation and other optional additions remain deferred until after demos.

## Step 5: maintainer demos and acceptance (RULE-18, RULE-19, RULE-26)

First qualify one small disposable phase with dependent/independent briefs, a review fix,
a guided stop, one-shot continuation and a saved takeover. Then the maintainer runs the
project-t demo separately on each edition. Do not reset or alter `../project-t` as a planning
side effect. Record plugin/runtime versions, input, settings, run ids and differences so
the comparison is interpretable; model outputs and vendor UI need not be identical.

Acceptance covers:

- The app meets its approved spec, judged by the maintainer; tests alone are insufficient.
- Decisions, review findings, mitigations, exact approvals and accepted limitations can be
  traced to changes. An unannounced question is answered in a fresh session from documents
  alone, including the relevant glossary term, without a codebase-wide read.
- Guided and one-shot behaviour match the selected mode. Each stage starts fresh, spec
  approval is present, required blockers surface, and saved work survives interruption.
- Either vendor can continue a supported checkpoint without repeating completed work.
  Both editions identify the actual builders/reviewers and preserve historical evidence.
- Compare per-stage context, calls, repeated reads, review laps and user interventions.
  Separate cached input, fresh input, output and estimated costs; do not treat aggregate
  context rereads as unique tokens or compare different workloads as a controlled benchmark.

Both successful demos and maintainer acceptance precede shared-code extraction. Keep the
failed runs and unresolved limitations; a green test suite is not demonstration acceptance.

## Later work and review order

After acceptance, plan common offerings under a shared folder and vendor-specific skill
parts under their respective folders, using demonstrated overlap to draw the boundary.
Add project-start host selection based on actual offerings, choose native niceties, prepare
public distribution, and introduce AMC-on-AMC in separately scoped work. Cross-vendor
feature calls remain a possibility, not a requirement of this edition.

Claude reviews this draft, then the maintainer may authorise Step 0's probe work. The
concrete design and charter approval at Step 0's exit precedes Steps 1–4; no further
routine implementation approval is required within that scope. Claude reviews Codex-built
changes. Step 5 is the maintainer's demo/acceptance pass. Commits cite this plan and step.
Review, implementation authority, merge permission and acceptance remain distinct.
