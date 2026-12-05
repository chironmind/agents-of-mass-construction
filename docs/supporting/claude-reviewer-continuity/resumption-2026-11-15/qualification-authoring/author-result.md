N1 failed natively, so RC2 step 8 stopped there. Nothing is qualified, no receipt was written, and N2–N6 were not run. I did not correct the product, weaken a check or retry. `claude/AGENTS.md` is unchanged, because the facts entry is only allowed after a successful qualification.

## Case results

| Case | Result |
|---|---|
| **N1** | **FAIL.** `codex-qualify` exited 1 after 115.6 s with `FAIL hex: native input growth 2,101 exceeds serialized byte growth`. |
| N2 | Not run; it needs a qualified receipt. The dispatch printed `unqualified: no qualification receipt for this binding` and launched nothing: no attempt, no rollout file, no reviewer directory. |
| N3–N5 | Not run; the native batch stopped at N1. |
| N6 | Not run. It needs a qualified receipt for the candidate; without one the unchanged candidate is already unqualified, so a changed copy can't show anything. |
| N7 | Partial, not passed. `usage --json` counts all 7 qualification threads exactly once under `unattributed`, with no laps. Lap and interrupted-attempt threads don't exist to check. |

## The failed requirement

It is plan §6.9 Q1's third proof, "across cases, native input growth ≤ serialized byte growth", as checked at `claude/scripts/amc_codex_review.py:1190`. The check compares each case's final-turn input tokens minus the baseline's against its total request bytes minus the baseline's.

- **Hex fails:** input grew 2,101 tokens over the baseline, but request bytes grew only 1,200.
- **The other four pass:** prose (−82 vs 583), code (807 vs 2,672), Unicode (481 vs 1,708) and structured (1,731 vs 4,291).
- **Model output doesn't explain it:** carried output differed by −14 tokens.
- **The content does:** hex costs 0.482 tokens per acknowledgement byte, the baseline 0.235. JSON escaping also inflates the baseline's request bytes.

Everything else held on all 7 threads:
- **Per-request bound:** input ≤ P + B held on every turn (minimum margin 579 tokens).
- **Host input:** the first-turn input was 9,162 tokens, under 64,000.
- **Peak:** peak input plus the 192,000 output and host reserves stays under 475,000.
- **Replies:** the six Q1 cases returned ready with no findings, and Q2 found exactly the two BLOCKING defects (`sum.py`, `even.py`).
- **Boundary:**
  - one sealed record of the same 10 tools as O1/O2 (`f6aebfc1…`);
  - `thread.environments` `[]`;
  - only user, agent and reasoning items;
  - no server request or compaction;
  - complete history, with rollout bytes unchanged after exit;
  - every window 475,000 and `config/read` at 500,000;
  - empty reviewer directories.

Whether the plan's wording or the product's check gets corrected is for you to decide. Rerunning the same fixtures would fail the same way.

## Source binding

- **Candidate:** `8d0fbf55`, checked at HEAD `72201619`. The `claude/` tree `8a9c50a3` is identical in both, and all 10 product hashes match `implementation-validation.json`.
- **Modules:** `amc_codex_review.py` `756f7182…`, `amc_codex_rpc.py` `d9e0e252…`.
- **Native:** codex-cli 0.167.2, user agent `amc_claude_review/0.167.2`, Claude Code 2.1.325. The protocol schema manifest `23849d82…` equals O1's and O2's.
- **Binding hashes:** the pre-launch binding is `0f019255…`. Rebuilt with what the threads observed it is `c3538e26…`, though no receipt exists.

## Commands actually run

All were run from the fixture, with `--host <amc>/claude`:
- `budget --codex-laps 7`: `ok`. Codex weekly was 52%, and 52 + 7 + 3 = 62 < 95.
- `codex-qualify`: the failure above. These were the only 7 model threads, about 296,504 tokens; the weekly reading was still 52% afterwards.
- `codex-review` for the would-be N2 lap: `unqualified:`.
- `usage --json`: the partial N7 above.

I did not rerun the three test suites; the product bytes are identical to the step-7 validation (483 tests).

## Remaining blockers

1. **N1 needs a scoped correction from you, and then a new signed candidate.** After that, all of N1–N7 must rerun from the start: 12 threads, gated per batch.
2. **N2–N7 cannot run until there is a qualified receipt.**
3. **The independent code reviews should wait for a passing qualification.**

The record notes that the `CODEX_*` variables inherited from the root orchestrator (names only, no values) reached the app-server environment. Their thread and session ids were correctly put on the forbidden-id list.

`docs/supporting/codex-usage-feedback/resumption-2026-11-15/handoff.md` and `resumption-2026-11-15/review-preparation/` changed during this session, but not by me. I left them alone, and I made no Git changes in the AMC checkout.

## Evidence

- **Public record:** `docs/supporting/claude-reviewer-continuity/rc2-native-qualification.json`, state `FAIL`, 23,088 bytes (under its 25,000 allowance), sha256 `625447d5…`.
- **Work scripts:** `native_cases.py`, `post_failure.py` and `build_record.py`, in `resumption-2026-11-15/qualification-authoring/`.
- **Private:** `docs/supporting/codex-usage-feedback/dump/rc2-native-qualification-2026-11-15/work/`, with logs, `n1-diagnosis.json` and `private-manifest.txt` (51 files, `61221847…`).
- **Fixture (kept):** `~/.local/share/amc/rc2-native-qualification-2026-11-15/fixture`. Its 7 attempt folders are under the fixture's ignored `docs/supporting/temp/amc-claude/`.
- **Reviewer directories:** 7, all empty, under `~/.local/share/amc/claude-edition-reviewer-cwd/`. They need to stay for usage attribution.
- **Native rollouts:** they stay in `~/.codex/sessions`; the record holds their hashes.
