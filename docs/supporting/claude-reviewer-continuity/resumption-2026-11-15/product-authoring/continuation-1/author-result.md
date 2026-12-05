Steps 3–7 of the RC2 plan are implemented and pass every local check. Nothing is committed, and no model, reviewer or native probe was called. Native qualification (N1–N7) and the independent review are still pending.

**Final checks (all exit 0):**

| Check | Result |
|---|---|
| Common suite | 128 tests OK |
| Claude suite | 100 tests OK |
| Codex suite | 255 tests OK |
| `claude plugin validate claude` | passed with warnings |
| `claude --plugin-dir claude plugin details amc` | 8 skills, 5 agents |
| Inventory check | only the 10 allowed files changed, none in `common/` or `codex/` |
| Host file | only "Review lap" and "Host-specific files" changed |

- Each suite ran as its own process, with scratch files and bytecode in the private folder.
- The validation warnings are only the known distribution ones: author, README, LICENSE and icon.
- The addendum patch was applied exactly and you signed it at `632c9c9f`.

**What changed in this continuation:**
- **Earlier failures.** The test failures from the interrupted run were real bugs, mostly in my tests. They are fixed and the full transport test module passes.
- **Two weak tests corrected:**
  - Test 2's "no other model is tried" check ran after its log had been cleared, so it checked nothing. It now checks each model-list case.
  - Test 15 never exercised a later split-child lap following its committed predecessor. A test now does.
- **Size.** I did no more compaction once your handoff arrived. My working-tree measurement of the host child's view of the transport modules is 15,296 bytes, against the 20,000 limit.

**Concerns for your triage (none fixed):**
- **Intermittent refusal, cause unknown.** In one full run during the first turn, three dispatches were refused before launch with "reviewer directory is not empty or lies inside a Git checkout". It has not recurred in six runs since. The message now names the directory and the `git rev-parse` result, so a recurrence will show the cause.
- **Construction order.** The plan says tests first, but I wrote both transport modules before the new test module. The record says so.
- **Module size.** `amc_codex_review.py` is 70,700 bytes against its 60,000 estimate. The three transport files total 138,341 bytes, under the combined 148,000.
- **Choices beyond the plan's text:**
  - The binding hashes the whole generated protocol schema, so any schema change requires requalification.
  - The mid-dispatch usage check stops when the reading plus the reserve reaches the maximum.
  - A userAgent or feature-entry change found after launch prints `FAIL`, not `unqualified:`.
  - A failed qualification writes no receipt.
  - The unchanged `demo/audit.py` now also counts known isolated reviewer threads.
- **Not seen natively yet.** The product's developer instructions and packet preface differ from the text O2 observed. N1 will be their first native run.

The `codex-usage-feedback/resumption-2026-11-15/` changes in `git status` (`handoff.md`, `packet-feasibility.json`, `protected-wording-question.md`) are not mine; I didn't touch them.

Next: you sign the candidate, then N1–N7 run (plan §10, step 8), followed by the dated `AGENTS.md` facts and the independent review.

Files are in `product-authoring/continuation-1/`:
- `result.md`
- `validation.json`
