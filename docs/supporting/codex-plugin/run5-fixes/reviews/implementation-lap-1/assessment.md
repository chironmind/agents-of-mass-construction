---
type: log
summary: All ten implementation-lap-1 findings addressed; final source requalified before lap 2.
status: addressed; awaiting independent verification
---

| Finding | Disposition |
|---|---|
| 1, execution records left dirty between laps | Host and lap procedures now commit the exact safe attempt records with every lap, before the next builder/review. Failed attempts and preflight save their records in a blocker checkpoint before reporting a stop. Regression commits failed/successful attempts and starts the next clean-tree review. |
| 2, alternate Git booleans | Signing lookup uses `git config --type=bool`; the missing-signing test configures `yes` and verifies that signing is required. |
| 3, preflight loses reviewer diagnostic/path | ReviewFailure carries the safe category, exact attempt directory and record; preflight returns all three. A real fake stdout-only DNS failure tests propagation through preflight. |
| 4, reviewed text misclassified as transport error | Transport categories inspect stderr and the final error result only. Zero-exit validation failures use a fixed validation/preparation category. A wrong-model response containing ENOTFOUND in assistant text cannot produce a DNS category. |
| 5, controller hides account diagnostics | Controller tool and stage start use refresh_from_server, persist the refresh result and expose stderr evidence. A missing/unconnected server remains explicitly unverified. Regression checks the dynamic-tool response. |
| 6, hard-coded transition version | Handoff provenance reads plugin.json's version. Existing real-Git transition tests pass. |
| 7, live qualification predates some edits | qualification-review-fixes.json reruns the synthetic preflight and actual native sandbox probe on the final revised source and records all 74 package hashes. Earlier qualification is retained as historical evidence. |
| 8, risk-data scope unclear | scope-after-review-fixes.json explicitly classifies the pre-existing run-5 risk row; risk-row-baseline-evidence.json records native status observations before fix-plan review (including 16:31 UTC). Root AGENTS.md requires this post-run audit row. No changes to that file were made during implementation. |
| 9, reviewed branch/revision missing | Prepared manifest now records reviewed_branch and reviewed_head separately from root/owner and optional diff revisions. Success regression verifies both. |
| 10, demo bootstrap sequence | README requires the owner to commit the exclude_archives sidecar choice while the archive is readable, before enabling the deny profile or initializing under it. A one-key sidecar can use package defaults. |

The new account-failure test exposed unclosed app-server pipe ResourceWarnings. The reader
now closes stdout on EOF, and close() closes stdin and joins the reader; the subsequent
136-test run passes without those warnings. This additional fix is included for lap-2 review.

Validation: tests-review-fixes-2.log (136 passed), qualification-review-fixes.json
(preflight passed; actual sandbox passed), and git diff --check. The earlier failed test
exposed an existing test that called the usage tool before a server was attached; that
case is now explicitly unverified instead of silently swallowed. Failed logs remain saved.
