---
type: plan
summary: Fix the Codex demo's evidence loss, native usage attribution, checkpoint overhead and execution preflight, with Claude review.
status: authorized; Claude plan review ready (lap 3)
---

# Codex run 5 fixes

Implementation authorized by the maintainer on 2026-11-05. Source baseline is the current
`v1.5-build` checkout at `75155fa89e32d3b00c30ca13c4681304c6693b99`; source changes are confined
to the independent `codex/` package and this work's supporting records. The explicitly
authorized evidence relocation also changes the sibling project-t working evidence paths
listed below. The original Claude plugin and charter remain unchanged.
The incident evidence is in `../demo-run-5/report.md` and its private run archives.

## Direction and interview, verbatim

Earlier decision, applying while the demo was running:

- Question: Should I fix these audit-trail defects in the Codex plugin now, preserving the failed attempt, or record them for changes after this demo?
- Options: Fix now; preserve the failed attempt | Record for after this demo
- Answer: Record for after this demo

The maintainer subsequently asked:

> what is this dump folder? What do you mean address the recorded defects? what have you been doing?

After clarification that the demo had been analysed and archived but the plugin was
unchanged, the maintainer authorized this work:

> ok, but that sh9ould be under docs/supporting and we should give it a better name than dump we could even call it temp and cleqr it out after. As for the changes please make them as the demo is over

No new product-scope questions are needed. Existing authority requires Codex-built work
to be reviewed by Claude, specifically `claude-opus-5-5` with `xhigh` effort. Review the
plan and implementation, resolve findings, and retain prompts, responses and failures.
No additional approval is needed to implement these authorized fixes. Publishing,
remote pushes and starting the next demo are separate actions.

## 1. Evidence layout and lifecycle

Use `docs/supporting/temp/amc/` for private working evidence: prompts, snapshots, commit
bodies, subprocess streams and manifests. Create narrow local
ignore rules plus a tracked explanatory README; never put credentials into them. Maintain
small committed execution records in `docs/supporting/executions/`, pointing to the exact
attempt and its state. These are records for future agents, not a requirement to read every
raw log. Failed and interrupted attempts survive; retries allocate new identities.

Resolve storage to the main worktree using Git's common directory and worktree metadata,
even when reviewing a linked builder worktree. Record the reviewed cwd/branch separately.
Only the orchestrator commits execution records in the main checkout; removing a builder
worktree must not remove evidence or introduce records outside its brief's allowed files.

Add a small stdlib helper for unique project-local work directories and execution records.
Reject path traversal and symlink escapes. Raw files/directories use 0600/0700. Save inputs
and a started manifest before a subprocess starts. Never use automatically deleted system
temporary directories for resumable runtime work. Atomic writes may still use adjacent
temporary files, as they already do, inside the destination directory.

Create tracked `docs/supporting/temp/.gitignore` (ignore everything except itself and
README.md) and a tracked README during project setup, before any raw inputs are written.
Existing projects initialize this layout and commit it through the normal setup path.
Do not rely on .git/info/exclude. A fresh clone with private evidence restored stays clean.
The reviewer's empty execution directory is the sole directory-location exception: use a
durable unique directory under `~/.local/share/amc/reviewer-cwd/`, outside any Git tree.
It holds no inputs, stdout/stderr or resumable scratch; all those stay under the project's
supporting paths. Verify no ancestor has `.git`, clear inherited Git repository-selector
variables, set PWD to that directory and verify Git discovery fails. Never delete it
automatically; the execution manifest names it. A live synthetic reviewer must confirm
that its host context reports no repository. Plan review found that a Git ceiling alone
was insufficient, so it is no longer the isolation claim.

