---
type: supporting
summary: Claude completed R2-B lap 1; twelve findings remain open and the complete follow-up packet exceeds the active cap before fixes.
---

# R2-B review checkpoint

Claude Opus 5.5 at xhigh reviewed signed source 1eba1223 in fresh session
2ca802b3-ced0-4fc7-942e-baac73060ad5. Verdict: **not ready**. Five blocking and seven
minor findings are recorded unchanged in ../reviews/r2-b-lap-1/review.md and reply.json.
The exchange and shared work ledger validate; this is one completed B lap, not approval.
B is 1/3, I is 0/3, and parent R2 is 4/9. The single owner-requested Claude review is done.

The blockers are: the byte-estimator baseline comparison permits slack; the native
output-capacity comparison has the unsafe direction; stale native CLI profiles cannot
refresh; missing private receipt evidence causes wasted repeat probes; and compatibility
tests do not establish both providers' historical packet classes. Seven further findings
cover dispatched-profile validation, probe usage attribution, stale resume commands,
structured error retention, admission-to-dispatched-packet binding, Claude overflow
classification/evidence and separate diff-size reporting. None is accepted or resolved.

All 390 candidate tests remain passing at product source 53db250d. Six Claude qualification
cases ran successfully, but the review found defects in that qualification logic; those
runs do not make the implementation ready. The exact packet passed at 595,052 bytes,
including the 12,000-byte reserve, and the native response reported a 1M context window.
The earlier 1M-token refusal did not recur. All raw streams and failure evidence remain.

The approved next-packet rule now stops dependent repairs: even the old complete packet
plus the new required reply/metadata exceeds 600,000 bytes, before any fix, disposition,
new validation or growth. Exact lower-bound arithmetic and source hashes are in
r2-b-followup-size-stop.json. Do not start fixes against an assumed later packet fit.
Prepare a concrete revised packet proposal preserving all twelve findings, full source,
required evidence, the original subjects and remaining budget. No increase or omission
is authorized by the request to send this review. Some suggested fixes mention files
outside the nine-file B inventory; resolve that scope in the proposal instead of editing
them implicitly. The broad Codex quota proposal remains unapproved. Further provider
usage must pass fresh normal admission or an actual scoped owner instruction.

Normal fixture usage settings were restored exactly after the review. No installation,
publication, push or merge occurred. The current task of obtaining Claude's review is
complete; implementation repairs and subsequent integration remain outstanding.
