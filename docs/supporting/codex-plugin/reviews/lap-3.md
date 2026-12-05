---
type: review
summary: Claude Opus 5.5 extra-high plan lap 3; 0 blocking and 0 minor findings remain.
status: review-ready
lap: 3
reviewer: claude
model: claude-opus-5-5
effort: xhigh
claude_session: 3e2977e5-f6d8-4554-bb91-d23b3a9ed317
verdict: ready
reviewed_hash: b5c5907b9893b62e1ef82867100ca0bfa39ec3fbcee1e3bcec6a33cd0aee74c2
---

# Claude lap 3

Date: 2026-11-04. CLI 2.1.318. Only the plan and review feedback were supplied, with
all file, shell and MCP tools disabled. The plan is preserved in
[lap-3-plan.md](lap-3-plan.md); line citations refer to that exact snapshot.
[The diff](lap-3-diff.md) records changes since the previous submitted plan.
The model and extra-high effort were verified as described in
[the transport record](lap-3-transport.md). Reviewer readiness is not maintainer approval.

## Prompt

````text
You are Claude Opus 5.5, the independent reviewer of this Codex-authored AMC plan. This is lap 3. Lap 2 resolved all eight lap-1 findings and left the two findings below. The user requests continued revision/review until ready, at extra-high effort; give your independent verdict, never readiness just to satisfy that request.

From lap 3 onward, AMC scopes review to the carried findings and the fix diff. Examine those two findings and the supplied diff; consult the numbered current plan only as needed to understand the changed behaviour. Do not re-open unrelated settled design choices or conduct a new full review. Report a new finding only if it is introduced by, or directly affects the correctness of, this diff. At most five new findings, no style/formatting or speculative features.

You receive only plan text, its revision diff and prior review findings. No repository source or other supporting documents are supplied and no tools are enabled. Do not claim you inspected those files. The user scope remains independent Codex edition, unchanged Claude plugin, saved-boundary takeover, reciprocal reviews and one-shot only after spec approval. Runtime implementation and live qualification remain later work.

For each current finding number 1 and 2 (L2-1 and L2-2), provide RESOLVED or NOT RESOLVED with evidence citing the actual revised plan line. Findings must cite docs/supporting/codex-plugin/plan.md. Return the supplied schema: resolved, findings and verdict. If any blocking finding remains, not ready; if only minor findings remain, ready with edits; if none, ready. Readiness does not authorize implementation or merge.

Earlier open findings (verbatim):

