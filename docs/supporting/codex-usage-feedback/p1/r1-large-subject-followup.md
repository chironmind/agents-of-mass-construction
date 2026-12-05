---
type: supporting
summary: Narrow bounded-memory refinement to the reviewed scope-binding fix; R1 lap 4 required before final closeout.
---

# Large-subject hashing follow-up

R1 lap 3 reviewed bb85cce5 and returned ready, resolving all three remaining IDs.
Its native session is 01a1d345-52c1-73e3-9cd3-4c5776577d53; the common checker recorded
zero open findings. Three of five total R1 laps are complete. This does not reopen
unrelated work or reset any budget.

The implicit-project fix for L1-1/L2-1 includes large binary/ignored subjects. A local
regression then showed that whole-file read_bytes allocated 17,840,366 bytes for a
17,825,792-byte subject. Preserve that failing regression as evidence. The helper now
hashes one-MiB blocks, retaining the same complete file digest without a whole-file
allocation. The test verifies digest equality and peak traced allocation below four MiB.
It does not impose a total file-size cap, skip evidence, or claim bounded disk I/O.

Only amc_questions.py and test_questions.py change from the lap-3 reviewed source.
197 Codex tests, the memory regression and native question attempt 5 pass. All nine
current P1 files are hash-bound in the validation report; common/Claude are unchanged.
The fourth review is limited to this refinement of the previous scope-binding fix.
There are no carried open findings to renumber: resolved must be empty. Any new issue
in this small fix diff belongs in findings. Prior ready work stays closed.
