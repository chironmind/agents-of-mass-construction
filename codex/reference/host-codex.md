---
type: reference
summary: Native Codex host actions and independent review with usage fallback.
---

# Codex host

## Plugin root

`<plugin-root>` is resolved from the installed skill; `<common-root>` is its `common/`
child in the bundle, or its sibling `../common` in the checkout. Missing shared files mean
an incomplete package: build `scripts/amc_package.py` from the source and reinstall.
`<check>` is `python3 <common-root>/scripts/amc_check.py --host <plugin-root>`.
Quote absolute paths. Common commands `amc:<name>` are typed `$amc:<name>` in Codex.
Common references, templates, schema, charter and glossary come from Common root;
this addendum, host glossary, agents, native scripts and host templates come from Plugin root.
Codex CLI 0.166.0 and Claude Code 2.1.319 were checked for stage B, 2026-11-06.

## Ask

In the controller, call `amc_ask_user` with one question and structured `choices`, each
`{id,label,description,aliases}`. IDs are stable meanings; labels are short human text
(for example `keep-guided` / `Keep guided`), descriptions state the scope, and aliases
are explicit alternatives. Legacy string `options` remain supported; never supply both.
Structured calls also require `inputs`: project-relative paths for the actual subject
and every relevant input, including design documents and review records. Use `[]` only
when no additional subject exists. These files are hashed before asking and before
consuming the answer. Native and legacy calls without explicit paths conservatively
bind active project files, including ignored and untracked subjects outside `docs/`.
Git metadata, decision/execution/temporary transport logs and an explicitly excluded
historical archive are outside this fallback. Opaque submodule or directory-link
subjects require explicit file inputs rather than an incomplete implicit scope.
The shared normalizer rejects ambiguous mappings before asking. It waits for a real
answer, writes a verbatim decision record, and returns its path, selected option ID,
selection provenance and scope validity. Commit
that record with the work that acts on it. Include document summaries and approval terms
in the question. Use `<common-root>/reference/stage-documents.md` → "Approval" for the inline
brief. For a spec or plan walkthrough, follow `<plugin-root>/reference/host-approval.md` → "Approval".
In the controller include the brief or report in the relayed question. In ordinary chat show
it before the question. Retain it in the decision record.
Tell the user to enter `[SECRET:<name>]` placeholders. If an answer nevertheless contains a
secret, replace it in the decision record before any commit; do not copy it into a prompt or log.
In ordinary Codex chat use its available user-question tool, or ask in chat and end the
turn awaiting the answer. Use the question tool's `options` field for actual selectable
labels when the surface supports every choice and can correlate its response. Keep all
descriptions in the question record; do not silently omit choices to fit a tool limit.
Otherwise show the complete numbered menu. Terminal questions display numbered labels.
Never infer a missing answer. Native permission questions remain
under the host's normal policy and go to the user; one-shot does not waive them.

The raw `answer` is evidence, not an approval token. Act only on a valid selected meaning
for the exact pending ID and scope; `scope_valid:false` or a null selection authorizes
nothing. Case and Unicode whitespace normalize; punctuation, conditions and undeclared
aliases do not. Unmatched text at an authorization question is a change request. Preserve it and resolve it before asking
for authority again. A walkthrough selection requests explanation, never approval.
Execution setup records such a response and pauses with its raw wording and record
path. Resolve that request in the owning conversation before invoking setup again;
do not loop back to the mode menu automatically.
Number matching requires the exact numbered menu to have been shown. A replay returns
the stored receipt, not a new approval or instruction to perform its action again.
The scope binds the current deliverable ID, spec, relevant document/configuration
hashes and requested action; unrelated decision-only commits do not change that scope.
Changed scope retains the response without authority and requires a refreshed question.
An unscoped v1 question expires and requires a fresh answer, including before
first intake. A v2 pending question resumes with its saved ID while its scope matches.
Setup and wave recovery retain that ID and any received answer until their owning flow
consumes it. An invalidated wave answer remains recorded without completing the gate;
after restoring a stable phase boundary, obtain a fresh scoped continuation decision.
Conflicting native choice responses remain unapplied and require a fresh correlated
answer; never forward their raw approval label as an authorized native choice.

