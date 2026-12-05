---
type: log
summary: Exact plan diff submitted for Claude lap 2.
status: reviewed
---

# Plan diff for lap 2

```diff
--- lap-1-plan.md
+++ plan.md
@@ -9,7 +9,8 @@
 Revised 2026-11-04 against `main` at `a66aa4df3c6da828f5959b27de6f190b92a39170`.
 Scope comes from [intake.md](intake.md); findings and probe limits are in
 [evidence.md](evidence.md). This replaces [plan-initial.md](plan-initial.md).
-Planning only: this draft has not had Claude review or maintainer implementation approval.
+Planning only; implementation approval is pending. Review history, exact input snapshots
+and findings are in `reviews/`; revisions are mapped in [changes.md](changes.md).
 
 ## Purpose and agreed scope
 
@@ -57,6 +58,9 @@
 Put installation and Codex development instructions inside `codex/`. Its charter needs
 maintainer-approved wording; the original charter remains authoritative for the original
 plugin. Proposed rule adaptations are reviewed before this separate edition is built.
+The nested layout passed a local stub inventory check; Step 0 also tests installation.
+If installed discovery conflicts, stop and propose a separate sibling checkout/package
+root, leaving the Claude root intact; do not silently relocate either edition.
 
 ## Record compatibility and takeover contract (RULE-14, RULE-18, RULE-22, RULE-33)
 
@@ -66,19 +70,32 @@
 from host execution details. Store enough current state to resume without conversation logs.
 
 The existing Claude reader rejects unknown `amc.json` keys. Do not add a provider key and
-call that compatible. Step 0 must prove the interchange using the unchanged Claude reader:
-
-- Shared `amc.json` remains acceptable to both editions. Put any additional Codex-only
-  execution settings/provenance in a separate documented file ignored by the Claude reader.
-- Record the active host, plugin version, role/model/effort bindings, reviewed revisions,
-  checkpoint commit, completed work, remaining work and next commands in a concise handoff.
-- Bind roles to supported target-host models explicitly at takeover. Record any required
-  settings or brief model-field amendments and their authority; preserve original values
-  in the decision record/Git history. Never guess an equivalent model or silently reinterpret
-  an approved brief. Product-scope changes still follow RULE-16.
+call that compatible. Step 0 tests candidate records; Steps 3–4 prove complete interchange:
+
+- Keep shared `amc.json` valid for both readers; put Codex-only settings in `amc-codex.json`.
+- The Codex edition supplies one deterministic transition command for either direction,
+  executable without a source-host model call. The user selects the target; the command
+  uses its recorded role/model/effort settings or explicit overrides, never guessed model
+  equivalences. Record the bindings used, including when source-host quota is exhausted.
+- Under the common run lock, verify the supported checkpoint and spec/phase revisions,
+  then prepare target-compatible `amc.json`, unstarted brief model/effort fields and AMC's
+  project-guidance section. Retain historical model names in validation allowlists; never
+  rewrite merged briefs or product decisions. Record authority and before/after bindings.
+- Commit `docs/supporting/handoff.md` with source/target host, plugin versions, pre-transition
+  commit, completed/remaining work, changed files and next native command. Its commit is
+  the new checkpoint. Preserve the prior handoff in Git history. Validate the target's
+  settings/status and clean state, then release the lock; a failed transition cannot launch
+  a stage and leaves an explicit recovery record, without discarding user work.
+- For Codex-to-Claude, this command prepares the existing branch/documents/markers and
+  emits the normal Claude stage command. Claude need not interpret the Codex sidecar or
+  a new resume protocol; its native stage-clear prompts remain. Incoming Codex resumes
+  the same common state. Product-scope changes still follow RULE-16.
 - Preserve old Codex review records as Codex's; new Claude reviews identify Claude. The
   next review uses the provider opposite the active builder. Do not rerun completed work
-  merely because the host changed, or count a historical review as a new review.
+  merely because the host changed, or count a historical review as a new review. Keep the
+  JSON reply schema unchanged; add identity to Markdown frontmatter (`reviewer`,
+  `claude_session`) and its body. Existing readers accept those keys; verify full resume.
+  Switching hosts does not waive opposite-provider review or its availability/usage gate.
 - A transferable checkpoint has no active workers, a coherent committed state, a released
   run lock and an unambiguous next action. A saved usage stop with an unfinished brief
   worktree remains resumable by its original host, but is not a cross-host checkpoint yet.
@@ -94,14 +111,16 @@
 
 | Mode | User interaction | Context transition |
 |---|---|---|
-| Guided | Stop at each stage; existing configurable approval stops still apply. | Save a handoff; use a verified native fresh-chat action or explicit user continuation. |
+| Guided | Stop at each stage; existing configurable approval stops still apply. | Save a handoff; start a verified fresh chat, automatically or by the user opening a new session with the supplied command. Continuing in the same chat does not qualify. |
 | One-shot | Interview, review and approve the spec, then run the remaining authorised stages/phases. | Save and start a fresh stage automatically; no routine clear/continue questions. |
 
-Choosing one-shot records which phases and local merge actions are authorised. It does not
-approve publishing or scope expansion. Both modes still stop for required decisions,
-unresolved blockers, usage stops and conflicts with uncommitted work. A spec change requires
-spec review and approval again. Never treat silence, a selected default, elapsed time or
-successful checks as the user's answer. Record exact approval words and what they approved.
+The spec defines phases (RULE-6); each later plan splits one phase into waves (RULE-7).
+One-shot spec approval explicitly covers all those phases through local merge and sets
+`stops: []`, waiving routine plan, brief-set, wave and merge approvals. It preserves review
+and all checks. A selected subset or different merge policy must be recorded explicitly;
+publishing is never implied. Guided mode retains the chosen stops. Both stop for required
+decisions, scope changes, blockers, usage and dirty-work conflicts. Spec changes require
+spec review/approval again. Silence or elapsed time never means approval.
 
 Starting a fresh thread through app-server is documented and exists in the installed
 0.166.0 schema. Direct self-clearing from a plugin has not been proved. A fresh worker
@@ -112,6 +131,9 @@
 decisions. It must not become a second model orchestrator or hide work in background stages.
 Prove the selected path before implementing the remainder. Manual continuation alone does
 not satisfy one-shot mode; compaction/resume/fork are not evidence of fresh context.
+One-shot invokes the same `pbbm` phase chain as guided execution, repeating it only for
+authorised spec phases. The transition controller supplies fresh sessions to that chain;
+it does not implement a second set of stage procedures.
 
 ## Step 0: prove contracts and settle edition rules (RULE-20, RULE-21, RULE-30)
 
@@ -119,9 +141,10 @@
 Record commands, prompts, sanitized replies, exact versions and failed attempts under
 `docs/supporting/codex-plugin/probes/`; replace scratch paths with `<review-dir>`.
 
-1. **Packaging:** load the separate portable root and all eight skills. Prove invocation,
-   arguments, explicit-only use and resource paths from the installed cache with the source
-   path unavailable in an isolated fixture. Do not rely on Claude variable substitution.
+1. **Packaging:** use a disposable minimal plugin with one inert skill to prove loading,
+   arguments, explicit-only use and installed-cache paths without its source path. Put
+   that stub under a temporary Claude-plugin copy and test validation/install/inventory
+   isolation. All eight real commands are qualified in Step 4, after they exist.
 2. **Fresh stages:** test any model-callable native transition first. Otherwise test a
    minimal native session/app-server controller: separate thread ids, no previous-stage
    message history or private sentinel, correct plugin/project instructions and bounded
@@ -134,9 +157,11 @@
    session identity, usage and read-only evidence access with a synthetic document/diff.
    Check actual tools and customizations, not just auto-approval flags. Do not assume
    `--bare` retains the current authentication route. No auth secrets enter records.
-5. **Interchange:** give each edition the other's saved spec/phase/usage-stop fixture.
-   Establish settings, model binding and project-guidance transitions, with no original
-   plugin edits. A running or partially built worktree is an explicit unsupported boundary.
+5. **Interchange:** hand-author minimal candidate settings, sidecar, handoff, model bindings
+   and provider-tagged review records, then exercise the unchanged Claude validators and
+   status reader. No completed Codex edition is required here. Define target preparation
+   from those results; prove actual cross-edition resume in Steps 3–4. In-flight worktree
+   takeover remains excluded.
 6. **Usage:** inspect available Codex rate-limit readings and parent/child events, plus
    Claude reviewer usage. Document missing windows and freshness. Do not infer account
    percentages from token counts or require an idle Claude chat to supply telemetry.
@@ -147,9 +172,10 @@
 guidance (35), development review (25), and the original host exclusions. The user's role
 decision is settled; the wording must accurately encode it without changing the root charter.
 
-Exit: recorded working contracts, a concrete continuation design, and approved Codex rule
-wording. If a required capability fails, report that evidence and revise this draft before
-claiming support. No broad runtime framework is justified by an untested possibility.
+Exit: bounded probe evidence, a concrete continuation/transition design and exact proposed
+Codex rule wording. Before Step 1, Claude reviews those outputs and the maintainer approves
+the resulting implementation scope, even if the probes pass. Probe approval alone is not
+build approval. This is one concrete design gate, not repeated permission at each later step.
 
 ## Step 1: create the independent package (RULE-1, RULE-14, RULE-21)
 
@@ -176,7 +202,7 @@
 - Adapt project `AGENTS.md` guidance without replacing the owner's instructions. Retain
   existing `CLAUDE.md` pointers on takeover; Codex needs no invented `CODEX.md`.
 - Preserve shared product documents and legacy evidence; implement the proved host-binding
-  transition and the separate Codex settings/provenance file only if needed.
+  transition and the Codex settings file, including the recorded takeover authority.
 
 Exit: documents and code traverse Codex build/check and Claude review; records explain the
 result in the same places as the original plugin without attributing Claude work to Codex.
@@ -200,6 +226,9 @@
 and explicit unknowns. Preserve the current warn-once/continue policy for unknown windows
 unless the maintainer changes it; distinguish an unknown reading from an actual usage stop.
 Do not claim Claude's detailed context-source estimates exist for Codex until measured.
+The unchanged Claude usage reader is provider-specific; do not promise that it attributes
+the earlier Codex-host period correctly. Preserve provenance and use the Codex audit for
+combined reporting, with any unsupported historical attribution explicitly unknown.
 
 Exit: an approved spec can reach local completion without routine stage prompts, every
 stage has fresh context, and a cold session can resume supported saved work from records.
@@ -251,8 +280,8 @@
 public distribution, and introduce AMC-on-AMC in separately scoped work. Cross-vendor
 feature calls remain a possibility, not a requirement of this edition.
 
-Claude reviews this Codex-authored draft; the maintainer approves the implementation plan
-and edition rule wording. Execute Step 0 before committing to the runtime design, then
-Steps 1–4, with Claude reviewing Codex-built changes. Step 5 belongs to the maintainer's
-demo/acceptance pass. Commits cite this plan and the step. Review, permission to implement,
-merge permission and acceptance remain distinct; this draft grants none of them.
+Claude reviews this draft, then the maintainer may authorise Step 0's probe work. The
+concrete design and charter approval at Step 0's exit precedes Steps 1–4; no further
+routine implementation approval is required within that scope. Claude reviews Codex-built
+changes. Step 5 is the maintainer's demo/acceptance pass. Commits cite this plan and step.
+Review, implementation authority, merge permission and acceptance remain distinct.
```
