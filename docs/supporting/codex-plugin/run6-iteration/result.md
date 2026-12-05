---
type: log
summary: Codex 0.2 implements run-6 corrections and native visual workflows in an independent source package.
status: implemented and independently reviewed READY; source delivery
---

# Codex 0.2 result

The owner accepted run 6's browser demo and authorized this iteration in
[owner-direction.md](owner-direction.md). This delivers the independent `codex/` package;
the original Claude package is unchanged and no common base was extracted. The source
includes the previously reviewed intake, follow-up-review, approval-presentation and PBBM
fixes. The installed demo cache remains 0.1.1; this work did not install, publish, commit,
archive or clean the demo.

## Run-6 corrections

| Observation | Implemented result |
|---|---|
| Three legitimate Markdown documents failed type validation | `agents` and `reference` are accepted; required summary/field validation remains. All three actual run-6 documents pass. |
| Denied historical archives caused Git index-refresh warnings | A local wrapper journals and restores exact index flags around affected operations, checks incoming archive identities and preserves recovery history after worktree removal. Host Git permission is still required. |
| A single build parent accumulated large context | The controller completes one wave per native thread, validates a committed handoff and starts the next automatically. Configured real wave decisions survive interruption; direct stages stop at their stage boundary. |
| Known issues could be inserted without an owner's decision | Workers report candidates. New accepted entries require a committed matching decision, mechanical provenance check and checker verification of actual consent. Closeout cannot leave unresolved candidates. |
| Native audit and host versions were hard to reconcile | Read-only status/audit reports exact registrations, attempts versus completed reviews, counters, context peaks, compactions and native versions. Optional unregistered discovery is separate and explicitly time-bounded. |

`$amc:status` answers from saved documentation and records before inspecting code. Compact
status and bounded worker reports reduce unnecessary orchestrator input. No measured token
saving is claimed: the next comparable full demo must establish that.

## Native features and polish

`$amc:visuals` generates or edits bitmap assets when the current host exposes native image
tools. It preserves the sanitized request, actual prompt, references, failures, inspection,
response metadata and asset hash. Unique assets and portable records live in the project;
raw attempts stay under `docs/supporting/temp/amc/`. Interrupted publication can resume
without overwriting an existing asset. Candidate generation, selection within brief scope,
Claude's written review and owner acceptance are distinct recorded events.

The same workflow supports image inputs, screenshot inspection and native browser checks
when available. Browser records name route/state/viewport, expected and observed behavior,
and saved evidence. Optional interactive displays retain portable source data/conclusions.
Relevant user-named connected sources can supply read-only context. No API-key fallback,
cross-vendor feature call, automatic publishing or invented tool availability was added.
See [the offerings inventory](../../../../codex/reference/offerings.md) and
[visual workflow](../../../../codex/reference/visuals.md).

Intake separates budget, model use, local commands, refresh and history choices. Spec/plan
approvals present a concise explanation and clickable document links, with an optional
walkthrough. One PBBM invocation continues the authorized chain through fresh contexts;
ordinary intake answers are recorded immediately and committed at stage checkpoints.

## Verification

The [validation record](validation.md) contains exact commands, results and limits.
199 Codex tests pass. Both new skills validate, ten relocated skills load, a real native
image was generated and imported, and the actual controller completed a two-thread wave
renewal probe. The archive wrapper passed under the native archive-deny profile with a
command-local Git metadata write grant. Failed harness attempts are retained and explained.
All 51 original Claude package files match their baseline. project-t's saved active content
and runtime state were preserved during the read-only regression audit.

Claude Opus 5.5 / xhigh reviewed the plan through READY at lap 4. Runtime and core features
both reached READY at lap 3. Integration laps 4–5 cleared the remaining package changes;
the final evidence-only correction received READY at lap 6 under the owner's standing
until-READY direction. The plugin's five-lap default is unchanged. Review prompts,
replies, model/effort confirmation, input hashes and raw streams are retained; see
[resolutions](review-resolutions.md). Transport failures never count as completed reviews.

The qualified native CLI is 0.166.0 and Claude Code is 2.1.318. Historical run-6 0.167.0
sessions are reported separately. Interactive image availability does not establish image
or browser tools in app-server workers; no browser tool or complete fresh product demo was
run here. The old unanswered chat-reply probe remains incomplete, not a manufactured answer.

Final source identity: [reviewed-package.json](reviewed-package.json),
[final verification](final-verification.json), and [iteration patch](implementation.patch).
There are 86 package files, with 46 changed or added relative to this iteration's baseline.
The final relocated copy matches every source hash. No findings remain open.
