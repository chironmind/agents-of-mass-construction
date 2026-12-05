---
type: review
summary: Codex lap 1 on the leak check change (db7b894a)
phase: 1
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a2365f-896b-7392-9dc9-bb1437258263
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: db7b894a8f53885033f080b7af926b553be10aff
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of the change for one brief, in this worktree.
Read only: docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, the diff from `git diff amc/d0002/phase-1...HEAD`, the files that diff
touches, and docs/GLOSSARY.md. Do not look anywhere else. The change has already passed its
brief's test, the project's checks, and the check that it changes only the brief's files.

Report missing necessary context instead of guessing.

Review as an adversary, but only for what matters:
1. Behavior that differs from what the brief asks for.
2. Correctness bugs: inputs or states that produce a wrong result or a crash.
3. A test that would still pass if the task were not done.
4. Keys, tokens or other secrets in the diff.
5. Code the change leaves without a caller, or adds where changing or removing existing code would do.
Suggest no speculative edge cases, and do not ask for work outside the brief.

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

1. **BLOCKING** — `tools/leak_check.py:70` — New functionality violates the requirement that output never reveal home paths or project names. Private-list errors print `tilde(path)` without further redaction. In-memory CLI probes confirmed that a malformed override under `~/Projects/example-forge/` prints the project name, while an unreadable override outside the supplied home prints its absolute home path. This blocks safe use of diagnostics during cleanup. **Fix:** Redact sensitive components of private-list diagnostic paths and add malformed/unreadable override tests covering paths inside a project folder and outside the supplied home.
2. **MINOR** — `tools/test_leak_check.py:123` — New test coverage derives expected email exceptions from the implementation's EMAIL_DOMAINS, contrary to the brief's requirement for independently specified expectations. Removing example.net from that constant still passed all three committed-pattern test methods in an in-memory mutation probe, although that required exception then produced a hit. MINOR because the current implementation includes the correct domains, but the tests cannot protect this requirement. **Fix:** Define all six expected domains independently in the tests and use that fixture for both exception and domain-containment assertions.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `tools/leak_check.py:70` — New functionality violates the requirement that output never reveal home paths or project names. Private-list errors print `tilde(path)` without further redaction. In-memory CLI probes confirmed that a malformed override under `~/Projects/example-forge/` prints the project name, while an unreadable override outside the supplied home prints its absolute home path. This blocks safe use of diagnostics during cleanup. **Fix:** Redact sensitive components of private-list diagnostic paths and add malformed/unreadable override tests covering paths inside a project folder and outside the supplied home.
2. **L1-2** **MINOR** — `tools/test_leak_check.py:123` — New test coverage derives expected email exceptions from the implementation's EMAIL_DOMAINS, contrary to the brief's requirement for independently specified expectations. Removing example.net from that constant still passed all three committed-pattern test methods in an in-memory mutation probe, although that required exception then produced a hit. MINOR because the current implementation includes the correct domains, but the tests cannot protect this requirement. **Fix:** Define all six expected domains independently in the tests and use that fixture for both exception and domain-containment assertions.

## Outcome

2026-12-02
- L1-1: fixed in `50c99d9c`: a private-list diagnostic names no path for an explicit list (`cannot read the private list`; a malformed line as `private list:<n>: …`) and the fixed `~/.config/amc/leak-check-private.txt` for the default; `tilde()` removed; new CLI tests for a list inside a project folder and one outside the home. Gate `phase-1/wave-1/build-the-leak-check` round 2 (`75c0cf2e`), resolved.
- L1-2: fixed in `50c99d9c`: the tests define the six email domains themselves and use them for the exception and containment tests. Gate round 2, resolved.
- In the same fix, the owner's decision on candidate C10 (`supporting/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md`; plan and brief changed in `bf5f76d5`): an explicit `--private-list` file that is missing or unreadable is exit 2. Gate round 2, resolved.
- Laps used: 1 of 5; 4 left.
- Reviewed: `db7b894a8f53885033f080b7af926b553be10aff`. Fixed: `50c99d9c` (after merging the phase branch, `7a85958e`).
- follow-up review: due (lap 2)
