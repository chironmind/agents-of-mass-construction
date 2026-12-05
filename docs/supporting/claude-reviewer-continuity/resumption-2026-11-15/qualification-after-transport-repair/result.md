---
type: log
summary: RC2 native requalification after the selected transport repair. N1–N7 all pass at the signed f08d6db7, using exactly the 12 permitted native threads. The canonical record is rebuilt (23,705 bytes), the previous PASS stays archived, claude/AGENTS.md has two corrected facts, and the documentation checks pass. Nothing was committed in AMC.
status: prepared-for-root-signing
---

# RC2 native requalification after the transport repair: result

**Evidence.**
- Commands, hashes and outcomes: [validation.json](validation.json).
- Detailed case evidence: [cases.json](cases.json), 69,467 bytes.
- The canonical record: [`rc2-native-qualification.json`](../../rc2-native-qualification.json).
- Raw streams stay private, listed in `<private>/private-manifest.txt` (149 files, `d811695a…`).

## Before any model call

- All 10 product hashes in `transport-repair/implementation-validation.json` (`a76c60bf…`) equaled the working tree and HEAD (`f08d6db7`).
- `native_cases.py` and `n4_controlled.py` differ from the earlier successful drivers only in their paths and import location.

## Cases

Each case ran once, in the handoff's order, and was inspected before the next began.

| Case | Result | Facts |
|---|---|---|
| N1 | **PASS** | `qualified …d5008981….json`, receipt `bed9f4ad…`, committed in the fixture as `2a06847`. It binds the signed modules `c9a0b4ee…` and `d9e0e252…`. 7 distinct threads equal the 7 new rollouts, with no problem on any thread; all were sealed on the same 10 tools (`f6aebfc1…`) with `environments []`. Q1 was ready in all six cases; Q2 found exactly the two BLOCKING defects. First-turn input 9,162; peak 14,354. |
| N2 | **PASS** | A 209,974-byte packet in two acks of 160,000 and 62,099 request bytes. The admission records equal the native counters. Aggregate max 236,896; context max 425,178; every window 475,000; `config/read` 500,000. Recorded once, with its sidecar. |
| N3 | **PASS** | A new directory and thread, `--previous` `lap-1.md` and the fix diff. Earlier findings 1 and 2 were carried and RESOLVED, `Open findings` is `None.`, and the sidecar was written. |
| N4 | **PASS** | The controlled case only. At ack-2 in flight, the ownership was verified, then SIGSTOP went to the group and SIGTERM to the helper (−15). The rerun waited its real 60.2 s and printed `running`, with nothing new and nothing changed. SIGCONT followed, and the group exited by itself about 50 ms later; nothing was forced. The `replaceable` boundary stopped at −9, with nothing new. One fresh dispatch printed `ok` and recorded once; the duplicate recording and dispatch were refused. |
| N5 | **PASS** | Stopped after `validated`, then `import` with no native call. Stopped after the lap write, then `import …/recording.json`. The rerun recording completed once, with one lap, one sidecar and `recorded`; a duplicate was refused. This ran the repaired L1-1 resume path natively. |
| N6 | **PASS** | A copy with a changed `amc_codex_rpc.py` differs only in `modules`. It printed `unqualified:`, with no attempt, rollout or reviewer directory. |
| N7 | **PASS** | `usage --json` counts 4 lap threads and 8 unattributed threads (7 probes and the interrupted N4), each exactly once. The expected ids come from the manifests. |

**Usage.**
- **Threads:** 12 of the 12 permitted (N1 7, N2 1, N3 1, N4 2, N5 1), with no retry or repeat. Independently, the fixture holds 12 attempts with 12 distinct threads, and exactly 12 rollout files carry those ids.
- **Codex weekly:** the gates read it at 60–62%.

## Records

- **Canonical record.** It was built once by this folder's `build_record.py`, adapted from the previous builder. The previous builder's first-run N4 section and threads are gone. Values it hard-coded (N1's figures, N3's carried sentence, the versions) are now computed or freshly checked. The builder writes nothing unless every check holds, including:
  - the archive is unchanged;
  - the receipt's modules equal the signed source;
  - the size limit is met.
- **What it holds.** Every thread and turn id, the C/B/R/P admission and native counters, each thread's boundary row, and its rollout and protocol hashes. A recheck after the build matched all 12 rows to the files on disk.
- **The previous PASS.** It is archived by root, and verified equal to HEAD before the replacement. Its detailed evidence is unchanged and committed, and is indexed in `qualification-attempts/pre-transport-repair/evidence.json`. No evidence was copied or moved, and root's `archive.json` is untouched.

## AGENTS.md

`122cb66e…` → `b5cbb3c1…`, 2 lines:
1. **The count:** "14 threads" became "12 threads", to match the referenced record.
2. **The token figures:** "about 0.48 / 0.24 tokens per request byte" became "about 0.56 / 0.28".
   - This record's N1 growth gives hex 3,444 / 6,099 = 0.565 and code 2,150 / 7,571 = 0.284.
   - The earlier campaign's retained receipt gives 0.562 and 0.282.
   - Neither reproduces 0.48 / 0.24.
   - **Flagged:** this corrects a figure the entry already had wrong, so revert it if you consider it out of scope.

Every other fact in the entry was rechecked against this campaign and still holds, the dead-client behaviour included.

**Checks after the change.**
- `claude plugin validate claude` passed with the known warnings; its log is byte-identical to the earlier one.
- `plugin details` shows 8 skills and 5 agents, also identical.
- The frontmatter check prints `ok`, and the inventory check exits 0.
- **The suites are reused (488).** No code byte changed, and no test reads `claude/AGENTS.md`.

## Notes

- **A driver quirk.** `n3.json`'s `open_findings` field captures prompt text, because the driver splits at the first `## Open findings`. The builder uses the lap's own last section instead. The driver was not changed.
- **The login label** now reads "ChatGPT (codex login status, a read-only check)". The old builder had a "(read only)" constant whose meaning I couldn't verify.
- **A file that is not mine.** Root's untracked `review-preparation/verify_repaired_candidate.py` appeared during this turn; I did not touch it.
- **Not done.** No AMC Git mutation (only fixture commits), no review, and no product code change. No reasoning content was read, and no tool use, compaction or overflow was provoked. No unrelated process was signalled; root's codex 0.169.0 daemon was untouched.

**Next.** Root signs and verifies the record and the AGENTS change, then dispatches the final transport lap and the first host lap.