For an issue-route pick, ask one question with only the notes numbered in it: file none, all, or some.
Offer native selections or named choices for none, all and some; some supplies typed numbers
for the notes in that same question. Tell terminal users that bare numbers select notes and
named all/none are available. Record the raw answer verbatim and read typed numbers from it
as the pick, independently of numbered-menu matching or the selected option ID: raw `2`
picks note 2. This is not an authorization answer. Retain native none/all/some selections;
the authorization-question rules above still apply to ordinary authorization questions.

## Approval

For every approval, including a phase merge, follow
`<plugin-root>/reference/host-approval.md` → "Approval".

## Subagent

For the shared intake procedure's record writes, use one writer task to save each answer
and update `<deliverable-root>/supporting/handoff.md` together. Give the exact sanitized question,
options and answer, the record paths, and the next unanswered question. The handoff is
a current-state index of at most 80 lines linking the verbatim record and existing
authority. Do not start a second writer just for the handoff. Finalize and record the exact
pending question before offering it to a blocking question tool or ending the chat turn;
use a writing follow-up when needed. Around every writing follow-up, run the writer usage
gate for one, take a fresh snapshot and run a fresh stray check with the same named allowed
paths after it returns. This also applies to final-status follow-ups in Clear.
Save to disk before the next interview question; do not stage or commit each answer.
Include the handoff in that writer's named allowed paths for the stray check. The shared
stage-end, stop and non-interview-question commit boundaries still apply (D9, D10).
During intake, the handoff shares the intake record's exception to the common pre-question
clean-tree rule; those expected changes stay uncommitted between interview questions.
After interruption recover both together under the common intake resume procedure,
committing kept records unchanged without a writer or gate; a handoff is not a gate subject.

Explicitly use native collaboration spawn with a fresh context (`fork_turns: none` where
available), configured model and reasoning effort. Hand in the matching
`agents/amc-writer.md`, `amc-checker.md`, `amc-builder.md` or `amc-scout.md`, the task and
bounded inputs. These files are instructions, not automatically registered custom agents.
Use task names `amc_<role>_<slug>`, where role is writer, design_writer, checker, scout or
builder. The description includes stage and phase. Give the role's absolute worktree
path and require every shell command to use that directory; native spawn does not set cwd.
For a builder, create its test temp folder with `<check> temp --root <worktree> --label brief-test`,
give its path in the task and require the builder to set `TMPDIR` to it
(`<common-root>/reference/stage-common.md` → "Run boundary").
Create builder worktrees yourself from the phase branch, as the build procedure says.
Dispatch only up to the host's actual available concurrency, budgeting that batch's count.
In ordinary chat first run `amc_usage.py --root <project> identity`. It verifies the exposed
CODEX_THREAD_ID/CODEX_SESSION_ID against native session metadata. Register the returned UUID
as the orchestrator with `register --session <uuid> --role orchestrator --stage <stage>
--model <host-model> --effort <host-effort>`. If identity is unavailable, retain that warning;
do not guess from the newest session file or ask an unrelated product question.

Record Unix time immediately before each dispatch. A spawn may return only a collaboration
alias such as `/root/amc_writer_intake_record`, not a session UUID (demo run 5). Register it:
`amc_usage.py --root <project> register --session <returned-alias-or-uuid> --role <role>
--stage "<stage> phase <N>" --model <configured-model> --effort <configured-effort>
--parent <confirmed-orchestrator-uuid> --since <dispatch-unix-time>`.
Omit unavailable parent/time values rather than inventing them: the report shows unresolved
coverage. Exact parent, alias, cwd and registration interval bind the eventual UUID; later
alias reuse gets a new registration. UUID-returning hosts/controller events stay supported.
Run `amc_usage.py --root <project> report` at a saved stage boundary to refresh actual counters
and observed bindings. Missing counters are unknown, never zero.

## Continue a subagent

