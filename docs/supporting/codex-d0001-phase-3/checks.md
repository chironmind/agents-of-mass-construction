---
type: log
summary: Native checker results and regression evidence for phase 3 Codex handoff 1.
---

# Checks

## Revised plan

Native Codex checker `phase3_checker` checked the revised plan before Claude lap 2. The first lap used local source, branch and baseline-search checks. The revised no-unexpected-question assertion reproduced the unwanted adoption question at `c6ebf8de` in the guided-thread test.

> Checker verdict: pass. The current plan resolves L1-1 through L1-5 at the design level. It expires active and parked legacy questions before the dirty-record exemption, preserves answers, and tests unanswered dirty recovery. It verifies both dynamic tools, independent threads, and refusal of paused outcomes with dirty work or a held lock. It supplies the checker severity definitions, calls for searches covering all removed symbols and status consumers, and now explicitly assigns checks before each review and on fixes, with lap-limit handling and truthful first-lap history. I reproduced S3 (8 lines/5 files), S4 (39/11), and all seven handoff baseline counts at c6ebf8de. Limits: read-only plan and source check; no suite, implementation, native dispatch or post-row-8 result verified. No open notes.

## Plan lap 2 corrections

The plan frontmatter, local links, whitespace and final newline passed. The native checker returned the following on the two corrected hunks.

> **Pass.** Both lap-2 findings are resolved in the plan.
>
> - **L2-1 [minor] resolved.** Step 1 retains all four stage-end instructions, including at a saved stop, and requires the guided-thread test to check the prompt.
> - **L2-2 [minor] resolved.** Step 5 requires verbatim checker records with evidence and limits, fixes for every note, send-back before review on a blocking note, and one concrete user decision at the send-back limit. Each fix must pass its applicable checks and a checker must read its diff before the next lap.
>
> The two diff hunks match the current plan. This read-only recheck covered those hunks only. No suite ran.

## Implementation

The native checker gave this note on the working tree.

> One minor checker note so far. G1-1 [minor] codex/scripts/amc_rpc.py:15 — removing the sole raise from amc_run.py leaves the RequestRefused type and AppServer.pump's nonfatal exception branch at :79 orphaned. Git grep at c6ebf8de shows only the class, catch, import and adoption-stop raise; the working tree has only the class and catch. Remove the adoption-only type and catch, keep normal exception reporting/re-raising, and include RequestRefused in the leftover search. I am finishing the remaining read-only checks.

The first implementation suite exposed a test-helper error in `References.test_every_section_reference_resolves`. It stripped the explicit common root and opened the Codex addendum, which lacks the common charter's Review heading. The isolated test reproduced the same failure. After correcting resolution for explicit roots, 16 focused tests passed, including both charter paths, the controller and RPC paths. A separate run passed all 41 historical-lap, reviewer-session and progress-page tests.

> **Pass. G1-1 [minor] resolved.** The RPC fix removes the orphaned `RequestRefused` class and catch. A repository search found no remaining Codex references. The ordinary handler still sends the error response and re-raises the exception. The host-layer test now resolves explicit common and plugin paths to their respective charters.
>
> I checked the implementation and tests against the approved plan and handoff. S3 returned zero matches. S4 returned exactly the 16 retained fixture lines in eight files. All seven narrower counts matched, and `git diff --check` passed. No checker notes remain open.
>
> This was a read-only working-tree check. I did not run suites or dispatch a native stage. The full Codex suite and final-commit verification remain separate gates.

The initial 288-test run also reported `Qualification binding changed during probes` while the RPC source was being corrected. The qualification binds the package's source hash before and after the probe. The full rerun used fixed source bytes.

On fixed source, `python3 -m unittest discover -s codex/tests` passed 288 tests in 165.313s. The baseline had 299 tests. The deleted module contained 17 tests for retired behavior and six regression tests were added. S3 found zero matches. S4 matched the same 16 fixture lines as the base in the eight named files. The seven item 6 counts were 4, 0, 2, 0, 0, 0 and 0. The broader retired-name search also returned no matches. The builder retained its required report field. Patch whitespace passed.

## Implementation lap 1 corrections

The new regression ran with the controller from `f488ce14` against a valid edited deliverable index. Both the same-branch plan question and the intake question on a switched branch raised `Deliverable index must be committed and unchanged before mutation`. With the corrected controller those questions reached the user, the replies bound the edited index hash, and the host permission requests succeeded on their own user answers. The existing wrong-deliverable test still refused all five question and permission methods on a branch switch. Both focused tests passed.

At `f488ce14` the builder's fixed ending existed, but the body omitted both the final-message requirement and the instruction to list a disputed or unapplied correction on its `unsettled:` line. Both instructions now appear, and the report template matches the original phase base byte for byte.

> **Pass. Both findings are resolved.**
>
> - **L1-1 [blocking] resolved.** The controller records the branch at stage start and checks the deliverable pin after a non-intake branch change. The regression tests cover questions and permissions with an edited index during intake and on the same branch, plus refusal after switching to a different deliverable.
> - **L1-2 [minor] resolved.** The builder’s final message is explicitly its report. Unapplied or disputed corrections must identify the finding or failed command on `unsettled:`. I verified the fixed reply block matches the phase base exactly.
>
> I checked the three-file diff and traced the affected paths. I did not rerun tests. The full suite was still underway when this check began.

The corrected implementation passed all 289 Codex tests in 155.579s. S3, S4, all seven item 6 counts, the broader retired-name search and patch whitespace passed. The two occurrences of `unsettled:` in the builder now document the same required final-report field.
