---
type: review
summary: Claude Opus 5.5 extra-high plan lap 2; 1 blocking and 1 minor findings remain.
status: findings-open
lap: 2
reviewer: claude
model: claude-opus-5-5
effort: xhigh
claude_session: 9a37f5e4-aba6-47e0-b083-1bcde91195e0
verdict: not ready
reviewed_hash: dc7fc5c65d1028db57d7932bfe49ae8c07c1fafdfbfbcd9e33672d1c045780f7
---

# Claude lap 2

Date: 2026-11-04. CLI 2.1.318. Only the plan and review feedback were supplied, with
all file, shell and MCP tools disabled. The plan is preserved in
[lap-2-plan.md](lap-2-plan.md); line citations refer to that exact snapshot.
[The diff](lap-2-diff.md) records changes since the previous submitted plan.
The model and extra-high effort were verified as described in
[the transport record](lap-2-transport.md). Reviewer readiness is not maintainer approval.

## Prompt

````text
You are Claude Opus 5.5, independent reviewer of a Codex-authored AMC implementation plan. This is lap 2, following your earlier plan-only review. The user requested investigation, plan revisions and repeated independent reviews until ready, with extra-high effort. Do not assume the edits are correct or change your verdict to satisfy that request.

You receive only the revised plan and the earlier review findings below. No repository source, intake, other supporting documents, credentials or tools are available. Locally investigated facts summarized inside the plan are the author's evidence, not files you inspected. Review the full revised plan for consistency, ability to implement, scope, authority, bounded complexity and preservation of auditability. The charter semantics made explicit in the plan are that the spec defines phases; each phase plan splits its phase into waves/briefs. Do not invent requirements outside the accepted scope stated in the plan. Probe targets need not already be implemented if the plan resolves them before depending on them.

For each of the eight prior findings, use its current numbered position (1 through 8) in resolved with RESOLVED or NOT RESOLVED and evidence citing the revised plan's actual line. A mixed finding may be resolved by correcting its false premise plus fixing its valid concern; explain why. Report at most five new findings, limited to concrete behaviour-changing gaps (BLOCKING) or actionable minor omissions (MINOR). No style, line-wrapping or speculative future-feature requests. If any blocking finding remains, verdict not ready; if only minor findings remain, ready with edits; if none remain, ready. Do not equate reviewer readiness with maintainer implementation approval.

Return only the structured object matching the supplied schema. Finding file is docs/supporting/codex-plugin/plan.md. The numbered text below reproduces the current file; line prefixes are not part of it.

Earlier open findings (verbatim):

1. **L1-1** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:137` — Step 0 asks for things that only exist after later steps. Probe 5 hands 'each edition' the other's saved fixtures, and probe 1 (line 122) loads 'all eight skills', but the package is created in Step 1 and the handoff and sidecar formats are designed in Steps 2–3. An agent cannot finish Step 0 as written, and the full two-way proof already sits at line 195. **Fix:** Narrow Step 0 to a minimal stub package plus hand-written fixtures: shared amc.json, a candidate sidecar file and a candidate handoff, each run through the unchanged Claude reader. Then say explicitly that full edition-to-edition interchange is proved in Steps 3–4.
2. **L1-2** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:75` — The plan does not say who performs a Codex-to-Claude takeover. The unchanged Claude plugin has no takeover step, cannot read a new handoff file and may reject or misuse approved brief model fields that name Codex models. As written, 'bind roles explicitly at takeover' only works in the Claude-to-Codex direction. **Fix:** Make the Codex edition prepare the outbound handoff: it rewrites settings and brief model fields into values the unchanged Claude plugin accepts, records the authority and original values, and confines the Claude-side resume to existing Claude commands and records. Also name the file location of the handoff record from line 74.
3. **L1-3** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:100` — One-shot is chosen at spec approval, but phases are only defined later, at the plan stage, so 'records which phases … are authorised' cannot be concrete when the user approves. The plan also never says whether the plan and brief approval stops are waived in one-shot (line 97 only keeps them for guided mode). **Fix:** Define the one-shot approval to cover all phases of the plan derived from the approved spec, through local merge. Record which configurable approval stops it waives, and require a stop if the generated plan goes beyond the approved spec.
4. **L1-4** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:150` — There are three separate approvals (probe work at line 118, rule wording, implementation plan), but the plan never says whether a successful Step 0 lets the agent go straight to Step 1. The continuation design picked in Step 0, possibly a local controller, is the main runtime commitment, yet nothing requires anyone to review or approve it. **Fix:** Add an explicit gate after Step 0: the probe evidence and the chosen continuation design get Claude review and maintainer approval, together with the charter wording, before Step 1 starts, even when every probe succeeds.
5. **L1-5** **MINOR** — `docs/supporting/codex-plugin/plan.md:97` — Guided mode allows 'explicit user continuation', but if that happens in the same chat it breaks line 25's requirement that every stage starts with fresh context. **Fix:** Define 'explicit user continuation' as the user opening a new session with a supplied resume command, and say that continuing in the same conversation does not count.
6. **L1-6** **MINOR** — `docs/supporting/codex-plugin/plan.md:38` — `codex/` sits inside the Claude plugin root, so it could be installed with the Claude plugin or trip root inventory tests. Claude's tests are frozen, so a failure would have no fix within the plan. This needs checking, not assuming. **Fix:** Add to probe 1 a check that the Claude plugin's install, manifest and inventory checks ignore `codex/`, and name a fallback location if they don't.
7. **L1-7** **MINOR** — `docs/supporting/codex-plugin/plan.md:79` — Review records written by Claude must identify Claude, but the plan doesn't check whether the existing review-record or finding schema can carry a provider field without the unchanged Claude reader rejecting it. That is the same risk the plan already flags for amc.json keys. **Fix:** Add review-record provider attribution to the Step 0 interchange probe, and choose a representation the unchanged Claude reader accepts.
8. **L1-8** **MINOR** — `docs/supporting/codex-plugin/plan.md:159` — `pbbm` keeps its chaining semantics while one-shot adds a second way to run stages automatically, and the plan never says how the two relate. That risks two divergent orchestration paths. **Fix:** State that one-shot means spec approval followed by `pbbm` (or its stages) using the proved fresh-context transitions, so both share one chaining mechanism.

