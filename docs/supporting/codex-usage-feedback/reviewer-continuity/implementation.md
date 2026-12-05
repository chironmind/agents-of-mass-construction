---
type: supporting
summary: RC1 implementation candidate and evidence boundaries under the approved reviewer-continuity plan.
---

RC1 implements a private session journal, immutable native-result checkpoints, complete
source/boundary delta coverage and qualified Claude continuation through separate production
executions. Canonical metadata retains native result, packet, reply, prior-lap and history
bindings. Missing or changed history starts a complete replacement baseline; ambiguous
unfinished turns stop for recovery. Completed native results are imported without another
model call. Proven terminal failure starts a fresh segment without adding a lap;
imports do not turn old account readings into current observations. Context exhaustion marks the next attempt for a complete baseline.

The canonical ledger remains authoritative through usage-only provider switches. Fresh
Codex fallback carries all retained boundaries; returning to Claude carries the latest
canonical findings and starts a complete fresh segment. Standalone legacy laps are preserved.
Claude invocation usage is accumulated once by native result ID, including multi-request
structured-output retries. Session-cumulative modelUsage is not added to invocation totals.

Codex continuation remains unavailable because the adapter cannot establish the required
isolation controls through resume/read; the qualified fresh route remains available. The
shared checks accept the new metadata without imposing it on old standalone Claude-host
records. The exact approved common/Codex charter diff is applied. No Claude-owned file is edited.

The recorded 430 tests pass as separate common/Claude/Codex processes. Native qualification
and review-packet measurements are bound separately. Earlier incomplete live probes are
preserved; no probe consumes a work-review lap. RC-code uses a fresh qualified independent
reviewer until this feature is independently ready. RC2/RC3 and P3-P7 remain pending.
No installation, merge, push, publication or owner acceptance is implied.
