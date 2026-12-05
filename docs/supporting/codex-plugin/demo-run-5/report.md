---
type: audit
summary: Interrupted Codex demo exposed missing failure capture and usage attribution, excessive checkpoint overhead, and incomplete environment qualification.
status: analysed; implementation not started
---

# project-t Codex demo run 5: interrupted-run review

Follow-up, 2026-11-05: the findings below have now been addressed in Codex 0.1.1, reviewed
ready by Claude Opus 5.5 / xhigh and installed locally. See
[the implementation and validation record](../run5-fixes/implementation.md). This report's
original outcome, paths and observations below describe the interrupted 0.1.0 run.

Observed 2026-11-05. The useful result is a resumable intake/spec checkpoint and several
concrete AMC defects. This is not an end-to-end Codex qualification, a finished app, or
a fair performance comparison with the complete Claude run 4.

## Outcome and evidence boundary

- Intake finished with nine product questions and verbatim answers. A fresh native Codex
  session started spec from the saved records. Both orchestrators ran `gpt-6-astra` / `xhigh`;
  the 35 workers' actual model/effort pairs match their registered settings.
- Spec is a 271-line draft. Its full checker gate passed, the 147-line risk report's
  full gate passed, and the mitigated spec's recheck passed. No completed gates were
  replayed for the review retry. Six high/medium mitigations were applied to the draft.
- Two Claude invocations failed before producing a verdict. The earlier automatic
  approval rejection did not launch Claude and is not a third attempt. Lap 1, independent
  review and spec approval remain outstanding. Plan, briefs, implementation and merge
  did not run. One-shot continuation and cross-vendor takeover were not exercised.
- Latest checkpoint is `2af60f4106d8df0fbe5f96f62bf03ca162284596`, main, clean tree, run
  lock absent. `docs/supporting/handoff.md` records the remaining work and authority.
  The handoff was written before the final lock release; its verification instruction
  should be followed rather than interpreted as evidence that the lock is still held.
- Package 0.1.0 used Codex 0.166.0 and Claude Code 2.1.318. All 69 installed package files
  still match the preparation hashes. The owner authorized local capture workarounds;
  no installed-plugin edits occurred.

The user chose on-demand updates, a broad public source mix, subscription CLI ranking,
local history and a Linux localhost app. The spec chose Python standard library/SQLite
within that delegation. These differences from run 4 are product choices, not plugin
regressions. Live source coverage and subscription execution remain unproven requirements.

## 1. Failure evidence must survive the failure (highest priority)

`codex/scripts/amc_review.py:invoke` buffers output and drops stdout on a nonzero exit;
timeouts drop captured output too. `main` saves the exact submitted prompt and metadata
only after successful parsing and validation. Consequently attempt 1's AMC log contains
only `FAIL Claude exited 1; no verdict recorded.` The user had to ask for the error.

Attempt 2 needed a project-local Python wrapper around `Popen.communicate` to capture
the discarded streams. That workaround found the error but still primarily saves output
when communication returns; it is not a general streaming/crash-safe fix.

After the stop, the observer recovered attempt 1's error from its matching native Claude
transcript. Both attempts recorded `getaddrinfo ENOTFOUND api.anthropic.com`. Attempt 2's
effort-status request succeeded locally with zero API duration; this was not a network
check. Its actual request retried ten times, took about 182 seconds and returned
`is_error: true`, empty model usage and zero reported model tokens. The result also says
`subtype: success`, showing why every field must be validated rather than accepting that
word alone. Neither attempt proves an actual model review occurred.

Changes proposed:

- Create an attempt directory and manifest before launching either preflight or review.
  Save the full approved input, hashes, safe invocation arguments and start state first.
- Stream stdout and stderr to separate durable files. Record launch error, exit/signal,
  timeout, parsing/validation result and completion state without losing the raw evidence.
- Distinguish attempt number from lap number. Retrying an unfinished lap creates a new
  attempt and reuses unchanged gates/approved inputs; previous attempts stay intact.
- Show the actionable error and saved paths immediately. Record native session identity
  as soon as it is observed, even if the final review fails.
- Apply the same principle to `amc_rpc.AppServer`, whose default stderr goes to `DEVNULL`,
  and usage refresh, which currently suppresses several failures without a diagnostic.

Acceptance: stdout-only error with empty stderr; effort preflight failure; malformed
JSON; model mismatch; partial output plus timeout/termination; launch failure; successful
review. A fresh session must locate and explain every attempt without provider-log hunting.

## 2. Durable project records need a defined layout

The plugin explicitly instructed `mktemp` for snapshots, prompts and commit bodies, and
an automatically removed reviewer cwd. This came from our implementation, not just from
the demo agent misunderstanding AMC. The owner's correction moved files to ignored
`dump/amc/spec/`; that survives a local process restart, but not a fresh clone by itself.

