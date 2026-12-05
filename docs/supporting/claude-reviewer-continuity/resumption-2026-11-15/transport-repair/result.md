---
type: log
summary: The three root-selected RC2 transport blockers (L1-1, L1-2 and L1-4) are corrected and verified locally. L1-3 stays policy-deferred and unfixed. The new tests failed on the original source in 15 of 15 subcases and pass now. All three suites pass, 488 tests. No native, model or reviewer call was made, and nothing was committed.
status: prepared-for-root-signing
---

# RC2 transport lap 1: selected repair result

- **Evidence.** The exact commands, hashes and logs are in [validation.json](validation.json). The author's response to each finding is in [responses.md](responses.md), for the remaining transport lap. The raw logs are under `docs/supporting/codex-usage-feedback/dump/rc2-transport-repair/author/`. The launcher's own `runtime/`, `stderr.log` and `stdout.jsonl` beside that folder were left untouched.
- **Triage followed.** `reviews/rc2-code-transport-lap-1/triage.md`, committed at `ed7f37ce` (sha256 `cf8b2bdb…`).

## Files

| File | Before | After |
|---|---|---|
| `claude/scripts/amc_codex_review.py` | `0a0c1d41…`, 71,006 bytes | `c9a0b4ee…`, 73,831 bytes |
| `claude/scripts/amc_codex_rpc.py` | `d9e0e252…` | unchanged |
| `claude/tests/test_codex_review.py` | `8500aacd…`, 63,742 bytes | `47c1fef7…`, 72,413 bytes |

**Growth.** The total is 11,496 bytes, against the forecast's 30,000-byte repair allowance. `responses.md` is 6,480 bytes; with the 5,803-byte findings extract that makes 12,283, within the 15,000-byte cap. Root still measures the actual packets.

## The corrections

1. **L1-1, a resumed recording.**
   - Every run of `steps()`, a resumed one included, first checks the persisted intent and its payload sources against this attempt (`intent_problem`): the expected lap and sidecar hashes and lengths, `out`, `lap`, `previous` and the admission against the dispatch block, and the prompt, reply and meta hashes against the attempt's own files.
   - It then checks the lap and the sidecar on disk, before any write. A missing or torn output is rebuilt from the verified transaction. Other bytes, or a foreign intent, are `recovery-needed`, and nothing is removed or recorded.
   - The lap that the common writer wrote is now fsynced with its folder before `lap-written` claims it.
2. **L1-2, a CRLF input.** `packet.txt` is written and read as exact UTF-8 bytes in prepare, dispatch, finish, verify and probe. Hashing is unchanged, and nothing is normalized.
3. **L1-4, activity during shutdown.**
   - After `Server.close()`, the complete protocol log is replayed through `check_events`, before the existing rollout equality check and before any accepted output.
   - A reader still alive after close, meaning the output had not ended, fails.
   - `Seen.replay` now counts an inbound line that is not a JSON object as activity instead of skipping it.
   - `amc_codex_rpc.py` did not need to change.

The detail is in `responses.md`.

## Red, then green

1. **Tests first.** Three new tests in `test_codex_review.py`:
   - L1-1: 10 resume cases;
   - L1-2: a CRLF input, end to end through recording;
   - L1-4: four shutdown cases.

   The fake app-server gained one opt-in key, `exit_raw`, and the `record` helper an optional `out`. No existing test method changed.
2. **Red.** Against the original source with the final tests, they exited 1 with `FAILED (failures=12, errors=3)`, 15 of 15 subcases:
   - L1-1 recorded over missing or empty files, or foreign bytes;
   - L1-2's sent chunks were LF-normalized;
   - L1-4's four cases were accepted.

   **Disclosed.** My first red run had a test-harness flaw: the later L1-1 cases failed at setup. I fixed it and reran. Then, after green, I tightened the assertions to the exact reasons and regenerated red on the final test file in an ignored scratch copy. All three runs are recorded.
3. **Green.** On the repaired source, the three focused tests pass.
4. **Load-bearing guards.** Removing any single new guard fails exactly its own cases:
   - the flush: all 10 L1-1 cases;
   - the intent check: the 3 intent and source cases;
   - the unreadable-line flag: the truncated message;
   - the reader check: the output-not-ended case;
   - the post-shutdown log check: all 4 L1-4 cases.
5. **Final checks**, each suite once, on the final source:

   | Check | Exit | Result |
   |---|---|---|
   | `python3 -m unittest discover -s common/tests` | 0 | 128 OK |
   | `python3 -m unittest discover -s claude/tests` | 0 | 105 OK (102 + 3 new) |
   | `python3 -m unittest discover -s codex/tests` | 0 | 255 OK |
   | `claude plugin validate claude` | 0 | passed with the known distribution warnings; byte-identical to the earlier log |
   | `claude --plugin-dir claude plugin details amc` | 0 | 8 skills, 5 agents; identical log |
   | `amc_check.py --host claude frontmatter claude/AGENTS.md` | 0 | ok |
   | `inventory_check.py` | 0 | nothing outside the inventory; `common/` and `codex/` unchanged |

## What did not change

- **Unchanged at AST level:** the profile (Astra, xhigh), the CLI controls, the ceiling and reserves, the limits, the qualification fixtures, the six Q1 cases and the Q2 defects, the schema, `thread_params`, `preadmit`, the seal, `recheck`, `inspect`, `record` and the accepted-record guarantee.
- **L1-3's `thread/start` path** is unchanged. It is now at line 716; it was at 708, shifted only by the `Seen.replay` edit.
- **RC2-A1 to A6** are untouched.
- **Not edited:** host adapters, documentation, AGENTS, charters, `common/`, `codex/`, control and mechanism files, and `docs/supporting/claude-usage-feedback/`.
- **Changes during this turn that are not mine.** Git status showed root's concurrent changes: `codex-usage-feedback/resumption-2026-11-15/handoff.md`, `launch_qualification_after_transport_repair.py` and `qualification-attempts/pre-transport-repair/`. I did not write or modify them.

## For root

- **Remaining blockers:** none for the three selected fixes.
- **Requalification is needed.** `amc_codex_review.py` is a bound file, so the current receipt no longer matches. Root signs the candidate, then requalifies N1–N7.
- **What the native logs show.** Read-only, the retained native N1–N7 logs show nothing inbound after the final `turn/completed`, no unparseable line, and exit 0. That is consistent with the stricter post-shutdown check, but it does not replace requalification.
- **Not done in this turn:** no native, model, reviewer or qualification call, and no AMC Git mutation.
