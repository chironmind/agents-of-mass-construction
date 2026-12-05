---
type: plan
summary: Codex-only run-6 corrections, native visual workflows and finalization polish, with independent Claude review.
status: READY at plan lap 4; implementation authorized by owner
---

# Codex 0.2.0 iteration

Authority: `owner-direction.md` quotes the request verbatim. Run 6's browser demo is
accepted. Keep the Claude package and project-t unchanged; no shared base or marketplace
publication. Preserve earlier uncommitted Codex fixes. Baseline: `baseline.json`.

## 1. Audit correctness and evidence

- Add legitimate `agents` and `reference` frontmatter types without weakening required
  summary/status/field validation. Run against the three actual run-6 failures read-only.
- A builder reports a *candidate* limitation, not an accepted known issue. Reuse an
  existing exact owner decision when present; otherwise ask once, recording the real
  question/options/answer. Only an explicit deferral enters KNOWN-ISSUES, linked to its
  decision. Candidates remain in gate/brief records until resolved. Closeout checks this
  provenance. Review verdicts and automated checks never count as owner acceptance.
- Add a read-only native Codex audit command and explicit `$amc:status` entry point.
  Refresh ledger information in memory only, report sessions and unknown counters,
  stage/role totals, observed host/model versions, context peaks and compactions when
  present. Keep provider token semantics separate, distinguish attempts/completed reviews,
  and label host guardians/unregistered sessions separately from AMC work. Match exact
  registered identities, not a broad project cwd heuristic. No pricing inference or
  assertion of equal demo scope. Reports can be saved by the caller under supporting/.

## 2. Archive-safe Git operations

Run 6 showed that pathspec-scoped status does not stop Git's index refresh during merge.
Provide a Codex-local wrapper for merge/switch/commit when `exclude_archives` is enabled.
It checks that an incoming tree does not change tracked archive content, snapshots original
archive index flags without reading archived file contents, and temporarily sets
skip-worktree only for those entries. Restore the exact original flags on success or
failure. Save a durable journal in the worktree Git directory and serialize wrappers;
recover an interrupted journal before another operation, never discard a live owner's
state. No global config changes, history rewrite, deletion or hidden active-project changes.
Route internal mutations and documented merge/switch/commit examples through it.
Unsupported archive-changing operations fail with an actionable diagnostic. Preserve raw
command results and retain recovery evidence. Verify normal merge, failed/conflicted merge,
pre-existing flags, interruption/recovery, and unchanged archive/index behavior in fixtures.

## 3. Context management without extra user work

For controller-owned builds, finish one wave per native thread. A new `renew` outcome means
a clean committed wave checkpoint, all workers finished, lock released, same build phase,
and strictly increased committed wave progress. The controller validates these facts and
starts a new thread automatically within the existing stage/scope authorization. An
ordinary approval to continue a wave is not a stage stop. Explicit stop still pauses;
changed spec/scope/grant is revalidated. Final wave advances to merge normally. Direct
single-stage skills retain their scope and document the fresh-context controller option.

Keep the orchestration input small: status, current wave brief headers, relevant decisions
and handoff paths; delegate whole-file reading/checking to workers. Bounded worker reports
include commit/check/finding paths, not copied logs. Add a compact status mode without
removing detailed forensic output. Do not claim measured savings without a comparable run.

## 4. Native OpenAI visual capabilities

Add `$amc:visuals` for explicit visual-work requests (ordinary language or command),
generating/editing project bitmap assets and using supplied
images as input. Discover actual host tools/skills, follow their current schema, and use
native image generation when exposed. No invented parity or automatic API/key fallback.
Read local images before edits, preserve transparency, version outputs, and copy project
assets into the repository before referring to them. Persist the exact request, effective
prompt, reference hashes, attempt/error/output metadata, selected asset hashes and acceptance
decision in supporting records. Ignore raw private/transient artifacts under supporting/temp;
commit selected assets and durable descriptions with their owning stage. Supplied generation
authority permits creation; mark candidate versus accepted distinctly and reuse applicable
owner instructions rather than adding gratuitous approval gates. Changed product scope still
uses RULE-16. Never overwrite unrelated assets or treat generated mockups as approved specs.

