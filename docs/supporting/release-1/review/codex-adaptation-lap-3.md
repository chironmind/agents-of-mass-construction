---
type: supporting
summary: Review lap 3 of Codex's release-1 adaptation (plan.md step 2, repeated), 2026-11-21, by a fresh read-only Claude reviewer on Opus 5.5. Ready - both findings of lap 2 RESOLVED, no BLOCKING finding, 1 new MINOR in the fix (the stage prompt no longer states the lock release for a saved stop). It is a known-issues line until fixed: asked, the owner chose that Codex changes that sentence before the release, checked with no new lap (codex-session-4.md). $1.98 at Opus list, measured.
---

# Review of Codex's adaptation, lap 3

- **Why:** step 2 of `docs/supporting/release-1/plan.md`, repeated on the commits of Codex's
  session 3 (`c27464b8`, `3e80c3e5`, handback `16ea6468`). The owner chose that Codex fixes
  lap 2's two findings before the release ("Codex fixes both (Recommended)").
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5`. Its instructions
  were `codex-adaptation-lap-3-request.md` beside this file.
- **Run:** 2026-11-21, about 7 minutes, 36 tool calls. It ran one test class and a probe
  under `~/Projects/amc-probes/release-1/adaptation-review-3/` (removed after) and wrote
  nothing in the repository.
- **Cost, measured from its transcript** (`agent-aff1d4608f34b22f4.jsonl`, 31 requests,
  summed per message id): $1.98 at list price. The estimate given before it ran was $3, in
  a range of $2 to $4.
  - re-reads: 2.61M tokens, $0.52
  - newly cached (5-minute): 128k tokens, $0.64
  - output: 41k tokens, $0.82

## The reply, as returned

```json
{"verdict": "ready", "resolved": [{"finding": 1, "status": "RESOLVED", "evidence": "codex/scripts/amc_run.py:294-298 now catches the Pending from adoption_check and turns it into policy_stop. Lines :876-891 remove amc-run.lock only after the server has exited, with a completed turn, no tracked or untracked workers and a paused outcome: a done or renew after a refusal still raises at :881-882 and keeps the lock. Those lines also keep uncommitted work and the pending retry question, and return 'paused'. The tests at codex/tests/test_review_readiness.py:284 and :321 would both fail at 7993152c: :284 (Stop, refused lock-release approval, draft kept for Resume) on the old refusal text and the clean-checkpoint error, and :321 ('yes' kept in unapplied_answers) on the escaping Pending. I ran ControllerAdoption (14 tests, OK) and a probe showing that amc_run.py loaded under a script module name, amc_run, amc_pbbm and amc_policy_adoption all use the single amc_questions.Pending class. I did not check the handback's 'Native checks'."}, {"finding": 2, "status": "RESOLVED", "evidence": "codex/scripts/amc_policy_adoption.py:76-78 now raises BRANCH_CHANGED (:21-22) when the branch changes while the policy question is open, after moving the answer into a new pending question's unapplied_answers. Lines :81-82 keep the unclear-answer message for an unmatched choice. codex/tests/test_review_readiness.py:128 switches branch and answers Adopt, then asserts that exact message, the kept answer and no policy record on either branch. It would fail at c27464b8, which raised 'Answer Adopt or Stop; your answer was kept and not applied' (read from the code, not run)."}], "findings": [{"severity": "MINOR", "file": "codex/scripts/amc_run.py", "line": 680, "problem": "Workflow: every stage end must finish its workers, commit its handoff and release amc-run.lock, including a saved stop (an owner's explicit stop, which the prompt says 'returns paused'). Controller.run still raises 'Stage did not save a clean checkpoint and release its run lock' when a stage ends without doing so (amc_run.py:884-885). Trigger: c27464b8 changed the stage prompt that every run gets, with or without a policy refusal. It narrowed 'Finish all workers, save a committed handoff, release the stage lock, and return only the required outcome JSON' to 'At normal stage completion, finish all workers, save a committed handoff and release the stage lock'. The controller's own instruction therefore no longer states this step for a saved stop. Impact: a stage model that does not count a saved stop as 'normal stage completion' can return paused with the lock held and work uncommitted. The run then ends 'AMC stopped', and the next run asks 'workers stopped; resume' and 'release verified stale lock'. Evidence: I only read this, in git show c27464b8 -- codex/scripts/amc_run.py; I did not run a live model turn. session.md 'Run lock' and 'Finishing a stage' still require the release. Severity MINOR: the change weakens the controller's own instruction, but the controller still detects an unclean end, and Resume recovers with the owner's confirmation without losing work.", "fix": "In Controller.prompt, replace 'At normal stage completion, finish all workers, save a committed handoff and release the stage lock.' with 'At every stage end except a false proceed from amc_check_review_policy, including a saved stop that returns paused, finish all workers, save a committed handoff and release the stage lock.'"}]}
```

## Triage (the orchestrator's, one pass)

**Lap 2's findings.** Both are RESOLVED, so the known-issues lines "Codex adaptation L2-1"
and "L2-2" are removed. The reviewer did not check the handback's "Native checks" (a
sandbox run and upstream Codex source), as the request allowed.

**The new finding.** MINOR, in `codex/`, which Claude does not edit (RULE-37).

| # | Finding | Disposition |
|---|---|---|
| 1 | `c27464b8` narrowed a sentence of the stage prompt to "At normal stage completion, finish all workers, save a committed handoff and release the stage lock", so the prompt no longer states those steps for a saved stop that returns paused | `docs/KNOWN-ISSUES.md`, "Codex adaptation L3-1". The reviewer's severity is kept. It was read, not run. Every stage gets this prompt, so it is not limited to the rare policy case; but the controller still detects an unclean end, `session.md` still requires the release, and the next run recovers with two questions. |

The remedy is one sentence, given word for word. The owner is asked whether Codex changes
it before the release. If so, it is checked against the reviewer's sentence and the suites,
with no further lap: `common/reference/readiness.md` lets a finding be fixed in place and
not re-reviewed.

## The owner's choice (2026-11-21)

Asked, with the finding set out in the chat first:

> Codex's two fixes were reviewed ready and both are resolved, but the review found 1 new
> minor issue in the fix: one sentence of Codex's stage prompt no longer says to release the
> run lock on a stop that returns paused (known-issues line L3-1). The reviewer gave the
> replacement sentence word for word. What should happen with it before the release?

The options:
- **Codex changes it, no new lap (Recommended):** "I write codex-session-4.md for you to
  start in Codex: that one sentence only. When it hands back, I check the change against the
  reviewer's wording and run the four suites, with no reviewer lap. About $1.50 of this
  session at list price. Step 3a waits until then."
- **Leave it on the list:** "It stays as the known-issues line 'Codex adaptation L3-1',
  already committed. No further Codex session before the release. Step 3a (Codex's review
  lap 4 of group 4) is next, at your word."
- **Codex changes it, with a lap 4:** "As the first option, but a fresh reviewer also
  reviews the change: about $2 for the reviewer plus about $2 of this session, at list
  price. A new lap can again find something new."

The answer: "Codex changes it, no new lap (Recommended)".

So the finding is handed to Codex in `docs/supporting/release-1/codex-session-4.md`, with
`Backlog: B4`. Its change is checked against the reviewer's sentence and the four suites,
and the line stays until then.

## The finding, fixed in place (2026-11-21)

Codex's session 4 changed the sentence in `f915dd04` and handed back in `c214a375`
(`docs/supporting/release-1/codex-handback-4.md`). Checked by the orchestrator, with no
review lap, as the owner chose:

- `git diff 5389aaaa..c214a375` holds one changed line outside the handback note:
  `codex/scripts/amc_run.py`:680, in `Controller.prompt`. The old sentence is replaced by the
  reviewer's sentence, word for word. "Return only the required outcome JSON." is kept. No
  test changed.
- Both commits are signed and carry `Backlog: B4`.
- The four suites pass at `c214a375`: common 150, Claude 104, Codex 297 and `tools` 31.
- `check` is clean, `commits B4` finds every touched section declared, and `drift` since
  `5389aaaa` shows no change for B3, B4 or B6.

So the known-issues line "Codex adaptation L3-1" is removed. Coverage: not re-reviewed, fixed
in place. Of this review's eleven findings over three laps, all are fixed. One line stays,
"Codex adaptation L1-5": the difference between the editions after an interrupted Stop is
kept, which the Codex host file now states.

## Checks at this step

- **Suites** at `16ea6468`, with `TMPDIR` under `~/Projects/amc-probes/release-1/`: common
  150, Claude 104, Codex 297 and `tools` 31, all OK. After this step's edits, which change
  no script, the common, Claude and `tools` suites passed again.
- **Signatures:** Codex's three commits are signed and carry `Backlog: B4`. The range
  touches only `codex/` and Codex's handback note.
- **`commits B3`, `commits B4`:** B4 gains `amc_questions.py` → (module) and `Pending`, and
  `amc_run.py` → `Pending`. Every touched section is declared.
- **`overlaps`:** unchanged for `codex/`.
- **`drift`, since `7993152c`:** B3, B4 and B6, no change.
- **`check`:** 57 entries, 0 errors.
