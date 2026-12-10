---
type: supporting
summary: Source, independent reviews and verification of the B133 fixes requested after d0003.
---

# B133 review and verification

## Authority

The maintainer asked:

> Read docs/supporting/after-d0003/codex-handover.md and fix the gaps it lists, under your own reviewed plan,
> in codex/ only, as it says. Commit on main with "Backlog: B133" in each message; nothing is pushed.

The handover reserves P2-1 and B134 and specifies the supporting records and final backlog/roadmap edits. See the [owner decisions](../after-d0003/read-in.md) and [reviewed plan](plan.md).

The maintainer selected “Approve Claude review for B133” in response to:

> May I send the B133 handover, plan, relevant source and test excerpts, scoped diff, and test results to the logged-in Claude Code reviewer for plan and implementation review? The previous approval covered d0003 phase 3.

Each review used a fresh, tool-free Claude Code 2.1.341 process outside Git, model `claude-opus-5-5`, effort `xhigh`, empty MCP configuration and the repository's structured review schema. Logs and packet digests below refer to the ignored evidence folder `docs/supporting/temp/b133-20261210T150207Z-1/`.

## Plan review

1. **Ready with edits.** The reviewer asked for an explicit default continuity failure on absence and measured stops, a fails-before check for removal of the unused lookup arguments, a frozen historical lap independent of the new code, the measured-stop cases specifically in `CodexReviewerChoice`, and a charter/guide handoff. All five were added to the plan.
2. **Ready with edits.** All five earlier findings were resolved. The reviewer asked to distinguish fixture production from implementation, to test a stop at the second synthetic lap and both fallback policies, and to pin the observed version-specific cache cleanup in each document. The revised plan covers each.
3. **Ready.** All three findings resolved. The signed plan and summary are in `7c4839c`.

## Regression evidence

The unchanged handover baseline `5bec6c3` passed all four suites (common 154, Claude 96, Codex 363, tools 39). New tests against the unchanged sources reproduced the gaps (`red-final-tests.log`). The signature check failed on the two test-only arguments. Both default stop policies returned the wrong continuity state, a later stop lost the usage diagnostic, and absence failed to surface the binding/version error. The preflight tests detected the unlocked cache shortcut and missing explicit binding. The direct lap had the wrong preference, fallback had the wrong announcement, the package still needed the Claude asset, and both guide checks lacked the handover facts.

Changes limited to test coverage used controlled faults. The old tests accepted each fault in the following table. Each strengthened test detected it; the actual implementation passes. See `mutations-baseline.log`, `mutations-green.log` and `binding-mutation-{baseline,green}.log`.

| Controlled change in a disposable fixture | Contract pinned |
| --- | --- |
| Put the recommendation on `always` | Exact `fallback (Recommended)` label |
| Reject an unrelated key | Diagnostic names the refused `codex_reviewer` key |
| Admit a matching synthetic fallback model profile at `high` | The brief's literal default `gpt-6.1-sol` / `xhigh` |
| Mishandle a Claude-only stop with Codex available | `usage-only` dispatches Codex and `never` stops |
| Add a second branch named `claude-package` or an unexpected destination tag | Entire destination ref set before and after reruns and changes |
| Change a single word in only the host's lookup paragraph | Both copies match after whitespace normalization |

The frozen configured lap and metadata under `codex/tests/fixtures/pre-b133-configured/` came from the actual pre-change recorder and a synthetic native response. Only the test's qualification resume command was supplied as a repo-relative command before recording. The original pair verifies byte-for-byte with the new verifier. Its Markdown and JSON SHA-256 digests are `657ec9756048781d52655832fca0e6ef21d8520727f85e8f85fec86de2711004` and `c624044236d8a89ceb7c02299e6997df41eaedaeca98a8eabe9036dcae5179e0`. New configured laps use the Codex preference, and true fallback laps continue to name Claude.

## Cache update and package

On 2026-12-10, `codex-cli 0.175.0` used a disposable home with a Git marketplace mapped entirely to a local fixture and `GIT_ALLOW_PROTOCOL=file`. After `codex plugin marketplace add <fixture>` and `codex plugin add amc@b133-fixture --json`, the returned cache directory ended in `amc/1.0.0` and existed. A local commit changed the fixture plugin to 2.0.0. After `codex plugin marketplace upgrade b133-fixture --json` and `codex plugin list --json`, the installed version was 2.0.0 and the 1.0.0 directory was absent. Another add returned the 2.0.0 directory. This records the combined upgrade/list observation without attributing deletion to an individual command. The probe script and output are `cache-update.py` and `cache-update.log`.

The signed implementation `3849ac0` carries a Codex-owned copy of the existing project artwork at `codex/assets/amc.png`. The checkout, installed and committed-tree layouts use it directly. An independent release rehearsal built the commit twice in a disposable bare repository. Both builds produced the same signed package commit `947cda314b9ddde2e9ec4205dbbab41aaf5ff964` with exactly `refs/heads/codex-package`. All 100 payload hashes, the checkout and exported identities, and the source ref snapshot matched. Package identity was `f1fd46b3c52f96baf2a8b269d0c2a41ca85a84100df31fc5082c45e750e31b1b`; the icon hash was `03e906c7b3bb9ffb754088ae4f5948eb2673d20669a3b64ea45f3bf6b85dc768`. Evidence is in `package.log`.

## Signed implementation checks

Every suite ran in its own process with bytecode disabled and a checker-allocated repository temp directory. Before implementation review, the signed candidate passed all four suites and all three original Codex brief commands.

