---
type: supporting
summary: The request to Codex for its review lap 4 of the plan for release 5 by hand - read lap 3's one open finding and the fix commit 48caefc only, judge whether it is resolved and whether the fix broke anything; the same reply schema. Written 2026-12-11 in step 1 of the plan. This file, whole, is the prompt as sent.
---

# Review request: Codex's plan lap 4

You are the independent reviewer of the fix made to the plan for release 5 of AMC after
Codex's third review lap, in this repository, on the branch `main`. You did not write the
plan. This is a fresh session: you have not seen laps 1 to 3. The limit is five laps. You
run read-only: write no file, make no commit, push and fetch nothing, change nothing on
GitHub or under `~/.codex`, install no plugin, and launch no other agent or session.

The plan is `docs/supporting/release-5/plan.md`. Lap 3 read lap 2's two open findings and
their fix commit and returned "ready with edits": one resolved, one not. It was fixed in one
commit, `48caefc`, which also added lap 3's record.

Your reply is committed to a public repository. Name no other project of this machine, no
home path, no user name and no email in it.

## What this lap reads, and only this

- Lap 3's reply and what was done with it:
  `docs/supporting/release-5/review/codex-plan-lap-3.md` → "The reply", "Triage" and "The
  history check".
- The fix: `git show 48caefc -- docs/supporting/release-5/plan.md`.
- Only what you need to check the fix: the bullet "the history check" in `plan.md` → step
  3, as it now stands, and `tools/leak-check.sh`.

Do not review the rest of the plan afresh. A new problem counts only if the fix introduced
it, or the fix's own text makes it visible.

## Decided by the owner, not under review

`plan.md` → "Your decisions" and "The interview, word for word". The interview, the records
under `review/` and the "Progress" notes are records, kept word for word.

## Under review

This finding was open after lap 3; `resolved` uses its number:

1. MINOR · `docs/supporting/release-5/plan.md` · step 3's gate, "the history check": the
   last count comparison read a command substitution's output and dropped its status, so a
   counting command that failed did not stop the preparation. Fixed in the bullet's
   commands: the two counts are assignments chained with `&&`.

RESOLVED or NOT RESOLVED, with one sentence of evidence citing file and line. An incomplete
fix is NOT RESOLVED.

Judge the commands as they now stand in the bullet. Does a failure of any preparation
command end the preparation with a status other than 0, whether or not the caller pipes the
output, with the scan then skipped and "exit 2" printed? Does the scan's own exit status
still show? Your sandbox cannot write the scratch repository: read the commands, and run
read-only parts or small stand-ins if you need them. A finding needs a failure a real run of
these commands on this machine could meet; say which.

Then report new problems the fix introduced, at most 5.

## How findings are classed

- **BLOCKING:** followed as written, the plan would fail, break something that works, do
  something outward without the owner's word, or go against the guide or the owner's answers.
- **MINOR:** anything else that is wrong, untrue, unclear or missing.

Every finding is fixed, minor ones included, so report only what you have checked. Each
finding has its file (from the repo root), its line (null if none) and one concrete remedy
in `fix`. In `problem`, say what is wrong, what follows from it, and the evidence. Suggest no
speculative edge cases. No style or formatting findings.

## Reply

Verdict: "not ready" when there is a BLOCKING finding; "ready with edits" when the finding
is NOT RESOLVED or there is a new MINOR finding; "ready" when it is RESOLVED and there is no
new finding. The reply must match the JSON schema you were given.
