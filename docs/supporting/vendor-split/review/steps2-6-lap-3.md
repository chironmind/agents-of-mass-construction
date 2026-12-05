---
type: review
summary: Codex lap 3 on vendor-split steps 2-6 (fix 764eb16b, lap 2's findings only): ready.
lap: 3
verdict: ready
codex_session: 01a1b177-f787-7db1-b95f-ab38600d043d
reviewer: codex
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 764eb16b
---

# Codex lap 3 on steps 2-6

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation in the AMC repository in the current directory. This is lap 3 on steps 2 to 6 of the vendor split: check only the earlier findings and the fix's diff (RULE-12). Read docs/supporting/vendor-split/review/steps2-6-lap-2.md (lap 2 and its Outcome), the fix `git show 764eb16b`, and the files it touches as they now stand. Do not read other docs/supporting/ files.

Lap 2's open findings, verbatim:
1. S26-L2-1 BLOCKING common/reference/stages/build.md:61 — Recording a candidate replaces the previous immediate known-issue commit, but neither this step nor "Known issues" commits the candidate file when its decision is postponed until merge. The next builder's stray check at line 54 therefore treats the orchestrator's own uncommitted candidate record as an out-of-worktree write and blocks the build. Fix: Commit candidate-record additions and updates before processing another builder's stray check, even when the user's disposition is deferred until merge.
2. S26-L2-2 BLOCKING common/reference/settings.md:24 — Selecting nothing jumps directly to Finish without committing the answer's decision record; selecting existing values likewise reaches project setup's instruction to skip the commit when amc.json is unchanged. These ordinary paths leave answers unrecorded or their records uncommitted, contradicting D8 and RULE-1/RULE-18. Fix: Commit the settings questions' decision records on both unchanged-settings paths without rewriting amc.json.

For each finding in order, say RESOLVED or NOT RESOLVED with evidence. Report a new finding only if this fix itself introduces a problem that would change behaviour. Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour; anything else is MINOR (RULE-12). Report at most 5 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — common/reference/stages/build.md:62 requires immediate candidate commits, and common/reference/stage-common.md:486 explicitly commits every addition or update before another builder's stray check, including deferred decisions.
2. **RESOLVED** — common/reference/settings.md:24 commits the decision record when nothing is selected, while common/reference/session.md:49 commits decision records alone when selected settings remain unchanged.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome

2026-11-06. Laps used: 3 of 5. S26-L2-1 and S26-L2-2 resolved (this lap); S26-L1-1 to
S26-L1-4 resolved in lap 2. No finding is open or accepted.
follow-up review: complete
