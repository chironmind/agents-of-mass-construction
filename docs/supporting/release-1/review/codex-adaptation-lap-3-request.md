---
type: supporting
summary: The request for review lap 3 of Codex's release-1 adaptation (plan.md step 2, repeated) - Codex's fixes for the two MINOR findings of lap 2, in c27464b8 and 3e80c3e5, reviewed by a fresh, independent, read-only Claude reviewer on Opus 5.5. A narrow lap on those two fixes only. Written 2026-11-21.
---

# Review request: Codex's adaptation, lap 3

You are the independent reviewer (RULE-3, RULE-12, RULE-25) of two fixes Codex made to the
Codex edition of AMC, in this repository (`~/Projects/amc`, branch
`codex/deliverable-plan`). Codex wrote them. You are the other vendor's reviewer and wrote
none of it. This is a narrow follow-up lap: lap 2 found 2 MINOR findings in Codex's earlier
fixes, and the owner chose that Codex fixes both before the release.

**You run read-only.**
- Write no file in this repository, make no commit, and change no Git state.
- Launch no other agent or session.
- A probe or a single test class may run, with `TMPDIR` and every file it writes under
  `~/Projects/amc-probes/release-1/adaptation-review-3/`. Never use `/tmp`.
- Read `codex/` with the Read tool, `grep` or `cat`. A `sed -n` naming `codex/` is refused
  by this repository's settings.

## The change

`git diff 7993152c..16ea6468`: 5 files under `codex/` and one handback note, about 23 KB.

| Commit | Finding it says it fixes |
|---|---|
| `c27464b8` (B4) | 1: after a refused policy check inside a stage, the stage returns paused and the controller releases the run lock |
| `3e80c3e5` (B4) | 2: a branch change during the policy question gets its own message |
| `16ea6468` | The handback note, `docs/supporting/release-1/codex-handback-3.md` |

## Read

- Lap 2's findings: `docs/supporting/release-1/review/codex-adaptation-lap-2.md` → "The
  reply, as returned". One JSON object on one long line; its `findings` are numbered 1 and
  2, each with its `problem` and `fix`. Print them with a short `python3 -c` rather than
  reading the file whole.
- What Codex was asked: `docs/supporting/release-1/codex-session-3.md`. For finding 1 it
  states the required outcome: after a Stop, or an answer that is kept and not applied, to a
  policy question asked inside a stage, the run ends paused with no run lock held, nothing
  is adopted, and the kept answer is still in the pending question. Codex could take the
  reviewer's remedy or reach that outcome its own way, without a larger redesign.
- What Codex says it did: `docs/supporting/release-1/codex-handback-3.md`.
- The diff, by commit and by file (`git show <commit> -- <file>`), and the code around it:
  `Controller.stage_policy`, `Controller._request` and `Controller.run` in
  `codex/scripts/amc_run.py`; `ask` and `retry_policy_answer` in
  `codex/scripts/amc_policy_adoption.py`; `Pending`, now in `codex/scripts/amc_questions.py`.
- The shared procedure, where a fix depends on it: "Run lock" and "Adoption check" in
  `common/reference/session.md`. `common/` and `claude/` are not under review.

## Already checked by the orchestrator

Do not repeat these.
- The four suites pass at `16ea6468`: common 150, Claude 104, Codex 297, `tools` 31.
- `python3 tools/backlog.py check`: 57 entries, 0 errors.
- The three commits are signed and carry `Backlog: B4`.
- The range touches only `codex/` and Codex's handback note.

## Judge

1. **The two findings.** RESOLVED or NOT RESOLVED, with evidence. Read each new or changed
   test: does it exercise the path, and would it fail without the fix?
2. **The lock release.** The controller now removes the run lock itself.
   - Does it remove the lock only in the case the finding names: a refused policy check, the
     stage returned paused, and every worker finished?
   - Can it remove a lock that another run holds, or one whose stage still has a worker
     running, or one whose stage claims `done`?
   - Is uncommitted stage work left for the next run's Resume, and is the pending policy
     question still there?
   - Does it change a run in which no policy check is refused?
3. **`Pending` moved.** It is now defined in `amc_questions.py` and imported. Is every
   `except Pending` and `raise Pending` still the same class, whether the controller is run
   as a script or imported as a module?
4. **Regressions.** Does anything that worked at `7993152c` no longer work?
5. **The text.** Does the changed passage of `codex/reference/host-codex.md` → "Review
   readiness" say what the code now does?
6. **The handback.** Is anything it states about the code or the tests untrue? Its "Native
   checks" cite a sandbox run and upstream Codex source. You are not asked to verify those;
   label them as not checked.

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as planned
or the next authorized step from proceeding, violates an essential release constraint, or is
an unintended regression of previously working required behaviour. Other defects and
defensive improvements are MINOR. A defensive safeguard against credible serious harm can
still block.

The next authorized steps are Codex's four review laps of the shared changes (step 3) and
then the release (steps 4 and 5).

Report new findings only: at most 4, most important first, each with its file, its line
(null if none) and one concrete remedy in `fix`. In `problem`, state the workflow or
requirement, the trigger, the impact, the evidence and the reason for the severity. Say
whether you ran it or read it. A finding in `codex/` is fixed by Codex, from your words
handed over as written, so make `fix` complete on its own. Do not report a further
improvement to something that is resolved, or a defect that was already there at
`f0b2f313` and that these two fixes did not touch.

## Reply

`resolved` holds two entries, one per lap-2 finding, in order: `finding` (1 or 2), `status`
and one sentence of `evidence` citing file and line. Verdict: "ready", "ready with edits" or
"not ready". Use "ready" when no blocking edit is required, even with MINOR findings.

Your final message is the reply: one JSON object matching
`common/schemas/review.schema.json`, and nothing else.

## How it is run (for the Claude session that runs it)

One fresh Opus 5.5 subagent, with this file as its instructions. Its reply and metadata are
recorded beside this file as `codex-adaptation-lap-3.md`, with its cost measured from its
transcript. The probe folder is removed after.
