---
type: review
summary: Claude plan-only lap 1 returned not ready with four blocking and four minor findings; structured output validated.
status: findings-open
lap: 1
reviewer: claude
model: claude-opus-5-5
claude_session: 58c0cb83-1f8f-4880-8fe8-c6e65a3fcf21
verdict: not ready
reviewed_sha256: ddb388c905cca14c8cd596d03943931905b359f4f4bcdbac0f16d8a5e09c548e
---

# Claude lap 1

Date: 2026-11-04. Claude Code 2.1.318; requested model `opus`, effort `high`.
Reviewed document: `docs/supporting/codex-plugin/plan.md`, captured exactly in
[lap-1-plan.md](lap-1-plan.md). Finding line numbers refer to that snapshot.
Only the plan was sent. Claude did not receive the intake, charter, evidence or repository
source and could not inspect them. See [attempt-1-rejected.md](attempt-1-rejected.md) for
the earlier rejected, unexecuted request with a broader payload.

The response below is preserved without corrections. The author's separate assessment is
[lap-1-assessment.md](lap-1-assessment.md). All eight findings remain open in this record;
no revision, follow-up lap, implementation approval or merge is implied.

## Prompt

````text
You are Claude, independently reviewing the Codex-authored AMC plan below. The user explicitly requested that Claude review this plan, also to test Claude CLI response handling. This is lap 1: review only, no implementation, approval or merge. You have no tools and receive only the plan text. Referenced repository files and interview records are not supplied; do not claim to have inspected them. Distinguish an internally demonstrable plan defect from an implementation fact that needs verification.

The plan describes the user's accepted scope: a separate Codex plugin without changing the Claude plugin, opposite-vendor reviews, saved-boundary takeover, guided stage stops or one-shot after spec approval, native niceties and shared-code extraction deferred until after core demos. Judge the plan against those stated decisions. Do not demand like-for-like vendor features or implementation of deferred work.

Look for contradictions, gaps that prevent an agent implementing the plan, ambiguous approvals, loss of auditability, context transition mistakes, unrealistic interoperability promises, circular dependencies between probes and implementation, and avoidable complexity. Explicit probe targets may remain unverified in a draft if they are resolved before implementation depends on them. No speculative edge cases, style, formatting or line-wrapping findings.

A finding is BLOCKING only if it would change implementation/agent behaviour or materially prevent proceeding; otherwise MINOR. Report at most 10 findings, most important first, each with source-relative file docs/supporting/codex-plugin/plan.md, actual line number from the numbered text below (or null), a one/two-sentence problem and one concrete fix. resolved must be [] for lap 1. Verdict is not ready for blocking findings, ready with edits for minor-only findings, otherwise ready. Return the structured review using the supplied schema, not an implementation. Do not treat your verdict as maintainer approval.

