The N1 fixture fix is done, and its new test failed before the fix and passes after. All three test suites pass: common 128, Claude 102, Codex 255. It is ready for you to sign; no model, Codex or reviewer call was made and nothing was committed.

**The fix.** Only `fixtures()` in `claude/scripts/amc_codex_review.py` changed.
- The baseline case still returns its single `baseline.py`.
- Prose, code, hex, Unicode and structured now return that same baseline file first, then their original file.
- Q2 still returns its two defect files.
- Every file body is unchanged byte for byte.

So each case's growth over the baseline is now exactly its own added file, not a swap for content with a different token density.

**The tests.** I added a class `Fixtures` to `claude/tests/test_codex_review.py` with two tests; no existing test or fake scenario changed.
- **Fixture test.** It pins the original sha256 of the baseline, each of the five other case files and both Q2 files. It also requires each case's rendered evidence to be the baseline's rendering followed by exactly its own file.
- **Growth-check test.** It runs `qualify()` with the Codex calls mocked out, using attempt 1's real numbers. It still fails with exactly `hex: native input growth 2,101 exceeds serialized byte growth`, and a negative byte growth is still treated as 0. Neither failure writes a receipt, and growth equal to byte growth passes.

**Before and after the fix:**
- **Before:** `python3 -B -m unittest -v claude.tests.test_codex_review.Fixtures` exited 1 with 5 failures, one per non-baseline case. The growth-check test passed, as it should, since that check is unchanged.
- **After:** the same command exits 0. The `Receipt` and `Admission` test classes, which include the six existing negative qualification scenarios, also pass (4 tests).
- **Suites:** each AGENTS.md command ran once, as its own process, on the final source. The Codex log ends with `FAIL synthetic failure`; that is a test's own printout after the runner's `Ran 255 tests … OK`, not a failure.

**File hashes:**

| File | Before | After |
|---|---|---|
| `amc_codex_review.py` | `756f7182…` | `0a0c1d41…` |
| `test_codex_review.py` | `60dacc1c…` | `8500aacd…` |

**For attempt 2.** I computed the request bytes offline. The baseline's acknowledgement requests are still 6,223 bytes, exactly attempt 1's. The other cases now add 5,482–9,190 bytes over it (hex adds 6,099). How many tokens they add is unknown until attempt 2 runs. The module's new hash changes the qualification binding, so N1–N7 must rerun at your signed candidate.

Nothing else changed: the growth check, every per-probe check, the model and its limits and reserves, the six cases and their instructions, and all transport and admission code. No other product file, `common/` or `codex/` file changed. The untracked `launch_qualification_attempt_2.py`, `qualification-attempt-2/` and `usage/rc2-fixture-correction/` are yours, not mine.

Files are in `docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/fixture-correction/`:
- result.md
- validation.json

Raw logs are in `docs/supporting/codex-usage-feedback/dump/rc2-n1-fixture-correction/`.
