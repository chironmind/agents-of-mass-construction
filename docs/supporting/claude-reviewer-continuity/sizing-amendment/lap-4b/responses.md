---
type: review-responses
summary: Lap-4b author responses (alternative B, three children) to the eight open findings of rc2-sizing-plan lap 3.
status: draft
---

# Responses (lap 4b, alternative B)

This is the same cycle, lap 3 of 10. Lap 4 stays as measured evidence: the two-child 3+2 fails its gate. The open findings are carried in canonical order. `fix-map.json` maps lap 4 to lap 4b.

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

**Fix:** Kept from lap 4 without change. `authority` binds the declaration and selection to the verified adoption, and `required_inputs` derives the exact per-child, per-lap inventory. The lap-4b helper differs from lap 4's only in the allocation rule (transport 2, host 2 with `cross_part`, docs 1) and its default declaration. A three-child synthetic adoption fixture refuses an omitted `selection.json`, an extra input, a selection changed after adoption, no adoption, and a synthetic record outside tests.

## L3-2 (BLOCKING) `rc2_code_split.py`:128

**Problem:** Recording recomputes the binding supplied in metadata but never matches it against a saved pre-dispatch admission or the actual prompt/native input manifest. A result can consequently be associated with another valid committed snapshot; the successful fixtures record only 'fixture prompt' without supplying its claimed bound inputs.

**Requested fix:** Persist the admitted binding before dispatch and require recording to match it and the qualified transport's actual packet/input digests, with rejection fixtures for substituted valid commits and stale or omitted dispatched evidence.

**Fix:** Kept from lap 4 without change: the persisted admission, sent-packet and request-evidence chain. Fixtures through the actual `admit`, `record` and `gate` refuse an altered packet, a missing request, a fabricated admission, a switched snapshot, an open finding at the gate and a tampered admission.

## L3-3 (BLOCKING) `measure_lap3.py`:279

**Problem:** L3 counts new-file bodies, checks and repair material while omitting the rest of the fixed/generated inventory that A4 still requires. Those omitted current rows total 319,061 serialized bytes, taking the same projection from 378,955 to 698,016 before additional framing, so the claimed LOW forecast does not establish the pre-code gate.

**Requested fix:** Define and enforce a complete RULE-12 L3 inventory with its governing and dependency context, assemble that packet, and regenerate its forecast and admission result within the unchanged ceiling.

**Fix:** Alternative B: three children 2+2+1 (host is `cross_part`; docs reviews once at the frozen final candidate). Every allocated lap packet, plus the conservative host L2 and docs-at-final variants, is assembled complete from its authoritative inventory. The unchanged pre-code gate PASSES; the worst lap is transport L2, MEDIUM (figures in the proposal). Allowances are unchanged and derived from the ownership partition. Transport drops `register`, `claude-handoff.md` and the RC1 blocks, which it does not consume; host and docs quote them complete.

## L3-4 (MINOR) `measure_lap3.py`:271

**Problem:** The context-limited extra-chunk count is calculated from L1 and reused after adding later-lap growth. Applying the existing 3.0-bytes/token loop to transport L2 requires six chunks against four already framed, so its overhead is two extra envelopes rather than the reported one.

**Requested fix:** Recompute context-limited chunk counts and envelope overhead for each complete lap projection, including the conservative host case, and regenerate the reported margins.

**Fix:** Kept from lap 4: each assembled packet computes its own chunks and context. Transport L1 needs 4/5 context-limited chunks and L2 5/6.
