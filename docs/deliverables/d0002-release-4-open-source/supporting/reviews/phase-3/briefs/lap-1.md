---
type: review
summary: lap 1 not ready: brief 1's search for the joined name prints the private name; no binary-file case
phase: 3
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a23c2f-258a-71c2-9ae4-8036489b2714
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:36` — The prescribed `git grep -n` prints the record line containing the private project name, whereas plan.md:135–140 explicitly requires that name never be printed. Running this discovery command as shown exposes the value before sanitization. This is a conflicting new instruction, not a confirmed regression; the command was not executed. It blocks the builder from following the prescribed step while satisfying the plan's confidentiality requirement. **Fix:** Replace the printing search with an in-memory substitution that asserts exactly one match and reports only success or failure.
2. **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10` — The replacement must retain binary-as-text scanning: plan.md:53–54 identifies the prototype's `-I` omission, and line 95 explicitly requires `--text`. However, the completion command and required test cases contain no binary fixture. A replacement retaining that omission could pass these cases before wave 2 deletes the old checker. This is a verification gap in the replacement, not an observed regression; severity is MINOR because incorrect implementation behavior has not been established. **Fix:** Add a tracked NUL-containing fixture with a required leak match and assert its exact location and exit status in the completion test and permanent suite.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:36` — The prescribed `git grep -n` prints the record line containing the private project name, whereas plan.md:135–140 explicitly requires that name never be printed. Running this discovery command as shown exposes the value before sanitization. This is a conflicting new instruction, not a confirmed regression; the command was not executed. It blocks the builder from following the prescribed step while satisfying the plan's confidentiality requirement. **Fix:** Replace the printing search with an in-memory substitution that asserts exactly one match and reports only success or failure.
2. **L1-2** **MINOR** — `docs/deliverables/d0002-release-4-open-source/phase-3/wave-1/add-the-grep-leak-check.md:10` — The replacement must retain binary-as-text scanning: plan.md:53–54 identifies the prototype's `-I` omission, and line 95 explicitly requires `--text`. However, the completion command and required test cases contain no binary fixture. A replacement retaining that omission could pass these cases before wave 2 deletes the old checker. This is a verification gap in the replacement, not an observed regression; severity is MINOR because incorrect implementation behavior has not been established. **Fix:** Add a tracked NUL-containing fixture with a required leak match and assert its exact location and exit status in the completion test and permanent suite.

## Outcome (2026-12-03)

- L1-1: fixed in brief 1 (`1985d9dc`), resolved at gate round 2 on phase-3/brief/add-the-grep-leak-check; that round's new blocking note G2-1 was fixed by a send-back and resolved at round 3 (`e407f1f1`).
- L1-2: fixed in brief 1 (`1985d9dc`), resolved at gate round 2 on phase-3/brief/add-the-grep-leak-check.
- The fix round also carried the gates' open minor notes: brief 1's G1-1 to G1-4 (resolved at round 2), and round 1's minor notes on briefs 2 (`022224f6`), 4 (`28443711`), 5 (`13a81279`) and 6 (`7f30720f`), each fixed and rechecked at round 2.
- Gate minor notes still open, for the next revision: brief 1's G3-1; brief 4's G2-1; brief 5's G1-1 (part open) and G2-1.
- No user decision on any finding.
- Laps used: 1 of 5; 4 left.
- Reviewed: the brief set at `9bfae144`; fixed at `e407f1f1`.
- follow-up review: due (lap 2)
