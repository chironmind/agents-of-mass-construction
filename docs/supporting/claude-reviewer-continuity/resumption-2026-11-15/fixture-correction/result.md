---
type: handoff
summary: The N1-F1 fixture correction is done and locally verified. Each non-baseline Q1 case is now the identical baseline file followed by its original typed file. The focused test fails on the old fixtures and passes on the new ones, and all three suites pass. No native call was made and nothing was committed.
status: prepared-for-root-signing
---

# RC2 N1 fixture correction: result

The exact commands, hashes and logs are in [validation.json](validation.json). The raw logs are under `docs/supporting/codex-usage-feedback/dump/rc2-n1-fixture-correction/`.

## The change

- **The product change.** Only `fixtures()` in `claude/scripts/amc_codex_review.py` changed (`756f7182…` → `0a0c1d41…`).
  - The baseline case still returns its single `baseline.py`.
  - Prose, code, hex, Unicode and structured now return that identical baseline file first, followed by their original typed file.
  - Q2 still returns its two defect files.
  - Every body is unchanged byte for byte. So each case's growth over the baseline is now exactly its typed payload, not a replacement with a different token density and different escaping.
- **The tests.** `claude/tests/test_codex_review.py` (`60dacc1c…` → `8500aacd…`) gains the class `Fixtures` with two focused tests. No existing test or fake scenario changed.

## Red, then green

1. **Red.** With the test file at its final bytes and the module still at `756f7182…`, `python3 -B -m unittest -v claude.tests.test_codex_review.Fixtures` exited 1 with 5 failures: prose, code, hex, unicode and structured. In each, the first file was the typed file, not `baseline.py`. The growth-predicate test passed, as it should, because the predicate is unchanged.
2. **Green.** After the `fixtures()` change, the same command exited 0, with 2 tests OK. The `Receipt` and `Admission` classes still pass, 4 tests. Those cover:
   - the six unchanged fake negative qualification scenarios;
   - the aggregate and context refusals.
3. **The suites, once each, on the final source:**

   | Suite | Exit | Tests |
   |---|---|---|
   | common | 0 | 128 OK |
   | claude | 0 | 102 OK (100 + 2) |
   | codex | 0 | 255 OK |

   In the Codex log, the line `FAIL synthetic failure` is a test's own output printed after `OK`. It is not a test failure.

## What the tests pin

- **Fixtures.** The tests pin these as sha256 values from the original code:
  - the baseline body;
  - all five typed bodies;
  - both Q2 bodies.

  They also require each case's rendered evidence to equal the baseline's rendering followed by exactly its typed file, with no `ALIAS`.
- **The growth predicate.** `qualify()` runs with `cli`, `prelaunch` and `probe` mocked, and attempt 1's actual numbers. It still fails with exactly `hex: native input growth 2,101 exceeds serialized byte growth`. A negative byte growth is still floored at 0. Neither failure writes a receipt, and growth equal to byte growth passes.

## Unchanged

These are all unchanged:
- the growth predicate and every `probe()` check;
- the model, profile, window, reserves and limits;
- the Q1 and Q2 instructions and the six cases;
- transport, admission, seal, recheck, recording and recovery;
- `common/`, `codex/`, the charter, `AGENTS.md` and every other product file.

## For attempt 2

- **Offline byte counts.** With no model call, the baseline's serialized acknowledgement bytes are 6,223, the same as attempt 1's. Each typed case now adds 5,482 to 9,190 serialized bytes over it; hex adds 6,099. The native token growth is unknown until attempt 2 runs.
- **The binding.** The module's hash is part of the qualification binding. N1–N7 must therefore rerun at root's signed candidate.

No native, model or reviewer call was made, and nothing was mutated in Git. No blocker remains for signing.