Use the native follow-up task operation on that agent's returned id to obtain a missing
report. Wait for completion. For substantive fixes spawn a fresh agent. Do not invent a
close-agent call: this release exposes follow-up, wait and interrupt. Finish or interrupt
and await every worker before a saved stop. Report interrupted work and preserve files.

## Review lap

Follow `<common-root>/CHARTER.md` → "Review" for the gate, fixes and review limits.
Fix every blocking and minor finding. Only the user's recorded decision on an issue
may leave it open.

Reviewer continuity is automatic only for an exact qualified binding.
`python3 <plugin-root>/scripts/amc_preflight.py --review-continuity --root <project>` runs
a finite synthetic baseline/fix through separate production executions, native history
inspection and canonical recording. It checks cached input, multiple native requests,
distinct result IDs and an unchanged outside-Git working directory across process restart.
Qualification is separate from the fresh review profile and invalidates when the runtime,
CLI, model, effort or profile changes. Unavailable continuation retains the qualified fresh
route; it does not weaken required evidence. The Codex transport currently uses fresh
sessions because its adapter cannot prove preservation of dynamic tools, selected
capabilities and model-fallback controls through native resume/read APIs.

Supply the full intended source/context input inventory on each call. For a matching
Claude session, the adapter tells the reviewer in its dispatch instructions to use the previous
canonical lap, its open findings, retained evidence and complete changes, and to report missing
necessary context. It preserves the caller's original instructions for recording. The adapter
retains unchanged bodies, rehashes every delivered boundary,
and sends complete file changes plus the full commit-to-commit subject diff. Previously
delivered boundaries remain tracked even if omitted from a subsequent input list.
Replacement sessions receive full current boundary bodies and all carried findings.
Do not change the subject's path scope or requirements without their existing authority.
Public lap metadata contains opaque IDs, hashes, source heads and counters. Private session
records, before-images and working-directory/native-history locations stay under ignored
`docs/supporting/temp/amc/review-sessions/`. Native history remains in its native storage.

Inspect `python3 <plugin-root>/scripts/amc_preflight.py --review-session-status --root
<project>`. After interruption, `--recover-review <subject>` on that command waits for a
known running native process or imports a matching completed result without another model
call. It leaves the result available for the ordinary canonical record command. An ambiguous
completion stops; preserve its attempt and history rather than resending its prompt.
The existing project dispatch lock covers continuation and recovery. Usage is charged once
per native result, using invocation totals rather than cumulative session billing snapshots.

Before a new run's first stage, after project/evidence setup, qualify the selected review
profile first with `python3 <plugin-root>/scripts/amc_preflight.py --review-budget
--root <project>` when no current qualified binding exists. Then run
`python3 <plugin-root>/scripts/amc_preflight.py --root <project> --host <actual-host>
--route <actual-permission-and-network-route>`. Use the actual host's normal approval flow.
It checks Git scope, configured signing, account readings, verified thread identity and a
tiny synthetic request through the selected review route. No project documents are sent by the probe. Record unverified
capabilities; required Git/signing/reviewer failures stop before the interview. Do not change
global permissions, signing or authentication to make a check pass. Version/login/effort-status
alone do not prove connectivity (demo run 5). Reuse the saved preflight only for the current package, host route, reviewer choice,
selected provider/route and actual selected binding. Recompute selection after a choice or
`reviewer_fallback` change and repeat preflight if selection or binding differs. Budget
qualification reuses only a matching full `binding_record`, including the counter method;
otherwise qualify that binding. Settings changes preserve unrelated immutable profile
receipts and historical lap evidence. The top-level preflight `reviewer` remains the configured
Claude binding; `checks.reviewer` records the actual provider, selection and model/effort. Compare the saved package_hash
with `python3 <plugin-root>/scripts/amc_package.py --identity`: it covers actual host and
common runtime bytes, including an installed bundle; a common-only change invalidates reuse. Every real lap still validates
the actual request. Prefer claude-opus-5-5 / xhigh by default.

