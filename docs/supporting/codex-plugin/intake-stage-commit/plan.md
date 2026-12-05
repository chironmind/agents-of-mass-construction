---
type: plan
summary: Save intake answers immediately to Markdown and commit them at the stage boundary, as directed during run 6.
status: implemented in source; Claude review ready; not installed during run 6
---

# Intake commit timing

Observed in run 6: eight separate `intake: record answer N` commits preceded the final
`intake: record` commit `5cfd00e`. The owner asked:

> are we committing and git adding after every questionis answered during intake?

After confirmation of the current behavior, the owner directed:

> slows things down a fair amout, we should be logging the questions and answers in a md file, there;s no need to commit at the end of every question, we can commit at the end of the stage

There were no options or additional questions. This direction authorizes the change.

Scope: the independent Codex edition's intake, shared asking/commit procedure and session
guidance. RULE-1/RULE-5 require verbatim answers in records; RULE-15/RULE-18/RULE-27 require
named, committed records for stage handoff. No charter edit is needed. The original Claude
edition and all runtime scripts remain unchanged.

1. Save every question, offered options and answer immediately in
   `docs/supporting/intake.md`, with existing secret placeholders. Keep the bounded handoff
   current through the same writer task. These ordinary interview edits remain unstaged
   and uncommitted between questions.
2. Explicitly exempt ordinary intake questions from the shared commit-before-asking rule.
   Expected uncommitted intake/decision/handoff edits within the same running stage are not
   stray work or a reason to ask the user to keep/stash them. Unexpected changes and actual
   interrupted-session recovery still use the existing preservation/resume policy.
3. At intake completion, mark the record done and commit intake, handoff, applicable
   decision records and allowed stage-owned side notes together as `intake: record`.
   Non-interview questions still commit known work before asking; only a stop answer or
   usage stop ends the run through Stopping. Planned context handoffs save a checkpoint.
   Unexpected host termination, including a controller pending-answer exit, preserves
   working files for recovery. After a keep/resume decision, checkpoint verbatim intake
   records unchanged, without a writer/gate or repeated continue question. A routine
   interview question or ordinary chat turn is not a context handoff.
4. Preserve setup/preflight, review, approval and other-stage commit boundaries. Do not
   rewrite run 6's existing commits or change its live installed package mid-demo. This
   source-only change is for the next package update; no version bump or install is claimed.

Validation: inspect the three changed procedures together for contradictory timing, check
their source diff and rule references, run the existing focused procedure checks, and
obtain Claude Opus 5.5/xhigh review of this plan and the patch. No new tests that merely
duplicate the prose. Retain the review prompt, response and exact input hashes here.
