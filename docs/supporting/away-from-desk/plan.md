---
type: plan
summary: Away from the desk (group 12 of the map of open work, Claude edition) - C3 adds one sentence to the chat line already said before plan mode's dialog ("if the phone does not show the approval, it is waiting at the computer"); C4 is closed without a pre-approval, because in the one probe session (Claude Code 2.1.325, auto mode) the progress page's calls raised no prompt and the write of an allow rule was refused; the probe's facts go into the Claude edition's notes and the known-issues list. No rule, no addendum, nothing in common/ or codex/.
status: draft
---

# Away from the desk (map group 12)

"You" is the maintainer. This is a plan: nothing under "The design" has been made. Step 0
saves this plan, the probe record and the request for Codex's plan lap 1. That lap ran on
2026-11-19 at your word: ready, with five minor findings, all fixed in this text
(`review/plan-lap-1-triage.md`). Steps 1 and 2 were built the same day ("Review and
approval state").

## Context

Two waits stalled project-a's runs: on 2026-11-07 the first `ArtifactData` write of a build
session waited 109 minutes on a permission prompt, and on 2026-11-15 a plan approval
waited 2 h 7 min because the phone did not show it. Your ruling (D4, 2026-11-15): the
phone need not support every step; a chat line that sends you to the computer is enough,
and the known issues list names what needs a desk. `changes.md` turned that into C3 (the
chat line) and C4 (pre-approve `Artifact` and `ArtifactData` at project setup), each
behind a probe.

Outcome: the line is said; C4 is closed on what the probe showed; what is still not
known is written down where the next person will look.

## What the probe showed

One real session, 2026-11-18, Claude Code 2.1.325, Sonnet 5.5, your default permission
mode `auto`, in `~/Projects/amc-probes/away-probe/`. Your observations are in the record
word for word.

| Question | Result |
|---|---|
| `CLAUDE_CODE_BRIDGE_SESSION_ID` while Remote Control is connected | set (two calls) |
| The same after `/remote-control` disconnected it, same session | absent |
| An option question on the phone | shown, answered there |
| A plan approval on the phone | shown, still there after the 6-minute wait, approved there |
| Publish, open and two `ArtifactData` writes, no allow rule | no prompt, in the terminal or on the phone |
| The session writes the allow rule to `.claude/settings.json` | refused by auto mode's classifier ("Undermining Oversight") |

Not seen: a tool permission prompt on the phone (none was raised); the variable in a
session started with Remote Control off, or off then on (it was already on); whether an
allow rule stops a prompt (the rule could not be written, and nothing prompted);
`ArtifactData` `get`, and the first calls of a fresh session (session 2 was not run). The
failure of 2026-11-15 did not reproduce, and why it happened is still not known.

One fact from project-a's transcript, read with your leave: the session of 2026-11-07 ran
Claude Code 2.1.319, and its transcript records no permission mode.

## Your answers, 2026-11-18 and 19

- **A1** The probes: one sitting on Sonnet, with the 6-minute wait.
- **A2** After session 1, on two more probe sessions in default mode: "We're spending way
  too much time and tokens on this, unless it's something that can be done quickly and
  easily we should move on". No further probe was run.
- **A3** C3, when the sentence is said: "Always". No check of the variable.
- **A4** C4: "Close it, record the facts". Setup stays as it is.
- On subagents: "You should definitely be using sub agents". One Explore agent on Sonnet
  swept the texts and tests.

## The design

### 1. C3: one sentence in the line before plan mode's dialog

`claude/reference/host-claude.md` → "Clear", step 1. Every stage ends with this dialog and
every approval stop is asked in it ("Approval"), so one edit covers them all.

Now:

> 1. Tell the user in one line: in the terminal, pick `Yes, clear context …` to go on to
>    `<next command>` in a fresh context (approve form: "to approve and go on"); through
>    Remote Control, which lacks that option, approve, then type `/clear` and
>    `<next command>`.

Proposed:

> 1. Tell the user in one chat line, before the dialog: in the terminal, pick
>    `Yes, clear context …` to go on to `<next command>` in a fresh context (approve form:
>    "to approve and go on"); through Remote Control, which lacks that option, approve,
>    then type `/clear` and `<next command>`; if the phone does not show the approval, it
>    is waiting at the computer.

### 2. C4: closed, setup unchanged

No pre-approval is built. In the probe session (auto mode, 2.1.325) the four calls raised
no prompt, so there was none to stop; that session's write of an allow rule was refused;
and telling you to add an untested rule by hand would be advice with nothing behind it.
That is one session: it does not show that no session will prompt, or that every such
write is refused. `host-claude.md` → "Project files" and `session.md` stay as they are.

### 3. The facts, in `claude/AGENTS.md`

A new block at the end of the checked facts, before "After a run on a project":

> Checked 2026-11-18 with Claude Code 2.1.325 (one probe session on Sonnet 5.5, permission
> mode `auto`; `docs/supporting/away-from-desk/probe-results.md`):
>
> - **What the phone shows.** Through Remote Control, an option question and plan mode's
>   approval both showed in the phone app and were answered there; the approval was still
>   there after a 6-minute wait. A tool permission prompt was not seen: none was raised.
> - **The Remote Control variable.** `CLAUDE_CODE_BRIDGE_SESSION_ID` was set in a Bash call
>   while Remote Control was connected and absent in the next one after `/remote-control`
>   disconnected it. Not seen: a session started with Remote Control off, or off then on.
>   AMC does not use it.
> - **The progress page in auto mode.** In that session Artifact publish and open and
>   `ArtifactData` `set` raised no permission prompt, with no allow rule for either tool
>   in the probe folder or in the user's settings files. `ArtifactData` `get` and a fresh
>   session's first calls were not exercised. The prompt of 2026-11-07 (project-a, 109 minutes)
>   was on 2.1.319; its transcript records no permission mode.
> - **Allow rules.** Auto mode's classifier refused that session's Write of
>   `{"permissions": {"allow": ["Artifact", "ArtifactData"]}}` to the project's
>   `.claude/settings.json` ("Undermining Oversight"): one refusal, in one session.
>   Whether such a rule stops a prompt is not tested.

### 4. The known-issues list, `docs/KNOWN-ISSUES.md`

Line 28 is rewritten, keeping its date and its decision record, and one line is added.
Both for your approval:

> - 2026-11-15 — Phone (Remote Control), Claude edition: the clear-context option is not offered there, and a plan approval or a permission prompt can fail to show (2026-11-15, 2026-11-07), so the run waits until it is answered at the computer; on Claude Code 2.1.325 an option question and a plan approval both showed (2026-11-18), and a permission prompt was not seen — claude/reference/host-claude.md ("Clear", "Approval") — owner decision: the phone need not support every step, and a chat line that sends the user to the computer is enough; it is said before plan mode's dialog, and a permission prompt cannot be announced beforehand — when a probe on a later Claude Code version shows the clear option, a plan approval and a tool permission prompt on the phone; an approval or prompt that fails to show again is added here and removes nothing — decision: docs/supporting/claude-usage-feedback/interview.md

> - 2026-11-19 — Progress page, Claude edition: a call to the page can wait on a tool permission prompt (109 minutes on 2026-11-07, Claude Code 2.1.319, mode not recorded); in one auto-mode session on 2.1.325 no call prompted, and other modes and a fresh session's first calls are not verified — claude/reference/host-claude.md ("Progress page", "Project files") — owner decision: setup does not pre-approve the tools, because auto mode refused the probe session's write of an allow rule and whether a rule stops the prompt is not tested — when an allow rule the user adds is shown to stop the prompt in a mode that prompts; a prompt seen again is added here and removes nothing — decision: docs/supporting/away-from-desk/plan.md

### 5. `docs/supporting/claude-usage-feedback/changes.md`

C3: "The chat line is still to build" becomes what was built and what the probe showed.
C4: closed, with the reason. "Not verified": the two items of this group are replaced by
what is left of them (the list under "Not verified, and open" below).

## Rules and addenda

None is touched. No charter rule and no addendum paragraph changes: RULE-22's addendum
sentence ("the clear-context option, deny rules") stays true, since setup writes nothing
new. There is no wording of that kind for you to apply.

## Shared files, and Codex's side

- **Shared:** only `docs/KNOWN-ISSUES.md` (two lines, both marked Claude edition).
  Nothing in `common/`.
- **Codex's side is empty.** `codex/` has no phone or remote note and no pre-approval; its
  progress page is a local export, not an artifact; `codex/README.md` already says it
  needs a user-connected terminal. No handover note is needed.

## Files

| Step | File | Change |
|---|---|---|
| 1 | `claude/reference/host-claude.md` | "Clear" step 1, the sentence of design 1 |
| 1 | `claude/AGENTS.md` | the block of design 3 |
| 2 | `docs/KNOWN-ISSUES.md` | line 28 rewritten, one line added |
| 2 | `docs/supporting/claude-usage-feedback/changes.md` | C3, C4, "Not verified" |

## Verification

- The Claude suite (97 today) and the common suite (142) still pass. The tests that pin
  "Clear" (`claude/tests/test_host_layer.py`, the `Deliverable:` lines and "changes
  nothing and stops") do not touch step 1. No test asserts the wording of step 1 or of
  the facts block: `claude/AGENTS.md` is checked only for the removed route's names, and
  the host file for its headings.
- `amc_check.py issues` fails on AMC's own list today, on lines 8 and 28 ("owner answer
  must be in a project or deliverable decisions directory"), before this plan. This plan
  does not change that; the new line will fail the same way. Noted for you, not fixed here.
- First real use: the next stage end in project-a shows the new line.

## Steps, one commit each, made only when you ask

0. Save this plan as `docs/supporting/away-from-desk/plan.md`, the probe record as
   `probe-results.md` beside it and the request as `review/plan-lap-1-request.md`. Delete
   `~/Projects/amc-probes/away-probe/` and the probe page (the page delete asks you to
   confirm). Stop.
1. Claude edition: the sentence (design 1) and the facts block (design 3).
2. Docs: the two known-issues lines (design 4) and `changes.md` (design 5).

## Cost

- **This planning session:** estimated before the reading at $4 to $7 at list price.
  Measured from the transcript through its 34th call: 4,200,768 tokens, $12.29 at list
  price (Claude Fable 5.2: input $8, output $40, cache read $0.20, 1-hour cache write $16
  per million tokens). Cached re-reads 3,600,005 tokens (85.7%), $0.72 (6%); newly cached
  519,158 (12.4%), $8.31 (68%); output 81,531 (1.9%), $3.26 (27%); uncached input 74. The
  calls of step 0 after that are not in the figure: about $0.90 more, so about $13.20 in
  all, about twice the estimate. Why: the session sat open for some 14 hours around the
  probe sitting, and each pause of over an hour had the whole conversation cached again.
  Newly cached text was estimated at 150,000 to 250,000 tokens and came to 519,158; the
  excess is about $5. Output was also twice the estimate.
- **The same session after step 0** (the commit, Codex's lap, its triage, the five fixes
  and steps 1 and 2): measured through its 62nd call, the whole session is 10,287,805
  tokens, $20.23 at list. Cached re-reads 9,350,032, $1.87 (9%); newly cached 797,719,
  $12.76 (63%); output 139,920, $5.60 (28%). Two more pauses of over an hour cached the
  conversation again.
- **The sweep agent:** 219,192 tokens in 7 calls on Sonnet 5.5, $0.19 at list (re-reads
  170,442, $0.02; newly cached 41,525, $0.10; output 7,211, $0.07), against $0.45
  estimated.
- **The probe session:** two transcript files, 47 calls on Sonnet 5.5, 3,077,371 tokens,
  $1.12 at list (re-reads 2,882,496, $0.29; newly cached 185,341, $0.74; output 9,418,
  $0.09), against $0.75 estimated for both probes. Its pauses also cached the
  conversation again. Nothing on the Fable week.
- **Implementation (steps 1 and 2):** four small text edits and two suite runs: estimated
  1M to 1.5M tokens, $2 to $3 on Fable in a fresh session.
- **Codex's plan lap:** estimated 0.3M to 0.6M tokens. Measured: 497,799 (490,420 input,
  of which 414,336 cached; 7,379 output), in 3 min 22 s. Its weekly reading was 95% before
  and after.

## Choices of this session inside the plan

1. The sentence is said only before plan mode's dialog. Not before an option question
   (the phone showed it), and not before a permission prompt (it cannot be foreseen).
2. It is said once, at step 1, and not again before a change request is asked again:
   you have just answered in that dialog.
3. The probe's facts go in `claude/AGENTS.md`, with the other checked facts about Claude
   Code, and not in the host file, which holds procedure.
4. The Remote Control variable is recorded and not used (A3).
5. Line 28 keeps its date and its decision record: the decision is the same, the facts
   under it changed. The progress-page line is new, dated 2026-11-19, and cites this plan
   for A4.
6. The probe record is kept as a file, so the two lines and the facts block have
   something committed to point at.

## Not verified, and open

- Whether an allow rule stops the prompt in a mode that prompts, and whether the phone
  shows a tool permission prompt. Two short default-mode sessions would settle both only
  if a prompt shows there at all (about $0.50 on Sonnet, 15 minutes); set aside by A2.
- `ArtifactData` `get`, and the first calls of a fresh session.
- The variable in a session started with Remote Control off, and off then on.
- Why 2026-11-07 prompted: the mode of that session is not recorded.
- Why the approval of 2026-11-15 did not show: it did not reproduce on 2.1.325.
- Whether "Push when actions required" is on (`changes.md`, C3): the settings files do
  not show it.
- Whether the phone still lacks the clear option on 2.1.325: not re-tested.
- The map says groups 11 and 12 "must be in before project-a resumes". After this plan nothing
  in AMC prevents C4's stall: one auto-mode session on 2.1.325 raised no prompt, and that
  is all the cover there is. If a project-a session prompts again, the new known-issues line
  is where it is recorded.

## Review and approval state

- 2026-11-19: written in plan mode with answers A1 to A4. Step 0 approved with the plan.
- 2026-11-19: step 0 done. This plan, `probe-results.md` and
  `review/plan-lap-1-request.md` are saved, not committed. The probe folder is deleted.
- 2026-11-19: committed at your word ("Let's commit") as `bcbc8e7a`. Not pushed.
- 2026-11-19: Codex's plan lap 1, run at your word ("If you're asking is a review then
  codex can review now") with its week at 95% and the usage gate at stop: **ready**, no
  blocking finding, five minor ones (`review/plan-lap-1.md`). All five are fixed in this
  text at the session's own discretion, as you restated the policy the same day: "for
  minors and nits it is up to the AI discretion to decide whether to fix or put in known
  issues. If the ai can't decide it can escalate to the user". Triage:
  `review/plan-lap-1-triage.md`.
- 2026-11-19: steps 1 and 2 built after the lap, on your question "why are we waiting on
  codex to do things?". Both suites pass. Not committed: the commit is yours to ask for,
  and so is dropping the change.
