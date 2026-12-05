---
type: review
summary: lap 2 ready: L1-1 and L1-2 resolved, no new finding
phase: 3
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a23c3b-3f91-79b0-8965-2383f50cb4fc
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

You are the adversarial reviewer of the brief set for phase 3 of the project in
this repository. Read only: docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, every brief under docs/deliverables/d0002-release-4-open-source/phase-3/wave-*/,
the frontmatter of docs/deliverables/d0002-release-4-open-source/spec.md, and docs/GLOSSARY.md. Do not look anywhere else. Review the
briefs together, as one set.

Report missing necessary context instead of guessing.

Each brief is one short task whose frontmatter states its model, effort, wave, dependencies,
the files it may change, the test that proves it is done, and its status.

Review as an adversary, but only for what matters:
1. A brief that does not match its row in the plan's table (wave, title, files).
2. Briefs in the same wave that change the same file, or a dependency on a brief in the
   same or a later wave.
3. A `test` that would pass without the task being done, or a task the `files` cannot hold.
4. A brief an agent could not carry out from its text alone, or one that does too much.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

This is lap 2; the briefs have changed since lap 1. Read everything the
first paragraph lists, in full. These findings were open after lap 1; `resolved` uses
their numbers:
1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:36` — The prescribed `git grep -n` prints the record line containing the private project name, whereas plan.md:135–140 explicitly requires that name never be printed. Running this discovery command as shown exposes the value before sanitization. This is a conflicting new instruction, not a confirmed regression; the command was not executed. It blocks the builder from following the prescribed step while satisfying the plan's confidentiality requirement. **Fix:** Replace the printing search with an in-memory substitution that asserts exactly one match and reports only success or failure.
2. **L1-2** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10` — The replacement must retain binary-as-text scanning: plan.md:53–54 identifies the prototype's `-I` omission, and line 95 explicitly requires `--text`. However, the completion command and required test cases contain no binary fixture. A replacement retaining that omission could pass these cases before wave 2 deletes the old checker. This is a verification gap in the replacement, not an observed regression; severity is MINOR because incorrect implementation behavior has not been established. **Fix:** Add a tracked NUL-containing fixture with a required leak match and assert its exact location and exit status in the completion test and permanent suite.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence.
Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:38 now prescribes an in-memory substitution asserting exactly one match, printing only success, and forbidding disclosure of the original line.
2. **RESOLVED** — docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10 and :34 require a tracked NUL-containing binary fixture with exact output b.bin:2 and exit 1 in both the completion command and permanent suite.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Outcome (2026-12-03)

- L1-1 and L1-2: resolved at lap 2 (fixed in `1985d9dc` and `e407f1f1`).
- No finding open after lap 2; no user decision on any finding.
- Minor fix of lap 2: the gates' open minor notes, brief 1's G3-1 (gate round 4, `f7abf43a`), brief 4's G2-1 (round 3, `46765aa1`) and brief 5's G1-1 and G2-1 (round 3, `fc7f7f42`), each resolved; milestone `05ab721a`. No gate note is open on any brief.
- Laps used: 2 of 5; 3 left.
- Reviewed: the brief set at `40d22985`; fixed at `05ab721a`.
- follow-up review: due (lap 3, on the minor fix's diff)
