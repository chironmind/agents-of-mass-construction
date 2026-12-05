---
type: log
summary: build-phase-5-gate-make-the-deliverable-start-one-commit: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 1's "Make the deliverable start one commit" has had two incomplete checker rounds in a row, so AMC asks you. Where it stands now: the change passes every command (the brief's test with the Codex suite, the five checks, the diff check). Both checkers found nothing blocking and the same one minor note: the builder kept a test the brief says to delete, `test_inspection_never_initializes` in `common/tests/test_deliverables.py`. Round 1's checker didn't open the project glossary. Round 2's read the three changed files only through the diff, which phase 4 also recorded as incomplete. Under your rule that minor notes get fixed, the test is deleted whichever you choose. What I recommend: a fresh builder deletes the test, then one full round whose checker reads every changed file whole. How do you want to go on?

**Options:** Fix, then a full round (Recommended) — A fresh builder deletes the test as the brief says. A fresh checker then reads the whole change at the fixed revision, each changed file whole, in parts. Then Codex's first review lap. Matches how phase 4 handled the same gap. | Take round 2 as complete — Round 2 counts as the full round. A fresh builder deletes the test, then a recheck reads only the note and the fix's diff. Faster, but no checker ever reads amc_check.py (1,529 lines) whole. | Stop — Save a handoff note, commit, release the run lock. /amc:pbbm picks it up from here later.

**Answer:** Fix, then a full round (Recommended)