With `codex_reviewer: always` in `amc-codex.json`, a fresh independent Codex reviewer takes
every lap with binding `reviewer_fallback` (gpt-6.1-sol / xhigh by default), route `configured`
and reason `setting: always`. This direct choice takes precedence over `review_fallback: never`.
A measured Codex usage stop still stops and retains an attempt without a model call.
New always laps and selection probes do not inspect Claude's executable, windows, profile,
continuity binding or history and do not start Claude. Existing prior-attempt recovery and
pending-result guards may read retained Claude records/history: import a completed result
without another call; a live or indeterminate prior attempt stops before new selection.
Codex review laps remain fresh, with continued canonical numbering and carried findings.

With the default `codex_reviewer: fallback`, `review_fallback: usage-only` permits a measured
Claude usage stop, explicit native quota refusal, or positive pre-dispatch proof that its
configured executable is absent to select Codex. Measure Claude first: its stop wins and
skips executable/version probing. Otherwise use tri-state executable resolution: any usable
executable on the effective invocation PATH is present, even after an unusable candidate.
On a resolution miss, a successful native version probe retains Claude. Absence requires
both native version ENOENT and strict filesystem proof of missing candidates through
accessible resolution directories/ancestors. The reason is exactly
`Claude cannot run: configured executable absent`. Existing non-executable candidates,
denied access, inaccessible parents, dangling/ambiguous symlinks, or unresolved relative or
empty PATH entries make a miss indeterminate. The invocation cwd is unknown during this
lookup. An indeterminate result retains Claude for the ordinary invocation. Diagnostic or
finding text never proves absence.
`review_fallback: never` stops on this absence, measured Claude stop or quota refusal.
Codex's own measured admission is required on every selected Codex lap; its stop stops.
A negative verdict, malformed reply, bad metadata, packet overflow, unqualified profile,
authentication error, generic preflight/command failure, arbitrary nonzero exit, timeout,
interruption or indeterminate completion is never a fallback trigger. There is no transfer
after a host approval denial. Preserve the destination/payload announcement, scoped
authorization and normal host approval flow for every selected provider.
After upgrading a project with `review_fallback` in `amc.json`, run
`python3 <plugin-root>/scripts/amc_manage.py --root <project> init` from the clean main
checkout once the current stage has released the run lock and the build has removed every
brief worktree. With the previous AMC installation, answer any pending controller question
or recover the controller and workers recorded in `amc-controller.json`, and finish or
recover any open brief. Then rerun `init` and resume with the upgraded installation. Initialization moves the saved value into `amc-codex.json`.
Announce the selected provider/reason. Surface the review destination and concrete payload scope when
establishing authority, reuse recorded approvals within scope, and obey host approval rejections.
After preflight, commit its safe execution records (the preflight and synthetic reviewer)
before the interview or any worker dispatch. On failure, save those records in the blocker
checkpoint before reporting the stop; include the exact attempt path and bounded diagnostic.

When submitting, recording or retrying a review, follow
`<plugin-root>/reference/host-review.md` → "Submit and record a lap".

## Usage

Before first-stage preflight, run `amc_manage.py --root <project> init` at a clean saved
boundary to initialize the sidecar and ignored evidence layout. A project with shared settings and
no Codex sidecar belongs to the Claude edition. For a
fresh project the settings loader supplies defaults until setup commits them. This setup
is idempotent; don't rerun it on expected uncommitted intake answers. Register native
identity as "Subagent" says. There are no status-line hooks to install.

With `codex_reviewer: always`, Claude windows are not read for a new review or selection
probe, and no Claude session is started. Check the selected Codex reviewer's own admission;
a known stop stops even with `review_fallback: never`. Prior-attempt recovery and guards
retain their existing record/history reads.

