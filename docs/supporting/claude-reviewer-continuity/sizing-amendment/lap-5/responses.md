---
type: review-responses
summary: Lap-5 author responses to the open findings after rc2-sizing-plan lap 4.
status: draft
---

# Responses (lap 5)

This is the same cycle, lap 4 of 10. L1-1, L3-1 and L3-4 are resolved and their fixes kept. The open findings are carried in canonical order. `fix-map.json` maps lap 4b to lap 5.

## L1-5 (BLOCKING), carried

**Lap-4 status, verbatim:** L1-5 remains unresolved because docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4b/measure_lap4b.py:276 underestimates the mandatory earlier review records, invalidating the complete forecasts.

**Fix:** see L4-1.

## L2-1 (BLOCKING), carried

**Lap-4 status, verbatim:** L2-1 remains unresolved because docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4b/rc2_code_split.py:260 does not bind the supplied request archive to the qualified execution and returned native result.

**Fix:** see L4-2.

## L2-3 (BLOCKING), carried

**Lap-4 status, verbatim:** L2-3's adopted-input loading is implemented, but complete regeneration remains unmet at docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4b/measure_lap4b.py:276 because earlier review records are replaced with undersized placeholders.

**Fix:** see L4-1.

## L3-2 (BLOCKING), carried

**Lap-4 status, verbatim:** L3-2 remains unresolved because docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4b/rc2_code_split.py:212 accepts request files without verifying their qualified session or correspondence to the recorded reply.

**Fix:** see L4-2.

## L3-3 (BLOCKING), carried

**Lap-4 status, verbatim:** L3-3 remains unresolved because docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4b/measure_lap4b.py:276 omits most of the actual mandatory earlier review.md contents from the replacement L2 forecasts.

**Fix:** see L4-1.

## L4-1 (BLOCKING) `measure_lap4b.py`:276

**Problem:** The authoritative L2 inventory includes the complete earlier review.md, whose unchanged ReviewLedger/render_lap output embeds the entire L1 prompt; this line substitutes a 15,000-byte findings placeholder. The forecast therefore omits most of a mandatory previous packet and does not establish the claimed PASS within 600,000 bytes.

**Requested fix:** Retain full review history, bind a verified attributed findings-and-responses extract as the later-lap input, and regenerate and test the complete forecasts through the actual L1-record-to-L2 assembly path.

**Fix:** Later laps now carry `findings-lap-<k>.json` instead of the full record. `rc2_code_split.findings_extract` derives it from the committed ledger entry (digest-bound), record (canonical open findings) and reply (findings, resolutions, verdict). `bind` recomputes it at admission, record and gate. Extract plus `responses.md` are capped at 15,000 per earlier lap and refused, never truncated. A real fixture runs `ReviewLedger.record`, producing a full `review.md` of over 200,000 bytes, then the extract, then an L2 assembly under 20,000. It refuses an omitted, altered or stale extract, changed history and overflow. The estimates are regenerated on this contract.

## L4-2 (BLOCKING) `rc2_code_split.py`:260

**Problem:** The supplied request archive is never matched to the qualified execution, request threadId, or final native result associated with the recorded session and reply; successful fixtures even supply thread/start with empty params. The supplied work driver's guard proof is native.actual_request_bytes, which this path never checks, so a fabricated or relabelled archive can satisfy these checks.

**Requested fix:** Integrate recording with the qualified driver's persisted actual_request_bytes and native submission evidence, verify written requests and the returned result against the admitted session and packet, and add fixtures rejecting fabricated or relabelled archives.

**Fix:** A new `rc2_code_dispatch.py` verifies the work driver's persisted evidence in producer format:
- `attempt.json` and the native session;
- the execution `manifest.json` submission (attempt id, instructions, packet and reply digests via `policy_hash`);
- `native.actual_request_bytes` equal to the manifest's, with the exact guard format and source digest, and every written request file (hashes, cumulative bytes, method and id);
- the qualified thread/start controls, model and effort, each turn's `threadId` and effort, ordered chunks equal to the packet, and the final schema;
- the native turn ids and acknowledgements, with the final result equal to `reply.json`.

Fixtures produce that evidence with the real `RequestBytes` and `bind_submission`. They refuse a wrong session or thread, a swapped valid execution, a forged or missing guard proof, a wrong guard source, a wrong native result and an empty thread/start; the unforged path records. These are synthetic offline fixtures, not a qualification.

## L4-3 (BLOCKING) `measure_lap4b.py`:280

**Problem:** The active framing path still reads the lap-2 drafts, which give transport three laps and assign host the documentation files now owned by docs. Those prompts contradict the proposed 2+2+1 allocation and finding partition.

**Requested fix:** Add corrected lap-4b host and transport drafts, preserve the lap-2 prompts as history, update selection.json to use the new drafts, and regenerate the packets.

**Fix:** Current drafts `lap-5/instructions-{transport,host,docs}.draft.txt` give each child its allocation, its owned files only, and the cross-part role to host alone. `selection.json` and the framing point at them, and a test checks every active draft; the lap-2 drafts remain history. The proposal's frontmatter, title, unchanged list, A2 and A4 now describe the three-child 2+2+1 split, the findings extract and the work-route acceptance.
