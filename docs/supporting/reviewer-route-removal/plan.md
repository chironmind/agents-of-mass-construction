---
type: plan
summary: Remove the Claude edition's Codex-reviewer route and bring back main's one-command review lap, with the reviewer's model, effort and window as flags (group 1 of the map of open work). Revised after Codex's review lap 1 and approved by the maintainer for implementation on 2026-11-17.
status: approved
---

# Remove the Claude edition's Codex-reviewer route (map group 1)

"You" is the maintainer. Step 0 was approved in plan mode on 2026-11-17. Revised the same
day after Codex's review lap 1: findings L1-1 and L1-2 are fixed here
(`review/plan-lap-1.md`, `review/plan-lap-1-triage.md`). The version Codex reviewed is at
commit `3a6dd0a4`. Steps 1 to 8 were approved in the chat the same day, with both charter
edits as proposed. See "Review and approval state" at the end.

## Context

The review of Codex's work found that the Claude edition's review lap had been replaced by
a route nobody asked for (`docs/supporting/codex-work-review/findings.md`, piece 3 F1):
an app-server transport with a qualification receipt, packets, attempt folders and
recovery. It has never reviewed anything real, its first lap on a project stops at
`unqualified:`, and it takes away what the reviewer did in all 123 of project-a's laps, which is
open files for itself. Your direction on 2026-11-17 (review D1): "What I really wanted was
to keep a reviewer session alive ... So what you're suggesting is correct." What was
suggested: remove the route, restore `main`'s lap, then build the kept reviewer as its own
change (group 6).

This plan is the removal only. Afterwards a lap is again one `codex exec` command plus
`codex-meta`, now with the reviewer you chose (Astra, `xhigh`, the larger window) set by
flags. The route's two scripts (1,348 and 190 lines) and its test file (1,402 lines) go.
The two deliverable boundary hooks, usage by deliverable and the readiness wording stay.

It cannot be done by reverting commits: one commit (`9ecfd0d5`) mixes the route with the
boundary hooks that the shared code and Codex's takeover need, and later commits rewrote
the route's lines. It is removed by hand, restoring from `git show main:<path>`.

## What approval covers

**Step 0 only:** save this plan in the repo, commit it (signed, no push), run Codex's
review of the plan from this session, triage it, and report to you. Steps 1 to 8 wait for
that review and for your approval in the chat, which also covers the charter wording below.

## Decisions

1. **Who runs Codex's laps: launched from here** (your answer, see the interview). One
   read-only `codex exec` per lap, with the cost stated first.
2. **The 14 known-issues lines about the route: left until group 4** (your answer).
3. **Laps follow the policy AMC adopted** (`docs/supporting/review-policy.md`): a blocking
   finding is fixed and that fix is reviewed; other findings go to `docs/KNOWN-ISSUES.md`
   with no fix and no further lap. This is the policy, not a lap limit of mine.
4. **Charter wording is yours.** Two edits are proposed below; you approve or reword them
   when you approve the implementation. I apply exactly what you approve.
5. **A whole lap inside a project** (`review-admit`, the lap, `review`) is not run by this
   plan. Whether to run one on project-a or the demo before calling this done is yours to decide
   when the implementation review is in.

## What changes

**Removed**

- `claude/scripts/amc_codex_review.py`, `claude/scripts/amc_codex_rpc.py`,
  `claude/tests/test_codex_review.py`.
- In `claude/scripts/amc_host.py`:
  - `_load_review` and `_review`, and the imports only they use;
  - from `register`: `codex-review`, `codex-qualify` and the `review` wrapper, so the
    common `review` is called directly again (the root `AGENTS.md` already says only the
    Codex edition wraps it);
  - usage attribution for reviewer threads outside the project: `reviewer_cwd`, `_load`,
    `isolated_attempts`, `_isolated`, the `reviewer` parameters, `--reviewer-cwd`, and the
    sidecar lookup in `_lap_sessions`. A lap's session runs in the project again, so the
    existing rule (its working folder is under the project root) finds it;
  - in `_lap_sessions` (line 402): the `_review.REVIEWS` fallback for an unreadable
    deliverable index, replaced by the same path written out, `docs/supporting/reviews`,
    as `main` had it. The ledgers taken from the deliverable context stay (finding L1-2);
  - in `_boundary`: the four `review-*` kinds. `brief-recovery` stays.