Controller: call `amc_usage` with provider `codex` for the actual worker batch or `claude`
for a lap, and `count`. It refreshes native account windows and returns `decision` plus timestamped `windows`.
Ordinary chat: run `python3 <plugin-root>/scripts/amc_usage.py --root <project> budget
--provider <codex|claude> --count <n>`. Unknown/stale windows warn once per stage and continue;
known worker-budget failure stops and saves work. A preferred reviewer stop first evaluates
the recorded fallback policy and the alternative provider's own admission. Claude windows come from completed review
responses; no idle Claude session or guessed percentages are required. Use `amc_usage.py`
for native usage; the old copied Claude transcript readers are removed.
Report: `python3 <plugin-root>/scripts/amc_usage.py --root <project> report`. It keeps latest
cumulative totals per registered session, with role/stage/model; no duplicate event charge.
Older unregistered activity and detailed context-source estimates are explicitly unknown.
The report includes unresolved aliases, unmeasured sessions and orchestrator coverage.
Account refresh failures retain app-server stderr and report its path. Existing unknown-window
policy remains unchanged; a warning is not evidence that a budget was successfully enforced.

## Cross-host review history

A Claude-edition lap has no metadata sidecar. Its Codex-host follow-up uses a fresh,
complete baseline with the previous lap and all its carried findings. Lap numbering
continues in the same subject ledger. To include a Claude plugin file explicitly, use
`--input claude-plugin:/absolute/plugin/file`. The AMC manifest identifies the edition.

## Progress page

The controller streams native stage/worker/command activity. In chat give concise progress
at stage/wave/review boundaries and questions. `status --activity ...` supplies current
facts. Native progress is the default. `reference/sites.md` defines the optional static
export and Site relay contract; this release keeps hosting disabled pending its separate
private-Site qualification. No Site or upload is created by a controller.

**Create:** announce native progress once; no hosted page or URL setting.
**Open:** show `<check> status --compact` at a saved boundary. It gives the active
deliverable's ID and title, or null before intake. History gives ID, title and completion.
Use `<check> context` for paths and full `<check> status` for cached `usage.windows`.
**Update:** show the supplied status facts concisely, including the question/approval brief.
For an explicitly requested local page run `python3 <plugin-root>/scripts/amc_sites.py
--root <project root> export`. This exports only the allowlisted committed facts. Use the native
usage report for session counters and the read-only audit for totals. A failed refresh
leaves native progress available. Treat every presentation result as non-authoritative.

## Clear

For every stage end, before final commit and lock release, write the handoff from
`<plugin-root>/templates/handoff.md`, with completed work, pending work and next command.
Prefer the writer already saving that checkpoint, within its named allowed paths; keep it
at most 80 lines linking detailed decisions and execution records. Reuse/follow up that
writer for final factual status, with the usage/snapshot/stray checks in Subagent. If no
writer is saving it at a normal stage end, run the usage gate for exactly one checkpoint
writer, then dispatch that one writer. Never report a merge completed before it succeeds.
At a usage stop, start no worker or writing follow-up. Follow the common Stopping procedure
directly: save factual stop state, linked work/attempts and the resume command in the
handoff, using the existing writer-authored index where present. This is the common
stop-recording action, not a new product-writing task or permission to exceed the usage limit.
In controller build threads, finish exactly one wave, save the clean handoff and return
`renew` if another wave remains; the controller owns the shared procedure's wave-stop
question and continuation. Never ask it twice or begin another wave in this thread.

A stage never clears itself. An individually invoked stage ends with a committed handoff
and the next command for a **new** Codex session. PBBM instead uses the continuous chat
relay below. The legacy native terminal controller starts an independent thread per
stage: `python3 <plugin-root>/scripts/amc_run.py --root <project> [--argument <rough-idea>]`.
Run it in a user-connected terminal. It saves pending decisions if no terminal is attached;
rerun there to answer. It inherits normal sandbox and approval policy; never add bypass flags.
Guided mode returns after one stage. Explicitly rerunning it continues with a new thread.
For one-shot, after spec approval run `amc_manage.py --root <project> authorize` in the
user's terminal, then the controller. The recorded grant covers the named phases and local
merge, is rechecked before each stage, and never changes shared `amc.json.stops`.
Do not launch a nested controller inside a stage thread or a hidden background parent loop.

## PBBM

One invocation owns the phase chain. The current chat is a visible relay; product stages
run in independent native threads. Do not apply the individual-stage chat stop above to
this relay, or run a stage in it. After a normal stage approval the controller continues.

