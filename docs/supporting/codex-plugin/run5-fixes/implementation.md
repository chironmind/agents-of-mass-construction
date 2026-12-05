---
type: log
summary: Run-5 fixes delivered as Codex 0.1.1; 137 tests pass, Claude review ready, 74 installed files verified.
status: implemented; reviewed ready; installed locally
---

# Run-5 fixes, Codex 0.1.1

Authority and acceptance criteria: [plan.md](plan.md). Claude Opus 5.5 / xhigh returned
`ready` on [plan lap 3](reviews/plan-lap-3/reply.json). The original failed attempts,
plan-review findings and failed test/probe logs are retained. No charter changes, remote
push or next demo stage are part of this work.

| Run-5 observation | Implemented behavior | Charter |
|---|---|---|
| Report sections 1–2: system-temp scratch and missing failed stdout | `amc_evidence.py` owns private `docs/supporting/temp/amc/` evidence in the main checkout; tracked ignore/README plus safe execution records outside temp. Review input and invocation state precede launch; separate effort/review streams survive failure, timeout and process death. | RULE-17, RULE-21, RULE-33 |
| Section 2: opaque reviewer transport | Visible bounded diagnostics; strict model/effort/schema/tool checks remain. Failed observed usage is separate from accepted review. Reviewer cwd is empty and outside Git; inputs, output and runtime scratch stay in supporting paths. | RULE-3, RULE-12, RULE-17 |
| Section 3: aliases mistaken for native UUIDs | Parent/alias/cwd/time-bounded registrations resolve exact native metadata, including sequential alias reuse; ambiguous, missing and legacy entries remain explicitly unresolved. Orchestrator identity is verified against native metadata. | RULE-21, RULE-32 |
| Section 3: missing account telemetry | App-server stderr is retained; refresh state and coverage are visible. Existing unknown-window policy remains. | RULE-21, RULE-32 |
| Section 4: repeated handoff writers and long context | One writer saves answer plus a linked handoff of at most 80 lines. The same worker may finish its task; history remains in the detailed records. | RULE-2, RULE-27, RULE-33 |
| Section 5: host route, signing and denied archives | Preflight before the interview verifies actual reviewer, Git and configured signing; identity/account gaps are explicit. Optional demo profile declares network access and archive denial. Explicit `exclude_archives` shares a scoped status helper across clean/stray checks and the `dirty` command. | RULE-3, RULE-20, RULE-30, RULE-32 |

Run-5 evidence relocation completed without losing bytes: 28 files moved from
`../project-t/dump/amc/spec/` to `../project-t/docs/supporting/temp/amc/run-5/spec/`.
[Relocation manifest](run5-evidence-relocation.json) verifies hashes against the existing
private run archive. No raw evidence was deleted. The historical restart cleanup manifest
still names the old dump paths: do not replay it as if it described the relocated files.

## Validation

- Baseline Codex suite: 116 tests passed. Initial implementation suite: **132 passed** in
  [tests-regressions-5.log](tests-regressions-5.log). Tests cover stdout-only failure,
  effort/parse/model/launch failures, timeout, killed-helper recovery, main-worktree retention,
  clone/restore ignores, path escapes, native identity/alias ambiguity/reuse, account stderr,
  denied archive with new/deleted active files, missing preflight capabilities and handoff procedure.
- After implementation lap 1, **136 passed** in tests-review-fixes-2.log, including the
  execution-record commit boundary, preflight error propagation, validation-category isolation
  and controller telemetry regressions. App-server pipe ResourceWarnings were also corrected.
- Lap 2 resolved all ten original findings and identified a broken-pipe cleanup edge case.
  Its fix adds a real dead-subprocess regression: **137 passed** in tests-review-fixes-3.log.
- Unchanged original Claude suite: **124 passed** in
  [claude-compatibility-tests.log](claude-compatibility-tests.log). Its 51 baseline file hashes
  are checked in the scope inventory. Runtime scratch for both suites used this work's ignored
  private directory via TMPDIR; no system-temp evidence path was introduced.
- Initial live synthetic preflight: **passed** in [qualification.json](qualification.json): configured
  Git signing and signature verification, account reading, pinned Claude Opus 5.5 / xhigh and
  Git-free reviewer host context. This observer's native identity was independently verified.
  The synthetic fixture truthfully reports that it is not this observer's own project.
  That initial probe preceded edits to amc_check.py and four procedure files; it is retained
  as historical evidence. After review fixes, both preflight and native sandbox checks were
  rerun successfully on the revised package in
  [qualification-review-fixes.json](qualification-review-fixes.json), with its full source hashes.
  The final two-file delta (app-server close error handling and its test) is recorded in
  qualification-app-server-final.json, which rechecks the real account/close path and records
  all current package hashes. Unchanged reviewer, signing and sandbox probes were reused.
- Native `codex sandbox -P amc-demo` check: **passed** in
  [qualification-sandbox-retry-2.json](qualification-sandbox-retry-2.json). Archive reads were
  denied, an unexpected active file was detected, archive paths were excluded from status,
  and Anthropic DNS resolved with network explicitly enabled. Two earlier CLI-argument
  mistakes in the probe harness are retained; successful preflight was not repeated.
- `git diff --check` passed. These checks qualify the recorded observer route and fixtures;
  they do not prove the next project-t demo or its token savings.

## Delivery boundary

Claude Opus 5.5 / xhigh returned **ready**, with no findings, on
[implementation lap 3](reviews/implementation-lap-3/reply.json). Lap 2 resolved the ten
original findings; lap 3 resolved its one new subprocess-cleanup finding. Exact inputs,
hashes, prompts, replies, effort confirmation and model metadata are retained per lap.

Installed 0.1.1 using `codex plugin add amc@amc-local --json`. All **74 installed files**
match [reviewed-package.json](reviewed-package.json) byte for byte; no manual cache edits.
[installation.json](installation.json) records the native result and full installed hashes.
The global Codex config hash did not change. Generated source bytecode was retained under
this work's private directory before installation, so it was not bundled as package input.

Final checks: 137 Codex tests pass, all 124 original Claude tests pass, all 51 original
Claude baseline files remain unchanged, and `git diff --check` passes. Source is local on
`codex-run5-fixes`, based on `75155fa89e32d3b00c30ca13c4681304c6693b99`; no commit or push
was made for these fixes. The earlier risk-data audit row remains a separately classified,
pre-existing change. Installation and the final source manifest still match after closeout.

The fresh project-t session must verify its actual loaded profile and run preflight before
intake. After delivery, the maintainer separately authorized cleanup; the verified run-5
working copies and stale state were removed while preserving the archives. See
[the cleanup record](../demo-run-5/cleanup.md). No new product stage, source commit or push
has been performed.