1. **L2-1** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:119` — One-shot waives its stops by setting `stops: []`, but the plan never limits that setting to the approved spec revision or says when it ends. If it persists, later guided runs lose the user's chosen stops (line 121), and a Codex-to-Claude takeover hands the unchanged Claude plugin an empty stop list beyond the recorded grant. **Fix:** Record the one-shot grant (spec revision, phases, merge policy and the prior stops) in the spec approval evidence, apply `stops: []` only under that grant, and restore the prior stops on completion, spec change or takeover unless the handoff explicitly records that the grant carries over.
2. **L2-2** **MINOR** — `docs/supporting/codex-plugin/plan.md:160` — Probe 5 covers model bindings for unstarted briefs, but not a merged Codex-built brief whose model/effort fields name Codex models, which the unchanged Claude validator will read after takeover. Line 82 forbids rewriting merged briefs and Claude's allowlist cannot change, so a rejection would leave no permitted fix and would not show up until Steps 3–4. **Fix:** Add a merged brief with Codex model/effort values to probe 5's fixtures, and if the unchanged Claude reader rejects it, settle a representation it accepts at the Step 0 design gate.

Fix diff:

--- lap-2-plan.md
+++ plan.md
@@ -115,12 +115,16 @@
 | One-shot | Interview, review and approve the spec, then run the remaining authorised stages/phases. | Save and start a fresh stage automatically; no routine clear/continue questions. |
 
 The spec defines phases (RULE-6); each later plan splits one phase into waves (RULE-7).
-One-shot spec approval explicitly covers all those phases through local merge and sets
-`stops: []`, waiving routine plan, brief-set, wave and merge approvals. It preserves review
-and all checks. A selected subset or different merge policy must be recorded explicitly;
-publishing is never implied. Guided mode retains the chosen stops. Both stop for required
-decisions, scope changes, blockers, usage and dirty-work conflicts. Spec changes require
-spec review/approval again. Silence or elapsed time never means approval.
+One-shot spec approval records a grant: approved spec revision, authorised phases, local
+merge policy and the user's chosen stops. Its Codex-only settings overlay supplies effective
+`stops: []`, waiving routine plan, brief-set, wave and merge approvals while preserving
+reviews/checks. Shared `amc.json.stops` stays unchanged. Before each stage, validate the
+grant against the current spec and phase. Completion, spec change, guided-mode selection
+or host takeover deactivates it, immediately restoring the shared stops; an interrupted
+one-shot resumes only after revalidating that same grant. Never carry it to Claude implicitly.
+A subset or different merge policy must be explicitly approved; publishing is never implied.
+Both modes still stop for scope changes, blockers, usage and dirty-work conflicts. Spec
+changes require spec review/approval again. Silence or elapsed time never means approval.
 
 Starting a fresh thread through app-server is documented and exists in the installed
 0.166.0 schema. Direct self-clearing from a plugin has not been proved. A fresh worker
@@ -157,9 +161,11 @@
    session identity, usage and read-only evidence access with a synthetic document/diff.
    Check actual tools and customizations, not just auto-approval flags. Do not assume
    `--bare` retains the current authentication route. No auth secrets enter records.
-5. **Interchange:** hand-author minimal candidate settings, sidecar, handoff, model bindings
-   and provider-tagged review records, then exercise the unchanged Claude validators and
-   status reader. No completed Codex edition is required here. Define target preparation
+5. **Interchange:** hand-author candidate settings, sidecar, handoff, provider-tagged reviews
+   and both unstarted and merged briefs with Codex model/effort values. Check the unchanged
+   Claude validators/status reader with target roles and historical allowlist entries;
+   resolve any rejection at the design gate without rewriting merged briefs. No completed
+   Codex edition is required here. Define target preparation
    from those results; prove actual cross-edition resume in Steps 3–4. In-flight worktree
    takeover remains excluded.
 6. **Usage:** inspect available Codex rate-limit readings and parent/child events, plus
@@ -238,7 +244,8 @@
 Use the copied/adapted test suite and focused integration fixtures for the new contracts:
 package relocation; malformed/refused reviews; two-lap finding carryover; recorded approval;
 fresh-stage history; pending question; interrupted transition; dirty-work preservation;
-provider attribution; unknown/stale readings; saved-stop takeover in both directions.
+provider attribution; unknown/stale readings; saved-stop takeover in both directions;
+one-shot grant expiry, same-grant resume and unchanged shared stops after mode/host changes.
 Retain failed probe evidence. Record versions and remaining unsupported behaviours in the
 Codex edition's instructions and risk questions; leave Claude's release records untouched.
 

Numbered current plan for the affected context:

   1 | ---
   2 | type: plan
   3 | summary: Draft independent Codex plugin, durable shared records and automatic stage transitions; compare demos before extracting common code.
   4 | status: draft
   5 | ---
   6 | 
   7 | # Independent Codex edition of AMC
   8 | 
   9 | Revised 2026-11-04 against `main` at `a66aa4df3c6da828f5959b27de6f190b92a39170`.
  10 | Scope comes from [intake.md](intake.md); findings and probe limits are in
  11 | [evidence.md](evidence.md). This replaces [plan-initial.md](plan-initial.md).
  12 | Planning only; implementation approval is pending. Review history, exact input snapshots
  13 | and findings are in `reviews/`; revisions are mapped in [changes.md](changes.md).
  14 | 
  15 | ## Purpose and agreed scope
  16 | 
  17 | AMC supplies the documentation and context discipline that a developer may lack time to
  18 | maintain manually. Decisions must survive a new conversation, a different model and a
  19 | vendor change. Common work must leave comparable, queryable records. Identical host
  20 | features, interfaces and implementation are not requirements.
  21 | 
  22 | - Create a separate Codex plugin by copying and adapting the current Claude plugin.
  23 |   Leave the existing Claude plugin, its charter and its tests unchanged.
  24 | - Claude builds, Codex reviews; Codex builds, Claude reviews, for documents and code.
  25 | - Support guided stage stops and one-shot execution after explicit spec approval.
  26 |   Both modes start every stage with fresh context reconstructed from committed records.
  27 | - Support vendor takeover at clean stage boundaries and saved usage stops. Taking over
  28 |   a running builder or an unfinished brief worktree is outside this iteration (Q3).
  29 | - Preserve shared document conventions and decision history from the outset. Extract
  30 |   shared implementation only after the maintainer has demonstrated both editions.
  31 | - Inventory OpenAI capabilities now; choose optional additions after the core demo (Q4).
  32 |   Do not recreate Claude artifacts or design tools. Saved project designs remain inputs.
  33 | - Local Linux use first. Keep the package relocatable for later marketplace/open-source
  34 |   distribution. Publishing, licensing choices, a common-core refactor and AMC building
  35 |   itself are later work, not hidden steps in this implementation.
  36 | 
  37 | ## Proposed package boundary
  38 | 
  39 | The existing repository root stays the Claude plugin root. Add a self-contained `codex/`:
  40 | 
  41 | ```text
  42 | codex/
  43 |   plugin.json
  44 |   CHARTER.md, GLOSSARY.md, defaults.json
  45 |   skills/<command>/SKILL.md
  46 |   agents/                         focused role instructions; loading proved in Step 0
  47 |   reference/host-codex.md
  48 |   reference/session.md, stage-common.md, settings.md, stages/, risk-questions.md
  49 |   templates/, schemas/, scripts/, tests/
  50 |   demo/                           only helpers required for Codex runs and comparison
  51 | ```
  52 | 
  53 | Everything needed at runtime stays inside that root. No symlinks to the parent, shared
  54 | runtime imports, global policy edits or generated common-core packaging layer.
  55 | Copy only relevant plugin material, with the source revision recorded; do not copy Git
  56 | metadata, historical run archives or unrelated supporting records. The package may retain
  57 | the AMC name because the two hosts install separate roots; actual discovery is a probe.
  58 | Put installation and Codex development instructions inside `codex/`. Its charter needs
  59 | maintainer-approved wording; the original charter remains authoritative for the original
  60 | plugin. Proposed rule adaptations are reviewed before this separate edition is built.
  61 | The nested layout passed a local stub inventory check; Step 0 also tests installation.
  62 | If installed discovery conflicts, stop and propose a separate sibling checkout/package
  63 | root, leaving the Claude root intact; do not silently relocate either edition.
  64 | 
  65 | ## Record compatibility and takeover contract (RULE-14, RULE-18, RULE-22, RULE-33)
  66 | 
  67 | Keep existing paths, frontmatter meanings, phase/wave order, document limits, stable finding
  68 | ids, review history, approval evidence and commit-to-brief links. Keep the interview verbatim,
  69 | including unsolicited steering and corrections. Separate product requirements and decisions
  70 | from host execution details. Store enough current state to resume without conversation logs.
  71 | 
  72 | The existing Claude reader rejects unknown `amc.json` keys. Do not add a provider key and
  73 | call that compatible. Step 0 tests candidate records; Steps 3–4 prove complete interchange:
  74 | 
  75 | - Keep shared `amc.json` valid for both readers; put Codex-only settings in `amc-codex.json`.
  76 | - The Codex edition supplies one deterministic transition command for either direction,
  77 |   executable without a source-host model call. The user selects the target; the command
  78 |   uses its recorded role/model/effort settings or explicit overrides, never guessed model
  79 |   equivalences. Record the bindings used, including when source-host quota is exhausted.
  80 | - Under the common run lock, verify the supported checkpoint and spec/phase revisions,
  81 |   then prepare target-compatible `amc.json`, unstarted brief model/effort fields and AMC's
  82 |   project-guidance section. Retain historical model names in validation allowlists; never
  83 |   rewrite merged briefs or product decisions. Record authority and before/after bindings.
  84 | - Commit `docs/supporting/handoff.md` with source/target host, plugin versions, pre-transition
  85 |   commit, completed/remaining work, changed files and next native command. Its commit is
  86 |   the new checkpoint. Preserve the prior handoff in Git history. Validate the target's
  87 |   settings/status and clean state, then release the lock; a failed transition cannot launch
  88 |   a stage and leaves an explicit recovery record, without discarding user work.
  89 | - For Codex-to-Claude, this command prepares the existing branch/documents/markers and
  90 |   emits the normal Claude stage command. Claude need not interpret the Codex sidecar or
  91 |   a new resume protocol; its native stage-clear prompts remain. Incoming Codex resumes
  92 |   the same common state. Product-scope changes still follow RULE-16.
  93 | - Preserve old Codex review records as Codex's; new Claude reviews identify Claude. The
  94 |   next review uses the provider opposite the active builder. Do not rerun completed work
  95 |   merely because the host changed, or count a historical review as a new review. Keep the
  96 |   JSON reply schema unchanged; add identity to Markdown frontmatter (`reviewer`,
  97 |   `claude_session`) and its body. Existing readers accept those keys; verify full resume.
  98 |   Switching hosts does not waive opposite-provider review or its availability/usage gate.
  99 | - A transferable checkpoint has no active workers, a coherent committed state, a released
 100 |   run lock and an unambiguous next action. A saved usage stop with an unfinished brief
 101 |   worktree remains resumable by its original host, but is not a cross-host checkpoint yet.
 102 |   Save that work and explain the remaining boundary; never discard or reset it to switch.
 103 | - Read relevant document summaries first, then only the records needed for the next action.
 104 |   A cold-session explanation of a decision must not require ingesting the source tree.
 105 | 
 106 | Bidirectional takeover is an acceptance requirement, not an assumed benefit of Markdown.
 107 | If existing readers cannot consume a proposed format, change the Codex format/transition
 108 | design. Do not modify the Claude plugin to make the test pass.
 109 | 
 110 | ## Execution modes (RULE-4, RULE-13, RULE-16, RULE-27, RULE-33)
 111 | 
 112 | | Mode | User interaction | Context transition |
 113 | |---|---|---|
 114 | | Guided | Stop at each stage; existing configurable approval stops still apply. | Save a handoff; start a verified fresh chat, automatically or by the user opening a new session with the supplied command. Continuing in the same chat does not qualify. |
 115 | | One-shot | Interview, review and approve the spec, then run the remaining authorised stages/phases. | Save and start a fresh stage automatically; no routine clear/continue questions. |
 116 | 
 117 | The spec defines phases (RULE-6); each later plan splits one phase into waves (RULE-7).
 118 | One-shot spec approval records a grant: approved spec revision, authorised phases, local
 119 | merge policy and the user's chosen stops. Its Codex-only settings overlay supplies effective
 120 | `stops: []`, waiving routine plan, brief-set, wave and merge approvals while preserving
 121 | reviews/checks. Shared `amc.json.stops` stays unchanged. Before each stage, validate the
 122 | grant against the current spec and phase. Completion, spec change, guided-mode selection
 123 | or host takeover deactivates it, immediately restoring the shared stops; an interrupted
 124 | one-shot resumes only after revalidating that same grant. Never carry it to Claude implicitly.
 125 | A subset or different merge policy must be explicitly approved; publishing is never implied.
 126 | Both modes still stop for scope changes, blockers, usage and dirty-work conflicts. Spec
 127 | changes require spec review/approval again. Silence or elapsed time never means approval.
 128 | 
 129 | Starting a fresh thread through app-server is documented and exists in the installed
 130 | 0.166.0 schema. Direct self-clearing from a plugin has not been proved. A fresh worker
 131 | inside an ever-growing parent conversation does not meet the stage-context requirement.
 132 | Use the simplest verified native transition first. If the host cannot perform it from a
 133 | plugin, use a small deterministic local controller around supported Codex sessions. It
 134 | passes a checkpoint and bounded instructions, streams visible progress and surfaces user
 135 | decisions. It must not become a second model orchestrator or hide work in background stages.
 136 | Prove the selected path before implementing the remainder. Manual continuation alone does
 137 | not satisfy one-shot mode; compaction/resume/fork are not evidence of fresh context.
 138 | One-shot invokes the same `pbbm` phase chain as guided execution, repeating it only for
 139 | authorised spec phases. The transition controller supplies fresh sessions to that chain;
 140 | it does not implement a second set of stage procedures.
 141 | 
 142 | ## Step 0: prove contracts and settle edition rules (RULE-20, RULE-21, RULE-30)
 143 | 
 144 | After approval of the probe work, use disposable local repositories and bounded prompts.
 145 | Record commands, prompts, sanitized replies, exact versions and failed attempts under
 146 | `docs/supporting/codex-plugin/probes/`; replace scratch paths with `<review-dir>`.
 147 | 
 148 | 1. **Packaging:** use a disposable minimal plugin with one inert skill to prove loading,
 149 |    arguments, explicit-only use and installed-cache paths without its source path. Put
 150 |    that stub under a temporary Claude-plugin copy and test validation/install/inventory
 151 |    isolation. All eight real commands are qualified in Step 4, after they exist.
 152 | 2. **Fresh stages:** test any model-callable native transition first. Otherwise test a
 153 |    minimal native session/app-server controller: separate thread ids, no previous-stage
 154 |    message history or private sentinel, correct plugin/project instructions and bounded
 155 |    checkpoint input. Observe actual requests/history, not just a model's claim to forget.
 156 |    Test progress visibility, a pending user question, interruption and the next stage.
 157 | 3. **Roles:** prove writer/checker/builder/scout dispatch, explicit model/effort selection,
 158 |    bounded hand-ins, concurrency, worktree cwd, follow-up and cleanup. Explicitly request
 159 |    delegation in the Codex instructions; do not assume Claude agent files register roles.
 160 | 4. **Claude review:** verify subscription-compatible `claude -p` structured replies,
 161 |    session identity, usage and read-only evidence access with a synthetic document/diff.
 162 |    Check actual tools and customizations, not just auto-approval flags. Do not assume
 163 |    `--bare` retains the current authentication route. No auth secrets enter records.
 164 | 5. **Interchange:** hand-author candidate settings, sidecar, handoff, provider-tagged reviews
 165 |    and both unstarted and merged briefs with Codex model/effort values. Check the unchanged
 166 |    Claude validators/status reader with target roles and historical allowlist entries;
 167 |    resolve any rejection at the design gate without rewriting merged briefs. No completed
 168 |    Codex edition is required here. Define target preparation
 169 |    from those results; prove actual cross-edition resume in Steps 3–4. In-flight worktree
 170 |    takeover remains excluded.
 171 | 6. **Usage:** inspect available Codex rate-limit readings and parent/child events, plus
 172 |    Claude reviewer usage. Document missing windows and freshness. Do not infer account
 173 |    percentages from token counts or require an idle Claude chat to supply telemetry.
 174 | 
 175 | Prepare exact Codex charter wording for the maintainer, retaining rule ids where meanings
 176 | carry over. Cover roles/reviewer (1/3 and dependent rules), approval/one-shot (4/13/33),
 177 | fresh context (27), progress (28), models (31), usage (32), optional design (34), project
 178 | guidance (35), development review (25), and the original host exclusions. The user's role
 179 | decision is settled; the wording must accurately encode it without changing the root charter.
 180 | 
 181 | Exit: bounded probe evidence, a concrete continuation/transition design and exact proposed
 182 | Codex rule wording. Before Step 1, Claude reviews those outputs and the maintainer approves
 183 | the resulting implementation scope, even if the probes pass. Probe approval alone is not
 184 | build approval. This is one concrete design gate, not repeated permission at each later step.
 185 | 
 186 | ## Step 1: create the independent package (RULE-1, RULE-14, RULE-21)
 187 | 
 188 | Copy the baseline into the agreed boundary, including its existing fixes and relevant
 189 | tests. Add the manifest, approved edition rules, installation instructions and origin
 190 | revision. Adapt paths and command spelling in the copy only. Preserve all eight commands
 191 | (intake, spec, plan, briefs, build, merge, pbbm, settings) and their stage semantics.
 192 | Check root Claude file hashes against the baseline. The package must work without parent
 193 | files or machine-specific paths; installation/refresh/removal must not change global policy.
 194 | 
 195 | ## Step 2: adapt orchestration and review (RULE-2, RULE-9, RULE-11, RULE-12)
 196 | 
 197 | - Implement Codex host actions and role instructions using Step 0's verified interfaces.
 198 |   Retain small orchestrator context, focused writers/builders, pre-review checks, bounded
 199 |   fix loops, stable findings and the v1.4 full-check/recheck distinction.
 200 | - Implement Claude review transport in the copy. Keep the existing finding schema;
 201 |   validate the structured result, preserve prompt/reply and carry findings between laps.
 202 |   Record provider, model, session and reviewed base/head revisions honestly.
 203 | - Supply precomputed diffs to a Read-only reviewer when required. Missing/refused output,
 204 |   schema errors, failed authentication and transport failures never count as a passing lap.
 205 |   Stop if the opposite provider is unavailable; there is no self-review fallback.
 206 | - Keep AMC-created worktrees based on the phase branch, file-scope checks, per-brief tests,
 207 |   integration checks and merge ordering. Budget only the batch actually dispatched.
 208 | - Adapt project `AGENTS.md` guidance without replacing the owner's instructions. Retain
 209 |   existing `CLAUDE.md` pointers on takeover; Codex needs no invented `CODEX.md`.
 210 | - Preserve shared product documents and legacy evidence; implement the proved host-binding
 211 |   transition and the Codex settings file, including the recorded takeover authority.
 212 | 
 213 | Exit: documents and code traverse Codex build/check and Claude review; records explain the
 214 | result in the same places as the original plugin without attributing Claude work to Codex.
 215 | 
 216 | ## Step 3: implement stage transitions, resume and usage (RULE-27, RULE-32, RULE-33)
 217 | 
 218 | Implement both modes using the contract from Step 0. A controller, if required, uses Python
 219 | stdlib and supported native process/protocol interfaces; keep lifecycle choices deterministic.
 220 | It must carry host approvals and questions to the user rather than answer them on their
 221 | behalf. Use normal sandbox/approval policy; never bypass it to achieve unattended execution.
 222 | 
 223 | Before transitioning, persist results and authorization, verify state, stop workers and
 224 | hand off the lock so two stages cannot run concurrently. Release/reacquire and revalidate
 225 | where necessary. A crash between save and launch must resume from the saved checkpoint
 226 | without repeating committed stage work. Preserve dirty files on within-host interruption.
 227 | Prove both directions of cross-host takeover at the supported saved boundaries.
 228 | 
 229 | Attribute usage by provider, role, model and stage: Codex now orchestrates/builds, Claude
 230 | reviews. Avoid cumulative-event double counting and retain transcripts outside committed
 231 | records with their existing secret protections. Use available account readings, timestamps
 232 | and explicit unknowns. Preserve the current warn-once/continue policy for unknown windows
 233 | unless the maintainer changes it; distinguish an unknown reading from an actual usage stop.
 234 | Do not claim Claude's detailed context-source estimates exist for Codex until measured.
 235 | The unchanged Claude usage reader is provider-specific; do not promise that it attributes
 236 | the earlier Codex-host period correctly. Preserve provenance and use the Codex audit for
 237 | combined reporting, with any unsupported historical attribution explicitly unknown.
 238 | 
 239 | Exit: an approved spec can reach local completion without routine stage prompts, every
 240 | stage has fresh context, and a cold session can resume supported saved work from records.
 241 | 
 242 | ## Step 4: qualify the core and document host offerings (RULE-20, RULE-29, RULE-30)
 243 | 
 244 | Use the copied/adapted test suite and focused integration fixtures for the new contracts:
 245 | package relocation; malformed/refused reviews; two-lap finding carryover; recorded approval;
 246 | fresh-stage history; pending question; interrupted transition; dirty-work preservation;
 247 | provider attribution; unknown/stale readings; saved-stop takeover in both directions;
 248 | one-shot grant expiry, same-grant resume and unchanged shared stops after mode/host changes.
 249 | Retain failed probe evidence. Record versions and remaining unsupported behaviours in the
 250 | Codex edition's instructions and risk questions; leave Claude's release records untouched.
 251 | 
 252 | Re-run the unchanged root suite and Claude manifest/inventory checks after adding the
 253 | package, as regression evidence. Verify the installed Codex command inventory independently.
 254 | Inventory native OpenAI offerings, host availability and possible AMC uses in a short
 255 | document. Image generation and other optional additions remain deferred until after demos.
 256 | 
 257 | ## Step 5: maintainer demos and acceptance (RULE-18, RULE-19, RULE-26)
 258 | 
 259 | First qualify one small disposable phase with dependent/independent briefs, a review fix,
 260 | a guided stop, one-shot continuation and a saved takeover. Then the maintainer runs the
 261 | project-t demo separately on each edition. Do not reset or alter `../project-t` as a planning
 262 | side effect. Record plugin/runtime versions, input, settings, run ids and differences so
 263 | the comparison is interpretable; model outputs and vendor UI need not be identical.
 264 | 
 265 | Acceptance covers:
 266 | 
 267 | - The app meets its approved spec, judged by the maintainer; tests alone are insufficient.
 268 | - Decisions, review findings, mitigations, exact approvals and accepted limitations can be
 269 |   traced to changes. An unannounced question is answered in a fresh session from documents
 270 |   alone, including the relevant glossary term, without a codebase-wide read.
 271 | - Guided and one-shot behaviour match the selected mode. Each stage starts fresh, spec
 272 |   approval is present, required blockers surface, and saved work survives interruption.
 273 | - Either vendor can continue a supported checkpoint without repeating completed work.
 274 |   Both editions identify the actual builders/reviewers and preserve historical evidence.
 275 | - Compare per-stage context, calls, repeated reads, review laps and user interventions.
 276 |   Separate cached input, fresh input, output and estimated costs; do not treat aggregate
 277 |   context rereads as unique tokens or compare different workloads as a controlled benchmark.
 278 | 
 279 | Both successful demos and maintainer acceptance precede shared-code extraction. Keep the
 280 | failed runs and unresolved limitations; a green test suite is not demonstration acceptance.
 281 | 
 282 | ## Later work and review order
 283 | 
 284 | After acceptance, plan common offerings under a shared folder and vendor-specific skill
 285 | parts under their respective folders, using demonstrated overlap to draw the boundary.
 286 | Add project-start host selection based on actual offerings, choose native niceties, prepare
 287 | public distribution, and introduce AMC-on-AMC in separately scoped work. Cross-vendor
 288 | feature calls remain a possibility, not a requirement of this edition.
 289 | 
 290 | Claude reviews this draft, then the maintainer may authorise Step 0's probe work. The
 291 | concrete design and charter approval at Step 0's exit precedes Steps 1–4; no further
 292 | routine implementation approval is required within that scope. Claude reviews Codex-built
 293 | changes. Step 5 is the maintainer's demo/acceptance pass. Commits cite this plan and step.
 294 | Review, implementation authority, merge permission and acceptance remain distinct.
````

## Reply

```json
{
  "verdict": "ready",
  "resolved": [
    {
      "finding": 1,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:118-124 records a grant (spec revision, phases, merge policy, chosen stops), applies stops: [] only via the Codex-only overlay while shared amc.json.stops stays unchanged, revalidates the grant before each stage and on resume, ends it on completion, spec change, guided-mode selection or host takeover, and line 248 adds tests for it."
    },
    {
      "finding": 2,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:164-167 adds both unstarted and merged briefs with Codex model/effort values to probe 5, checks them with the unchanged Claude validators/status reader, and resolves any rejection at the design gate without rewriting merged briefs."
    }
  ],
  "findings": []
}
```

## Open findings

None.
