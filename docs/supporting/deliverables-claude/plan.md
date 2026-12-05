---
type: plan
summary: The Claude edition's adapter for repeated deliverables (step P5 of the usage-feedback plan) - the two boundary hooks, deliverable-scoped paths, reviewer route, usage attribution, progress page, demo tools and the approved addendum wording; revised after Codex's review lap 1 and approved by the maintainer for implementation on 2026-11-15.
status: approved
---

# Claude adapter for repeated deliverables (step P5)

Revised on 2026-11-15 after Codex's review lap 1: findings P1-1 and P1-2 are fixed here,
and its answers Q1 to Q4 are adopted (`review/plan-lap-1.md`,
`review/plan-lap-1-triage.md`). The version the maintainer saw in plan mode is at commit
`c1b74836`. "You" is the maintainer. See "Review and approval state" at the end.

## Context

Codex finished the shared and Codex-edition work for repeated deliverables at `ea4325b6`
and left the Claude edition's share in
`docs/supporting/codex-usage-feedback/resumption-2026-11-15/claude-handover.md`.
A "deliverable" is one intake-to-merge cycle; a project can now run several in a row
(`d0001`, `d0002`, ...), each with its own spec, phases, reviews and decisions.

Today the Claude edition cannot do that, and it blocks host takeover: four real takeover
tests in the Codex suite fail because the Claude host lacks the two boundary hooks.

Authority: the approved parent plan `docs/supporting/codex-usage-feedback/plan.md` (step
P5), its contract `contracts.md` C1, and your approval of the charter wording
(`protected-wording-decision.md`, patch SHA256 `dd4b209f...`).

**What approval covers.** Step 0 was approved in plan mode on 2026-11-15: saving this
plan, committing that record (no push) and getting Codex's review. That is done. The
approval to implement steps 1 to 10 as revised was given in the chat the same day (see
"Review and approval state").

## Decisions (yours; the recommended defaults stood with step 0's approval)

1. **Who runs Codex's review.** Your open Codex session, from a request you paste.
   Nothing is launched from here. Done this way for the plan lap. The alternative, this
   edition's own `codex-review` route, needs a 7-session self-test in this repo first.
2. **How many laps.** My recommendation, not a rule of yours: one lap for the plan and
   one for the implementation, a further lap only if you ask for it, and findings triaged
   under the readiness policy you adopted (blockers and regressions fixed, everything
   else to `docs/KNOWN-ISSUES.md`). After lap 1 came back not ready you asked for a second
   plan lap, which is requested in `review/plan-lap-2-request.md`.
3. **Reviewer self-test after the change.** This plan must change the reviewer script
   (finding 1 below), which invalidates its development self-test (12 Codex threads last
   time). Recommended: rerun it once, after the implementation review, not before.
4. **Not part of this plan:** the reviews of Codex's own changes that the approved
   schedule put before P5 (R3, R4, R6) and were deferred, RC3, and the final integration
   review. I will bring those to you separately, with their cost, after P5.

## Corrections to P5's file list

P5 says my approved plan may correct its inventory. Three corrections:

1. **Add `claude/scripts/amc_codex_review.py` and `claude/tests/test_codex_review.py`.**
   The reviewer script (new in RC2) accepts laps only under `docs/supporting/reviews/` and
   keeps all attempts in one folder. A second deliverable records its laps under its own
   folder, so every lap would be refused; and because attempts are matched by subject and
   lap, `d0001`'s recorded `spec` lap 1 would block `d0002`'s.
2. **Add `claude/tests/test_takeover.py` (new)** for the cross-host cases below.
3. **No change to `claude/scripts/amc_statusline.py`** or its test: it only writes the
   usage-window snapshot and has no path or stage logic. Confirmed again at step 3.

Two shared changes are needed but `common/` is Codex's in this work (decision D7), so
they go back to Codex as a note rather than being edited here:

- **H1.** `status` has no source revision; the approved addendum wording asks the page to
  show one. Request: add `revision` (HEAD) to `project_status`. Until then the page shows
  the update time only.
- **H2.** `stage-common.md` still writes a plan's spec-change proposal to
  `docs/supporting/phase-<N>-spec-change.md`, which is not scoped to a deliverable.

Codex confirmed both and keeps them (lap 1, Q2). H1 lands before step 5 is called
complete; H2 lands before the nested spec-change route is exercised; both land before the
combined integration checks.

## Design

### 1. Boundary hooks (`claude/scripts/amc_host.py`)

