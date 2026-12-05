---
type: supporting
summary: The request to Codex for review lap 1 of the plan for group 12 of the map of open work (away from the desk, Claude edition) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-19; run the same day at the maintainer's word ("codex can review now"), with Codex's week at 95% and the usage gate at stop.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/away-from-desk/plan.md` in this repository, as it is in the working tree,
committed or not. It is a plan: none of its changes has been made. You run read-only.
Write no file, and launch no other agent or session.

## What the plan must do

Two waits stalled a live project's runs on the Claude edition: a progress-page write that
waited 109 minutes on a permission prompt, and a plan approval that the phone did not
show. The maintainer's ruling is that the phone need not support every step: a chat line
that sends the user to the computer is enough, and the known issues list names what needs
a desk. The plan adds one sentence to the line the session already says before plan
mode's dialog, closes the pre-approval of the progress page's tools without building it,
and records what a probe showed. It is small on purpose.

Decided by the maintainer and not under review: answers A1 to A4 in the plan's "Your
answers". In particular, that the sentence is said always and the Remote Control variable
is not used (A3), that no pre-approval is built (A4), and that no further probe is run
(A2).

Under review: whether the plan's account of the texts and of the probe record is right;
whether one edit to "Clear" step 1 reaches every plan-mode dialog a run raises; the six
"Choices of this session inside the plan"; the two known-issues lines and the facts block
as worded; and whether the plan is right that no rule, no addendum, nothing in `common/`
and nothing in `codex/` needs to change.

## Read

- The plan, in full.
- `docs/supporting/away-from-desk/probe-results.md`, in full. It is the evidence; the
  maintainer's observations in it are word for word.
- `docs/supporting/claude-usage-feedback/changes.md`: D4 (line 31), C3 (line 123), C4
  (line 143) and "Not verified" (line 219).
- `claude/reference/host-claude.md`: "Progress page", "Approval", "Clear", "An approval
  with the clear" and "Project files".
- `claude/AGENTS.md`: the "Checked" blocks from line 207.
- `claude/CHARTER.md`: the RULE-27 and RULE-22 paragraphs.
- `docs/KNOWN-ISSUES.md`: line 28 and the form of its neighbours.
- `common/reference/session.md`: setup step 5 and loop step 6, where the host's project
  settings are added.
- `claude/tests/test_host_layer.py`: what it pins of the host file.
- Your own edition, as far as you need it to confirm or correct "Codex's side is empty".

## Judge

1. **The account.** Is every statement the plan makes about the current texts, the tests
   and the probe record true? Name any that the files do not bear out.
2. **Reach of the sentence.** Does every plan-mode dialog of a run pass through "Clear"
   step 1? Name any path that calls ExitPlanMode without it. The plan chooses not to
   repeat the line before a change request is asked again (choice 2): is anything lost?
3. **The wording.** Is the proposed step 1 still one line a session can say, and does it
   tell a user on the phone what to do when nothing shows?
4. **Closing C4.** Given the record, is "no pre-approval" a sound reading of A4, or does
   the record support something the plan missed? The plan does not claim to know why the
   prompt of 2026-11-07 appeared. Is anything it does claim about that stronger than the
   record?
5. **The two known-issues lines.** Does each state only what is known, name the right
   place, and carry a removal condition that can actually be observed? The plan notes that
   `amc_check.py issues` already fails on this repository's own list and leaves that
   alone: is that right to leave?
6. **The facts block.** Is each sentence supported by the record, and is
   `claude/AGENTS.md` the right home for it?
7. **What is not touched.** Is the plan right that RULE-22's addendum sentence stays
   true, that no shared procedure changes, and that your edition has nothing to adapt?
8. **What is left open.** Is the list under "Not verified, and open" complete? Is any item
   on it something the change should not go ahead without?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. If your edition has something to adapt, report it as a finding. The
orchestrator records the final disposition.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.