Add host-aware visual checks: native image viewing for screenshots/assets; browser checks
when the host exposes a browser and the project has a runnable UI. Save route, state,
viewport, observed result and evidence paths; distinguish automated checks from owner demo
acceptance. Missing optional tools are recorded and skipped; a tool required by approved
scope is an explicit blocker with its available choices. CLI browser/interactive rendering
is not assumed. Inline tables/diagrams/linkable approval briefs remain portable; optional
native visualization is used only if exposed and useful, with source data saved locally.
Connected tools can supply explicitly relevant read-only context; no automatic publishing,
mail, scheduling, marketplace installation or cross-vendor feature calls.

Integrate these workflows at intake/design, spec/plan acceptance criteria, brief asset scope
and merge checks. Native feature availability is recorded with host/version/time, not treated
as an account entitlement. Keep most capability guidance in a dedicated reference document.

## 5. Package polish and qualification

- Update Codex charter only where owner-authorized behavior changes, offerings inventory,
  skill routing, README/commands, handoff and templates; remove stale terminal-only PBBM
  guidance. Separate intake constraints (budget, AI usage, local CLI, refresh/history)
  rather than assuming one answer decides unrelated product choices.
- Version 0.2.0 carries previously reviewed fixes plus this iteration. Re-check installed
  Codex/Claude versions and required native app-server behavior with bounded probes in
  an isolated AMC-side fixture, not project-t. Re-check review model/effort/isolation.
- Run the entire Codex unittest suite plus targeted behavior tests, skill validation,
  relocatable package validation and Claude-root preservation hashes. Keep all probes and
  failed attempts under this work's private/ directory. Exercise a real native image call
  if available and a fresh-thread wave continuation without building the demo product.
- Claude Opus 5.5/xhigh reviews the plan, then exact implementation/evidence until READY.
  Save full streams, attempts and resolutions. No failed transport counts as a review.
  Record native behavior that remains untested; do not equate synthetic qualification with
  owner acceptance of a future full demo. Deliver source and next-run instructions, without
  archiving/cleaning project-t, altering a live cache or publishing as a side effect.

## Evidence and completion

The implementation patch and hashes are relative to this iteration's baseline so earlier
fixes remain identifiable. Completion requires the authorized changes, passing checks,
independent READY, explicit feature availability/qualification limits, and a durable handoff.
The synthetic PBBM question left unanswered before this iteration is not user approval;
retire or preserve that incomplete probe honestly, without manufacturing an answer.

## Plan lap 1 resolutions (binding details)

1. Archive mutations hold a nonblocking OS flock in the per-worktree Git directory;
   the child inherits it so an orphan Git process prevents recovery. Write/fsync original
   flags, index entries, HEAD, resolved target and operation before changing flags. Record
   post-operation and restored listings, then mark restored. Recover only with the lock;
   never abort a merge or remove index.lock as part of recovery. Keep failed journals.
2. The controller checks open journals in all worktrees during recovery and before any
   accepted stage/wave checkpoint. Keep a start-of-run archive flag snapshot and compare
   remaining worktrees at each checkpoint; unexpected manual toggles block. New worktrees
   may not retain unclosed journals. Closeout uses the same explicit archive check.
3. The controller asks a guided configured wave stop after the clean checkpoint and before renewal, with the completed/next wave
   named in a structured decision context. Save and commit the actual continue/stop answer;
   the controller verifies the committed continue record and passes its path into the next
   thread. A stop returns paused. Renewal requires the same brief set, every brief in the
   current wave merged, later waves unchanged, a new committed handoff, no live workers or
   brief worktrees, and unchanged spec authority. Final wave uses done.
4. Capability evidence names surface and role; interactive-host availability never proves
   app-server or subagent availability. Generation/inspection within a running stage belongs
   to the appropriately scoped writer/builder/checker, not its orchestrator. An explicit
   visual-work request outside a stage (ordinary language or `$amc:visuals`) may perform its
   named asset task in the invoking host. Automatic skill selection supplies guidance only;
   it grants no write authority. New skills retain the host default of automatic selection.
   Unknown host permission methods fail closed with saved request/diagnostic evidence;
   no model supplies consent. Native qualification labels exactly the tested surface/role.
   We will not claim app-server/subagent image support from an interactive image test.
5. Codex charter amendments: RULE-13 candidate decisions, RULE-27 wave renewal, RULE-34
   optional native visuals, RULE-36 owner-linked deferral, edition/date. All new instruction
   resources and scripts cite existing rule IDs. Root Claude charter remains unchanged.