Revised plan:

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
 118 | One-shot spec approval explicitly covers all those phases through local merge and sets
 119 | `stops: []`, waiving routine plan, brief-set, wave and merge approvals. It preserves review
 120 | and all checks. A selected subset or different merge policy must be recorded explicitly;
 121 | publishing is never implied. Guided mode retains the chosen stops. Both stop for required
 122 | decisions, scope changes, blockers, usage and dirty-work conflicts. Spec changes require
 123 | spec review/approval again. Silence or elapsed time never means approval.
 124 | 
 125 | Starting a fresh thread through app-server is documented and exists in the installed
 126 | 0.166.0 schema. Direct self-clearing from a plugin has not been proved. A fresh worker
 127 | inside an ever-growing parent conversation does not meet the stage-context requirement.
 128 | Use the simplest verified native transition first. If the host cannot perform it from a
 129 | plugin, use a small deterministic local controller around supported Codex sessions. It
 130 | passes a checkpoint and bounded instructions, streams visible progress and surfaces user
 131 | decisions. It must not become a second model orchestrator or hide work in background stages.
 132 | Prove the selected path before implementing the remainder. Manual continuation alone does
 133 | not satisfy one-shot mode; compaction/resume/fork are not evidence of fresh context.
 134 | One-shot invokes the same `pbbm` phase chain as guided execution, repeating it only for
 135 | authorised spec phases. The transition controller supplies fresh sessions to that chain;
 136 | it does not implement a second set of stage procedures.
 137 | 
 138 | ## Step 0: prove contracts and settle edition rules (RULE-20, RULE-21, RULE-30)
 139 | 
 140 | After approval of the probe work, use disposable local repositories and bounded prompts.
 141 | Record commands, prompts, sanitized replies, exact versions and failed attempts under
 142 | `docs/supporting/codex-plugin/probes/`; replace scratch paths with `<review-dir>`.
 143 | 
 144 | 1. **Packaging:** use a disposable minimal plugin with one inert skill to prove loading,
 145 |    arguments, explicit-only use and installed-cache paths without its source path. Put
 146 |    that stub under a temporary Claude-plugin copy and test validation/install/inventory
 147 |    isolation. All eight real commands are qualified in Step 4, after they exist.
 148 | 2. **Fresh stages:** test any model-callable native transition first. Otherwise test a
 149 |    minimal native session/app-server controller: separate thread ids, no previous-stage
 150 |    message history or private sentinel, correct plugin/project instructions and bounded
 151 |    checkpoint input. Observe actual requests/history, not just a model's claim to forget.
 152 |    Test progress visibility, a pending user question, interruption and the next stage.
 153 | 3. **Roles:** prove writer/checker/builder/scout dispatch, explicit model/effort selection,
 154 |    bounded hand-ins, concurrency, worktree cwd, follow-up and cleanup. Explicitly request
 155 |    delegation in the Codex instructions; do not assume Claude agent files register roles.
 156 | 4. **Claude review:** verify subscription-compatible `claude -p` structured replies,
 157 |    session identity, usage and read-only evidence access with a synthetic document/diff.
 158 |    Check actual tools and customizations, not just auto-approval flags. Do not assume
 159 |    `--bare` retains the current authentication route. No auth secrets enter records.
 160 | 5. **Interchange:** hand-author minimal candidate settings, sidecar, handoff, model bindings
 161 |    and provider-tagged review records, then exercise the unchanged Claude validators and
 162 |    status reader. No completed Codex edition is required here. Define target preparation
 163 |    from those results; prove actual cross-edition resume in Steps 3–4. In-flight worktree
 164 |    takeover remains excluded.
 165 | 6. **Usage:** inspect available Codex rate-limit readings and parent/child events, plus
 166 |    Claude reviewer usage. Document missing windows and freshness. Do not infer account
 167 |    percentages from token counts or require an idle Claude chat to supply telemetry.
 168 | 
 169 | Prepare exact Codex charter wording for the maintainer, retaining rule ids where meanings
 170 | carry over. Cover roles/reviewer (1/3 and dependent rules), approval/one-shot (4/13/33),
 171 | fresh context (27), progress (28), models (31), usage (32), optional design (34), project
 172 | guidance (35), development review (25), and the original host exclusions. The user's role
 173 | decision is settled; the wording must accurately encode it without changing the root charter.
 174 | 
 175 | Exit: bounded probe evidence, a concrete continuation/transition design and exact proposed
 176 | Codex rule wording. Before Step 1, Claude reviews those outputs and the maintainer approves
 177 | the resulting implementation scope, even if the probes pass. Probe approval alone is not
 178 | build approval. This is one concrete design gate, not repeated permission at each later step.
 179 | 
 180 | ## Step 1: create the independent package (RULE-1, RULE-14, RULE-21)
 181 | 
 182 | Copy the baseline into the agreed boundary, including its existing fixes and relevant
 183 | tests. Add the manifest, approved edition rules, installation instructions and origin
 184 | revision. Adapt paths and command spelling in the copy only. Preserve all eight commands
 185 | (intake, spec, plan, briefs, build, merge, pbbm, settings) and their stage semantics.
 186 | Check root Claude file hashes against the baseline. The package must work without parent
 187 | files or machine-specific paths; installation/refresh/removal must not change global policy.
 188 | 
 189 | ## Step 2: adapt orchestration and review (RULE-2, RULE-9, RULE-11, RULE-12)
 190 | 
 191 | - Implement Codex host actions and role instructions using Step 0's verified interfaces.
 192 |   Retain small orchestrator context, focused writers/builders, pre-review checks, bounded
 193 |   fix loops, stable findings and the v1.4 full-check/recheck distinction.
 194 | - Implement Claude review transport in the copy. Keep the existing finding schema;
 195 |   validate the structured result, preserve prompt/reply and carry findings between laps.
 196 |   Record provider, model, session and reviewed base/head revisions honestly.
 197 | - Supply precomputed diffs to a Read-only reviewer when required. Missing/refused output,
 198 |   schema errors, failed authentication and transport failures never count as a passing lap.
 199 |   Stop if the opposite provider is unavailable; there is no self-review fallback.
 200 | - Keep AMC-created worktrees based on the phase branch, file-scope checks, per-brief tests,
 201 |   integration checks and merge ordering. Budget only the batch actually dispatched.
 202 | - Adapt project `AGENTS.md` guidance without replacing the owner's instructions. Retain
 203 |   existing `CLAUDE.md` pointers on takeover; Codex needs no invented `CODEX.md`.
 204 | - Preserve shared product documents and legacy evidence; implement the proved host-binding
 205 |   transition and the Codex settings file, including the recorded takeover authority.
 206 | 
 207 | Exit: documents and code traverse Codex build/check and Claude review; records explain the
 208 | result in the same places as the original plugin without attributing Claude work to Codex.
 209 | 
 210 | ## Step 3: implement stage transitions, resume and usage (RULE-27, RULE-32, RULE-33)
 211 | 
 212 | Implement both modes using the contract from Step 0. A controller, if required, uses Python
 213 | stdlib and supported native process/protocol interfaces; keep lifecycle choices deterministic.
 214 | It must carry host approvals and questions to the user rather than answer them on their
 215 | behalf. Use normal sandbox/approval policy; never bypass it to achieve unattended execution.
 216 | 
 217 | Before transitioning, persist results and authorization, verify state, stop workers and
 218 | hand off the lock so two stages cannot run concurrently. Release/reacquire and revalidate
 219 | where necessary. A crash between save and launch must resume from the saved checkpoint
 220 | without repeating committed stage work. Preserve dirty files on within-host interruption.
 221 | Prove both directions of cross-host takeover at the supported saved boundaries.
 222 | 
 223 | Attribute usage by provider, role, model and stage: Codex now orchestrates/builds, Claude
 224 | reviews. Avoid cumulative-event double counting and retain transcripts outside committed
 225 | records with their existing secret protections. Use available account readings, timestamps
 226 | and explicit unknowns. Preserve the current warn-once/continue policy for unknown windows
 227 | unless the maintainer changes it; distinguish an unknown reading from an actual usage stop.
 228 | Do not claim Claude's detailed context-source estimates exist for Codex until measured.
 229 | The unchanged Claude usage reader is provider-specific; do not promise that it attributes
 230 | the earlier Codex-host period correctly. Preserve provenance and use the Codex audit for
 231 | combined reporting, with any unsupported historical attribution explicitly unknown.
 232 | 
 233 | Exit: an approved spec can reach local completion without routine stage prompts, every
 234 | stage has fresh context, and a cold session can resume supported saved work from records.
 235 | 
 236 | ## Step 4: qualify the core and document host offerings (RULE-20, RULE-29, RULE-30)
 237 | 
 238 | Use the copied/adapted test suite and focused integration fixtures for the new contracts:
 239 | package relocation; malformed/refused reviews; two-lap finding carryover; recorded approval;
 240 | fresh-stage history; pending question; interrupted transition; dirty-work preservation;
 241 | provider attribution; unknown/stale readings; saved-stop takeover in both directions.
 242 | Retain failed probe evidence. Record versions and remaining unsupported behaviours in the
 243 | Codex edition's instructions and risk questions; leave Claude's release records untouched.
 244 | 
 245 | Re-run the unchanged root suite and Claude manifest/inventory checks after adding the
 246 | package, as regression evidence. Verify the installed Codex command inventory independently.
 247 | Inventory native OpenAI offerings, host availability and possible AMC uses in a short
 248 | document. Image generation and other optional additions remain deferred until after demos.
 249 | 
 250 | ## Step 5: maintainer demos and acceptance (RULE-18, RULE-19, RULE-26)
 251 | 
 252 | First qualify one small disposable phase with dependent/independent briefs, a review fix,
 253 | a guided stop, one-shot continuation and a saved takeover. Then the maintainer runs the
 254 | project-t demo separately on each edition. Do not reset or alter `../project-t` as a planning
 255 | side effect. Record plugin/runtime versions, input, settings, run ids and differences so
 256 | the comparison is interpretable; model outputs and vendor UI need not be identical.
 257 | 
 258 | Acceptance covers:
 259 | 
 260 | - The app meets its approved spec, judged by the maintainer; tests alone are insufficient.
 261 | - Decisions, review findings, mitigations, exact approvals and accepted limitations can be
 262 |   traced to changes. An unannounced question is answered in a fresh session from documents
 263 |   alone, including the relevant glossary term, without a codebase-wide read.
 264 | - Guided and one-shot behaviour match the selected mode. Each stage starts fresh, spec
 265 |   approval is present, required blockers surface, and saved work survives interruption.
 266 | - Either vendor can continue a supported checkpoint without repeating completed work.
 267 |   Both editions identify the actual builders/reviewers and preserve historical evidence.
 268 | - Compare per-stage context, calls, repeated reads, review laps and user interventions.
 269 |   Separate cached input, fresh input, output and estimated costs; do not treat aggregate
 270 |   context rereads as unique tokens or compare different workloads as a controlled benchmark.
 271 | 
 272 | Both successful demos and maintainer acceptance precede shared-code extraction. Keep the
 273 | failed runs and unresolved limitations; a green test suite is not demonstration acceptance.
 274 | 
 275 | ## Later work and review order
 276 | 
 277 | After acceptance, plan common offerings under a shared folder and vendor-specific skill
 278 | parts under their respective folders, using demonstrated overlap to draw the boundary.
 279 | Add project-start host selection based on actual offerings, choose native niceties, prepare
 280 | public distribution, and introduce AMC-on-AMC in separately scoped work. Cross-vendor
 281 | feature calls remain a possibility, not a requirement of this edition.
 282 | 
 283 | Claude reviews this draft, then the maintainer may authorise Step 0's probe work. The
 284 | concrete design and charter approval at Step 0's exit precedes Steps 1–4; no further
 285 | routine implementation approval is required within that scope. Claude reviews Codex-built
 286 | changes. Step 5 is the maintainer's demo/acceptance pass. Commits cite this plan and step.
 287 | Review, implementation authority, merge permission and acceptance remain distinct.