Document cleanup as an explicit end-of-run operation after verified archival, preserving
the safe committed summaries and archive manifest. Move the still-existing run 5 dump to
the new supporting location without losing bytes; retain its previous private archives
and record the relocation. Exact source: `~/Projects/project-t/dump/amc/spec/`;
destination: `~/Projects/project-t/docs/supporting/temp/amc/run-5/spec/`.
This owner-directed move completed while plan review ran: all 28 files matched the private
archive before and after the move; a local ignore rule existed before the move; no evidence
was deleted. `run5-evidence-relocation.json` records it. Setup will promote the ignore rule
to the tracked layout above. Do not rewrite historical reports to imply it was always there.

## 2. Reviewer and controller diagnostics

Stream stdout/stderr directly to durable files, including nonzero exits, parsing errors,
timeouts, signals and launch failures. Preserve effort-status and actual-review invocations
separately. Keep isolation flags, explicit evidence inputs, strict schema, pinned model and
effort validation. Include exit/signal and terminal state; on abrupt process death leave a
started record that the next session can recognize, not a false completed status.

Show a useful bounded error category and private log paths immediately. Do not copy
arbitrary provider stdout or credentials into committed summaries. Capture observed
session/usage on failed requests without treating requested model identity as proven.
Distinguish attempt count from review lap count. Never replace independent review or replay
unchanged passing gates because transport failed.

Preserve app-server stderr in the same project-local evidence area. Surface account-refresh
failure and evidence paths; retain timestamps and existing unknown-window policy. Avoid
logging arbitrary full RPC payloads, which can include sensitive user input.

## 3. Native identity and usage

Represent collaboration aliases and native UUIDs separately. Alias registration requires
the known parent UUID and an observation/start bound; resolve only exact native metadata
matching alias, parent and project/worktree. Never guess from cwd or select an ambiguous
session. Bound each alias registration from its start until the next registration of the
same alias under the same parent, so a later retry cannot invalidate an earlier match.
Once uniquely resolved, bind it immutably to that UUID. Keep unresolved/missing telemetry
explicit. Read only matching transcript bodies;
metadata inspection may discover candidates. Migrate legacy alias-only entries to an
explicit unresolved state instead of silently counting them as zero.

UUID registration remains supported for controller sessions. Use actual observed model and
effort, preserve cumulative-counter deduplication, and report unresolved registrations and
orchestrator coverage. Use the host-provided thread ID when exposed; otherwise report it
unavailable and require a confirmed ID before attributing a guided parent session. The
confirmed mechanism is the native `CODEX_THREAD_ID`/`CODEX_SESSION_ID` environment value,
checked against that session's metadata, not a guessed newest file. The existing run-5
live spawn return and child metadata provide the actual host-shape fixture; reuse those
saved events rather than launch an extra agent solely to repeat an observed contract.
If no ID is exposed, retain an unresolved registration and explicit coverage warning;
do not ask a new product question or attribute zero usage. Failed
Claude attempts may contribute observed usage but never count as completed reviews.

## 4. Checkpoint efficiency

One bounded writer can append the verbatim answer and update the current handoff together.
Do not spawn a second writer merely to repeat the same checkpoint. Preserve independent
checkers and fresh stage contexts. The handoff is a compact index of current state,
authority, completed gates/reviews and next action; detailed history belongs in linked
decision/attempt records. Reuse an existing worker for finishing the same task where the
native host supports it; substantial new work still gets a fresh context.

## 5. Execution preflight and denied archives

Provide a bounded explicit preflight, using the actual invoking host and its normal
approval flow, for Git checks, signing-agent access, account telemetry, exposed native
thread ID checked against session metadata, and a tiny synthetic
reviewer request using the same model/effort/isolation path. Do not change global settings
or silently disable signing, authentication, archive deny rules or host safeguards. Record
what was actually verified; a version/effort-status check is not network proof.

Add an explicit Codex-only project exclusion setting for the demo's historical `archive/`.
Apply exclusions consistently to dirty-state and stray checks, disable index preloading for
these scoped status calls, and report the scope. Do not silently exclude arbitrary paths,
hide active docs/code, or label a scoped check whole-repository verification. Preserve
tracking of all other paths, including unexpected new root entries. Use a shared internal
helper rather than the demo's runtime subprocess monkeypatch.

