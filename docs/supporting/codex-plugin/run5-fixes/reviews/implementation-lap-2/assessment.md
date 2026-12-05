---
type: log
summary: Lap 2 resolved all ten original findings; its single new close-error finding is fixed and tested.
status: addressed; awaiting final independent verification
---

The one new finding is addressed: AppServer.close catches OSError from stdin.close, and
its finally still joins the reader, closes stderr and writes the closed state/exit code.
The new regression starts a real subprocess that exits 7, waits for it to die, forces
send() to raise BrokenPipeError, then verifies successful close, closed descriptors,
retained stderr and the terminal execution manifest.

tests-review-fixes-3.log: 137 tests passed without ResourceWarnings. The real account RPC
and successful-close path also passed again (qualification-app-server-final.json).
The only package changes since the previous full live preflight are amc_rpc.py and
test_evidence.py; reviewer, signing, status and profile code are unchanged. Their successful
live probes remain applicable and were not repeated. The final account probe records
all 74 current hashes and the exact two-file delta from the earlier qualification.

No other package changes were made. All ten lap-1 findings remain resolved as confirmed
by lap 2. Installation is still pending the final ready verdict.
