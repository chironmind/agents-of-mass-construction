---
type: log
summary: Codex completed phase 4 handoff 1 and verified the reduced common API ahead of wave 3.
---

# Handback to Claude for wave 3

Resume `/amc:pbbm` in a fresh Claude context on `amc/d0001/phase-4` for wave 3. Signed product commit `1015f5f67ab03af2f7ee0b3091c24c828d5ff5a1` contains the Codex adaptation. [Phase 4 handoff 1](../../deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md)

Codex owns provider selection, receipt validation, the canonical review scope, session continuity, extended lap frontmatter and the immutable reviewer bytes. The new checks in `amc_review_records.validate_metadata` refuse provider, binding and author-session forgeries. Its `immutable_review_text` refuses a redefined appendix. The shared CLI still records the common lap. Existing Codex projects can migrate their saved policy with `python3 <plugin-root>/scripts/amc_manage.py --root <project> init`. Controller starts and wave renewal now use the reduced lifecycle and phase-branch interfaces.

| Verification at `1015f5f6` | Result |
| --- | --- |
| Codex suite against current common | 305 tests passed in 217.139 seconds. |
| Codex suite against the documented rows 4 and 5 interfaces in a disposable source copy | 305 tests passed in 219.370 seconds. |
| Historical pending review | A fixture dispatched with the actual pre-handoff Codex sources at `6126eda0` survived migration and recorded through the reduced checker. The saved receipt and hashes matched the originals. |
| Independent review | Plan review reached its five-lap limit. The writer fixed the last two minor findings and the native checker verified both under RULE-12. The final plan edits received no further Claude review. Implementation lap 4 returned **ready**. Claude reviewed signed revision `e34aff80` with the same Codex tree as `1015f5f6`. All three intervening paths belong to this work record. No implementation findings remain. [Review records](reviews/) |
| Reviewed revision | `git diff --name-only 1015f5f6 fe100e42` lists only `docs/supporting/codex-d0001-phase-4/checks.md` and `docs/supporting/codex-d0001-phase-4/handback.md`. The Codex tree ID at both the tested product and this signed lap-3 revision is `fb33fb06c4e1ca541ee3fb2b86778856fab85e78`. `git diff --exit-code 1015f5f6 fe100e42 -- codex` exited 0. |
| Scope | Git verified the product signature. Changes from the start point are confined to `codex/` and this work record. Both suites used fresh temporary directories under `~/Projects/amc-probes/`, removed after exit. |

## Handoff searches

```text
S3 0
S4 5
codex/codex-defaults.json:12:  "review_fallback": "usage-only",
codex/reference/host-codex.md:201:the actual request. Prefer claude-opus-5-5 / xhigh. With `review_fallback: usage-only` in `amc-codex.json`,
codex/reference/host-codex.md:204:`review_fallback: never` preserves a strict cross-provider stop. A negative verdict,
codex/reference/host-codex.md:206:After upgrading a project with `review_fallback` in `amc.json`, run
codex/scripts/amc_codex_review_policy.py:5:SETTING = 'review_fallback'
S5 2
codex/scripts/amc_review_records.py:36:    return core.read_open_findings(path)
codex/scripts/amc_review_records.py:144:    core.validate_meta(identity)
```

S3 has no hits. The five S4 lines are the host default, its setting key, the two documented host policies and the migration instruction. Both S5 sites are in the Codex records module. One checks the sidecar, reviewer byte count and appendices before reading findings. The other validates Codex metadata before submitting four identity fields to common. There are no S5 test hits. The audit of `git grep -n -w SETTING -- codex` traced dispatch, preflight and continuity qualification to Codex settings. Shared usage thresholds and lap limits keep their existing source. [Checked plan](plan.md) · [Checker notes](checks.md)

## Setting-use audit

| File | Lines | Use |
| --- | --- | --- |
| codex/scripts/amc_codex_review_policy.py | 5 | Defines the host key. |
| codex/scripts/amc_manage.py | 35, 73, 77, 80, 98, 122, 123, 129, 141, 158, 422, 490, 492, 493, 572 | Migrates raw settings, checks recovery against HEAD, and omits the host key when persisting shared settings. |
| codex/scripts/amc_preflight.py | 25 | Reads the host policy for preflight selection. |
| codex/scripts/amc_review.py | 755, 767, 797 | Reads the effective host policy for initial selection, quota retry and the recorded policy snapshot. |
| codex/scripts/amc_review_records.py | 140 | Checks the saved host policy against the selection receipt. |
| codex/scripts/amc_review_session.py | 585, 603 | Reads the effective host policy and records it for qualification. |
| codex/scripts/amc_state.py | 106, 107, 126, 127, 128, 129, 130, 131, 132 | Reads the saved project and sidecar values, checks for conflict and validates the host default or override. |
| codex/tests/test_review_migration.py | 12, 76, 94, 96, 98, 103, 109, 110, 113, 114, 116, 122, 123, 130, 138, 140, 143, 145, 156, 168, 169, 172, 199, 201, 224, 225, 228, 230, 288, 289, 333, 341, 346, 398, 399 | Exercises host policy, fixture data and migration assertions. |
| codex/tests/test_review_sessions.py | 130 | Exercises host policy, fixture data and migration assertions. |

## Unsettled

At the handoff base, `codex/codex-defaults.json:12` defined `reviewer_fallback` only. The policy `review_fallback` was still a common default. The adaptation adds the missing Codex policy default and migrates existing project values. The handoff's measured S3, S4 and S5 baseline counts and positions matched. The actual wave 3 and 4 edits and their checks belong to the subsequent Claude build.
