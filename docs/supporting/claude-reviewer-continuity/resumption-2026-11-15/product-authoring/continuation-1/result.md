---
type: handoff
summary: RC2 plan steps 3-7 are implemented and locally verified. The addendum is exact, and the three suites pass separately (common 128, claude 100, codex 255). Plugin validation and details pass, and the diff stays inside the inventory. No model, review or native probe was run, and nothing is committed. N1-N7 and independent review are pending.
status: prepared-for-root-signing
---

# RC2 product author: steps 3-7, result

The bound facts, hashes and commands are in [validation.json](validation.json). This continuation finished the work of session `2f99ea5e…`, whose first run was stopped by the launcher timer.

## What was built

- **Step 3.** The approved `claude-protected-wording.diff` was applied byte for byte. Its record is [addendum-applied.json](../addendum-applied.json), and root signed the addendum at `632c9c9f`. The addendum names no Codex reviewer model.
- **`amc_codex_rpc.py` (new).** A PID-gated, stdio, newline-delimited JSON-RPC client:
  - every message is kept in a private log;
  - server requests are refused, and the attempt fails;
  - close sends SIGTERM to the process group, then SIGKILL after 10 seconds.
- **`amc_codex_review.py` (new).** It holds:
  - the fixed profile: `gpt-6-astra`, `xhigh`, a 500,000-token request and an expected 475,000;
  - the packet and its admission;
  - the transport: start controls, preflight, seal and recheck;
  - the dispatch manifest and the recording wrapper's transaction;
  - recovery and qualification (Q1 and Q2, and the receipt).
- **`amc_host.py`.**
  - `codex-review`, `codex-qualify` and the `review` wrapper are registered.
  - `reviewer_cwd` is added to the usage paths.
  - Isolated-attempt usage attribution is added.
  - `codex-meta` is removed.
- **Docs.**
  - `host-claude.md`: only "Review lap" and "Host-specific files" change.
  - `GLOSSARY.md`: **declared tool**, **qualification receipt** and **review attempt** are added.
  - `AGENTS.md`: `claude-reviewer-continuity/` is added to the records list, and the `codex-meta` fact is marked retired. The dated verified-facts entry waits for N1-N7.
- **Tests.**
  - `test_codex_review.py` has tests 1-15, run against a scripted fake app-server.
  - `test_usage.py`: `CodexMeta` is removed, and test 16 is added.
  - `test_host_layer.py` has tests 17-20.

## Construction order (as it actually happened)

The plan says to write the tests first. They were not. I wrote `amc_codex_rpc.py`, then `amc_codex_review.py` and the `amc_host.py` changes, and only then `test_codex_review.py`. The test runs then drove fixes; one example is attempt ids that did not sort in creation order. After that I restructured the module for the host-surface limit (below).

## Verification at the final state

| Check | Result |
|---|---|
| `python3 -m unittest discover -s common/tests` | exit 0, 128 tests OK |
| `python3 -m unittest discover -s claude/tests` | exit 0, 100 tests OK |
| `python3 -m unittest discover -s codex/tests` | exit 0, 255 tests OK |
| `claude plugin validate claude` | exit 0, passed with warnings |
| `claude --plugin-dir claude plugin details amc` | exit 0, 8 skills, 5 agents |
| Inventory and host-file sections | exit 0: 10 allowed files; none in `common/` or `codex/`; only the two named sections |

- Each suite ran as its own process, with scratch and bytecode under `docs/supporting/codex-usage-feedback/dump/rc2-product-continue-1/`.
- The validation warnings are only the known distribution items: author, README, LICENSE and icon.

## Sizes and the host's view of the transport

- **The host child's view.** The committed `select_sources.py` rules, run over the working tree, select 15,296 bytes of the transport modules for the host child. The limit is 20,000.
  - Before the restructure the selection was 64,755 bytes.
  - To fix it, the contract strings became named constants: result lines, file names, attempt and receipt prefixes, and the receipt type. `dispatch` and `qualify` now run threads through `review_thread()`.
  - The selection still quotes the handlers, `dispatch`, `record`, `qualify`, `finish` and `Attempt`.
  - I stopped refactoring at the continuation handoff.
- **File sizes.** `amc_codex_review.py` is 70,700 bytes, over its 60,000 estimate. The transport files total 138,341 bytes, under the combined 148,000. Root measures the signed packet.

## Corrections in this continuation

- **Test 2.** The "no other model is tried" assertion ran after the log had been cleared, so it checked nothing. It now asserts that no `thread/start` happens for each model-list case.
- **Test 15.** A later split-child lap after its committed predecessor was not exercised. It now is, with `test_a_later_child_lap`.

## For root's triage (not fixed)

- **An unexplained, intermittent refusal.**
  - What happened: in one full module run of the first turn, three dispatches were refused before launch with "reviewer directory is not empty or lies inside a Git checkout". They were two subtests of test 2 and the recovery test.
  - Since then it has not recurred: 1 full module run, 3 targeted runs and 2 full suite runs.
  - The cause is unknown. The message now names the directory and the `git rev-parse` result.
- **Choices beyond the plan's text.**
  - The binding hashes the whole generated protocol schema.
  - The usage check during dispatch stops at reading plus reserve ≥ maximum.
  - A userAgent or feature-entry change found after launch prints `FAIL`, not `unqualified:`.
  - A failed qualification writes no receipt.
  - `select_codex_sessions` gains an optional parameter. As a result, the unchanged `demo/audit.py` also counts known isolated threads.
- **Not yet observed natively.**
  - The product's developer instructions and packet preface differ from the text O2 observed. N1 is their first native run.
  - Every native failure mode was exercised only against the fake app-server.
- **Test-only nits.**
  - A dead no-op block remains in one recording test.
  - Test 6 does not assert directly that the preflight request counts in the projection.

## Remaining blockers and next task

No local blocker remains. Next:

1. Root signs the candidate.
2. N1-N7 run under plan §10 step 8, in a throwaway project behind the usage gate:
   - N1: `budget --codex-laps 7`, then `codex-qualify` and the receipt;
   - N2-N5: laps, interruption and import;
   - N6: an unqualified binding;
   - N7: usage attribution.
3. Record `rc2-native-qualification.json` and the dated `AGENTS.md` facts.
4. Run the independent RC2-code review of the transport, host and docs children.