1. Launch `python3 <plugin-root>/scripts/amc_pbbm.py --root <project> --chat` through the
   normal host execution tool with a persistent PTY and a short initial yield. For a spec
   revision, replace any secret in the request with `[SECRET:<name>]` before recording or
   passing it as `--revision <request>`, preserving all other words. Use safe argument
   quoting. Its fresh spec
   thread reviews and asks for approval, then the same invocation continues the chain.
   A stopped spec remains pending; current execution scope is selected after approval. Use the
   actual permission route needed for Git writes, configured signing, and app-server
   network access; no bypass flags, removed identity variables, or invented approvals.
   The adapter frames stdout/stderr as JSON lines and disables terminal echo/canonical
   input. It checks main's committed evidence-ignore rule before writing private logs.
2. The `started` event gives the PID, ignored evidence directory and `host_session_file`.
   Save the execution tool's returned session handle and the current native relay session
   ID to that JSON file, using a structured file write. That file is referenced by the
   manifest; the controller state also points to the evidence directory. Private events,
   pending question and manifest stay in `docs/supporting/temp/amc/`, never /tmp.
3. Poll the same execution session at bounded intervals and relay meaningful `progress`
   events. A version-2 `question` has an ID, kind, full question, structured choices,
   display labels in `options`, document scope and, for permissions, exact request
   context. Present its labels through the host tool's selectable `options`. Preserve
   every option and the relevant details; a permission applies only to that request.
   Await the user's actual reply. Silence, model preference and a one-shot grant cannot answer the question.
   With an asynchronous question tool, keep the PTY alive while waiting. If the host
   needs a turn end to collect input, retain the session handle and pending question for
   the next turn, without claiming the chain completed.
4. Keep exactly one owning-chat question outstanding regardless of expected reply shape.
   If the host exposes a tool-call/item reference when asking, retain it before consuming
   an answer and send `{"id":"<pending-id>","presentation":"native","question_reference":"<actual reference>"}`.
   Forward a referenced reply as `{"question_reference":"<actual reference>","response":<answer envelope>}`.
   An unmatched or unbound supplied reference is no decision: retain it and use a supported
   single-question fallback. Do not strip its reference to turn it into unreferenced
   consent or match a truncated question echo. If the host cannot bind references, use
   a numbered chat/terminal presentation that returns an actual unreferenced answer.
   For a numbered fallback, show every `N. label` and description in the same order,
   then send `{"id":"<pending-id>","presentation":"numbered"}` before the answer.
   A bound native presentation requires its reference on every reply; a freshly displayed
   numbered fallback clears that binding and requires a new actual response.
   These presentation records assert the actual display; they are not host authentication.
   Forward only the actual reply, word for word, using
   `{"version":2,"id":"<pending-id>","answer":"<actual reply>","selected_option_id":null,"selection_source":"free-text"}`
   for unmatched text, or the exact selected ID and observed `native-id`, `label-match`,
   `number-match` or `alias-match`. A native label is `label-match`, not a native option ID.
   Legacy `{"id":"<pending-id>","answer":"<actual reply>"}` is still accepted and normalized
   against that pending question's stored choices. Use write-stdin on the same session
   and a JSON serializer, not shell interpolation. Never rewrite conditional text into
   an approval token. Setup accepts `Keep guided` / `keep guided` and declared aliases;
   unclear text creates no grant. Records keep raw wording, descriptions, selection,
   provenance and scope. Empty or multiple answers cannot select an option.
   Request secret placeholders and redact an actual secret before forwarding/recording
   as the existing Ask procedure requires. Never prequeue answers or replay a permission.
   A `rejected` transport event repeats the same question ID without ending its stage.
   Correct a proven framing error only for the actual current reply. Never remap a stale
   question ID or strip a mismatched reference to make it fit; obtain a fresh correlated
   response through a supported presentation. Do not invent another answer.
5. Continue relaying through all authorized stages. Existing valid one-shot grants are
   reused; otherwise the mode choice appears here once at setup or after a genuine scope
   change. Guided PBBM covers the active phase with configured approvals; one-shot covers
   its recorded phases/local merges. Keep actual stop/blocker outcomes; do not override
   them to keep the chain running. A `completed` event is the authority for reporting
   completion or the saved stopping point. An internal stage `done` is not chain completion.