- `claude/reference/host-claude.md`: the route's "Review lap" text (lines 43 to 102), the
  `review-*` kinds and withdrawal text under "Deliverable boundary" (294 to 332), and the
  two scripts under "Host-specific files" (407 to 413).
- `claude/AGENTS.md`: the RC2 qualification facts (240 to 259) and the note that
  `codex-meta` is retired.
- `claude/GLOSSARY.md`: **declared tool**, **qualification receipt**, **review attempt**.
- Tests of the above: `ReviewerRoute`'s route phrases and the check that forbids
  `codex exec` (`test_host_layer.py`), lines 99 to 109 of the same file,
  `IsolatedAttribution` (`test_usage.py`), and the attempt cases and helpers in
  `test_takeover.py`.

**Restored from `main`**

- `codex_lap_meta`, `cmd_codex_meta` and the `codex-meta` parser in `amc_host.py`
  (`main:claude/scripts/amc_host.py` 523 to 577), and the `CodexMeta` tests
  (`main:claude/tests/test_usage.py` 377 to 410), which also run the common
  `validate_meta` on its output.
- The host file's "Review lap" section, as below.

**Kept**

- Usage by deliverable, `deliverable_boundary`, deliverable scoping in the host file, and
  the readiness wording in the three agents and both templates.
- The hook tests that are not about attempts move from `test_codex_review.py` (its
  `Boundary` class) to `test_host_layer.py`.
- Two kept assertions expect the old refusal text, "Only a reviewer attempt":
  `claude/tests/test_takeover.py:229` and the moved `test_brief_markers_and_worktrees`
  (`test_codex_review.py:1024`). Both change to the new refusal and keep their checks
  that the unfinished brief stays pending (finding L1-1).
- `resolve_deliverable_boundary` stays, as a hook that always refuses (next section).

### The restored lap, in the host file

```
## Review lap (RULE-3, RULE-12, RULE-17, RULE-31, RULE-32)

- Preflight: `codex --version` and `codex login status`; both must succeed. A preflight
  result is never reused: it runs at the start of every run.
- The usage gate: `<check> budget --codex-laps 1`.
- A lap, with the filled prompt in `$P`, from `<dir>` (the project root, or the brief's
  worktree for a change):
  `codex exec --json -s read-only -C <dir> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema <common-root>/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`
  The reply is `$P.json`. The Codex session id is the output of
  `head -1 "$P.events" | python3 -c 'import json,sys; print(json.load(sys.stdin)["thread_id"])'`.
  Then the lap's metadata: `<check> codex-meta --session <id> --out "$P.meta.json"`, which
  reads the model and effort the lap ran with from Codex's session file (RULE-31); on
  `FAIL`, ask the user (a blocker) with that line. This host keeps no other lap records.
- Every lap is a fresh session. Continuing a reviewer session is not available in this
  edition.
- No fallback reviewer. When the usage gate prints `stop:`, the run saves its work and
  stops (`stage-common.md` → "Stopping").
```

The three flags are literal in that line. `main` set none, so a lap ran on whatever
`~/.codex/config.toml` named: Astra at `xhigh` with a 258,400 window in every project-a lap.
Making them project settings would need a change to the shared settings check and is not
asked for. The prompt is read from stdin, so a background run does not wait on it.

### The withdrawal hook

