---
type: log
summary: Cumulative P0 repair checks, numbered-packet measurements and completed generator provenance comparisons.
---

# Repair validation

At source HEAD `85850728`, before committing P0 documentation/fixture repairs:

- Python AST and JSON parsing passed for all P0 scripts/data.
- Every retained checkpoint file matched its Git-snapshot hash; all six baseline question
  artifacts and four old-assembler packet hashes matched retained bytes.
- Known probe script hashes matched their retained Git revisions. The initial historical
  stopped attempt explicitly lacks exact script bytes; no binding was invented.
- Reproduced both finite-sample predicates using `analyze_probes.py`; generator and input
  hashes matched. This is not routine profile qualification.
- Original R0 lap-1 prompt matches its recorded hash; no prior exchange was rewritten.
- All 128 original source hashes still match. `git diff 91661b9b -- common claude codex`
  is empty. Reused common 79 / Claude 69 / Codex 138 passing baseline suite results;
  no source change justifies repeating them.
- P1's seven existing full files total exactly 179,472 bytes, matching the sizing proposal.
- `git diff --check` passed. P1 entry still awaits its explicit sizing decision and R0.

## R0 lap 2 repair validation

All 128 runtime hashes still match; separate baseline suites remain applicable. Python/JSON parsing, all ten retained baseline artifact hashes, Sites declaration hashes, measured packet input hashes and exact current annotation-generator hashes pass. Original native measurements are unchanged.

Committed `capture_fixtures.py` at `999d3835`: `afc65ed4df23ee0310631345126e2a8c2c94585c22488ae243538f594aa819b9`; equals recorded execution hash. It was uncommitted when captured.

Original `enrich_provenance.py` at `999d3835`: `2f2d5bab779a4a11e4ebb906dcbf6ee5749bc1834ac00dbac194710101b67264`; that first annotation run had no execution-time generator hash and is not claimed otherwise. The revised generator was rerun and now records its exact running bytes: `c1825bf7bc3736e80ef7eabfbdc5d9de1d16c7e55c7dafa02535e3b2c2c141d4`. Verified after commit: `33559a4d:docs/supporting/codex-usage-feedback/p0/enrich_provenance.py` hashes to that same `c1825bf7bc3736e80ef7eabfbdc5d9de1d16c7e55c7dafa02535e3b2c2c141d4`; PASS, equal to the execution hash in all annotations.

`capture_question_resumption.py` exact execution hash: `78c4d8c413291f08d6d4d0b61b0c9518ed84de11b51477fce1c65070fd4bc323`. It ran uncommitted; its own execution-time hash matches the retained script. Older native/local probe scripts committed later are labelled identity assumed; the missing initial script remains bytes missing.

Measured source/context totals: 192,832 / 32,530 numbered bytes. Actual proposed instructions/schema plus separators: 2,414. Lap-2 estimate: 348,776, leaving 1,224 under the unchanged approved 350,000 ceiling; every real attempt must measure/hash its complete packet before dispatch.

`33559a4d:docs/supporting/codex-usage-feedback/p0/measure_p1_packet.py` hashes to `fb4a29cc90316a4126c2cd220f6e2bf01a131c1b5063557636dc5d1939d4db88`; PASS, equals that revision's recorded execution hash. It was uncommitted when run; the actual running script recorded its bytes. The revised estimate now labels that binding explicitly.

## R0 lap 3 repair validation

- `9dcc8b06:docs/supporting/codex-usage-feedback/p0/enrich_provenance.py` SHA-256 `c1825bf7bc3736e80ef7eabfbdc5d9de1d16c7e55c7dafa02535e3b2c2c141d4`: PASS, equals recorded execution hash in `claude-probes-attempt-2.json`.
- `9dcc8b06:docs/supporting/codex-usage-feedback/p0/measure_p1_packet.py` SHA-256 `74c904221d4b150e4b1ffa335ebc8d60f2bf8d8a9802ed5e0ce194e3c36b104a`: PASS, equals recorded execution hash in `p1-packet-estimate.json`.

Actual comparisons above ran after commit and before lap 4 dispatch. JSON/Python parsing, all estimator input hashes and the exact 326-byte wrapper extraction passed. Revised complete estimates are 314,283 (lap 1) / 344,283 (lap 2), headroom 5,717. The owner question, answer and response wrapper match `2dba4758` byte for byte; only explanatory provenance prose was clarified. Runtime diff against approved `91661b9b` is empty.
