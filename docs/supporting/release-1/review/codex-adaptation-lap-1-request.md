---
type: supporting
summary: The request for review lap 1 of Codex's release-1 adaptation (plan.md step 2) - the Codex edition adapted to groups 4 and 5 (B3, B4) in d8541ee4, 4435cb29 and 459498e2, reviewed by a fresh, independent, read-only Claude reviewer on Opus 5.5. What to read, what to judge against the handover notes, how findings are classed and the shape of the reply. Written 2026-11-21.
---

# Review request: Codex's adaptation, lap 1

You are the independent reviewer (RULE-3, RULE-12, RULE-25) of a change Codex made to the
Codex edition of AMC, in this repository (`~/Projects/amc`, branch
`codex/deliverable-plan`). Codex wrote it. You are the other vendor's reviewer and wrote
none of it. It is step 2 of `docs/supporting/release-1/plan.md`.

**You run read-only.**
- Write no file in this repository, make no commit, and change no Git state.
- Launch no other agent or session.
- A probe or a single test class may run, with `TMPDIR` and every file it writes under
  `~/Projects/amc-probes/release-1/adaptation-review/`. Never use `/tmp`.
- Read `codex/` with the Read tool, `grep` or `cat`. A `sed -n` naming `codex/` is refused
  by this repository's settings.

## The change

`git diff ccffab4b..d96ee850`: 16 files under `codex/` and 3 under `docs/supporting/`,
about 114 KB. Read it by commit and by file (`git show <commit> -- <file>`), not whole.

| Commit | What it says it does |
|---|---|
| `d8541ee4` (B3) | Uses the shared committed-lap admission, retires split reviews and the foreign transport marker, allows two Git reads under archive exclusion, adapts the review fixtures and the continuity probe. |
| `4435cb29` (B4) | Recovers or obtains the policy adoption before acting on a stage answer, checks again after a branch switch, and updates the checker, the host procedure and the controller tests. |
| `459498e2` (B4) | Records the owner's RC3 deferral (B37) and corrects the 2026-11-12 plan's state. |
| `d96ee850` | The handback note, `docs/supporting/release-1/codex-handback-1.md`. |

## What it had to do

The session's prompt is `docs/supporting/release-1/codex-session-1.md`. It names these
notes, which are the requirements:

1. `docs/supporting/readiness-records/codex-handover.md`, all of it: "What it takes in your
   edition", "Saved records stay readable", "Asked of you" and "Added 2026-11-20". It
   carries two earlier notes:
   - `docs/supporting/lap-past-limit/codex-handover.md`: the extra-lap receipt goes, and
     saved laps stay readable
   - `docs/supporting/reviewer-route-removal/codex-handover.md`: "Three tests for a marker
     no lap carries"
2. `docs/supporting/one-policy/codex-handover.md`: "What your edition has to adapt", points
   1 to 8.
3. `docs/supporting/backlog/codex-handover.md`, "Asked of you", points 2 and 3 only. Point 1
   (the package) and points 4 and 5 are later steps and not under review.

The shared behaviour the edition adapts to is in `common/`: `review_admission`, `cmd_review`
and `validate_review_scope` in `common/scripts/amc_check.py`; `policy`, `effective` and
`_answered` in `common/scripts/amc_readiness.py`; "Adoption check" and "The loop" in
`common/reference/session.md`; "The project's policy" in `common/reference/readiness.md`;
"Review lap" in `common/reference/stage-common.md`. `common/` and `claude/` are not under
review: they are as Codex's later laps will review them.

## Already checked by the orchestrator

Do not repeat these.
- The four suites pass at `d96ee850`: common 150, Claude 104, Codex 287, `tools` 31.
- `python3 tools/backlog.py check`: 57 entries, 0 errors.
- The four commits are signed and carry their `Backlog:` lines.
- The range touches only `codex/`, `docs/supporting/codex-usage-feedback/` and the handback
  note. Nothing under `common/` or `claude/` changed.

## Read

- The handback note first. Its "Reviewer reading" names the functions to follow.
- The notes above, then the diff.
- For B3: `subject_scope`, `prior_lap`, `_review_selected` and `_record_lap` in
  `codex/scripts/amc_review.py`; `Session.packet` and `_qualify` in
  `codex/scripts/amc_review_session.py`; the pending-scope comparison in
  `codex/scripts/amc_preflight.py`; the `git` hook in `codex/scripts/amc_host.py`.
- For B4: `codex/scripts/amc_policy_adoption.py` (new), and `Controller.recover`,
  `Controller.question`, `Controller.run` and the branch-switch tool in
  `codex/scripts/amc_run.py`.