`deliverable-resolve` is a shared command; the Claude side supplies only the hook
`resolve_deliverable_boundary`, and all it can withdraw is a dead reviewer attempt.
Without attempts it has nothing to withdraw. Recommended: keep it as a few lines that
always refuse ("the Claude edition holds nothing that can be withdrawn; settle unfinished
briefs with `/amc:pbbm`"), because the shared contract (root `AGENTS.md`, "Deliverable
boundary hooks") says each host implements both hooks, and without it the command fails
with "Host lacks resolve_deliverable_boundary". No start or takeover calls this hook, and
the outcome for every input is the same as today once attempts are gone: a refusal.

Not reported at the boundary, as on `main`: a lap interrupted between its reply and its
recording. Its files are in the project's temp folder and the lap is simply run again.

## Charter and addendum: wording proposed to you

1. **`common/CHARTER.md`, RULE-3, one sentence.** `main`'s lap checks usage only, and has
   no packet.
   - Now: "The selected provider must pass its own usage, capability and packet/context
     checks."
   - Proposed: "The selected provider must pass its own usage check; an edition that sends
     its reviewer a packet also checks capability and packet/context."
2. **`claude/CHARTER.md`, the RULE-3, RULE-12 paragraph**, which describes a reviewer this
   edition does not have (piece 4 F3). Proposed, replacing all eight lines:
   "- **RULE-3, RULE-12 The reviewer** is Codex. Each lap is a fresh read-only Codex
   session in the project's checkout, or in the brief's worktree for a change, started
   with the model, effort and context window the host file names; the lap records the
   session and the model and effort it ran with. This edition has no fallback reviewer
   and continues no reviewer session: when Codex cannot review, the run saves its work
   and stops."
   `claude/tests/test_host_layer.py` holds the current paragraph word for word, so the
   test changes in the same commit.

**Not now, a correction to the map:** RULE-12 needs no edit for this group. Its sentence
on "verified retained evidence", and RULE-3's sentences on continued laps, are written as
"may" and stand in the way only of the kept reviewer. They move to group 6, when it is
known what that reviewer does. No test binds the wording of the common RULE-3 or RULE-12.

## Codex's side

Nothing in `codex/` has to change. It imports nothing from the route, and its suite loads
the Claude host only for the boundary, `status` and `review-admit`. Its suite is run, not
edited, and must pass.

One note is handed over by file (`codex-handover.md` in this work's folder): three places
in `codex/scripts` and one test fixture recognise a Claude lap by the route's
`claude-app-server-v1` marker. No lap anywhere carries it, and after this none can; a
Claude lap is the plain record again (provider, model, effort, session), as in project-a's 123
laps. Whether to drop those branches is Codex's, in a session you start.

## Steps

0. Save this plan as `docs/supporting/reviewer-route-removal/plan.md`; commit. Write the
   review request, run plan lap 1 (below), record prompt and reply under `review/`, triage,
   report. Update the map (`~/.claude/plans/amc-open-work-map.md`) for the three
   corrections: RULE-12 to group 6, the known-issues lines to group 4, Codex's side a note.
1. Baseline: run the three suites as they are and record the counts.
2. Restore `codex-meta` and its tests. Commit.
3. Remove the route: the scripts, the host code, the host file, `claude/AGENTS.md`, the
   glossary and their tests, as listed above. Commit. The addendum is untouched here, so
   its test still passes.
4. The charter wording you approved: both edits and the test's constant. Commit.
5. The handover note to Codex. Commit.
6. Verify (below).
7. Implementation review by Codex, run with the exact line the host file now gives, then
   `codex-meta` on its session. Triage under decision 3.
8. Close: a dated line under "Verified tool facts" in `claude/AGENTS.md` for what the live
   laps showed (RULE-30), and this plan's "Review and approval state".

One signed commit per step; each names this plan and its step. Nothing is pushed.

**How a lap is run from here.** The prompt and outputs go in
`~/Projects/amc-probes/reviewer-route-removal/<lap>/`, deleted once prompt and reply are
copied into `review/`. The command is the host-file line above with `-C ~/Projects/amc`,
in the background; a session file must appear under `~/.codex/sessions/` within two
minutes or the run is stopped. Cost, said before each lap: project-a's 123 laps averaged about
450,000 Codex tokens, mostly cached re-reads, and took 82 seconds at the median and 292 at
most. Plan lap 1 reads this plan and the route's code, so expect up to about 1M tokens.
Measured: plan lap 1 took 1.29M tokens, 1.15M of them cached input, and about one point
of Codex's weekly window.

## Verification

- The three suites pass, each as its own process, before (step 1) and after (step 6):
  `python3 -m unittest discover -s common/tests`, `-s claude/tests`, `-s codex/tests`.
- `claude plugin validate claude` and `claude --plugin-dir claude plugin details amc`.
- No `codex-review`, `codex-qualify`, `amc_codex_review`, `amc_codex_rpc`,
  `claude-app-server-v1` or `reviewer_cwd` left under `claude/`.
- Live, on real subjects (this plan, then its implementation): each lap's session file
  shows `gpt-6-astra`, `xhigh` and the window it ran with, and `codex-meta` on the
  implementation lap writes metadata the common `validate_meta` accepts.
- The window flag takes effect on `codex exec`: plan lap 1's session file records a
  context window of 475,000 (`main` ran every project-a lap at 258,400). If a later lap shows
  otherwise, I stop and tell you.
- Not tested by this plan: a whole lap inside a project (decision 5).

## Not in this plan

- The kept reviewer and the same-vendor reviewer (group 6); the lap past the limit
  (group 3); the 14 known-issues lines (group 4).
- The records under `docs/supporting/claude-reviewer-continuity/` stay: they are history.
- Left on disk unless you say otherwise: 33 empty folders under
  `~/.local/share/amc/claude-edition-reviewer-cwd/` and the route's attempt folders under
  `docs/supporting/temp/amc-claude/` in this repo.
- No project needs migrating: none holds a receipt, an attempt or a lap from the route.

## Review and approval state

**Interview, 2026-11-17, word for word.**

- Earlier the same day, on the map: "For information, no further with is going into project-a
  until this is done", then "if you need me to do anything in project-a I will, I was just trying
  to say don't stop any work because of project-a, this takees priority", then "So we're want to
  plan here or in a clean session, if here please proceed".
- Question: "Codex has to review the plan for removing the Claude edition's reviewer
  route, and later its implementation. Who runs those review laps?"
  - "Launch from here (Recommended)": "I run one read-only `codex exec` per lap from this
    session, on Astra at xhigh with the larger window. That is the very command the plan
    restores, so it also tests the window flag for real. By project-a's 123 laps a lap averages
    about 450,000 Codex tokens, mostly cached re-reads, and takes one to five minutes. I
    state the cost again before each lap."
  - "Your open Codex session": "As for the last plan: I write a request file and you paste
    it into your own Codex session. Nothing is launched from here, and the window flag
    stays untested until a project next runs a review."
  - Answer: "Launch from here (Recommended)".
- Question: "The known-issues list has 14 lines about the reviewer route being removed.
  The map said they go with it, but by the current rule a line is removed only with a
  proof file that its finding was fixed, and group 4 deletes that rule. What should happen
  to the 14 lines?"
  - "Leave until group 4 (Recommended)": "Nothing breaks if they stay, though for a while
    they describe code that is gone. Group 4 removes the proof rule, and the lines go then
    with no extra files."
  - "Remove now, with proofs": "I write the proof files the current rule asks for, one for
    each of the eight old review records behind those lines, in a format group 4 deletes.
    The rule is written for fixed findings, so it may not fit code that was removed."
  - "Remove now, plainly": "The lines go in this change with no proof files. Rerunning the
    readiness check on those eight old review records would then fail until group 4 lands."
  - Answer: "Leave until group 4 (Recommended)".

**Step 0, 2026-11-17.** Question: the plan above, shown in plan mode's approval dialog and
in the chat. Options: plan mode's approval dialog (its labels do not reach the session).
Answer, as the session received it: `User has approved your plan`. By the plan's own
wording this approves step 0 only. Plan lap 1 is requested in
[review/plan-lap-1-request.md](review/plan-lap-1-request.md).

**The usage gate, 2026-11-17.** Before the lap, `<check> budget --codex-laps 1` printed
`stop: codex_weekly 92% resets 2026-11-21T10:22:29+00:00`, and nothing was launched.
Question: "Codex's weekly usage is at 92% and resets on 21 November at 10:22 UTC, so the
usage gate refused the plan-review lap (ceiling 95%). Nothing was launched. How should the
plan for removing the reviewer route get its review?"

- "Fresh Claude reviewer now (Recommended)": "RULE-3 allows a reviewer from the same
  vendor when the usage gate stops the other one, and it is what you asked for as I3. A
  fresh Claude subagent on Opus 5.5 gets only the request file, reads the code itself and
  writes nothing. Expect about 200,000 to 500,000 Claude tokens: this session's two code
  searches of similar size took 174,000 and 181,000. I record that the reviewer was Claude
  and why. Codex can still review the implementation after its reset."
- "Wait for Codex's reset": "The plan lap runs on or after 21 November. Group 1 stops
  until then, and I go on to the plan for the usage-meter experiment, which needs no
  Codex."
- "Run Codex anyway": "Override the gate for this one lap. Codex has 8 points left before
  its weekly limit, so the lap may be cut off part-way, and Codex's own work would then
  also wait for the reset."
- Answer: "Run Codex anyway".

**Plan review, lap 1, 2026-11-17.** Codex (`gpt-6-astra`, `xhigh`, window 475,000, session
`01a1e90e-f3cf-7d70-9a21-1ed4265d4d5f`) replied in
[review/plan-lap-1.md](review/plan-lap-1.md), commit `530ffffe`: **ready with edits**, one
BLOCKING finding and one MINOR. It took 4 min 38 s and 1,289,523 tokens, of which
1,150,976 were cached input; Codex's weekly reading went from 92% to 93%.

**Triage.** [review/plan-lap-1-triage.md](review/plan-lap-1-triage.md): both findings
confirmed against the code and fixed in this revision; L1-2 is recorded as BLOCKING, with
the reason; nothing deferred.

**Approval to implement, 2026-11-17.** Three questions, asked together after the report
of lap 1.

- Question: "Codex reviewed the plan to remove the Claude edition's reviewer route: "ready
  with edits", two findings, both now fixed in the plan. How should it proceed?"
  - "Implement now (Recommended)": "Approves steps 1 to 8. The two fixes are small and the
    test suites check them directly. Codex confirms both when it reviews the
    implementation, so no second plan lap is spent while Codex is at 93% of its weekly
    window."
  - "Review the fixes first": "A second plan lap by Codex before any code changes: about
    1.3M tokens and one more point of its weekly window, run past the usage gate again."
  - "Wait for Codex's reset": "Nothing more happens on this group until 21 November; then
    the second plan lap runs."
  - Answer: "Implement now (Recommended)".
- Question: "RULE-3 in common/CHARTER.md says: "The selected provider must pass its own
  usage, capability and packet/context checks." The restored lap checks usage only and
  sends no packet. Proposed: "The selected provider must pass its own usage check; an
  edition that sends its reviewer a packet also checks capability and packet/context."
  What wording do you want?"
  - "Use it as proposed (Recommended)": "I apply exactly that sentence. Codex's review
    raised nothing against it."
  - "Leave RULE-3 as it is": "The restored lap would then not meet that sentence. I would
    record that in the known-issues list and leave the edit for a later charter sitting."
  - Answer: "Use it as proposed (Recommended)".
- Question: "The reviewer paragraph in claude/CHARTER.md describes the route being
  removed. Proposed replacement: "**RULE-3, RULE-12 The reviewer** is Codex. Each lap is a
  fresh read-only Codex session in the project's checkout, or in the brief's worktree for
  a change, started with the model, effort and context window the host file names; the
  lap records the session and the model and effort it ran with. This edition has no
  fallback reviewer and continues no reviewer session: when Codex cannot review, the run
  saves its work and stops." What wording do you want?"
  - "Use it as proposed (Recommended)": "I apply exactly that paragraph, and change the
    test that pins the paragraph's words in the same commit. Codex's review raised nothing
    against it."
  - "Leave it until group 6": "The paragraph keeps describing the removed route until the
    kept reviewer is built, and the test that pins its words stays as it is."
  - Answer: "Use it as proposed (Recommended)".

Read as: steps 1 to 8 of this revision are approved with both charter edits as proposed;
the two fixes from lap 1 are checked by the suites and confirmed by Codex in the
implementation review (step 7), with no second plan lap.

**Step 1, baseline, 2026-11-17.** At `2475e26a`, each suite as its own process: common
149 of 149, Claude 137 of 137, Codex 290 of 290.

**Steps 2 to 6, 2026-11-17.** One signed commit per step, nothing pushed: `2706294c`
(`codex-meta` back), `3b41866a` (the route removed), `299c8919` (the charter wording as
approved), then the handover note to Codex ([codex-handover.md](codex-handover.md)).

- At `299c8919`, each suite as its own process: common 149 of 149, Claude 96 of 96, Codex
  290 of 290. The Claude suite ran in 16 s, against 100 s before.
- `claude plugin validate claude` passes with the directory warnings `claude/AGENTS.md`
  expects; `plugin details` shows 8 skills and 5 agents.
- No `codex-review`, `codex-qualify`, `amc_codex_review`, `amc_codex_rpc`,
  `claude-app-server-v1` or `reviewer_cwd` is left under `claude/`; a test now checks it.
- `codex-meta`, run by hand on plan lap 1's real session (Codex CLI 0.167.2), wrote
  `gpt-6-astra` and `xhigh`, and the common `validate_meta` accepted it.
- One departure from the plan: the kept boundary tests went to `claude/tests/test_usage.py`,
  which has the git-repo fixture and already tests `amc_host.py`, not to
  `test_host_layer.py`, which only reads text.
- Not replaced: the takeover tests that used a reviewer attempt as the Claude side's
  pending intent (source, inactive target and nested). An unfinished brief still covers
  the refusal in both directions for a project without an index.

**The usage gate again, step 7, 2026-11-17.** `<check> budget --codex-laps 1` printed
`stop: codex_weekly 93%`. Question: "The reviewer route is removed and all three test
suites pass. The implementation review is next, but Codex's weekly usage reads 93%
(ceiling 95%, reset 21 November 10:22 UTC), so the usage gate refuses the lap. The plan
lap cost 1.29M tokens and moved the reading by one point. Who reviews the implementation?"

- "Run Codex anyway (Recommended)": "Override the gate for this one lap, as for the plan
  lap. Expect about 1.3M tokens, five minutes and one more point, leaving Codex near 94%.
  It runs with the exact command the host file now gives, so it is also the live test of
  the restored lap."
- "Fresh Claude reviewer": "A fresh Claude subagent on Opus 5.5 gets only the request file
  and reads the code itself, about 200,000 to 500,000 Claude tokens. Codex's quota is
  untouched, but the restored command is then not exercised on this change."
- "Wait for Codex's reset": "The lap runs on or after 21 November. The code stays
  committed and unreviewed until then, and I go on to the plan for the usage-meter
  experiment."
- Answer: "Run Codex anyway (Recommended)".

**Review lap 2, the implementation, 2026-11-17.** Requested in
[review/implementation-lap-2-request.md](review/implementation-lap-2-request.md), reviewed
at `307e01bf`. Codex (`gpt-6-astra`, `xhigh`, window 475,000, session
`01a1e93a-cf70-7142-a4df-bc52d82be390`) replied in
[review/implementation-lap-2.md](review/implementation-lap-2.md), commit `3fdae37c`:
**ready**. L1-1 and L1-2 RESOLVED; two MINOR findings, L2-1 and L2-2. The lap ran with the
exact line the host file gives and its metadata came from the restored `codex-meta`. It
took 3 min 58 s and 1,210,617 tokens, of which 1,076,480 were cached input; Codex's weekly
reading stayed at 93%.

**Triage.** [review/implementation-lap-2-triage.md](review/implementation-lap-2-triage.md):
both new findings confirmed and deferred to `docs/KNOWN-ISSUES.md` under the adopted
policy, with no fix and no further lap. L2-1: no takeover test with pending work in a
nested deliverable. L2-2: the handover note misdescribes how Codex's code treats a plain
Claude lap; the behaviour works. Only the maintainer schedules them.

**Step 8, 2026-11-17.** `claude/AGENTS.md`, "Verified tool facts", has a dated entry for
what the two live laps showed (RULE-30).

**Correction, 2026-11-17.** Two of the questions above priced a fresh Claude reviewer at
"about 200,000 to 500,000 Claude tokens", from the 174,000 and 181,000 that the session's
task notifications gave for its two code searches. Measured afterwards from those
searches' transcripts, they took 13,412,863 tokens in all (122 calls on Opus 5.5:
13,001,255 cached re-reads, 331,420 newly cached, 79,944 written). The notification figure
is not a total. The estimate in the questions was therefore far too low by count; the
maintainer chose Codex both times, so no answer rested on it.

**Closing answers, 2026-11-17.** The report on the finished work put three things to the
maintainer, word for word:

1. "**A whole lap inside a project before calling this done.** I'd leave it for group 6,
   whose trial on one project-a subject is a real project lap anyway."
2. "**The two deferred findings.** Both are small: a test of about 15 lines and two
   sentences in the note. I'd schedule both; neither needs a review lap."
3. "**A Codex session on the handover note**, if you want its three now-unreachable
   branches dropped. Codex stays at 93% until 21 November."

Answer: "Agreed to leave it for group 6, happy to schedule both, and yes please give codex
a handover note. Happy to start a new session for the next group if you want to give me a
prompt".

What followed, the same day, two signed commits, nothing pushed:

- **Decision 5 is settled:** no whole lap inside a project is run for this plan. The first
  one on the restored command is group 6's trial on one project-a subject. Until then that path
  (`review-admit`, the lap, `review`) is covered by the suites and by this plan's two laps'
  command and metadata, not by a project run.
- **L2-1, fixed in `0c1782c4`:**
  `test_a_nested_deliverables_unfinished_brief_refuses_in_either_direction` in
  `claude/tests/test_takeover.py` puts an unfinished brief marker under d0002's run folder
  (`.git/amc-runs/d0002/phase-1/a.json`), checks that a takeover refuses in both directions
  and changes nothing, and that it succeeds once the brief is settled. Claude suite: 97 of
  97.
- **L2-2, fixed in `7480661b`:** the handover note's paragraph now describes the no-sidecar
  return at `codex/scripts/amc_review.py:307` to `311` and the fresh-baseline branch at
  `amc_review_session.py:244`. The note also carries the maintainer's answer as what is
  asked of Codex: drop the three marker tests and the fixture, or say why one should stay.
- **Neither fix was reviewed by Codex**, as the report proposed: a test and a paragraph,
  with Codex's weekly usage at 93%.
- **The two known-issues lines stay**, each now saying it was scheduled and fixed and in
  which commit. Removing a line needs the proof files that group 4 deletes, so they are
  treated like the 14 lines on the removed route. The maintainer decided that for the 14;
  for these two it is this session's reading of that answer, reported to the maintainer.
  `readiness` on lap 2 still shows the gate complete with both findings deferred.

Nothing is open in this plan. Codex's session on the note is the maintainer's to start.

**Checked read-only while planning, at `f2bc1e86`:** Codex CLI 0.167.2 accepts `-m`, `-c`,
`--json`, `--output-schema` and `-o` on `codex exec`; `~/.codex/config.toml` names
`gpt-6-astra` and `xhigh` and no window; no test reads the repo's own
`docs/KNOWN-ISSUES.md`; nothing under `codex/` names the route's scripts or commands.
