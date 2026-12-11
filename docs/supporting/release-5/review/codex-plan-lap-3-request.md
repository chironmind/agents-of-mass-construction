---
type: supporting
summary: The request to Codex for its review lap 3 of the plan for release 5 by hand - read lap 2's two open findings and the fix commit 8291faf only, judge whether each is resolved and whether the fix broke anything; the same reply schema. Written 2026-12-11 in step 1 of the plan. This file, whole, is the prompt as sent.
---

# Review request: Codex's plan lap 3

You are the independent reviewer of the fix made to the plan for release 5 of AMC after
Codex's second review lap, in this repository, on the branch `main`. You did not write the
plan. This is a fresh session: you have not seen laps 1 and 2. You run read-only: write no
file, make no commit, push and fetch nothing, change nothing on GitHub or under `~/.codex`,
install no plugin, and launch no other agent or session.

The plan is `docs/supporting/release-5/plan.md`, with `summary.md` and `codex-session-1.md`
beside it. Lap 2 read lap 1's four findings and their fix commit and returned "ready with
edits": three resolved, one not, and one new MINOR finding. The two were fixed in one
commit, `8291faf`, which also added lap 2's record.

Your reply is committed to a public repository. Name no other project of this machine, no
home path, no user name and no email in it.

## What this lap reads, and only this

- Lap 2's reply and what was done with it:
  `docs/supporting/release-5/review/codex-plan-lap-2.md` → "The reply", "Triage" and "The
  history check".
- The fix: `git show 8291faf -- docs/supporting/release-5/plan.md docs/supporting/release-5/summary.md`.
- Only what you need to check the fix: `tools/leak-check.sh`, and the lines a finding cites.

Do not review the rest of the plan afresh. A new problem counts only if the fix introduced
it, or the fix's own text makes it visible.

## Decided by the owner, not under review

`plan.md` → "Your decisions" and "The interview, word for word". The interview, the records
under `review/` and the "Progress" notes are records, kept word for word.

## Under review

These findings were open after lap 2; `resolved` uses their numbers:

1. MINOR · `docs/supporting/release-5/plan.md` · step 3's gate, "the history check": a
   preparation command that failed did not stop the check before the scan (lap 1's finding
   1, not resolved in lap 2, and lap 2's own finding 1). Fixed in that bullet's commands.
2. MINOR · `docs/supporting/release-5/plan.md` · the same bullet put the count of 448
   commits at the end of step 1; it was the count at `01347d2`. Fixed in the bullet's first
   sentence.

For each: RESOLVED or NOT RESOLVED, with one sentence of evidence citing file and line. An
incomplete fix is NOT RESOLVED.

For finding 1, judge the commands as they now stand in the bullet. Does a failure of any
preparation command (a `git` command in a pipeline, in either loop, `mkdir`, the staging)
end the preparation with a status other than 0, whether or not the caller pipes the output,
and is the scan then skipped and "exit 2" printed? Do the commands still reach every path of
every commit in `origin/main..main`, every new blob, the messages and the identities, and
does the scan's own exit status still show? Your sandbox cannot write the scratch
repository: read the commands, and run read-only parts or small stand-ins if you need them.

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

Verdict: "not ready" when there is a BLOCKING finding; "ready with edits" when a finding is
NOT RESOLVED or there is a new MINOR finding; "ready" when both are RESOLVED and there is no
new finding. The reply must match the JSON schema you were given.
