---
type: supporting
summary: The request for review lap 2 of Codex's release-1 adaptation (plan.md step 2, repeated) - Codex's fixes for the eight MINOR findings of lap 1, in 045c8dd8, 10389ce5 and 228bcf49, reviewed by a fresh, independent, read-only Claude reviewer on Opus 5.5. What to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-21.
---

# Review request: Codex's adaptation, lap 2

You are the independent reviewer (RULE-3, RULE-12, RULE-25) of fixes Codex made to the
Codex edition of AMC, in this repository (`~/Projects/amc`, branch
`codex/deliverable-plan`). Codex wrote them. You are the other vendor's reviewer and wrote
none of it. This is a follow-up lap: lap 1 found 8 MINOR findings, and at the owner's word
("Let's ask codex to fix the minor issues this time") Codex fixed them.

**You run read-only.**
- Write no file in this repository, make no commit, and change no Git state.
- Launch no other agent or session.
- A probe or a single test class may run, with `TMPDIR` and every file it writes under
  `~/Projects/amc-probes/release-1/adaptation-review-2/`. Never use `/tmp`.
- Read `codex/` with the Read tool, `grep` or `cat`. A `sed -n` naming `codex/` is refused
  by this repository's settings.

## The change

`git diff f0b2f313..b541acd3`: 7 files under `codex/` and 2 handback notes, about 32 KB.

| Commit | Findings it says it fixes |
|---|---|
| `045c8dd8` (B3) | 3, 4, 6, 7: review dispatch, the plugin input, saved sessions, admission diagnostics |
| `10389ce5` (B4) | 1, 2, 5: policy answers, the branch check, recovery of a Stop |
| `228bcf49` | 8: one line in `codex-handback-1.md` |
| `b541acd3` | The handback note, `docs/supporting/release-1/codex-handback-2.md` |

## Read

- Lap 1's findings: `docs/supporting/release-1/review/codex-adaptation-lap-1.md` → "The
  reply, as returned". One JSON object; its `findings` are numbered 1 to 8 in order, each
  with its `problem` and `fix`.
- What Codex was asked: `docs/supporting/release-1/codex-session-2.md`, including its three
  notes. Finding 4 was to take the first remedy (the test and the corrected text, the
  `claude-plugin:` input kept). Finding 5's remedy was the sentence in the host file.
- What Codex says it did: `docs/supporting/release-1/codex-handback-2.md`.
- The diff, by commit and by file (`git show <commit> -- <file>`), and the code around it.
- The shared behaviour, where a fix depends on it: `review_admission` and `cmd_review` in
  `common/scripts/amc_check.py`; "Adoption check", "The loop" and "Asking the user" in
  `common/reference/session.md`. `common/` and `claude/` are not under review.

## Already checked by the orchestrator

Do not repeat these.
- The four suites pass at `b541acd3`: common 150, Claude 104, Codex 295, `tools` 31.
- `python3 tools/backlog.py check`: 57 entries, 0 errors.
- The four commits are signed and carry their `Backlog:` lines.
- The range touches only `codex/` and Codex's two handback notes.

## Judge

1. **Each of the 8 findings.** RESOLVED or NOT RESOLVED, with evidence. A finding is
   resolved when the defect its `problem` states is gone, and the test its `fix` asks for
   exists and would fail without the fix. Read each new test: does it exercise the path, or
   does a mock make it pass whatever the code does?
2. **What the fixes changed beyond the findings.** Two of them change how the controller
   runs:
   - Finding 1: a policy answer that is neither Adopt nor Stop is now kept
     (`retry_policy_answer` and `ask` in `codex/scripts/amc_policy_adoption.py`). Can a kept
     answer be applied later as an Adopt or a Stop it never was? Can it block the question
     from being asked again?
   - Finding 2: the controller now checks adoption itself before it serves a stage question
     or approval on a changed branch (`Controller.stage_policy`, `Controller._request` and
     `Controller.__init__` in `codex/scripts/amc_run.py`; `RequestRefused` and
     `AppServer.pump` in `codex/scripts/amc_rpc.py`). Can it refuse a request on a branch
     that is adopted? Can it leave a stage or its lock stuck after a refusal? Does any
     request kind still get through unchecked? Does it change a run that never switches
     branch?
3. **Regressions.** Does anything that worked at `f0b2f313` no longer work?
4. **The texts.** Do the changed passages of `codex/reference/host-codex.md` ("Review
   readiness", "Review lap", "Cross-host review history") say what the code now does?
5. **The handback.** Is anything it states untrue? It names one difference from
   `session.md`: after Keep commits an interrupted Stop record, Codex ends the run and the
   next command asks again. That difference is known and recorded, and is not a finding.

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as planned
or the next authorized step from proceeding, violates an essential release constraint, or is
an unintended regression of previously working required behaviour. Other defects and
defensive improvements are MINOR. A defensive safeguard against credible serious harm can
still block.

The next authorized steps are Codex's four review laps of the shared changes (step 3) and
then the release (steps 4 and 5).

Report new findings only: at most 6, most important first, each with its file, its line
(null if none) and one concrete remedy in `fix`. In `problem`, state the workflow or
requirement, the trigger, the impact, the evidence and the reason for the severity. Say
whether you ran it or read it. A finding in `codex/` is fixed by Codex, from your words
handed over as written, so make `fix` complete on its own. Do not report a further
improvement to something that is resolved. Label anything you could not check.

## Reply

`resolved` holds eight entries, one per lap-1 finding, in order: `finding` (1 to 8),
`status` and one sentence of `evidence` citing file and line. Verdict: "ready", "ready with
edits" or "not ready". Use "ready" when no blocking edit is required, even with MINOR
findings or a finding NOT RESOLVED.

Your final message is the reply: one JSON object matching
`common/schemas/review.schema.json`, and nothing else.

## How it is run (for the Claude session that runs it)

One fresh Opus 5.5 subagent, with this file as its instructions. Its reply and metadata are
recorded beside this file as `codex-adaptation-lap-2.md`, with its cost measured from its
transcript. The probe folder is removed after.