The exact plan is numbered below. Numbers are not part of the file.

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
  12 | Planning only: this draft has not had Claude review or maintainer implementation approval.
  13 | 
  14 | ## Purpose and agreed scope
  15 | 
  16 | AMC supplies the documentation and context discipline that a developer may lack time to
  17 | maintain manually. Decisions must survive a new conversation, a different model and a
  18 | vendor change. Common work must leave comparable, queryable records. Identical host
  19 | features, interfaces and implementation are not requirements.
  20 | 
  21 | - Create a separate Codex plugin by copying and adapting the current Claude plugin.
  22 |   Leave the existing Claude plugin, its charter and its tests unchanged.
  23 | - Claude builds, Codex reviews; Codex builds, Claude reviews, for documents and code.
  24 | - Support guided stage stops and one-shot execution after explicit spec approval.
  25 |   Both modes start every stage with fresh context reconstructed from committed records.
  26 | - Support vendor takeover at clean stage boundaries and saved usage stops. Taking over
  27 |   a running builder or an unfinished brief worktree is outside this iteration (Q3).
  28 | - Preserve shared document conventions and decision history from the outset. Extract
  29 |   shared implementation only after the maintainer has demonstrated both editions.
  30 | - Inventory OpenAI capabilities now; choose optional additions after the core demo (Q4).
  31 |   Do not recreate Claude artifacts or design tools. Saved project designs remain inputs.
  32 | - Local Linux use first. Keep the package relocatable for later marketplace/open-source
  33 |   distribution. Publishing, licensing choices, a common-core refactor and AMC building
  34 |   itself are later work, not hidden steps in this implementation.
  35 | 
  36 | ## Proposed package boundary
  37 | 
  38 | The existing repository root stays the Claude plugin root. Add a self-contained `codex/`:
  39 | 
  40 | ```text
  41 | codex/
  42 |   plugin.json
  43 |   CHARTER.md, GLOSSARY.md, defaults.json
  44 |   skills/<command>/SKILL.md
  45 |   agents/                         focused role instructions; loading proved in Step 0
  46 |   reference/host-codex.md
  47 |   reference/session.md, stage-common.md, settings.md, stages/, risk-questions.md
  48 |   templates/, schemas/, scripts/, tests/
  49 |   demo/                           only helpers required for Codex runs and comparison
  50 | ```
  51 | 
  52 | Everything needed at runtime stays inside that root. No symlinks to the parent, shared
  53 | runtime imports, global policy edits or generated common-core packaging layer.
  54 | Copy only relevant plugin material, with the source revision recorded; do not copy Git
  55 | metadata, historical run archives or unrelated supporting records. The package may retain
  56 | the AMC name because the two hosts install separate roots; actual discovery is a probe.
  57 | Put installation and Codex development instructions inside `codex/`. Its charter needs
  58 | maintainer-approved wording; the original charter remains authoritative for the original
  59 | plugin. Proposed rule adaptations are reviewed before this separate edition is built.
  60 | 
  61 | ## Record compatibility and takeover contract (RULE-14, RULE-18, RULE-22, RULE-33)
  62 | 
  63 | Keep existing paths, frontmatter meanings, phase/wave order, document limits, stable finding
  64 | ids, review history, approval evidence and commit-to-brief links. Keep the interview verbatim,
  65 | including unsolicited steering and corrections. Separate product requirements and decisions
  66 | from host execution details. Store enough current state to resume without conversation logs.
  67 | 
  68 | The existing Claude reader rejects unknown `amc.json` keys. Do not add a provider key and
  69 | call that compatible. Step 0 must prove the interchange using the unchanged Claude reader:
  70 | 
  71 | - Shared `amc.json` remains acceptable to both editions. Put any additional Codex-only
  72 |   execution settings/provenance in a separate documented file ignored by the Claude reader.
  73 | - Record the active host, plugin version, role/model/effort bindings, reviewed revisions,
  74 |   checkpoint commit, completed work, remaining work and next commands in a concise handoff.
  75 | - Bind roles to supported target-host models explicitly at takeover. Record any required
  76 |   settings or brief model-field amendments and their authority; preserve original values
  77 |   in the decision record/Git history. Never guess an equivalent model or silently reinterpret
  78 |   an approved brief. Product-scope changes still follow RULE-16.
  79 | - Preserve old Codex review records as Codex's; new Claude reviews identify Claude. The
  80 |   next review uses the provider opposite the active builder. Do not rerun completed work
  81 |   merely because the host changed, or count a historical review as a new review.
  82 | - A transferable checkpoint has no active workers, a coherent committed state, a released
  83 |   run lock and an unambiguous next action. A saved usage stop with an unfinished brief
  84 |   worktree remains resumable by its original host, but is not a cross-host checkpoint yet.
  85 |   Save that work and explain the remaining boundary; never discard or reset it to switch.
  86 | - Read relevant document summaries first, then only the records needed for the next action.
  87 |   A cold-session explanation of a decision must not require ingesting the source tree.
  88 | 
  89 | Bidirectional takeover is an acceptance requirement, not an assumed benefit of Markdown.
  90 | If existing readers cannot consume a proposed format, change the Codex format/transition
  91 | design. Do not modify the Claude plugin to make the test pass.
  92 | 
  93 | ## Execution modes (RULE-4, RULE-13, RULE-16, RULE-27, RULE-33)
  94 | 
  95 | | Mode | User interaction | Context transition |
  96 | |---|---|---|
  97 | | Guided | Stop at each stage; existing configurable approval stops still apply. | Save a handoff; use a verified native fresh-chat action or explicit user continuation. |
  98 | | One-shot | Interview, review and approve the spec, then run the remaining authorised stages/phases. | Save and start a fresh stage automatically; no routine clear/continue questions. |
  99 | 
 100 | Choosing one-shot records which phases and local merge actions are authorised. It does not
 101 | approve publishing or scope expansion. Both modes still stop for required decisions,
 102 | unresolved blockers, usage stops and conflicts with uncommitted work. A spec change requires
 103 | spec review and approval again. Never treat silence, a selected default, elapsed time or
 104 | successful checks as the user's answer. Record exact approval words and what they approved.
 105 | 
 106 | Starting a fresh thread through app-server is documented and exists in the installed
 107 | 0.166.0 schema. Direct self-clearing from a plugin has not been proved. A fresh worker
 108 | inside an ever-growing parent conversation does not meet the stage-context requirement.
 109 | Use the simplest verified native transition first. If the host cannot perform it from a
 110 | plugin, use a small deterministic local controller around supported Codex sessions. It
 111 | passes a checkpoint and bounded instructions, streams visible progress and surfaces user
 112 | decisions. It must not become a second model orchestrator or hide work in background stages.
 113 | Prove the selected path before implementing the remainder. Manual continuation alone does
 114 | not satisfy one-shot mode; compaction/resume/fork are not evidence of fresh context.
 115 | 
 116 | ## Step 0: prove contracts and settle edition rules (RULE-20, RULE-21, RULE-30)
 117 | 
 118 | After approval of the probe work, use disposable local repositories and bounded prompts.
 119 | Record commands, prompts, sanitized replies, exact versions and failed attempts under
 120 | `docs/supporting/codex-plugin/probes/`; replace scratch paths with `<review-dir>`.
 121 | 
 122 | 1. **Packaging:** load the separate portable root and all eight skills. Prove invocation,
 123 |    arguments, explicit-only use and resource paths from the installed cache with the source
 124 |    path unavailable in an isolated fixture. Do not rely on Claude variable substitution.
 125 | 2. **Fresh stages:** test any model-callable native transition first. Otherwise test a
 126 |    minimal native session/app-server controller: separate thread ids, no previous-stage
 127 |    message history or private sentinel, correct plugin/project instructions and bounded
 128 |    checkpoint input. Observe actual requests/history, not just a model's claim to forget.
 129 |    Test progress visibility, a pending user question, interruption and the next stage.
 130 | 3. **Roles:** prove writer/checker/builder/scout dispatch, explicit model/effort selection,
 131 |    bounded hand-ins, concurrency, worktree cwd, follow-up and cleanup. Explicitly request
 132 |    delegation in the Codex instructions; do not assume Claude agent files register roles.
 133 | 4. **Claude review:** verify subscription-compatible `claude -p` structured replies,
 134 |    session identity, usage and read-only evidence access with a synthetic document/diff.
 135 |    Check actual tools and customizations, not just auto-approval flags. Do not assume
 136 |    `--bare` retains the current authentication route. No auth secrets enter records.
 137 | 5. **Interchange:** give each edition the other's saved spec/phase/usage-stop fixture.
 138 |    Establish settings, model binding and project-guidance transitions, with no original
 139 |    plugin edits. A running or partially built worktree is an explicit unsupported boundary.
 140 | 6. **Usage:** inspect available Codex rate-limit readings and parent/child events, plus
 141 |    Claude reviewer usage. Document missing windows and freshness. Do not infer account
 142 |    percentages from token counts or require an idle Claude chat to supply telemetry.
 143 | 
 144 | Prepare exact Codex charter wording for the maintainer, retaining rule ids where meanings
 145 | carry over. Cover roles/reviewer (1/3 and dependent rules), approval/one-shot (4/13/33),
 146 | fresh context (27), progress (28), models (31), usage (32), optional design (34), project
 147 | guidance (35), development review (25), and the original host exclusions. The user's role
 148 | decision is settled; the wording must accurately encode it without changing the root charter.
 149 | 
 150 | Exit: recorded working contracts, a concrete continuation design, and approved Codex rule
 151 | wording. If a required capability fails, report that evidence and revise this draft before
 152 | claiming support. No broad runtime framework is justified by an untested possibility.
 153 | 
 154 | ## Step 1: create the independent package (RULE-1, RULE-14, RULE-21)
 155 | 
 156 | Copy the baseline into the agreed boundary, including its existing fixes and relevant
 157 | tests. Add the manifest, approved edition rules, installation instructions and origin
 158 | revision. Adapt paths and command spelling in the copy only. Preserve all eight commands
 159 | (intake, spec, plan, briefs, build, merge, pbbm, settings) and their stage semantics.
 160 | Check root Claude file hashes against the baseline. The package must work without parent
 161 | files or machine-specific paths; installation/refresh/removal must not change global policy.
 162 | 
 163 | ## Step 2: adapt orchestration and review (RULE-2, RULE-9, RULE-11, RULE-12)
 164 | 
 165 | - Implement Codex host actions and role instructions using Step 0's verified interfaces.
 166 |   Retain small orchestrator context, focused writers/builders, pre-review checks, bounded
 167 |   fix loops, stable findings and the v1.4 full-check/recheck distinction.
 168 | - Implement Claude review transport in the copy. Keep the existing finding schema;
 169 |   validate the structured result, preserve prompt/reply and carry findings between laps.
 170 |   Record provider, model, session and reviewed base/head revisions honestly.
 171 | - Supply precomputed diffs to a Read-only reviewer when required. Missing/refused output,
 172 |   schema errors, failed authentication and transport failures never count as a passing lap.
 173 |   Stop if the opposite provider is unavailable; there is no self-review fallback.
 174 | - Keep AMC-created worktrees based on the phase branch, file-scope checks, per-brief tests,
 175 |   integration checks and merge ordering. Budget only the batch actually dispatched.
 176 | - Adapt project `AGENTS.md` guidance without replacing the owner's instructions. Retain
 177 |   existing `CLAUDE.md` pointers on takeover; Codex needs no invented `CODEX.md`.
 178 | - Preserve shared product documents and legacy evidence; implement the proved host-binding
 179 |   transition and the separate Codex settings/provenance file only if needed.
 180 | 
 181 | Exit: documents and code traverse Codex build/check and Claude review; records explain the
 182 | result in the same places as the original plugin without attributing Claude work to Codex.
 183 | 
 184 | ## Step 3: implement stage transitions, resume and usage (RULE-27, RULE-32, RULE-33)
 185 | 
 186 | Implement both modes using the contract from Step 0. A controller, if required, uses Python
 187 | stdlib and supported native process/protocol interfaces; keep lifecycle choices deterministic.
 188 | It must carry host approvals and questions to the user rather than answer them on their
 189 | behalf. Use normal sandbox/approval policy; never bypass it to achieve unattended execution.
 190 | 
 191 | Before transitioning, persist results and authorization, verify state, stop workers and
 192 | hand off the lock so two stages cannot run concurrently. Release/reacquire and revalidate
 193 | where necessary. A crash between save and launch must resume from the saved checkpoint
 194 | without repeating committed stage work. Preserve dirty files on within-host interruption.
 195 | Prove both directions of cross-host takeover at the supported saved boundaries.
 196 | 
 197 | Attribute usage by provider, role, model and stage: Codex now orchestrates/builds, Claude
 198 | reviews. Avoid cumulative-event double counting and retain transcripts outside committed
 199 | records with their existing secret protections. Use available account readings, timestamps
 200 | and explicit unknowns. Preserve the current warn-once/continue policy for unknown windows
 201 | unless the maintainer changes it; distinguish an unknown reading from an actual usage stop.
 202 | Do not claim Claude's detailed context-source estimates exist for Codex until measured.
 203 | 
 204 | Exit: an approved spec can reach local completion without routine stage prompts, every
 205 | stage has fresh context, and a cold session can resume supported saved work from records.
 206 | 
 207 | ## Step 4: qualify the core and document host offerings (RULE-20, RULE-29, RULE-30)
 208 | 
 209 | Use the copied/adapted test suite and focused integration fixtures for the new contracts:
 210 | package relocation; malformed/refused reviews; two-lap finding carryover; recorded approval;
 211 | fresh-stage history; pending question; interrupted transition; dirty-work preservation;
 212 | provider attribution; unknown/stale readings; saved-stop takeover in both directions.
 213 | Retain failed probe evidence. Record versions and remaining unsupported behaviours in the
 214 | Codex edition's instructions and risk questions; leave Claude's release records untouched.
 215 | 
 216 | Re-run the unchanged root suite and Claude manifest/inventory checks after adding the
 217 | package, as regression evidence. Verify the installed Codex command inventory independently.
 218 | Inventory native OpenAI offerings, host availability and possible AMC uses in a short
 219 | document. Image generation and other optional additions remain deferred until after demos.
 220 | 
 221 | ## Step 5: maintainer demos and acceptance (RULE-18, RULE-19, RULE-26)
 222 | 
 223 | First qualify one small disposable phase with dependent/independent briefs, a review fix,
 224 | a guided stop, one-shot continuation and a saved takeover. Then the maintainer runs the
 225 | project-t demo separately on each edition. Do not reset or alter `../project-t` as a planning
 226 | side effect. Record plugin/runtime versions, input, settings, run ids and differences so
 227 | the comparison is interpretable; model outputs and vendor UI need not be identical.
 228 | 
 229 | Acceptance covers:
 230 | 
 231 | - The app meets its approved spec, judged by the maintainer; tests alone are insufficient.
 232 | - Decisions, review findings, mitigations, exact approvals and accepted limitations can be
 233 |   traced to changes. An unannounced question is answered in a fresh session from documents
 234 |   alone, including the relevant glossary term, without a codebase-wide read.
 235 | - Guided and one-shot behaviour match the selected mode. Each stage starts fresh, spec
 236 |   approval is present, required blockers surface, and saved work survives interruption.
 237 | - Either vendor can continue a supported checkpoint without repeating completed work.
 238 |   Both editions identify the actual builders/reviewers and preserve historical evidence.
 239 | - Compare per-stage context, calls, repeated reads, review laps and user interventions.
 240 |   Separate cached input, fresh input, output and estimated costs; do not treat aggregate
 241 |   context rereads as unique tokens or compare different workloads as a controlled benchmark.
 242 | 
 243 | Both successful demos and maintainer acceptance precede shared-code extraction. Keep the
 244 | failed runs and unresolved limitations; a green test suite is not demonstration acceptance.
 245 | 
 246 | ## Later work and review order
 247 | 
 248 | After acceptance, plan common offerings under a shared folder and vendor-specific skill
 249 | parts under their respective folders, using demonstrated overlap to draw the boundary.
 250 | Add project-start host selection based on actual offerings, choose native niceties, prepare
 251 | public distribution, and introduce AMC-on-AMC in separately scoped work. Cross-vendor
 252 | feature calls remain a possibility, not a requirement of this edition.
 253 | 
 254 | Claude reviews this Codex-authored draft; the maintainer approves the implementation plan
 255 | and edition rule wording. Execute Step 0 before committing to the runtime design, then
 256 | Steps 1–4, with Claude reviewing Codex-built changes. Step 5 belongs to the maintainer's
 257 | demo/acceptance pass. Commits cite this plan and the step. Review, permission to implement,
 258 | merge permission and acceptance remain distinct; this draft grants none of them.
