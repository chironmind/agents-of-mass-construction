---
type: review
summary: Plan lap 1 of away from the desk (map group 12) - ready; five minor findings: claims about auto mode and the progress page wider than the one probe session, three facts the probe record does not preserve, removal conditions of the two known-issues lines that cannot be observed, two open items dropped, and one sentence on tests too broad.
lap: 1
verdict: ready
reviewer: codex
codex_session: 01a1f20f-4699-7180-8432-924145588b69
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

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

## Reply

### Findings

1. **MINOR** — `docs/supporting/away-from-desk/plan.md:85` — Closing C4 turns observed results into general guarantees: “cannot write an allow rule” and “C4's stall is covered” exceed the single refusal and successful calls recorded in probe-results.md:41-63; the fresh-context ArtifactData get required by claude/reference/host-claude.md:95 was not exercised. This is MINOR because A4 independently authorizes leaving setup unchanged, but the wording overstates what future project-a runs can rely on. **Fix:** Scope these claims throughout the plan and proposed records to this session's observed calls and refused Write, and explicitly retain future prompting and ArtifactData get as unverified without requiring another probe.
2. **MINOR** — `docs/supporting/away-from-desk/plan.md:105` — Publishing the checked block would assert “no allow rule anywhere,” an exact attempted JSON payload and project-a version/mode metadata that the cited probe record does not preserve: its step 9 records the refused project-file write, while its final note identifies the default mode without documenting inherited permissions. These details were not independently verifiable from the supplied evidence; this is a MINOR provenance gap, not evidence that A4 should change. **Fix:** Replace “no allow rule anywhere” with “no probe allow rule was installed” and provide existing-source references for the exact payload and project-a metadata if those details are retained.
3. **MINOR** — `docs/supporting/away-from-desk/plan.md:117` — The phone issue's condition “forwards every prompt” supplies no bounded, observable way to establish closure, especially when the recorded approval failure was intermittent and did not reproduce. This is MINOR because it affects future issue disposition rather than the proposed desk fallback; the progress-page line's “prompt is seen again” is observable as a revisit trigger, not proof of resolution. **Fix:** Define a future version-specific check covering the clear option and named dialog types, and distinguish reopening on recurrence from removal after the limitation is shown resolved.
4. **MINOR** — `docs/supporting/away-from-desk/plan.md:211` — The replacement open-items list drops the unresolved explanation of the November 15 approval failure and the notification-setting uncertainty retained in changes.md:131-140, while “two short default-mode sessions would settle both” assumes a permission prompt will reproduce. This is MINOR because these uncertainties do not prevent the unconditional chat warning or the maintainer's decision to stop probing. **Fix:** Carry those uncertainties forward and describe any future permission comparison as conditional on reproducing a baseline prompt, leaving further probing deferred under A2.
5. **MINOR** — `docs/supporting/away-from-desk/plan.md:154` — The blanket statement that no test pins claude/AGENTS.md or “Project files” overlooks the forbidden-name assertions over AGENTS.md at claude/tests/test_host_layer.py:212-222 and the required heading at lines 45-51. This is MINOR because neither constrains the proposed wording; the declared 97/142 test counts match, but suite execution was not reverified under this review's no-write restriction. **Fix:** Narrow the statement to say that no test asserts Clear step 1's wording or the proposed checked-facts block.

**Verdict:** ready

## Open findings

1. **L1-1** **MINOR** — `docs/supporting/away-from-desk/plan.md:85` — Closing C4 turns observed results into general guarantees: “cannot write an allow rule” and “C4's stall is covered” exceed the single refusal and successful calls recorded in probe-results.md:41-63; the fresh-context ArtifactData get required by claude/reference/host-claude.md:95 was not exercised. This is MINOR because A4 independently authorizes leaving setup unchanged, but the wording overstates what future project-a runs can rely on. **Fix:** Scope these claims throughout the plan and proposed records to this session's observed calls and refused Write, and explicitly retain future prompting and ArtifactData get as unverified without requiring another probe.
2. **L1-2** **MINOR** — `docs/supporting/away-from-desk/plan.md:105` — Publishing the checked block would assert “no allow rule anywhere,” an exact attempted JSON payload and project-a version/mode metadata that the cited probe record does not preserve: its step 9 records the refused project-file write, while its final note identifies the default mode without documenting inherited permissions. These details were not independently verifiable from the supplied evidence; this is a MINOR provenance gap, not evidence that A4 should change. **Fix:** Replace “no allow rule anywhere” with “no probe allow rule was installed” and provide existing-source references for the exact payload and project-a metadata if those details are retained.
3. **L1-3** **MINOR** — `docs/supporting/away-from-desk/plan.md:117` — The phone issue's condition “forwards every prompt” supplies no bounded, observable way to establish closure, especially when the recorded approval failure was intermittent and did not reproduce. This is MINOR because it affects future issue disposition rather than the proposed desk fallback; the progress-page line's “prompt is seen again” is observable as a revisit trigger, not proof of resolution. **Fix:** Define a future version-specific check covering the clear option and named dialog types, and distinguish reopening on recurrence from removal after the limitation is shown resolved.
4. **L1-4** **MINOR** — `docs/supporting/away-from-desk/plan.md:211` — The replacement open-items list drops the unresolved explanation of the November 15 approval failure and the notification-setting uncertainty retained in changes.md:131-140, while “two short default-mode sessions would settle both” assumes a permission prompt will reproduce. This is MINOR because these uncertainties do not prevent the unconditional chat warning or the maintainer's decision to stop probing. **Fix:** Carry those uncertainties forward and describe any future permission comparison as conditional on reproducing a baseline prompt, leaving further probing deferred under A2.
5. **L1-5** **MINOR** — `docs/supporting/away-from-desk/plan.md:154` — The blanket statement that no test pins claude/AGENTS.md or “Project files” overlooks the forbidden-name assertions over AGENTS.md at claude/tests/test_host_layer.py:212-222 and the required heading at lines 45-51. This is MINOR because neither constrains the proposed wording; the declared 97/142 test counts match, but suite execution was not reverified under this review's no-write restriction. **Fix:** Narrow the statement to say that no test asserts Clear step 1's wording or the proposed checked-facts block.
