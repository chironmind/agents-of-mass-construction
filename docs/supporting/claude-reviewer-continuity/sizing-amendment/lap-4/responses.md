---
type: review-responses
summary: Lap-4 author responses after rc2-sizing-plan lap 3.
status: draft
---

# Responses to rc2-sizing-plan lap 3

This is the same cycle, lap 3 of 10, with nothing reset. L1-3 and L2-2 are resolved. The open findings are carried in canonical order: L1-1, L1-5, L2-1, L2-3, L3-1, L3-2, L3-3, L3-4. `fix-map.json` maps every lap-3 file to its fate.

## L1-1 (BLOCKING), carried

**Lap-3 status, verbatim:** L1-1 remains unresolved because sizing-amendment/lap-3/rc2_code_split.py:84 trusts the caller's required-input list rather than deriving the authoritative child inventory.

**Fix:** see L3-1.

## L1-5 (BLOCKING), carried

**Lap-3 status, verbatim:** L1-5 remains unresolved because sizing-amendment/lap-3/measure_lap3.py:279 omits governing and dependency inputs from L3 despite restoring them to the declared inventories.

**Fix:** see L3-3.

## L2-1 (BLOCKING), carried

**Lap-3 status, verbatim:** L2-1 remains unresolved because sizing-amendment/lap-3/rc2_code_split.py:128 verifies post-dispatch metadata against git without matching a persisted admission or the evidence actually dispatched.

**Fix:** see L3-2.

## L2-3 (BLOCKING), carried

**Lap-3 status, verbatim:** L2-3's adopted-requirements loading is implemented at sizing-amendment/lap-3/measure_lap3.py:101, but the complete-regeneration requirement remains unmet by its incomplete L3 forecast at line 279.

**Fix:** see L3-3.

## L3-1 (BLOCKING) `rc2_code_split.py`:84

**Problem:** Completeness is checked only against caller-supplied required paths, which admit(), record() and gate() accept unchanged. Omitting a mandatory selection.json input from both inputs and required therefore passes every binding check.

**Requested fix:** Derive required child paths from the committed, verified adopted selection and declaration, and add a rejection fixture that omits a mandatory input from both caller lists.

**Fix:** `authority` takes the declaration and `selection.json` only from the commit, equal to the verified adoption's bindings. `required_inputs` derives each child lap's inventory (`per_lap`), and the packet must equal it exactly; there is no caller list. Real git fixtures refuse: `selection.json` left out of the only input list; an extra input; a changed selection or declaration after adoption; no adoption; a synthetic adoption outside tests.

## L3-2 (BLOCKING) `rc2_code_split.py`:128

**Problem:** Recording recomputes the binding supplied in metadata but never matches it against a saved pre-dispatch admission or the actual prompt/native input manifest. A result can consequently be associated with another valid committed snapshot; the successful fixtures record only 'fixture prompt' without supplying its claimed bound inputs.

**Requested fix:** Persist the admitted binding before dispatch and require recording to match it and the qualified transport's actual packet/input digests, with rejection fixtures for substituted valid commits and stale or omitted dispatched evidence.

**Fix:** `admit` writes `admission.json` (scope, binding, and the digest of the packet assembled from the committed inputs) before any send. `record` and `gate` re-verify, from git: the binding against the admission and the head commit; the sent `prompt.md` against the admitted digest and a fresh assembly; and the saved request files (hashes, order, chunk offsets, bodies equal to the packet, final schema). The fixtures go through the actual `admit`, a simulated transport writing real request files, `record` and `gate`, with real packets and committed inputs. They refuse: a switch to another valid commit; an altered packet; a missing or stale request; a fabricated admission; a tampered admission at the gate. Open findings are still refused, and 3+2 = 5 is unchanged.

## L3-3 (BLOCKING) `measure_lap3.py`:279

**Problem:** L3 counts new-file bodies, checks and repair material while omitting the rest of the fixed/generated inventory that A4 still requires. Those omitted current rows total 319,061 serialized bytes, taking the same projection from 378,955 to 698,016 before additional framing, so the claimed LOW forecast does not establish the pre-code gate.

**Requested fix:** Define and enforce a complete RULE-12 L3 inventory with its governing and dependency context, assemble that packet, and regenerate its forecast and admission result within the unchanged ceiling.

**Fix:** Every lap packet is now assembled complete from its authoritative inventory: transport L1–L3, host L1, L2 and conservative L2, and the alternatives. Measured, the gate FAILS: transport L2 586,274 (HIGH); transport L3 666,976 (over; 601,196 even with zero repair growth); host conservative L2 582,323 (HIGH). No justified complete refinement closes the transport L3 gap. The measured blocker and alternatives A and B are in the proposal; this needs an owner decision.

## L3-4 (MINOR) `measure_lap3.py`:271

**Problem:** The context-limited extra-chunk count is calculated from L1 and reused after adding later-lap growth. Applying the existing 3.0-bytes/token loop to transport L2 requires six chunks against four already framed, so its overhead is two extra envelopes rather than the reported one.

**Requested fix:** Recompute context-limited chunk counts and envelope overhead for each complete lap projection, including the conservative host case, and regenerate the reported margins.

**Fix:** Each assembled packet computes its own maximal chunks, its context-limited chunks at 3.699 and 3.0 bytes/token, and 408 bytes per extra envelope. A test shows growth raising the chunk count. Transport L1 needs 4/5 context-limited chunks, L2 5/7, and L3 does not fit the window at 3.0 bytes/token.
