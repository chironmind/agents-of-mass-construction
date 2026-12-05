---
type: review
summary: Codex lap 2 on phase 3's plan and spec-change proposal: ready, L1-1 and L1-2 resolved, no new finding
phase: 3
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a23c0d-ac80-7ac0-b19e-fb15a49b0dd6
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer of docs/deliverables/d0002-release-4-open-source/phase-3/plan.md and docs/deliverables/d0002-release-4-open-source/supporting/phase-3-spec-change.md for the project in this
repository. Read only: docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, docs/deliverables/d0002-release-4-open-source/supporting/phase-3-spec-change.md, docs/GLOSSARY.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/deliverables/d0002-release-4-open-source/phase-3/risks.md, docs/deliverables/d0002-release-4-open-source/phase-2/closeout.md, the decision records under docs/deliverables/d0002-release-4-open-source/supporting/decisions/ that the spec's `## Decisions` and the plan cite for phase 3, docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md sections `## C4`, `## C6`, `## C11` to `## C14`, `## C18`, `## C19`, `## C21`, `## C22` (the candidates this phase takes), docs/BACKLOG.md entry `## B117` (which this phase builds), docs/KNOWN-ISSUES.md (the lines this phase removes), AGENTS.md (the repository's own commands), and the files the plan's rows name, with `git grep` over the repository to check the rows' file lists. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: split phase 3 (`leak-check-rework`) of the spec into waves of briefs, say which run in parallel, and end with a table, one line per brief, giving its wave, title and files, including every existing test that pins the behaviour it changes. The spec-change proposal: each change gives its document, section heading, current text word for word and proposed text, and none changes goals, non-goals or phases.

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

This is lap 2; the document has changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:100` — The replacement's output contract can disclose a private name when both a file's path and its contents match. Lines 93–94 hide path hits behind `git ls-files:<n>`, but line 100 specifies `<path>:<line>` for content hits without defining a safe path representation. The existing fixture in tools/test_leak_check.py:247–254 exercises exactly this combination; tools/leak_check.py:205–214 redacts the path for both outputs. This is an ambiguity in the new replacement design, with an untested regression risk: a literal implementation would put private names into diagnostic records, violating spec.md's personal-data constraint. **Fix:** Specify a safe identifier for content hits in files whose paths match, and carry the existing combined path-and-content fixture into the new test file.
2. **L1-2** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:153` — C21's proposed fix remains incomplete: for a plugin outside both the project and home folder, this rule preserves whatever path the task supplies, which may be absolute. Lines 157–160 then require both quoting that path unchanged and writing no absolute path, including in `read:`. These instructions cannot both hold for an absolute external path, and spec.md:178–202 expressly requires the plan to settle this form under the absolute-path prohibition. This is a confirmed document contradiction, not a reproduced runtime regression; it blocks an unambiguous C18 implementation. **Fix:** Define a non-absolute form for outside-home files, such as a path relative to the project root, and use it consistently in tasks, `Must read:`, replies, the glossary proposal and the AGENTS.md instruction.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:100–102 specifies safe identifiers for content hits in flagged paths, and lines 131–133 retain the combined-hit fixture.
2. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-3/plan.md:158–166 defines project-relative external paths consistently for tasks and replies, with matching AGENTS wording at lines 187–189 and glossary wording in supporting/phase-3-spec-change.md:56.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-12-03)

- L1-1: resolved at lap 2 (fixed in `a40e12cc`, gate round 3 on phase-3/plan).
- L1-2: resolved at lap 2 (fixed in `a40e12cc` and `bffb9c4a`, gate round 3 on phase-3/plan and round 2 on phase-3/spec-change).
- No finding open; no user decision on any finding.
- Laps used: 2 of 5; 3 left.
- Reviewed: the plan, the proposal and the risk report at `0cc221eb`; no fix after this lap.
- follow-up review: complete