6. Candidates are recorded at discovery and resolved before merge (closeout gate blocks
   while open). A missing exact prior owner decision asks once, even in one-shot. Reuse
   requires the checker to match issue, location and disposition in the cited decision.
7. Unregistered discovery uses explicit exact cwd and UTC window, is opt-in, and stays
   outside AMC totals. Live project-t verification includes before/after HEAD, status, index
   flags and AMC-state snapshots. Read-only reporting must not create ledger/lock files.
8. Flag protection targets the observed merge refresh and fixture-reproduced switch/commit
   refresh cases; do not generalize to unrelated Git commands. Compare archive tree/index
   identities before mutation. Support failed merge recovery and explicit abort/continue
   without claiming the wrapper resolves conflicts. Retain a check-only path if a command
   does not need flag toggling on the qualified Git version.
9. The owner's explicit supporting/temp location governs resumable scratch. Do not copy
   known secrets into any evidence location: sanitize before capture, use synthetic test
   screens, and inspect images with a native visual tool before selecting them for commit.
   The review record states the inspection and limitations; raw secret-bearing screenshots
   are not archived. User-named connector sources only, linked by reference. Moving raw
   secrets into .git would not solve disclosure and would contradict the requested layout.
10. Asset states distinguish generated candidate, selected within approved brief scope,
    independent written-record review, native visual inspection and owner acceptance.
    Owner acceptance is only an actual user decision, reusable when applicable. Claude's
    text-only transport does not visually review binaries. Run usage checks before image
    batches; image-specific usage remains unknown absent native counters, never estimated
    from text-token totals. Optional tools do not silently expand scope or require keys.
11. Stamp each native probe/review with actual CLI versions, refresh risk-question release
    fields, and requalify affected facts if versions change mid-iteration. Current command
    PATH reports Codex 0.166.0 / Claude 2.1.318; run 6's 0.167.0 sessions remain historical
    evidence, not qualification of this CLI. Record source surface separately.
12. Five laps per review subject. Continue after minor fixes while laps remain. Completion
    targets an independent READY on final changes, with no open findings; at the cap disclose
    remaining findings and ask the owner one concrete decision, without silently adding laps.

## Plan lap 2 resolutions

- Per-command Git settings disable detached auto-GC/maintenance; no global config changes.
  Background custom hooks are outside the wrapper's control: an inherited live lock blocks
  honestly rather than being stolen. A fixture forces auto-GC and verifies subsequent lock
  acquisition. Closed journal/listing copies go to the common Git directory's
  `amc-archive-history/` immediately on restoration, surviving linked-worktree removal.
  Open journals block removal; run archival must include this runtime evidence.
- Every probe records the resolved CLI executable and native handshake/session metadata,
  not PATH version alone. Surface/version mismatches are recorded separately.
- Fixture evidence (`private/git-refresh-probe.json`, `private/git-commit-refresh-probe.json`):
  denied archive traversal occurs in merge, switch and commit -a; ordinary staged/--only
  commits do not require toggling. The latter use a check-only path under the same lock.
- Implementation choice for wave decisions: the controller, not the stage model, owns the
  configured question after verifying the clean checkpoint. It records the real response,
  commits it, persists a receipt and passes its path to the next thread. This gives one
  authoritative question and preserves EOF/stop answers. The stage must not duplicate it.

## Plan lap 3 resolutions

- Without an effective wave stop the controller asks nothing, renews under existing
  stage/scope authority and stores a config/grant/checkpoint receipt with no answer field.
  The committed continue-answer requirement applies only when a wave stop is configured.
- While a wave question is pending, preserve its checked HEAD, spec and settings. The
  controller reacquires the stage lock for the decision-only commit using the Git wrapper.
  Verify the recorded answer hash and reject any other HEAD/config/spec/working-tree change;
  save the real decision and pause on drift. Re-run renewal validation, worker/worktree,
  archive and authority checks after the answer and before dispatching the next thread.

## Development review-cap exception — evidence correction

After features integration lap 5, the code and prior findings were clear; one new minor
finding concerned this work's cache-count evidence. The owner's standing instruction to
continue until READY authorizes one focused sixth review of that corrected comparison.
The exact request, prior erroneous record, complete 74-file comparison and resolution are
in review-resolutions.md and cache-preservation*.json. No package changes, reset of lap
count, new subject or alteration of the plugin's five-lap default accompanies this exception.