`deliverable_boundary(root, context)` is read-only and returns
`{"host": "claude", "pending": [...]}`, each item `{id, kind, record, resume}`.

What this edition saves outside committed stage records, and so reports:

| Saved state | Kind | Settled by |
|---|---|---|
| A brief's run marker under `<git common>/amc-runs/**` whose state is not `merged`, or a Git worktree on a brief branch (lap 1, Q1) | `brief-recovery` | `/amc:pbbm` (not withdrawable, as in Codex's hook) |
| A reviewer attempt with an unfinished `recording.json` | `review-recording` | rerunning the record command it holds (not withdrawable) |
| A reviewer attempt whose processes are alive | `review-running` | waiting for it to stop (not withdrawable) |
| A reviewer attempt that holds a result not yet recorded: state `validated`, a dead attempt with a persisted final completion, or `recovery-needed` | `review-result` | importing and recording it (dispatching that lap again prints `import`, with no model call); for `recovery-needed`, the owner's decision the host file already requires (not withdrawable) |
| Any other unfinished attempt, shown dead and without a result | `review-attempt` | withdrawal, or dispatching that lap again |

The last two rows are told apart by the evidence `inspect` already uses (live processes,
a persisted final completion, a final reply in Codex's rollout), read without saving
anything, never by the last manifest state alone. If that evidence cannot be read, the
attempt is a `review-result` (lap 1, P1-2). A brief that is approved but not started has
no marker and no worktree, and is not reported.

A malformed marker or manifest raises, so unknown state refuses. The hook does not look
at the run lock: `deliverable-start` and `transition` hold it themselves while they call
the hook, and a lock held by another run already refuses both.

What this edition does not save, stated in the host file so nobody infers it: an approval
asked in plan mode's dialog (the document stays `draft` and is asked again), the progress
page's pending question, and the stop handoff (a committed record both hosts read).

`resolve_deliverable_boundary(root, context, decision)` mirrors Codex's checks: exact
keys, `host == "claude"`, the context pin, `action == "withdraw"`, unique IDs that are all
currently pending and withdrawable. Only `review-attempt` items are withdrawable. It
writes `withdrawn.json` beside the attempt's manifest (decision record, pin, time); the
manifest is left byte-for-byte. A withdrawn attempt is then final, as `replaceable` is,
for the hook and for every reviewer entry point that could import, record or recover it
(lap 1, Q3). Withdrawal never makes a lap that has a completed result dispatchable again.
It grants nothing and activates nothing.

Limitation, listed in `docs/KNOWN-ISSUES.md` with step 1: RC2 gives `recovery-needed` no
command that settles it; the owner decides. Such an attempt therefore blocks the next
deliverable and a takeover until then. This plan adds no way to discard a result, because
that would change RC2's guarantee and needs your decision.

### 2. Reviewer route (`amc_codex_review.py`, `amc_host.py`)

- The reviews folder comes from the shared resolver (`core.deliverable_context` /
  `core.require_current_context`), replacing the fixed `REVIEWS` path and the literal
  `/docs/supporting/reviews/` check on `--out`.
- The ordinary review scope that `admit` builds carries the deliverable's ID for a nested
  deliverable, taken from the resolved current context before the dispatch is sealed, so
  the shared `validate_review_scope` accepts the recording. The split admission's own
  binding is kept and the scope of a project without an index is unchanged. Admission,
  recovery and recording all compare that binding, not only the folder (lap 1, P1-1).
- Attempts live in `docs/supporting/temp/amc-claude/` for the legacy layout (unchanged)
  and `docs/supporting/temp/amc-claude/<id>/` for a nested one, the same pattern as
  `amc-runs/<id>`.
- Session IDs that must never be reused (`forbidden_ids`) and the usage reader's
  `isolated_attempts` scan every deliverable's reviews and attempts, not only the active one.
- The qualification receipt stays project-wide. The script's bytes change, so each
  project reruns `codex-qualify` once, which is what the route already requires.

### 3. Host file, entry points, roles, templates

- `claude/reference/host-claude.md`: design saved to `<deliverable-root>/design/`; the
  clear and approve forms gain a `Deliverable: <id> <index hash>` line that the fresh
  context checks against the resolved context before acting (mismatch: stop, change
  nothing); a new "Deliverable boundary" section; `done` names
  `/amc:intake <idea>` as the way to start the next deliverable.
- `claude/skills/spec/SKILL.md`, `pbbm/SKILL.md`, `intake/SKILL.md`: C1's routing table.
  A revision request against a completed deliverable is refused, kept as an
  unapplied-input record, and pointed at intake.
- `claude/agents/*.md`, `templates/project-agents.md`, `templates/project-claude.md`,
  `claude/GLOSSARY.md`, `claude/AGENTS.md`: fixed `docs/...` paths become resolved ones,
  with `context`/`status` named as the way to find them.

### 4. Usage attribution (`amc_host.py`, `claude/demo/audit.py`)

- The reader takes a session's deliverable from the marker the `stage` command prints
  (`stage <stage> deliverable <id> [phase <N>]`), not from the command text. A subagent
  takes the deliverable its session was in when it started.
- Both marker formats are read. The marker carries an ID whenever the project has an
  index, a registered legacy `d0001` included (lap 1, Q4). A session with no recorded
  identity stays unattributed; nothing is inferred from a phase number.
- Reports and the usage log gain a `deliverable` field. Output for a project without an
  index is byte-identical to today.
- `audit.py`'s path categories accept the nested layout.

### 5. Progress page (`claude/templates/progress.html`)

Shows the active deliverable (ID and title), the completed ones, an open start journal
with its recovery command, and the update time (plus the revision once H1 lands). The
Artifact, the `state/current` document and the approval behaviour are unchanged.

### 6. Demo restart (`claude/demo/restart.py`)

Archives `amc-deliverable-starts/` with the other Git-side state and refuses while a
start journal is open.

### 7. Charter addendum (`claude/CHARTER.md`)

Apply exactly the Claude part of the approved patch
(`git apply --include=claude/CHARTER.md`), then confirm the whole patch reverse-applies
cleanly. RC2's reviewer bullet is untouched.

## Steps and their checks

| Step | Work | Check |
|---|---|---|
| 0 | Save and commit this plan; Codex reviews it; triage; your approval recorded | Reviewed plan approved |
| 1 | Hooks (design 1) | New `Boundary` tests; the four failing Codex takeover tests pass unchanged. Withdrawal is refused for a validated result, a persisted final completion and an unpersisted final reply, admits no new call for that lap, and leaves import and recovery available; an eligible withdrawal is tested separately; RC2's recovery tests are kept |
| 2 | Reviewer route (design 2) | A nested lap recorded through the Claude recording wrapper and the shared scope validation, asserting the recorded ID; the same subject and lap in two deliverables; the no-index case unchanged; wrong `--out` refused. No live model call |
| 3 | Host file, entry points, roles, templates (design 3) | Existing host-file and reference tests, extended |
| 4 | Usage and audit (design 4) | Both marker formats; legacy output unchanged |
| 5 | Progress page (design 5) | Page test with legacy, nested and absent fields |
| 6 | Demo restart (design 6) | Restart tests |
| 7 | Charter addendum (design 7) | Reverse-apply check of the full approved patch |
| 8 | `test_takeover.py`: both directions, legacy and nested; pending on the source, pending on the inactive target, missing adapter, withdrawal, success only when both are clear | Drives Codex's real `transition` command, never mocked |
| 9 | All three suites as separate processes; hand-back note to Codex (H1, H2, package rebuild and smoke) | Counts recorded |
| 10 | Codex's implementation review (R5), triage; then decision 3 | Recorded |

Each step is one signed commit naming this plan and its step, made only after step 0's
approval. Nothing is pushed, merged or installed. `codex/` is never edited; tests run it.

## Verification

- `python3 -m unittest discover -s common/tests`, `-s claude/tests`, `-s codex/tests`, each
  as its own process, with temp files under `~/Projects/amc-probes/` (never `/tmp`),
  deleted afterwards.
- By hand on a throwaway repo under `~/Projects/amc-probes/`:
  `amc_check.py --host claude context --root R --boundary` on a clear project, with an
  unmerged marker, and with an unfinished attempt; then `deliverable-start` for a second
  deliverable and a `status` that shows both.
- A legacy project (no `docs/deliverables.md`) behaves exactly as before: same paths,
  same usage output, same review recording.

## Out of scope

RC3, the deferred reviews of Codex's work, the integration review, the Codex package, any
install or live-project trial, and the changes tracked from your own feedback
(`docs/supporting/claude-usage-feedback/changes.md`), which follow as their own plan.

## Interview

The maintainer's words that started this work, 2026-11-15, word for word:

> Letting it run Claude code itself was catastrophic and burnt an incredible amount of tokens for no reason. It has left you a handover file in the supporting docs section for the codex feedback, let me know if you can't find it

No question was asked before the plan was shown. The plan's four decisions were put to
the maintainer inside it, each with its recommended default.

## Review and approval state

- **Step 0, 2026-11-15.** Question: the plan above, shown in plan mode's approval dialog.
  Options: plan mode's approval dialog (its labels do not reach the session). Answer, as
  the session received it: `User has approved your plan`. By the plan's own wording this
  approves step 0 only, and leaves the four decisions at their recommended defaults.
- **Plan review, lap 1.** Requested in
  [review/plan-lap-1-request.md](review/plan-lap-1-request.md). Codex (`gpt-6-astra`,
  `xhigh`, in its open session) replied in [review/plan-lap-1.md](review/plan-lap-1.md),
  commit `870079e2`: **not ready**, two BLOCKING findings, no MINOR ones, the three
  inventory corrections accepted, Q1 to Q4 answered.
- **Triage.** [review/plan-lap-1-triage.md](review/plan-lap-1-triage.md): both findings
  confirmed against the code and fixed in this revision; nothing deferred.
- **Plan review, lap 2.** Asked for by the maintainer on 2026-11-15, in reply to the
  assistant's report of lap 1, which had called one lap "your one-lap rule" and asked for
  approval to implement and whether to commit. Word for word: "When did u set the one
  review lap? I'm happy to do another codex review. As for the commits you can make two
  commit s". The one-lap limit was the assistant's recommendation in decision 2, not the
  maintainer's rule. Requested in
  [review/plan-lap-2-request.md](review/plan-lap-2-request.md); not yet returned.
- **Lap 2 not run.** The request was committed (`3ee8b6fc`) but the maintainer withdrew
  the ask before it was sent, in the approval below.
- **Approval to implement, 2026-11-15.** Question, asked in the chat: implementation
  "waits for that reply and your approval". Answer, word for word: "Oh it's fine then,
  plan approved, please proceed, well see if it needed another review of any cuts are
  going during implementation". Read as: steps 1 to 10 of this revision are approved,
  lap 1's corrections go ahead without a second plan lap, and a further review is
  decided if problems show up during implementation. Step 10's implementation review by
  Codex stands as planned.
- **Implementation, steps 1 to 9, 2026-11-15.** One signed commit per step, `9ecfd0d5` to
  `38371fb9`, then the hand-back. At `38371fb9`, each suite as its own process: common 142
  of 142, Claude 134 of 134, Codex 275 of 275; the four takeover tests that needed the
  hooks pass unchanged. Found while implementing and not in the plan: the reviewer's
  self-test leaves seven `validated` probe attempts, which are receipt evidence and not
  laps, so a probe is pending only while it runs. One departure: step 5's committed test
  is static, and the page's script was run by hand under Node against real `status`
  output. The hand-back to Codex is [codex-handback.md](codex-handback.md).
- **Step 10, requested.** The implementation review is requested in
  [review/implementation-lap-1-request.md](review/implementation-lap-1-request.md).
- **Implementation review, lap 1, 2026-11-16.** Codex (`gpt-6-astra`, `xhigh`, in its open
  session) replied in [review/implementation-lap-1.md](review/implementation-lap-1.md),
  commit `60b4c764`: **not ready**. P1-1 and P1-2 resolved, the probe rule right, all three
  suites passing as measured. One BLOCKING finding, I1-1: a takeover from Codex ignores
  the source installation that is named, a defect in `codex/` that step 8's tests did not
  exercise. One MINOR, I1-2: an unknown attempt state is classified as withdrawable.
- **Triage.**
  [review/implementation-lap-1-triage.md](review/implementation-lap-1-triage.md): I1-1
  confirmed by reproduction; its tests are added in `9833bc63`, two of them failing until
  Codex corrects its runtime (H3 in the hand-back). I1-2 deferred to
  `docs/KNOWN-ISSUES.md`. The reviewer's coverage note is acted on in the same commit:
  Codex's own pending revision through the real command, and the nested missing-source
  cases. Claude suite: 137 tests, 135 passing.
- **Still open in step 10.** H3 landing and the two tests passing unedited; then decision
  3 (rerunning the reviewer's native self-test once), which is the maintainer's.
- Checked read-only on 2026-11-15 at `e89a2215`: the four takeover tests named in
  `claude-handover.md` fail with `Host lacks deliverable_boundary`; the approved patch's
  SHA256 is `dd4b209fd331beb8b4174ae70e4bcca77d274fd179aa96883e3dc71bd1cfe3d4`, its
  `claude/CHARTER.md` part applies cleanly and its common and Codex parts are already
  applied.
