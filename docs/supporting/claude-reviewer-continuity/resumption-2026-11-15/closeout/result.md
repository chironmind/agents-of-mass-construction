---
type: log
summary: RC2 step 10 closeout authored. Three durable records were written from root's signed settlement, and every cited value was mechanically verified. No product edit, model call, review or Git mutation. Awaiting root verification and signature.
status: prepared-for-root-signing
---

# RC2 step 10 closeout: result

The checks are in [validation.json](validation.json).

## Written

| Record | sha256 | Bytes |
|---|---|---|
| [`rc2-review-validation.json`](../../rc2-review-validation.json) | `1c9eaf0a…` | 17,170 |
| [`rc2-review-closeout.md`](../../rc2-review-closeout.md) | `c76228f9…` | 9,946 |
| [`rc3-handoff.md`](../../rc3-handoff.md) | `0eb2075d…` | 16,154 |

## Basis

Root's settlement (`9901378d…`, committed in `297df062`) has all three child gates complete at the current trees: `claude 4607151d`, `common 97dcadb6` and `codex 0da4ea15`. The 10 product hashes and every record, ledger and verification hash it cites still verify, and no product path has changed since `8993f036`.

## What the records preserve

- **Raw verdicts**, kept apart from effective readiness:
  - transport: raw **not ready**, effective ready;
  - host: ready, 1 of 2 laps used;
  - docs: ready, 1 of 1.
- **Laps:** 4 of 5 used. The spare host lap is not required.
- **Stable finding IDs:**
  - transport L1-1, L1-2 and L1-4 are RESOLVED;
  - transport L1-3 stays raw BLOCKING, triaged MINOR and deferred, and NOT RESOLVED in the lap-2 reply;
  - docs L1-1, RC2-DOC-1 and RC2-A1 to RC2-A6 are deferred.

  None is recorded as owner acceptance.
- **Two distinct L6-1 findings:** RC2-plan's was resolved at lap 7; RC2-sizing-plan's was locally checked and not independently re-reviewed.
- **Tests and checks:**
  - the 488 tests at `f08d6db7`, reused on the verified basis that only `claude/AGENTS.md` changed since, and no test reads it;
  - the final documentation checks;
  - N1–N7 PASS (`23764b07…`), with root's verification.
- **History.** The earlier qualification attempts stay historical; none is a current failure.

## The handoff

**Requirements covered.** It covers every §14 RC3 requirement:
- both host orders;
- a foreign lap breaking the chain;
- unavailable continuation;
- the legacy missing sidecar;
- Codex reading Claude-edition sidecars;
- the lock and recovery;
- mixed usage;
- packaged execution;
- the B1 observation and activity audit;
- replacement segments and provider switches.

**The guarantee.** It states the accepted-record guarantee exactly, and that Codex continuation is unavailable in both editions.

**The execution map.** It updates the map's historical RC2 status. It also adds the four RC2-code Codex fresh-route laps to the B1 inventory, with their session ids.

**Two facts verified for RC3** (read-only, no code changed):
- For every lap after the first, Codex `Session.packet()` reads the previous `.meta.json` with no missing-file branch.
- Claude sidecars keep delivered inputs under `dispatch.inputs`. So Codex's `previous_meta.get('inputs', [])` sees an empty set over a Claude-edition previous lap. This is recorded for RC3 to settle, not as an RC2 finding.

## Disclosed

During drafting I first wrote the settlement hash from a 16-character prefix, with an invented remainder. The mechanical hash check caught it before anything else ran. I replaced it with the recomputed value, and the full recheck passed.

## Not done

- No product, AGENTS, code or test edit, and no suite run.
- No model, review, native or qualification call, and no RC3 execution.
- No AMC Git mutation, installation, merge, push or publication.
- `docs/supporting/claude-usage-feedback/` and native reasoning were not read.

Root verifies and signs the records.