Document a demo profile that isolates previous archives while explicitly allowing needed
network operations when chosen by the owner; verify it rather than assuming escalation
behavior. Guided start must surface exact external-review destination/scope and reuse
existing concrete authority, respecting actual host approval rejections.

## 6. Validation, review and delivery

Add meaningful regression tests for stdout-only errors, preflight failure, malformed JSON,
wrong model, partial timeout/interruption, failure preservation and success; aliases with
duplicate names under different parents, ambiguity/missing identity and legacy entries;
account-refresh diagnostics; and explicit archive exclusion with new-file detection.
Use project-local test scratch via TMPDIR for the test run. Run the Codex suite and the
unchanged original suite for compatibility; do not claim either proves the next live demo.

Run a bounded live synthetic preflight and reviewer probe without starting project-t stages.
Update the independent package version before final review. Review the final patch with
Claude Opus 5.5/xhigh until ready, preserving exact reviewed inputs and failures. Refresh
the installed package through the normal native mechanism, then compare every installed
file SHA-256 with the final reviewed file manifest (and commit if one is authorized).
Do not edit cached files by hand or make post-review package edits without another review.

Keep this run's original failures and archive intact. Record implementation, test results,
review verdicts, installation provenance and remaining live-demo checks in this directory.

Each change record names its run-5 report section and charter RULE id (RULE-20, RULE-21).
Save an allowlisted diff inventory against the baseline, including uncommitted/untracked
work; an empty committed diff alone does not prove scope. Record the exact host, cwd,
profile and escalation/network route for each live probe. Observer success qualifies only
that route; preflight in the fresh project-t demo session remains a live-demo gate.

## Acceptance matrix

| Contract | Check and required observation |
|---|---|
| Failure capture | Fake reviewer exits nonzero with stdout-only error; full streams, prepared input, exit and error category survive, no verdict. |
| Preflight/parse/model | Failed effort call, malformed JSON and wrong model each preserve evidence and stop without an accepted review. |
| Process death | Timeout preserves partial output; kill the helper after its started record and recover files plus nonterminal status in a new process. |
| Launch failure | Missing executable leaves a failed execution record and no fabricated reviewer session/model. |
| Isolation | No reviewer-cwd ancestor has `.git`; Git discovery fails; a live synthetic reviewer reports no repository in host context; schema-only tools and pinned identity still validate. |
| Worktree retention | Review a linked builder worktree, remove it, and verify raw attempts and execution records still exist in the main checkout. |
| Clone/restore | Commit setup, clone, restore ignored evidence and verify `git check-ignore` and clean status; resume paths remain discoverable. |
| Storage boundaries | Traversal/symlink escape rejected; private files 0600 and directories 0700; no runtime writes under system temp. |
| Native identities | Fixture from the real guided spawn output resolves via confirmed parent+alias+start/end bounds; different parent ignored, ambiguity unresolved, missing parent explicitly unresolved; sequential alias reuse keeps both UUIDs correctly attributed. |
| Execution preflight | Missing signing agent, telemetry or confirmed thread ID is reported as unverified with evidence paths; no settings are changed; failed reviewer transport blocks first-stage work. |
| Telemetry | Repeated cumulative events do not double-charge; absent counters stay unknown; failed refresh exposes retained stderr location and existing budget policy. |
| Scoped checks | Explicit historical archive exclusion works with a denied archive directory; unexpected new active root file is still flagged, and scope is reported. |
| Checkpoint procedure | Static procedure check requires one writer for answer plus handoff and a bounded linked handoff index. Token/session-count comparison remains a next-demo observation. |
| Scope/install | Original Claude files unchanged; installed manifest equals final reviewed package bytes including version. |
