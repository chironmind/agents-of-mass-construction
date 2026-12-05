---
type: log
summary: Author responses to RC2 transport lap 1. L1-1, L1-2 and L1-4 are corrected, each with tests that failed first; L1-3 is not resolved, because root deferred it in the committed triage.
---

# RC2 transport lap 1: author responses

This is the author's evidence for the next transport lap. It is not a reviewer resolution.

- **Source.** `claude/scripts/amc_codex_review.py` changed from `0a0c1d41…` to `c9a0b4ee…`. `amc_codex_rpc.py` is unchanged (`d9e0e252…`). `claude/tests/test_codex_review.py` changed from `8500aacd…` to `47c1fef7…`.
- **Triage.** `reviews/rc2-code-transport-lap-1/triage.md`, committed at `ed7f37ce`, sha256 `cf8b2bdb7d4f5bbe72ca2432954377d360961b4cf01388356cabf49b85fa77c9`.
- **Checks.** See `transport-repair/validation.json`. Each new test failed on the old source. All three suites pass: common 128, Claude 105, Codex 255. Removing any single new guard fails exactly the cases that guard protects.

## L1-1: corrected

**The defect.** On resume from `lap-written` or `sidecar-written`, `steps()` skipped the checks of earlier steps. It could mark the attempt recorded over a missing or changed lap or sidecar.

**The change.** Every run of `steps()` now checks the same things before writing anything, whatever step it resumes at.
1. **The intent** (`intent_problem`). It must be this attempt's own, or the attempt becomes `recovery-needed`:
   - its expected lap and sidecar (sha256 and length) equal `expected-lap.md` and `--meta`;
   - its `out`, `lap`, `previous` and admission equal the dispatch block, whose sha256 must still match;
   - its prompt, reply and meta hashes equal the attempt's own `instructions.md`, `reply.json` and `meta.json`;
   - an attempt already marked `recorded` carries the same two hashes.
2. **The lap.** If it equals the expected bytes, the step is done. If it is missing, or a strict prefix (torn), it is removed and rebuilt by `core.cmd_review` from the verified arguments, then compared again. Any other bytes are `recovery-needed`, and nothing is removed.
3. **The sidecar.** If it is equal, the step is done. If it is missing, it is rewritten atomically from the verified meta. Any other bytes are `recovery-needed`.

The common writer does not fsync. So the lap and its folder are now fsynced before `lap-written` is persisted.

**Unchanged.** The lock, the rule that a rerun uses the arguments in `recording.json`, "already recorded", the torn-write rule, `aborted` only from `intent`, no admission recheck on resume, and no model call.

**Tests.** `Recording.test_a_resumed_transaction_checks_its_intent_and_every_claimed_artifact`, 10 cases.
- **They recover:** a missing lap and a torn lap at `lap-written`; a missing lap and a missing sidecar at `sidecar-written`.
- **They become `recovery-needed`:** a changed lap at either state; a changed sidecar; a changed `expected-lap.md`; a changed intent hash; an intent naming another subject's lap. In each, the review files stay byte for byte as they were, and nothing is recorded.
- **Every case** checks that nothing is launched and that the lap was fsynced before `lap-written`.

On the old source, every case recorded anyway: with the file missing, an empty lap, or foreign bytes.

## L1-2: corrected

**The defect.** `read_text()` translated CRLF and lone CR when the packet was read back. So the sent packet differed from the admitted hash, and recording failed.

**The change.** `packet.txt` is now read and written as exact UTF-8 bytes everywhere: in `prepare`, `dispatch`, `finish` (which derives `instructions.md` from it), `verify` and `probe`. `verify` hashes the raw bytes and decodes them only after the hash matches. No hash check was weakened, and nothing is normalized.

**Tests.** `Packet.test_a_crlf_input_is_kept_exactly_to_recording` sends a 12,000-line CRLF input with a lone CR through the fake app-server and records it. It checks that:
- the input record's hash equals the file's;
- `packet.txt`, the dispatch hash and `bundle_hash` agree;
- the at least two chunks rebuild `packet.txt` byte for byte;
- the texts sent equal the acknowledgement texts;
- `instructions.md` is exact;
- the recording succeeds.

On the old source, the chunks were LF-normalized.

## L1-3: NOT RESOLVED (root deferred it)

Root's committed triage (`ed7f37ce`, `cf8b2bdb…`) reclassified L1-3 as MINOR, deferred under the adopted policy. It is a policy deferral, not an individual owner acceptance. It is listed in `docs/KNOWN-ISSUES.md`. This turn was told not to fix it, and did not.

The `thread/start` path is unchanged. It is now at line 716; it was at line 708, and moved only because of the `Seen.replay` edit above it.
- The actual request still carries the configured MCP names, and is sent before its own aggregate check.
- The preflight admission still stops before any model turn.

**Recovery.** Reduce the oversized local MCP-name inventory. A pre-send guard remains work for the owner to schedule.

## L1-4: corrected

**The defect.** Messages read during `Server.close()` were never validated. Only the rollout was compared after shutdown.

**The change.** After `Server.close()` has returned (the process waited for, the reader joined, the log closed), `Transport.run` replays the complete protocol log and runs `check_events` over every dispatched turn. This happens before the rollout equality check and before any accepted output.
- **What fails the attempt** (`FAIL boundary: after shutdown, the protocol log: …`): any fatal finding, or a reader still alive after close's bounded join, which means the output had not ended.
- **What is kept.** The first event's type and item id, never its content.
- **Unreadable messages.** `Seen.replay` now counts an inbound line that is not a JSON object as activity instead of skipping it. The live reader already fails on such a line.
- `amc_codex_rpc.py` is unchanged, and no native tool use was provoked.

**Tests.** `Activity.test_shutdown_activity_is_never_accepted`. With the rollout unchanged, its last record is still the final turn's `task_complete`. The fake writes each of these during SIGTERM:
- a `commandExecution` tool notification;
- an `item/tool/requestUserInput` server request;
- a truncated message.

A fourth case mocks the reader as still alive after close. Each case fails with its exact reason, and leaves no `reply.json`, `meta.json` or `instructions.md`; the content never reaches the manifest. On the old source, all four were accepted.
