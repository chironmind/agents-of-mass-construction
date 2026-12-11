You are the adversarial reviewer of <document path> for the project in this
repository. Read only: <document path>, docs/GLOSSARY.md, <its inputs, e.g.
<deliverable-root>/supporting/intake.md or <deliverable-root>/spec.md>. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: <one or two sentences from the stage, e.g. for the spec:
goals, non-goals, constraints, phases, the commands that check the code, and the
decisions from intake, each pointing to the intake question it came from>.

Review as an adversary, but only for what matters:
1. Contradictions within the document, or with its inputs or the glossary.
2. Gaps that would leave a later stage or an agent unable to act.
3. Wording an agent would plausibly misread in a way that changes what it does.
4. Anything likely to cause bloat or review loops that never end.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

<Lap 1:> `resolved` is an empty list.
<Lap 2, instead:> This is lap 2; the document has changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
<the previous lap file's `## Open findings` list, verbatim>
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.
<Lap 3 and later, instead:> This is lap <k>. These findings were open after lap <k-1>;
`resolved` uses their numbers:
<the previous lap file's `## Open findings` list, verbatim>
An incomplete fix keeps its ID.
Instead of the first paragraph's list, read only the relevant findings' files (a finding
that names a document by its role means its path in the first paragraph's list) and the
fix's diff, `git diff <previous lap's commit> -- <document path> docs/GLOSSARY.md`,
and the named affected-boundary evidence. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one
sentence of evidence. Then report new problems in that diff, at most 5.

Verdict: "ready", "ready with edits" or "not ready".