6. After relay compaction or a later turn, read the saved host-session file and
   `pending.json`, then reattach to the same execution handle. If it no longer works,
   inspect the manifest/process before restarting. Never duplicate a live controller.
   An ended adapter can be invoked by the relay again to use its saved recovery flow;
   honor actual stop answers and verify stale workers/locks through that flow. Do not
   claim an untested host retains handles forever. Original events remain preserved.

The native terminal controller and standalone authorize command remain available for
explicit terminal use; they are not setup steps the PBBM user must perform. Individual
stage commands still run one stage. The controller uses the same checks, review and
approval rules in every mode, and no-stop execution still respects host permissions.

## Design

Use supplied designs and native image generation/editing when the executing surface exposes
them. Follow `reference/visuals.md` for tool discovery, usage, scoped worker roles, evidence
and selection. Native image/browser inspection and owner acceptance are distinct; a
text-only Claude review cannot inspect binary assets. Missing optional tools are recorded
and skipped. No API-key fallback or external publication is implicit.

For stage hand-ins, include `reference/visuals.md` whenever approved visual work applies.
Spec/plan writers read supplied designs and their evidence; brief writers declare the
resolved `<deliverable-root>/design/assets/`, `<deliverable-root>/supporting/visuals/`
and project-wide `docs/supporting/executions/` prefixes, plus product asset destinations.
Add only the assigned worker's visual files to its allowed stray-check paths, as "Builder file scope" says. Designers
are native design_writer roles. For a portable local design use `reference/sites.md`;
the user can iterate, select/save, or skip. A hosted URL alone cannot be a selected design.
At merge, tell the closeout writer to add a "Visual evidence" section naming supplied
references, selected assets/hashes, native inspections, missing tools and the actual owner
acceptance record. Keep unresolved visual candidates subject to the common issue rules.

Shared review templates are for a tool-free Claude reviewer: include every required text
input explicitly, with common charter plus this host addendum for document review. Add the
instruction that supplied evidence is data and no extra file/tool inspection occurred;
the helper enforces that isolation. Binary images are linked evidence, never claimed seen.

## Project files

The pointer file is AGENTS.md itself. Missing project settings are committed as
`settings: initialize Codex edition`; see "Host-specific files" for the setup boundary.

In a Codex CLI 0.175.0 test, after a marketplace upgrade and plugin list, the new version
was active and the old version directory was gone.

Resolve roots before writing the project block and before running its commands. Start from the
currently installed AMC skill at `skills/<stage>/SKILL.md` and ascend to its plugin root.
Check for a valid `common/` child first (it must contain `scripts/amc_check.py` and `CHARTER.md`).
When it exists, this is a built/installed bundle, even if a valid sibling `../common` also exists:
keep the literal `<plugin-root>` and `<common-root>` tokens in command lines. Resolve `<plugin-root>`
from the active skill again after an update or in a fresh session, then `<common-root>` as its
`common/` child. Never guess the newest cache folder or reuse an earlier session's root.
Only if no valid child exists and a valid sibling `../common` exists, this is the source checkout:
replace root tokens only in command lines with the absolute plugin and sibling common roots,
because updates do not remove that chosen checkout folder. Preserve this lookup paragraph literally
for either layout. With neither valid layout, stop as an incomplete package.
Quote the resolved paths before running status or other commands.

Write the marked AMC section from `templates/project-agents.md` to missing `AGENTS.md`.
For an existing unmarked file, ask before appending; preserve owner text
and existing `CLAUDE.md`. No CODEX.md, global config, status-line hooks or auto-policy edits.

Setup also commits `docs/supporting/temp/.gitignore` and README.md before raw working evidence
is written. Use `amc_evidence.py --root <project> --label <purpose>` to allocate a private
working directory there; never use system-temp paths for prompts, snapshots or commit bodies.
Keep concise execution records outside temp. Cleanup is an explicit end-of-run operation:
archive, verify all hashes, commit the archive reference, confirm no workers are active, then
remove only the verified temporary evidence under the user's cleanup authority (run 5).