````

## Reply

```json
{
  "verdict": "not ready",
  "resolved": [],
  "findings": [
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 137,
      "problem": "Step 0 asks for things that only exist after later steps. Probe 5 hands 'each edition' the other's saved fixtures, and probe 1 (line 122) loads 'all eight skills', but the package is created in Step 1 and the handoff and sidecar formats are designed in Steps 2–3. An agent cannot finish Step 0 as written, and the full two-way proof already sits at line 195.",
      "fix": "Narrow Step 0 to a minimal stub package plus hand-written fixtures: shared amc.json, a candidate sidecar file and a candidate handoff, each run through the unchanged Claude reader. Then say explicitly that full edition-to-edition interchange is proved in Steps 3–4."
    },
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 75,
      "problem": "The plan does not say who performs a Codex-to-Claude takeover. The unchanged Claude plugin has no takeover step, cannot read a new handoff file and may reject or misuse approved brief model fields that name Codex models. As written, 'bind roles explicitly at takeover' only works in the Claude-to-Codex direction.",
      "fix": "Make the Codex edition prepare the outbound handoff: it rewrites settings and brief model fields into values the unchanged Claude plugin accepts, records the authority and original values, and confines the Claude-side resume to existing Claude commands and records. Also name the file location of the handoff record from line 74."
    },
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 100,
      "problem": "One-shot is chosen at spec approval, but phases are only defined later, at the plan stage, so 'records which phases … are authorised' cannot be concrete when the user approves. The plan also never says whether the plan and brief approval stops are waived in one-shot (line 97 only keeps them for guided mode).",
      "fix": "Define the one-shot approval to cover all phases of the plan derived from the approved spec, through local merge. Record which configurable approval stops it waives, and require a stop if the generated plan goes beyond the approved spec."
    },
    {
      "severity": "BLOCKING",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 150,
      "problem": "There are three separate approvals (probe work at line 118, rule wording, implementation plan), but the plan never says whether a successful Step 0 lets the agent go straight to Step 1. The continuation design picked in Step 0, possibly a local controller, is the main runtime commitment, yet nothing requires anyone to review or approve it.",
      "fix": "Add an explicit gate after Step 0: the probe evidence and the chosen continuation design get Claude review and maintainer approval, together with the charter wording, before Step 1 starts, even when every probe succeeds."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 97,
      "problem": "Guided mode allows 'explicit user continuation', but if that happens in the same chat it breaks line 25's requirement that every stage starts with fresh context.",
      "fix": "Define 'explicit user continuation' as the user opening a new session with a supplied resume command, and say that continuing in the same conversation does not count."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 38,
      "problem": "`codex/` sits inside the Claude plugin root, so it could be installed with the Claude plugin or trip root inventory tests. Claude's tests are frozen, so a failure would have no fix within the plan. This needs checking, not assuming.",
      "fix": "Add to probe 1 a check that the Claude plugin's install, manifest and inventory checks ignore `codex/`, and name a fallback location if they don't."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 79,
      "problem": "Review records written by Claude must identify Claude, but the plan doesn't check whether the existing review-record or finding schema can carry a provider field without the unchanged Claude reader rejecting it. That is the same risk the plan already flags for amc.json keys.",
      "fix": "Add review-record provider attribution to the Step 0 interchange probe, and choose a representation the unchanged Claude reader accepts."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-plugin/plan.md",
      "line": 159,
      "problem": "`pbbm` keeps its chaining semantics while one-shot adds a second way to run stages automatically, and the plan never says how the two relate. That risks two divergent orchestration paths.",
      "fix": "State that one-shot means spec approval followed by `pbbm` (or its stages) using the proved fresh-context transitions, so both share one chaining mechanism."
    }
  ]
}
```

