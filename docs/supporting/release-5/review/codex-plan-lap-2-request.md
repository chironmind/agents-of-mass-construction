---
type: supporting
summary: The request to Codex for its review lap 2 of the plan for release 5 by hand - read lap 1's four findings and the fix commit 9628328 only, judge whether each is resolved and whether the fixes broke anything; the same reply schema as lap 1. Written 2026-12-11 in step 1 of the plan. This file, whole, is the prompt as sent.
---

# Review request: Codex's plan lap 2

You are the independent reviewer of the fixes made to the plan for release 5 of AMC after
Codex's first review lap, in this repository, on the branch `main`. You did not write the
plan. This is a fresh session: you have not seen lap 1. You run read-only: write no file,
make no commit, push and fetch nothing, change nothing on GitHub or under `~/.codex`,
install no plugin, and launch no other agent or session.

The plan is three files in `docs/supporting/release-5/`: `plan.md`, `summary.md` and
`codex-session-1.md`. Lap 1 reviewed them as they stood in `01347d2` and returned "ready
with edits" with four MINOR findings. They were fixed in one commit, `9628328`, which also
added lap 1's record.

Your reply is committed to a public repository. Name no other project of this machine, no
home path, no user name and no email in it.

## What this lap reads, and only this

- Lap 1's findings and what was done with each:
  `docs/supporting/release-5/review/codex-plan-lap-1.md` → "The reply", "Triage" and "The
  history check".
- The fixes: `git show 9628328 -- docs/supporting/release-5/plan.md docs/supporting/release-5/summary.md`.
- Only what you need to check a fix: the lines a finding cites, and the files a fix's new
  text names (`tools/leak-check.sh`, `codex/scripts/amc_package_release.py`,
  `.codex/config.toml`, `codex/README.md`, `docs/supporting/release-3/codex-session-2.md`).

Do not review the rest of the plan afresh. A new problem counts only if a fix introduced it,
or a fix's own text makes it visible.

## Decided by the owner, not under review

`plan.md` → "Your decisions" and "The interview, word for word". The interview, the records
under `review/` and the "Progress" notes are records, kept word for word: text in them that
a fix replaced elsewhere is not a finding.

## Under review

These findings were open after lap 1; `resolved` uses their numbers:

1. MINOR · `docs/supporting/release-5/plan.md` · the history check missed a path whose blob
   is reused, and the leak-check script's line-break rule. Fixed in step 3's gate: the
   script itself runs in a scratch repository, by the commands in that bullet.
2. MINOR · `docs/supporting/release-5/plan.md` · the proposed guide text left the fetch's
   destination ref open. Fixed in step 7's proposed bullet for `AGENTS.md`.
3. MINOR · `docs/supporting/release-5/plan.md` · step 6 said nothing of the permissions its
   network commands and outside writes need. Fixed in step 6's closing paragraph.
4. MINOR · `docs/supporting/release-5/plan.md` · `git tag -v` named no tag. Fixed in step 4,
   command 5.

For each: RESOLVED or NOT RESOLVED, with one sentence of evidence citing file and line. An
incomplete fix is NOT RESOLVED.

For finding 1, judge the commands as written in step 3's gate: do they reach every path of
every commit in `origin/main..main` whatever blobs are shared, every new blob, the commit
messages and the identities; does running `tools/leak-check.sh` from the scratch repository
apply its ordinary patterns, its path rule and its line-break rule to them; and does a scan
that fails show as one? Your sandbox cannot write the scratch repository: read the commands
and the script, and run the read-only parts if you need them. Is dropping the lines that
start `Co-Authored-By: Claude ` from the messages sound?

Then report new problems the fixes introduced, at most 5: a contradiction between the three
files, a check that cannot pass, a fact in the new text that is untrue, a cross-reference
that no longer matches.

## How findings are classed

- **BLOCKING:** followed as written, the plan or the prompt would fail, break something that
  works, do something outward without the owner's word, or go against the guide or the
  owner's answers.
- **MINOR:** anything else that is wrong, untrue, unclear or missing.

Every finding is fixed, minor ones included, so report only what you have checked. Each
finding has its file (from the repo root), its line (null if none) and one concrete remedy
in `fix`. In `problem`, say what is wrong, what follows from it, and the evidence. Suggest no
speculative edge cases. No style or formatting findings.

## Reply

Verdict: "not ready" when a finding is NOT RESOLVED as blocking or there is a new BLOCKING
finding; "ready with edits" when a lap 1 finding is NOT RESOLVED or there are only MINOR
findings; "ready" when all four are RESOLVED and there is no new finding. The reply must
match the JSON schema you were given.
