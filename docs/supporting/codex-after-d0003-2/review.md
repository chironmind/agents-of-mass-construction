---
type: supporting
summary: B135 review decisions and regression evidence for the second d0003 Codex handover.
---

# B135 review and verification

The maintainer requested:

> Read docs/supporting/after-d0003/codex-handover-2.md and fix what it lists, under your own reviewed plan, in codex/ only, as it says. Commit on main with "Backlog: B135" in each message; nothing is pushed.

The [handover](../after-d0003/codex-handover-2.md) records the owner's three decisions. Local main started at `f26c12e`. The B133 check was already on that commit. The [plan](plan.md) covers the three leftovers and the two changes chosen by the owner.

The maintainer authorized the reviewer:

> Approve Claude review for B135. Send the scoped plan and implementation review packets to the logged-in Claude Code reviewer and continue. Commit locally on main and push nothing.

Each lap uses a fresh Claude Code process on the logged-in account, outside the checkout, with tools and MCP servers disabled, the model `claude-opus-5-5`, effort `xhigh` and the repository's structured review schema. Input and output hashes identify the retained packets.

All four baseline suites passed at `f26c12e`: common 154, Claude 96, Codex 372 and tools 39. Each ran with bytecode disabled and its own checker-allocated temp directory. The existing configured-lap test also passed individually against its frozen Claude-preferred receipt (`old-lap.log`).

## Controlled faults before implementation

In disposable copies of the baseline source, the ordinary preflight test passed with the configured Claude effort changed from `xhigh` to `high`. It also passed with an independently changed Codex effort and a synthetic server and profile admitting that effort. The budget preflight test passed with the same changed Codex effort. With the unused `qualified` attribute removed after fixture setup, that test instead failed while entering its own mock. The product calls `qualify` at this boundary. The script and first results are `preflight-faults.py` and `preflight-before.log` in `docs/supporting/temp/b135-20261210T195205Z-1/`.

## Plan review

On lap 1 Claude returned **ready with edits** with two minor findings. An absence-evidence test used an invalid preferred provider and a nonempty Claude admission, either of which could trigger the rejection. The revised plan gives that test a valid Codex basis with absence as its only fault. The second finding concerned stopped direct receipts. A stopped receipt naming Claude also needs rejection under each fallback policy. On lap 2 Claude marked both findings resolved and returned **ready**. The reviewed plan and summary are in `fdc8454`.

## Regression results

The implementation is `fcf3bdc`. Each row uses the same fault or requirement on both sides. The four product regression methods were replayed with the final test files over an archive of `f26c12e`.

| Item and check | Baseline | Fixed |
| --- | --- | --- |
| L-1. Change only the configured Claude effort to `high` | Ordinary preflight test accepted it | Fails at the synthetic call's expected Claude effort |
| L-1. Change only the selected Codex effort to `high`, with a matching synthetic profile and server | Ordinary preflight test accepted it | Fails at the recorded selected binding |
| L-2. Change the Codex qualification effort to `high` | Budget preflight test accepted it | Fails at the literal `qualify` call expectation |
| L-2. Remove the unused lookup attribute after setup | Budget test failed entering its obsolete mock | Budget test passes and covers qualification and the usage stop |
| L-3. Check the real preflight's private selection evidence | Manifest contained the unused null field | Field absent, with the existing path, candidate, native error and public privacy checks passing |
| D-1. Check a fresh configured lap naming Claude, with matching frontmatter, record length, record digest and recomputed receipt digest | Full lap checker accepted the pair | Full lap checker reports an invalid selection receipt |
| D-1. Attempt a stopped direct receipt naming Claude | Accepted under both fallback policies | Both policies reject the wrong preference |
| D-1. Disable only the check for absence evidence on a direct receipt | Old test accepted the injected fault | Revised test detects it |
| D-2. Check the observation's location and the operational lookup paragraph | Observation was inside the copied paragraph | Observation is in the host introduction, the template excludes it, and both lookup paragraphs match |

The controlled preflight runs are in `preflight-before.log` and `preflight-after.log`. The guard mutation is in `absence-fault-before.log` and `absence-fault-after.log`. The product regressions have per-method `red-*.log` and `green-*.log` files in the same evidence directory. The old fixture and its acceptance test were removed as requested. The verifier continues to accept a genuine configured Codex lap, and the untouched legacy receipts without a reviewer-choice field remain covered.

## Checks before implementation review

Four separate suites and all three original Codex brief commands passed on signed commit `fcf3bdc`. They ran with checker-allocated temp directories and bytecode disabled. The full suites passed 662 tests.

| Check | Result | Log |
| --- | --- | --- |
| Common | 154 passed in 4.523s | `final-common.log` |
| Claude | 96 passed in 0.988s | `final-claude.log` |
| Codex | 373 passed in 195.971s | `final-codex.log` |
| Tools | 39 passed in 3.959s | `final-tools.log` |
| Phase 1 brief | 1 passed in 0.003s and text ok | `final-brief1.log` |
| Phase 2 brief | 104 passed in 63.784s | `final-brief2.log` |
| Phase 3 brief | 27 passed in 12.235s | `final-brief3.log` |

## Implementation review

Claude returned **ready** on the first implementation lap with no findings. The review covered the scoped product diff at `fcf3bdc`, the relevant unchanged source boundaries, the handover, plan, regression evidence and suite results.

| Lap | Native Claude session | Packet SHA-256 | Reply SHA-256 | Verdict |
| --- | --- | --- | --- | --- |
| plan1 | `85188873-8366-4bc8-bf87-e72d7baacd13` | `9a431fbe47bf3a9fcfcb64f4aa253f674adf7c664283e405d5a6c0245aa8b687` | `9bbdb584fd62a71e146a97ff02eed5211e7b53bf6f095263664ca7baeb410afb` | ready with edits |
| plan2 | `46491ac0-adfd-476f-9e59-15643bc28a70` | `c85dc6dfc9d3bda3f3f27f0ff3e84dc42600ed233b60b2e9bd2659f7875f0a1e` | `0a3dc12eda36421c48db459a3e5298ad3a0cc50eadcb5c4eb31a663b1c21037f` | ready |
| impl1 | `87f5dee8-b21a-434f-9d60-2e3b2209d66a` | `3ca26e424434629ad07b7f7505a5e60a900a8a0ce2ade37fc734a49077d89867` | `5a618ecfcc72ecf553b780f4c079b2bcbd6778eb9357f418193261143018c079` | ready |

## Handoff

The final commit removes only B135 from the work lists. The backlog and roadmap both match their contents before B135 was added at `f26c12e`. B134 returns to roadmap item 1. The backlog check reported 95 entries and zero errors. All product changes are under `codex/`.

The handover author still checks the commits and reruns the four suites before release planning. B135 requires no new charter or root-guide wording. All commits are local.