## Open findings

1. **L1-1** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:137` — Step 0 asks for things that only exist after later steps. Probe 5 hands 'each edition' the other's saved fixtures, and probe 1 (line 122) loads 'all eight skills', but the package is created in Step 1 and the handoff and sidecar formats are designed in Steps 2–3. An agent cannot finish Step 0 as written, and the full two-way proof already sits at line 195. **Fix:** Narrow Step 0 to a minimal stub package plus hand-written fixtures: shared amc.json, a candidate sidecar file and a candidate handoff, each run through the unchanged Claude reader. Then say explicitly that full edition-to-edition interchange is proved in Steps 3–4.
2. **L1-2** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:75` — The plan does not say who performs a Codex-to-Claude takeover. The unchanged Claude plugin has no takeover step, cannot read a new handoff file and may reject or misuse approved brief model fields that name Codex models. As written, 'bind roles explicitly at takeover' only works in the Claude-to-Codex direction. **Fix:** Make the Codex edition prepare the outbound handoff: it rewrites settings and brief model fields into values the unchanged Claude plugin accepts, records the authority and original values, and confines the Claude-side resume to existing Claude commands and records. Also name the file location of the handoff record from line 74.
3. **L1-3** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:100` — One-shot is chosen at spec approval, but phases are only defined later, at the plan stage, so 'records which phases … are authorised' cannot be concrete when the user approves. The plan also never says whether the plan and brief approval stops are waived in one-shot (line 97 only keeps them for guided mode). **Fix:** Define the one-shot approval to cover all phases of the plan derived from the approved spec, through local merge. Record which configurable approval stops it waives, and require a stop if the generated plan goes beyond the approved spec.
4. **L1-4** **BLOCKING** — `docs/supporting/codex-plugin/plan.md:150` — There are three separate approvals (probe work at line 118, rule wording, implementation plan), but the plan never says whether a successful Step 0 lets the agent go straight to Step 1. The continuation design picked in Step 0, possibly a local controller, is the main runtime commitment, yet nothing requires anyone to review or approve it. **Fix:** Add an explicit gate after Step 0: the probe evidence and the chosen continuation design get Claude review and maintainer approval, together with the charter wording, before Step 1 starts, even when every probe succeeds.
5. **L1-5** **MINOR** — `docs/supporting/codex-plugin/plan.md:97` — Guided mode allows 'explicit user continuation', but if that happens in the same chat it breaks line 25's requirement that every stage starts with fresh context. **Fix:** Define 'explicit user continuation' as the user opening a new session with a supplied resume command, and say that continuing in the same conversation does not count.
6. **L1-6** **MINOR** — `docs/supporting/codex-plugin/plan.md:38` — `codex/` sits inside the Claude plugin root, so it could be installed with the Claude plugin or trip root inventory tests. Claude's tests are frozen, so a failure would have no fix within the plan. This needs checking, not assuming. **Fix:** Add to probe 1 a check that the Claude plugin's install, manifest and inventory checks ignore `codex/`, and name a fallback location if they don't.
7. **L1-7** **MINOR** — `docs/supporting/codex-plugin/plan.md:79` — Review records written by Claude must identify Claude, but the plan doesn't check whether the existing review-record or finding schema can carry a provider field without the unchanged Claude reader rejecting it. That is the same risk the plan already flags for amc.json keys. **Fix:** Add review-record provider attribution to the Step 0 interchange probe, and choose a representation the unchanged Claude reader accepts.
8. **L1-8** **MINOR** — `docs/supporting/codex-plugin/plan.md:159` — `pbbm` keeps its chaining semantics while one-shot adds a second way to run stages automatically, and the plan never says how the two relate. That risks two divergent orchestration paths. **Fix:** State that one-shot means spec approval followed by `pbbm` (or its stages) using the proved fresh-context transitions, so both share one chaining mechanism.