- The texts: `codex/reference/host-codex.md` ("Review lap", "Review readiness" and the
  passages the notes name) and `codex/agents/amc-checker.md`.
- The tests the range changed, under `codex/tests/`.
- The two records: `docs/supporting/codex-usage-feedback/plan.md` → "Review and approval
  state", and `resumption-2026-11-16/delivery-closeout.md` → "RC3 release decision on
  2026-11-20".

## Judge

1. **Each request of the notes.** Go through them one by one: met, not met, or met in a way
   that differs from the note. The handback says "The handovers' step-1 requests are
   covered" and "No common change is requested". Are both true?
2. **Admission (B3).**
   - Does every path that admits or records a lap go through the shared `review_admission`,
     with the limit taken from its result?
   - Are the split behaviour, the `extra-lap-N.json` receipt and `authorizations` gone from
     what new laps do and write?
   - `cmd_review` refuses an `--out` that is not `lap-<--lap>.md`. Does `_record_lap` always
     pass matching names?
3. **Saved records stay readable.**
   - Do `prior_lap` and `verify_lap` still read a saved lap whose scope carries
     `authorizations`, `split` or `source_revision`, and does a Codex test cover it?
   - Does a session key computed for a saved session still match, with the null slot kept?
4. **The marker.** Is the `claude-app-server-v1` side gone from the three places, and is a
   plain Claude lap (no sidecar, no `transport`) still read with its carried findings?
5. **The tests.** The handback counts 14 old test ids removed or replaced and 11 added.
   - Did every removed test cover only retired behaviour: split reviews, the receipt, the
     transport sidecar?
   - Is any behaviour that is still required left with no test?
   - Was any kept test weakened to pass: an assertion dropped, a mock widened, a fixture
     that now skips the path it was written for?
6. **The `git` hook.** Are `for-each-ref --contains` and `merge-base --is-ancestor`
   classified as reads under archive exclusion, and is nothing else let through that was
   refused before?
7. **Policy adoption (B4)**, against `session.md` → "Adoption check" and the one-policy
   note's point 2.
   - Recover: is a policy record or decision record left uncommitted by an interrupted run
     committed alone and unchanged, before status is recomputed?
   - Is a saved Adopt answer completed word for word, without asking again?
   - Adopt: is a record committed on another branch of the deliverable copied unchanged
     before the owner is asked?
   - Stop: does it end the run, with its record, and is it never reused as an adoption?
   - Does all of this happen before a saved answer or the stage routing is acted on, and
     again after a stage's branch step changes the branch?
   - Can the question be asked with no deliverable binding?
8. **The continuity probe.** Does `_qualify`'s synthetic fixture commit a
   `docs/supporting/review-policy.md` whose question and answer say it is synthetic, so that
   no native request is spent on a lap that is then refused?
9. **The texts.** Do `codex/reference/host-codex.md` and `codex/agents/amc-checker.md` now
   agree with the shared texts: no `legacy` tag rule, no partition process, no receipt
   paragraph, one pointer to "Review lap" step 6?
10. **The two records.** Are the corrected plan state and the RC3 deferral true to
    `docs/BACKLOG.md` B37 and `docs/KNOWN-ISSUES.md`, and do they claim nothing that is not
    built?
11. **The handback.** Is anything it states untrue? Its "Scope and step-2 bookkeeping" lists
    sections for the orchestrator to declare in the backlog: do they match what the commits
    touched?

Two explicit questions:
- After this change, can the Codex edition admit or record a lap by any path without the
  committed adoption record, or past the limit without the recorded answer in the committed
  previous lap?
- Can a Stop answer, or a run interrupted at any point of the adoption check, leave a state
  that a later run treats as adopted?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as planned
or the next authorized step from proceeding, violates an essential release constraint, or is
an unintended regression of previously working required behaviour. Other defects and
defensive improvements are MINOR. A defensive safeguard against credible serious harm can
still block.

The next authorized steps are Codex's four review laps of the shared changes (step 3) and
then the release (steps 4 and 5).

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement, the
trigger, the impact, the evidence and the reason for the severity. Say whether you ran it or
read it. A finding in `codex/` is fixed by Codex, from your words handed over as written, so
make `fix` complete on its own. A change you find `common/` needs is a finding too, with
`common/` as its file. Label anything you could not check.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings.

Your final message is the reply: one JSON object matching
`common/schemas/review.schema.json`, and nothing else.

## How it is run (for the Claude session that runs it)

One fresh Opus 5.5 subagent, with this file as its instructions. Its reply and metadata are
recorded beside this file as `codex-adaptation-lap-1.md`, with its cost measured from its
transcript. The probe folder is removed after.