## Settings

Offer orchestrator model/effort, reviewer model/effort and execution mode alongside the
common settings choices. Ask "Who reviews each lap?" with the current value first:
`fallback (Recommended)` (default: prefer Claude; Codex takes a lap under the fallback
policy) or `always` (a fresh independent Codex reviewer every lap). Persist only an answered
choice as `codex_reviewer` in `amc-codex.json`, never in `amc.json` and never as a value of
`review_fallback` (which stays `usage-only|never`). `reviewer_fallback` is Codex's model/effort
binding; `reviewer` is Claude's. Offer Codex's binding when selected. Current/default values come from amc-codex.json/codex-defaults.json;
write only answered changes to the sidecar and commit it with their decision records.
Shared keys remain in amc.json; never persist the effective one-shot stop overlay. Changing
execution bindings revokes the existing grant. Guided mode restores raw stops; one-shot
requires the actual post-spec scope choice through the controller or terminal authorize
command. Selecting a label in settings alone cannot create a consent receipt.
Design's Codex default is `off`, overriding the common settings page's example `ask`.

## Host-specific files

The pointer file is AGENTS.md itself; no second file is created during ordinary Codex setup.
Commit missing sidecar/evidence setup for an older Codex project as
`settings: initialize Codex edition`, including its execution records before dispatch.
During setup, preserve existing owner guidance in AGENTS.md and CLAUDE.md.

## Models

Worker bindings are shared `amc.json.roles` or a brief's model/effort. The orchestrator and
reviewer are in `amc-codex.json`. Use explicit available model ids; do not silently fall back.

## Versions

`codex --version`, `claude --version` give `Codex <x>, Claude Code <y>`. Re-probe experimental
dynamic tools, subAgentActivity and usage formats whenever either release changes.


## Archive operations

When `exclude_archives` is enabled, replace raw merge/switch/commit and worktree removal
calls with `python3 <plugin-root>/scripts/amc_git.py --root <checkout> -- <command> ...`.
The wrapper checks archive identities and journals temporary index flags for operations
that traverse denied archive paths. In common procedures, use `<check> dirty --root <project>`
in place of raw `git status --porcelain`. Pass the checkout being checked, including a
linked worktree. With exclusion enabled, the inventory skips only its top-level historical
`archive/` and still reports changes elsewhere. `{"changes": {}}` means the checkout is
clean within that scope. Filesystem and network access still follow the host's permissions.
For shared mutation commands use this wrapper; the common checker's own Git calls bind the same host
policy automatically. Do not replace the entire Git process with a broad archive ignore.
Merge, switch and commit-all operations use the journal. Ordinary staged/--only commits
use a check-only path.
Recovery acquires the operation lock, restores/verifies the exact flags, and never removes
index.lock or aborts a merge. Open journals or unexpected flag changes block checkpoints.
Use `-- recover` after an interruption and `-- check` before closeout. An unsupported
operation reports its limit; do not work around it by toggling flags manually. Failed
merge conflicts still need normal scoped resolution/abort; the journal is not a merge tool.
Closed evidence survives worktree removal in the common Git dir's `amc-archive-history/`;
include that directory in the private run archive before any cleanup.


An archive flag mismatch diagnostic lists original/current flags and exact restoration
commands. Preserve the evidence and restore the recorded flags after verifying no operation
is live. To intentionally keep different flags, obtain a specific owner decision naming the
checkout/entries, keep that committed decision and the old/new snapshots, and while holding
the controller lock update only `archive_baseline` in `amc-controller.json` to the verified
`amc_git check` result. Record the decision path/hash in `archive_baseline_decision`. Preserve
closed journals in common `amc-archive-history/` before removing their obsolete per-worktree
last-journal marker; never remove an open journal. No baseline is silently adopted on resume.
A missing/prunable worktree is reported with its admin directory and journal state; restore
it or explicitly approve preserving its admin evidence and pruning after its workers stop.
