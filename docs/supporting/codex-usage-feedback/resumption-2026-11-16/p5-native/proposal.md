---
type: log
summary: Concrete maintainer decision request and bounded plan for one current-source rerun of the Claude reviewer native self-test.
---

# P5 native self-test rerun proposal

## Decision still reserved

P5's approved plan records this as step 10's decision 3: after R5, the maintainer decides whether the reviewer's native self-test is rerun once. The Claude hand-back repeats that condition and says the reviewer script changed, so the RC2 qualification no longer covers the implementation. This packet prepares the exact request and runnable plan; it does not make that decision or authorize execution.

**Proposed decision for the maintainer:** authorize one run of the existing finite N1–N7 native self-test against the exact source and CLI binding in `source-binding.json`, using the path-only launcher and sequence in `runbook.md`. The hard ceiling is twelve new native model threads total: N1 seven, N2 one, N3 one, N4 two, N5 one, N6/N7 zero. No retry, replacement case, repeat, or implicit additional call. A failed/ambiguous case stops the campaign for review; it does not grant a retry. All account usage gates in the approved recipe remain mandatory.

The scope is the synthetic reviewer qualification only. The command uses the real production Claude-host `codex-review` and `codex-qualify` paths against an isolated synthetic project. It does not review or change product code, edit Claude-owned files, perform the P5 implementation, merge, publish, install, or claim cross-host qualification. The owner still controls this one rerun decision.

## Why rerun

The prior qualification was a PASS at `f08d6db7ffdd60313b9187d0f88699ca6fa1be52` with `amc_codex_review.py` bound to SHA256 `c9a0b4ee…`. P5 changed that reviewer module; current source is SHA256 `21c7f43d2f970ca815d6b9f03fab838d9b0e66577192f12532e4fb810046e4db`. The previous receipt is historical evidence for its own binding, not this current source. The current `amc_codex_rpc.py` is unchanged from the previous binding, but that does not cover the changed review module.

The existing approved RC2 recipe already exercises this exact fresh-review adapter route. `native_cases.py`, `n4_controlled.py`, and `build_record.py` are not changed. Since those scripts hard-code the prior fixture and in-repository private log location, `launch_native.py` only redirects those path globals into a new external fixture/work directory. It leaves the tested case logic, production CLI, model profile and gates unchanged. The qualification record builder is intentionally excluded: it validates the old transport-repair gate and writes the old canonical record, so it is unsafe to reuse for this new binding.

## Exact previous usage evidence

The prior structured qualification record lists 12 threads and native per-turn counters. Summing its 44 counter-bearing turn rows gives 1,128,073 input tokens, including 239,872 cached input tokens, plus 1,829 output tokens (1,129,902 total tokens by the recorded `input + output` field). This is an observed counter total, not a dollar-cost quote or a forecast. The prior maximum per-turn admission figures were 236,896 for `C+B+R+12,000` and 425,178 for `P+B+256,000`; each turn used the reported 475,000 context window and 600,000 admission ceiling. No dollar cost is recorded. The rerun must use the same profile and ceilings; no token estimate is invented.

## Source and execution binding

`source-binding.json` records the complete checkout commit observed while preparing this request, the exact relevant current source hashes, the unchanged prior qualifying source hashes, the existing driver hashes, and the installed Codex CLI entrypoint/version. Before every case the launcher checks those source/CLI bindings and refuses on drift. If any bound byte or the installed CLI changes before execution, stop and prepare a new decision request rather than silently using a different candidate.

The existing raw result, old fixture and archived earlier receipts remain untouched. The new fixture and private case logs are placed under `~/Projects/amc-probes/p5-native-rerun-2026-11-16-00bd4502/`; no probe data is written to `/tmp` or into the checkout. The launcher sets `PYTHONDONTWRITEBYTECODE=1` and an external `TMPDIR`, but preserves inherited `CODEX_*` identity variables as the existing recipe requires.