````

## Reply

```json
{
  "verdict": "not ready",
  "resolved": [
    {
      "finding": 1,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:144-147 narrows probe 1 to a disposable one-skill stub and defers qualifying all eight commands to Step 4, and lines 160-164 (with line 73) limit probe 5 to hand-authored fixtures checked by the unchanged Claude validators, proving full interchange in Steps 3–4."
    },
    {
      "finding": 2,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:76-92 makes the Codex edition's deterministic command handle both directions, rewriting target settings and unstarted brief bindings and recording authority and before/after values; line 84 names `docs/supporting/handoff.md`, and lines 89-91 limit Claude to its native stage command."
    },
    {
      "finding": 3,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:117-123 extends the approval to all spec-defined phases through local merge, lists the waived plan/brief-set/wave/merge stops and stops for scope changes; the persistence of `stops: []` is raised separately as a new finding."
    },
    {
      "finding": 4,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:175-178 requires Claude review and maintainer approval of the probe evidence, continuation design and charter wording before Step 1 even if every probe passes, and line 283-285 repeats this."
    },
    {
      "finding": 5,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:114 defines continuation as the user opening a new session with the supplied command and states that continuing in the same chat does not qualify."
    },
    {
      "finding": 6,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:145-146 tests validation/install/inventory isolation inside a temporary Claude-plugin copy, lines 61-63 name a sibling-root fallback, and line 245 re-runs the Claude checks."
    },
    {
      "finding": 7,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:95-97 keeps the JSON reply schema, records identity in Markdown frontmatter (`reviewer`, `claude_session`) and body, and line 160-161 runs provider-tagged review records through the unchanged validators."
    },
    {
      "finding": 8,
      "status": "RESOLVED",
      "evidence": "docs/supporting/codex-plugin/plan.md:134-136 has one-shot invoke the same `pbbm` phase chain, with the controller only supplying fresh sessions and no second set of stage procedures."
    }
  ],
  "findings": [
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 119,
      "problem": "One-shot waives its stops by setting `stops: []`, but the plan never limits that setting to the approved spec revision or says when it ends. If it persists, later guided runs lose the user's chosen stops (line 121), and a Codex-to-Claude takeover hands the unchanged Claude plugin an empty stop list beyond the recorded grant.",
      "fix": "Record the one-shot grant (spec revision, phases, merge policy and the prior stops) in the spec approval evidence, apply `stops: []` only under that grant, and restore the prior stops on completion, spec change or takeover unless the handoff explicitly records that the grant carries over."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 160,
      "problem": "Probe 5 covers model bindings for unstarted briefs, but not a merged Codex-built brief whose model/effort fields name Codex models, which the unchanged Claude validator will read after takeover. Line 82 forbids rewriting merged briefs and Claude's allowlist cannot change, so a rejection would leave no permitted fix and would not show up until Steps 3–4.",
      "fix": "Add a merged brief with Codex model/effort values to probe 5's fixtures, and if the unchanged Claude reader rejects it, settle a representation it accepts at the Step 0 design gate."
    }
  ]
}
```

## Open findings

1. **L2-1** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:119` — One-shot waives its stops by setting `stops: []`, but the plan never limits that setting to the approved spec revision or says when it ends. If it persists, later guided runs lose the user's chosen stops (line 121), and a Codex-to-Claude takeover hands the unchanged Claude plugin an empty stop list beyond the recorded grant. **Fix:** Record the one-shot grant (spec revision, phases, merge policy and the prior stops) in the spec approval evidence, apply `stops: []` only under that grant, and restore the prior stops on completion, spec change or takeover unless the handoff explicitly records that the grant carries over.
2. **L2-2** **MINOR** — `docs/supporting/codex-plugin/plan.md:160` — Probe 5 covers model bindings for unstarted briefs, but not a merged Codex-built brief whose model/effort fields name Codex models, which the unchanged Claude validator will read after takeover. Line 82 forbids rewriting merged briefs and Claude's allowlist cannot change, so a rejection would leave no permitted fix and would not show up until Steps 3–4. **Fix:** Add a merged brief with Codex model/effort values to probe 5's fixtures, and if the unchanged Claude reader rejects it, settle a representation it accepts at the Step 0 design gate.