| Check | Result | Retained log |
| --- | --- | --- |
| Common | 154 tests in 3.005s, OK | `signed-common.log` |
| Claude | 96 tests in 0.818s, OK | `signed-claude.log` |
| Codex | 371 tests in 200.001s, OK | `signed-codex.log` |
| Tools | 39 tests in 2.968s, OK | `signed-tools.log` |
| Phase 1 brief | 1 test in 0.002s, OK and text ok | `signed-brief1.log` |
| Phase 2 brief | 102 tests in 66.024s, OK | `signed-brief2.log` |
| Phase 3 brief | 27 tests in 7.050s, OK | `signed-brief3.log` |

Whitespace and tracked-file leak checks passed. The package-builder rehearsal and the seven controlled fault checks above also passed.

## Review packet provenance

| Lap | Session | Input SHA-256 | Result SHA-256 | Verdict |
| --- | --- | --- | --- | --- |
| plan1 | `63c0e4a6-c288-4185-a5cf-6240b9d27a16` | `9880f05248d81446b24e61e3f5132deb466a71f27560aabc7cc49dfdc2f2d79f` | `d8c788a778b181e30b0811a7f7be6ec025a631b762339a5decc77d66d6df3d40` | ready with edits |
| plan2 | `f3b49b51-a53a-4395-a265-602f3e3e42f6` | `cfb49ab1ddd17c3e96f5ccdd869e7fa29a8ba5a3a4a7638c23aaec1dd0bf85ab` | `151f4e3a830d4968e8c620d01370ce5c860c609ecce602b617c3c10b33f0c17f` | ready with edits |
| plan3 | `8e328fcf-d1ff-48ce-ace2-0b23d2c94dd3` | `203c819ef43fedd9a86b5ad6756888e72e430671bba35f238f6a0b0043f5687b` | `00cf87516b6c4a248cecf4570773cb58d06b4c8b980613c53a3df17cd8008f89` | ready |
| impl1 | `62695ae8-50b3-4378-b58c-009b34d074b8` | `f64355fe4fe2cfe6fefeb7811e133f85b7cec9a026a0f8d6542b4f803853d94e` | `354349372a4e7fa4924b97cf309c6c8ff9586aa5afee377a832c0a9c7b087e44` | not ready |
| impl2 | `3195de75-8189-4507-b822-3fbfd8137aee` | `09e70788d52b9830c3df6ae43efa35e2071a844ad0cdc50c2c259e3b12374688` | `f8335b451317351337ef50dce449a603709eb7405737f784eb362f66d8bf2358` | ready |

## Implementation review

Claude marked the first implementation **not ready**. Commit `24c4fb6` addresses the three findings.

- **Mixed PATH and fallback.** The review raised a blocking concern that a missing absolute candidate combined with an unresolved relative or empty PATH entry would incorrectly select Codex or stop. The original diff omitted the unchanged early return in `executable_availability`. The lookup returned `indeterminate` before the version probe. The production selector retained Claude and recorded no absence reason in all four combinations of path and fallback policy. The new regression test checks those four outcomes. Deleting the early return only in a disposable process made the test catch all four. The second packet includes the complete helper and selector from both commits. See `mixed-path.log` and `guard-mutation.log`.
- **Local installation in the offerings table.** Dropping “local” from the Limit cell still passed the original test because the row label also mentioned it. The test now requires “local build” and the three publication facts in the Limit cell. The same fault passes the old test and fails the corrected one. See `offer-cell-before.log` and `offer-cell-after.log`.
- **Lookup working directory.** The host guide now describes the actual condition. The invocation working directory is unknown when the probe runs, so unresolved relative and empty PATH entries leave a miss indeterminate. The documentation check failed on the old sentence and passed after correction. See `guide-cwd-red.log` and `guide-cwd-green.log`.

On lap 2 Claude returned **ready**, marked all three findings resolved, and reported no new findings. The reviewer confirmed that the original mixed-PATH concern arose from the omitted context.

## Checks before re-review

Every check ran on signed commit `24c4fb6`. The four suite processes passed 661 tests in total. The three original brief commands passed independently.

| Check | Result | Log |
| --- | --- | --- |
| Common | 154 passed | `final-common.log` |
| Claude | 96 passed | `final-claude.log` |
| Codex | 372 passed | `final-codex.log` |
| Tools | 39 passed | `final-tools.log` |
| Phase 1 brief | 1 passed and text ok | `final-brief1.log` |
| Phase 2 brief | 103 passed | `final-brief2.log` |
| Phase 3 brief | 27 passed | `final-brief3.log` |

Two builds from the corrected signed source produced the same signed commit `963086cf97b20987910bbbc725c664b2abb1de83` in the disposable destination. Its only ref was `refs/heads/codex-package`. All 100 file hashes matched, both layouts had package identity `c4010a15f1a8b8b5b986f59bd6a02e223e69e7b436e1cf7afd00acda1d91cc47`, and the source refs were unchanged. See `final-package.log`.

## Handoff

The closing commit removes B133 from both work lists. The remaining roadmap items keep their order, with B134 first. The backlog check reported 95 entries and zero errors. Product edits are confined to `codex/`. B133 requires no new charter or root-guide wording. The maintainer owns the earlier publication wording under B134.

The Claude session that wrote the handover still checks these commits and reruns the four suites before release planning, as the handover requests. All B133 commits and package rehearsals were local.