Use predictable project-local paths under `docs/supporting/` for safe input/decision
records, attempt summaries and manifests. Keep necessary raw streams under a documented,
restricted, ignored project-local evidence directory when they cannot safely be committed.
The committed record must name those paths and the archive that preserves them. Do not
commit credentials or make later sessions ingest all raw logs. Empty reviewer execution
directories can remain isolated while their inputs and output records remain durable.

Acceptance: terminate a review mid-call, resume in a new session, and recover its precise
state without `/tmp`. Restore the checkpoint in a fresh checkout plus its private evidence
archive; verify manifest hashes, pending authority and the next unfinished action.

## 3. Native usage attribution is broken in guided chat

The private ledger has 35 worker entries keyed by collaboration paths such as
`/root/amc_writer_intake_record`. `refresh_sessions` accepts UUID session identifiers only,
so it ignores every entry. It contains no token counters, no orchestrator registrations
and no account windows. This is a concrete host-contract mismatch: the instruction says
register the returned native worker id, but this host returns a collaboration path there.

The historical transcripts provide the real UUID and exact native parent relationship.
`analyse.py` reconstructs this run from the two confirmed parent IDs and their descendants,
cross-checking worker roles/model settings against the saved ledger. It does not rewrite
the live ledger or infer membership just because another session used the same cwd.

| Group | Sessions | Cumulative input tokens | Cached input included in input | Output tokens |
|---|---:|---:|---:|---:|
| Intake orchestrator | 1 | 9,701,291 | 9,607,168 | 39,346 |
| Intake writers | 21 | 1,607,751 | 1,419,648 | 18,071 |
| Spec orchestrator | 1 | 13,579,857 | 13,452,416 | 52,031 |
| Spec workers | 14 | 2,848,739 | 2,512,256 | 36,432 |
| AMC total | 37 | 27,737,638 | 26,991,488 | 145,880 |
| Host approval guardians, separate | 2 | 6,789,737 | 6,260,864 | 7,814 |

These are cumulative native request counters, not distinct context tokens or a bill.
Cached input is already included; reasoning output is already part of output. AMC input
was 97.3% cached. The two orchestrators account for 83.9% of AMC input. Observer sessions,
the later synthetic Claude probe and run 4's Codex reviewers are excluded. Guardian usage
is shown separately rather than silently added to an AMC worker role. The last included
demo event is 16:05:18 UTC; the reproducible audit cutoff is 16:10 UTC.

Fix registration to keep both collaboration alias and native UUID, with explicit pending
identity if the UUID is not yet exposed. Validate registration rather than silently
accepting an unresolvable identifier. Test the actual host's spawn return shape. Report
orchestrator and failed review usage separately; never display missing telemetry as zero.

Account windows were also unavailable throughout. Continuing with a once-per-stage warning
matches the edition's current documented policy; it does not prove budget enforcement
worked. Preserve the refresh failure and make coverage explicit. Reconsider that policy
for unattended mode only as a separate owner decision, not a retroactive rule violation.

## 4. The decision trail is useful, but checkpoint work is too expensive

Intake used 21 writers for nine questions. In many cases one writer saved the answer and
another wrote a handoff for the next question. Across both stages, 14 worker task names
explicitly contain `handoff`. The final handoff is roughly 14 KB, carrying repeated
historical authority and incident details along with current state.

Keep verbatim decisions, but let the same bounded writer save the answer and update the
current checkpoint in one task. Use the native fresh-worker follow-up capability where
the task remains the same. Keep history in append-only decision/attempt records and make
the handoff a short index of current state, authority, completed checks and next action.
Continue to use independent checkers and fresh stage contexts. Do not collapse review
roles or let a writer approve its own work to save tokens.

Acceptance: repeat a small guided interview with identical required records; an interrupted
question remains recoverable, while an answered question does not routinely launch two
workers. Compare session counts, cumulative input and uncached input at the same boundary.

## 5. Qualify the actual execution environment before the demo

