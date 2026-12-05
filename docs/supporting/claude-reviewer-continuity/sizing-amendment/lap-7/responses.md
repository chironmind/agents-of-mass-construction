---
type: review-responses
summary: Author response to sizing-amendment lap 6 (reviewed at 87119af2), its one new blocking finding L6-1, with the fix in lap 7 and the test that proves it. All ten carried findings were resolved at lap 6 and are unchanged.
status: proposal
---

# Responses to lap 6 (sizing amendment)

Lap 6 resolved L2-1, L2-3, L3-2, L4-2 and L5-1 to L5-6. Lap 7 changes none of that code: `rc2_code_split.py` is byte-identical, and `rc2_code_dispatch.py` changes only the lap-7 paths in `MECHANISM`. Paths below are in `sizing-amendment/lap-7/`.

**L6-1. An admission persisted before the first attempt save was unrecoverable.** Fixed in `rc2_code_review.py`.
- Nothing is sent before the first `attempt.json` save, so an `admission.json` without an attempt means an unsent lap. `dispatch` now takes a third branch for it: it calls the new `readmit` and reuses the admission instead of calling `admit` again.
- `readmit` re-verifies the persisted admission through `rc2_code_dispatch.admitted`: authority and adoption at its commit, the re-derived binding, the mechanism, the scope and a fresh assembly equal to its packet digests. It also requires three more things:
  - the admission binds the revision being dispatched (a stale admission for another candidate commit is refused);
  - the lap is still the next one within the shared budget (`split.scope`);
  - no unregistered result exists (`ReviewLedger.admit`).
- The new attempt records the admission's sha256 and `reused_admission: true`.
- `resume` without an attempt no longer fails on a missing file. It refuses plainly, "Unsent admission without an attempt", and points to `dispatch`, as it already did for an unsent attempt.
- The existing unsent-attempt retry now goes through the same `readmit`, so it gains the same revision and next-lap checks. The after-send rules are unchanged: a spent call is never re-sent, a replied lap resumes into recording, and a recorded lap finishes idempotently.

**Test:** `Controller.test_interrupted_between_admission_and_first_attempt`.
1. The fixture kills the controller at its first attempt save (a `BaseException`, before anything is written), leaving `admission.json` and no `attempt.json`, with no native call.
2. `resume` refuses and points to `dispatch`.
3. Two tampered admissions are refused (packet digest; binding input), with nothing sent.
4. A dispatch at a newer candidate commit is refused as stale.
5. Dispatch at the admitted revision then recovers. The admission bytes are unchanged, the attempt binds their digest, there is exactly one native send and one execution with written requests (thread/start and two turn/start), and there is one ledger entry.
6. The other children follow, and the gate settles with no problems.

The earlier recovery test, the whole controller sequence and all lap-6 protections still pass unchanged (24 tests in all).

**Figures.** No child-packet input grew. Transport L2 stays MEDIUM: 576,680 context-limited, 3,320 above the HIGH threshold (lap 6: 576,696 and 3,304). The 16 bytes come from the shorter history note in `selection.json`. Every other lap is LOW, and the gate passes.
