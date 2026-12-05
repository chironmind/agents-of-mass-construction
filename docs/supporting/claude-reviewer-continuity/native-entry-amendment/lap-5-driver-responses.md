---
type: review-response
summary: RC2-plan L4-5 exact native request-byte gate and focused verification; historical payload estimates retain their actual meaning.
---

# L4-5 — exact transport bytes

Fixed in the work driver and `request_bytes.py`, pending lap5 verification. The existing adapter's `aggregate_visible_bytes` counts its encoded payload proxy. It omits the thread/start envelope and differs from the RPC transport's default ASCII escaping. It never established the previously claimed actual cumulative request bound; the lap4 metadata is preserved without relabelling that value.

The work-only wrapper replaces the native client's send method for this dispatch only. It serializes each request once using the same default `json.dumps` plus newline as `AppServer.send`, then writes those exact bytes to the binary stdin stream. Before every thread/start or turn/start write, the gate refuses a cumulative total above588000. The12000 reserve therefore remains inside the600000 ceiling. It saves each counted request and its hash, byte length, native request id, method, cumulative total and prepared/written state. A partial write is an error, not a retry. A refusal writes no further request. Successful review metadata requires all counted requests written, matching private hashes/lengths, exactly one thread/start plus every native turn/start, no refusal and total+12000<=600000.

The adapter's existing payload/context/usage guards remain in addition to this stricter gate. The logical packet measurement is explicitly labelled as such; only the new actual-request record establishes actual transport bytes. No existing product adapter, qualification receipt, completed review or source binding is rewritten. Earlier actual totals were not captured by this guard and are not retroactively claimed; RC3's separately scoped Codex route audit must also examine this payload-versus-transport distinction.

Five focused deterministic checks passed; command, cases and exact source hashes are in request-bytes-validation.json. No native test or new review was used for these checks. The complete new guard, tests and result are supplied to lap5, alongside the full changed work driver. The Claude-authored plan fixes are recorded separately in lap-5-plan-responses.md.
