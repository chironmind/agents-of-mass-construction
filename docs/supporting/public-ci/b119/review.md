---
type: supporting
summary: Independent B119 review laps and local test results.
---

# B119 review and verification

The maintainer approved sending the B119 plan and implementation packets to the logged-in Claude Code reviewer. Each lap used a fresh tool-free session outside the checkout, with only structured output available. Claude Code 2.1.337 confirmed `xhigh` effort and reported the requested model `claude-opus-5-5`.

## Plan, lap 1

**ready with edits**. Claude requested two minor edits. Record the Git version and exec path for each run so that a mixed installation is detectable. Cite the successful geometric-maintenance run that justifies keeping the strategy choice in the fixture.

Session `74acf4e8-9b2f-45d1-8ca9-cf8022d27074`. Packet SHA-256 `d3f346ea814bef8c8b0a5537062900196c0f2b59746060501d7825ad26997d7c`.

## Plan, lap 2

**ready**. Claude confirmed that the revised plan identifies both installations and verifies their exec paths. It also cites the geometric-maintenance run as evidence that the guard already works with the new default.

Session `88b1b94d-050c-4602-bbce-15f1daf9692b`. Packet SHA-256 `8332ad7848f7bcef03f8d53078ab0581f0534fc8e6b4d15ccc6d7d2fbf350c44`.

## Implementation, lap 1

**ready with edits**. Claude reported one minor finding about the test evidence. The system exec path in the verification table lacked a reference directory, so the reader could not reconstruct the path Git printed.

Session `85c49980-97a5-4351-bc4b-5c1772d6fc66`. Packet SHA-256 `939a2fb68494508ce7db92f390dbcfd8f1c909e381ab089ab7adc277535b9588`.

## Implementation, lap 2

**ready**. The table now identifies its path conventions. Claude received the original system exec path for comparison and closed the finding. Both implementation laps reviewed the same test diff.

Session `e47cd2f7-b3d3-424b-b044-ae89b5d51424`. Packet SHA-256 `cc516ad07517818da92eb8581de9c04ad02b9f7a26225765cc46b08b9868fa38`.

## Local verification

The focused command was `python3 -m unittest discover -s codex/tests -p test_iteration.py -k test_auto_gc_is_synchronous`. The full run used `python3 -m unittest discover -s codex/tests`.
Each run used a fresh disposable `TMPDIR` under `~/Projects/amc-probes`, with `PYTHONDONTWRITEBYTECODE=1`, `GIT_EXEC_PATH` unset and no environment-injected Git configuration.
Git returned absolute exec paths. Per `AGENTS.md`, the system path in the table is relative to the
repository root, and `~` in the other two rows denotes the home directory. The system path starts
at the filesystem root and has the components `usr`, `lib` and `git-core`, in that order.

| Run | `git --version` | Exec path (repository- or home-relative) | Result |
| --- | --- | --- | --- |
| Focused test | `git version 2.43.0` | `../../../../usr/lib/git-core` | 1 passed |
| Focused test | `git version 2.56.1` | `~/Projects/amc-probes/git-2.56.1-build/install/libexec/git-core` | 1 passed |
| Codex suite | `git version 2.56.1` | `~/Projects/amc-probes/git-2.56.1-build/install/libexec/git-core` | 315 passed |

The Git executable in each reported exec path also returned the selected version.
The only Codex file changed from `4a20c3a` was `codex/tests/test_iteration.py` (SHA-256 `e499e4d6da284adcfa23ca2f9db841d06df57d47aa726f731b55281006031733`).
