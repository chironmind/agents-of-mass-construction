---
type: handoff
summary: RC2 step 8 is complete at 42fdc224. N1–N7 pass, using 14 native threads. The canonical record is written, claude/AGENTS.md has its facts entry, and plugin validation is unchanged. The candidate is ready for root signing and the independent code reviews.
status: prepared-for-root-signing
---

# RC2 native qualification: completion

The full details are in [validation.json](validation.json), the canonical [rc2-native-qualification.json](../../rc2-native-qualification.json) (24,973 bytes) and [cases-completion.json](cases-completion.json).

## Gate

Before any model call, all 10 product hashes in `fixture-correction/implementation-validation.json` equaled the working tree and HEAD. After the run, the 9 files other than `AGENTS.md` still do.

## Results

| Case | Result | Where |
|---|---|---|
| N1 | PASS: receipt `ea2ecee6…`, binding `32770e6d…`, 7 threads | attempt 2, reused |
| N2, N3 | PASS | attempt 2, reused |
| N4 | PASS | first run in attempt 2; the live-process proof in `rc2-n4-controlled` |
| N5 | PASS | `native_cases.py n5` |
| N6 | PASS | `native_cases.py n6` |
| N7 | PASS: 5 lap threads and 9 unattributed, each once | `n4_controlled.py n7` |

## The supplementary N4

1. **Ownership.** At 8.73 s, ack-1 had completed and ack-2 was in flight. Before any signal, the harness proved the recorded group was the helper's own app-server: the manifest pids, the parent, the reviewer-directory cwd, the `app-server` command line and the group's membership.
2. **Stop, then kill.** SIGSTOP went to that group, then SIGTERM to the helper (−15).
3. **`running`.** The production rerun waited its real 60.2 s and printed `running …13976550`. There was no new attempt, thread or rollout, and the old rollout, protocol log and state were unchanged.
4. **Resume.** SIGCONT went to the same group in `finally`. It exited by itself about 50 ms later; nothing was forced.
5. **The replaceable boundary.** The production `inspect()` ran unchanged and returned None with the attempt `replaceable`. The work-only wrapper then stopped the process (−9) before `prepare`. There was no new rollout, attempt or reviewer directory, and the manifest snapshot is retained.
6. **The fresh attempt.** One ordinary dispatch printed `ok`, and the only new rollout was its own. It recorded once. The duplicate recording printed `FAIL this attempt is already recorded`, and the duplicate dispatch `FAIL lap already recorded`, with no native call.

## Threads

There are **14** in total:
- 7 for N1;
- 1 each for N2 and N3;
- 2 for the first N4;
- 2 for the controlled N4;
- 1 for N5.

Attempt 2 used 11. Its report said 10, which was wrong.

## Records

- **Canonical record.** It replaces attempt 1's FAIL, which is archived byte for byte under `qualification-attempts/attempt-1/`. It was built by the new `build_pass_record.py`, which recomputes each thread from the retained evidence and writes nothing unless every check holds.
- **Unchanged.** The attempt-2 records, scripts and private manifest are untouched.

## AGENTS.md

One dated "Checked 2026-11-15" entry was appended to "Verified tool facts", 21 lines (`ceed5406…` → `122cb66e…`). It covers:
- the profile values;
- the 10 declared tools alongside `environments: []`;
- the rollout `session_meta` and history;
- the app-server exiting when its client dies;
- how tokens per byte vary by content.

After the entry:
- `claude plugin validate claude` passed with the known distribution warnings;
- `plugin details` shows 8 skills and 5 agents;
- both logs are byte-identical to step 7's;
- the frontmatter check prints `ok`.

The suites were not rerun because no code changed.

Nothing in the AMC checkout was committed or staged. The synthetic fixture is clean at `6a1d5f4`.