The observer added `project-t/.codex/config.toml` at setup commit `a314591` to deny access
to previous solutions and archives. The custom profile extends `:workspace` and omits
`network.enabled`; the inherited command-network setting is restricted. This was an
incomplete preparation choice: archive isolation did not require adding a network
restriction, and successful reviewer connectivity was not tested from the real demo host.
Filesystem and network permissions are separate controls in the
[official permissions documentation](https://learn.chatgpt.com/docs/permissions).

Both failed review invocations explicitly requested `sandbox_permissions: require_escalated`
and launched, so their DNS failures cannot be explained merely by spotting the restrictive
profile. The records do not establish the effective network namespace of the launched
Claude process. Do not diagnose a persistent machine-wide DNS outage or change global
authentication/settings based on `ENOTFOUND` alone.

Additional observed setup friction:

- Git status encountered permission errors when traversing the denied `archive/` path.
  The demo wrote `dump/amc/spec/project-t-amc-safe.py` to scope status paths and disable
  index preloading. A private monkeypatch should not be needed to use deterministic AMC
  checks. Define the intended active-project scope and test denied archives without
  silently certifying a whole-repository check that could not see part of it.
- Signing failed with `No agent running`; the user authorized unsigned local commits
  separately for intake and spec. That is a recorded exception, not proof the signing
  key was absent. Test GPG-agent access through the intended execution permissions.
- Automatic approval review rejected the initial six-document Claude payload as lacking
  explicit authorization. The session then obtained a concrete payload approval. This
  was a real host-policy rejection; it was not merely an invented AMC confirmation.
  Surface destination and scope when agreeing the external-review workflow, and reuse
  the recorded approval for its unchanged authorized scope.

Recommended preflight: the same host and permission route used for real work must verify
Git checks with the archive deny rules, signing, account-window retrieval, and one tiny
tool-free request to the pinned reviewer. A version check, local `/effort status`, and
logged-in status are insufficient. If command network access is desired inside the demo
profile, explicitly enable it while retaining file-deny rules; do not switch to unrestricted
filesystem access or change global defaults just to make this demo run.

### Bounded post-stop connectivity tests

The maintainer offered the open session for testing. From the observer:

1. Default sandbox: `api.anthropic.com` DNS failed.
2. Approved execution outside the sandbox: Anthropic and example.com DNS resolved;
   unauthenticated HTTPS to the Anthropic root returned HTTP 404, proving transport only.
3. A synthetic request using the helper's isolation flags, `claude-opus-5-5`, requested
   `xhigh`, empty execution directory, no project input and a tiny JSON schema succeeded
   at 16:21:21 UTC. Returned model usage identifies `claude-opus-5-5`; the structured
   response is `{"ok": true}`. No fallback model was requested. This is not a spec review
   or a separate verification that the server applied an effective effort level.

`probe_claude.py` and its private output preserve this probe. Its account usage is real but
excluded from run 5 totals. The open demo session was asked to perform the same bounded
check, because a successful observer invocation does not prove its environment is identical.
The earlier failure's environment/transient cause remains unresolved pending that result.

## What to change first and how to re-test

1. Fix durable attempt capture and project-local evidence paths together (sections 1–2).
2. Fix native alias/UUID attribution and visible telemetry failures (section 3).
3. Qualify the actual demo permissions, signing and reviewer route; remove the need for
   the private Git wrapper through a reviewed scope rule (section 5).
4. Simplify answer/checkpoint writes and handoff contents without losing verbatim history
   (section 4).
5. Have Claude review the concrete change plan and implementation on the owner-requested
   Opus 5.5 / xhigh settings. No review verdict is claimed for this analysis.
6. Reuse the saved spec checkpoint for a targeted recovery test: preserve attempts 1–2,
   execute only unfinished lap 1 as attempt 3 once connectivity is proven, then follow
   the existing review and user-approval gates. Do not restart intake or repeat unchanged
   passing gates. A later clean full demo is still required for one-shot/build/merge parity.

No plugin/source/cache fixes or configuration changes were made during this analysis.
Only audit records/scripts in AMC were added, plus the risk-data row required after a run.
The open demo session retains stage authority. No reset, cleanup, commit or push occurred.

## Preserved checkpoint and reproducibility

Private checkpoint: `~/.local/share/amc/runs/project-t/run-5-interrupted-2af60f4/`.
156 files, 17,158,436 bytes at capture, with SHA-256 hashes in `archive-manifest.json`.
The archive includes a verified Git bundle of main and its history, the ignored dump,
AMC private state, 39 native Codex sessions, both Claude attempt directories, the 69
installed package files and the observer records available at capture. No live project
files were changed. This is a checkpoint archive, not `restart.py --apply`/`--clean` or
the final archive of a completed run. Later activity in the still-open session needs an
additional snapshot; it must not overwrite this one. This report was written after capture.

Supporting records:

- `preflight.json`: preparation state and exact installed-package hashes.
- `feedback.md`: verbatim feedback/decision and the earlier observation preserved in time.
- `native-usage.json`, `analyse.py`: native identities, counters, hashes and reproduction.
- `archive-manifest.json`, `archive_checkpoint.py`: checkpoint inventory and capture procedure.
- `probe_claude.py`, ignored `private/claude-connectivity-1/`: fixed synthetic probe and
  complete raw output, also copied into the private archive under `observer-records/`.

The legacy `demo/audit.py` report is not used to certify native Codex orchestration: its
Claude-oriented stage/source accounting does not supply this edition's missing alias/UUID
mapping. No detailed source-attribution percentage is claimed here. The new script is a
run-specific investigation record, not a replacement production audit tool.
