---
type: supporting
summary: Native lossless staged packet qualified before RF1 coding; one fresh session, one final verdict, native per-turn admission and unchanged reserves.
---

# Staged evidence qualification

Approved RF0 permits investigation of a larger provider-specific route before RF1.
The committed candidate ff863078 passed six local tests and native staged-probe-1.
Its complete logical payload was 576,252 bytes; all serialized
transport turns together were 580,277 bytes, under 600,000.
Five ordered evidence chunks were acknowledged in one fresh independent read-only
Codex session, then a separate control turn requested the only review verdict.
The strict reply identified all three intentional bugs, at the beginning, middle and
end of the complete source-load fixture. No tool or compaction item was observed;
source/sentinel unchanged. This synthetic test is not a formal product review lap.

Actual native binding: amc/0.167.2, gpt-6.1-sol / xhigh.
Session: 01a1d2c7-70cd-7eb2-8ffb-9098dff11743. Observed context window: 475,000. Native final context:
167,076 tokens. All per-turn usage gates passed normally.
Every next serialized turn is admitted using previous native last-turn input+output,
plus one token per next UTF-8 byte, plus unchanged 128,000 output / 64,000 host /
64,000 safety reserves. Cached input is included in native input and not added twice.
This avoids guessing a global bytes/token ratio or shrinking reserves. A missing,
changed or inconsistent observation stops; a capacity stop is an incomplete attempt,
never permission to omit evidence or claim a lap. Full lossless reconstruction is
checked before the final verdict request. The 600,000 total byte guard still applies.

The candidate preserves configured native isolation and checks no observed tool use.
It does not claim access to an undisclosed built-in tool catalog. The product adapter
must preserve these controls and requalify its own actual source/model/CLI bindings.
No product code imports the work-record driver. This route admits RF-code only; it
does not silently grant a new R1 route or reset any subject budget. The single-message
180,000-byte bridge and Claude's separate proposed 500,000-byte ceiling are unchanged.

## Outside-Git requalification

The first candidate checked fresh read-only behavior but did not check that /tmp itself
was outside Git. Tests exposed that /tmp has a Git repository on this machine. The
corrected work-record driver now creates/checks an empty external reviewer directory
and clears inherited Git locator variables. Staged probe 2 at 5fa80767 repeated the
same full fixture successfully: 580,277 aggregate bytes, five evidence chunks and one
verdict, native final context 167,116, all three bugs found, normal usage passed. The
current profile binds that corrected driver; probe 1 remains historical evidence only.

The product adapter independently qualified its own source/model/effort/CLI binding in
its checked external directory, then passed an end-to-end synthetic fallback using
current native Claude usage (94 percent weekly, normal gate stopped). It recorded an
actual fresh Codex session and a ready verdict, passed common record/verify checks and
advanced only the synthetic subject to lap 2. See product-probe.json and the native
metadata/reply siblings. None of these probes counts as RF-code or R1 implementation review.
