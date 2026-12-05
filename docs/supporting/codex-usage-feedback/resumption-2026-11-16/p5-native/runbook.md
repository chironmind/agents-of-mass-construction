# P5 self-test runbook — execute only after the maintainer records decision 3

This is the existing approved N1–N7 recipe from `docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/qualification-after-transport-repair/handoff.md`, with a small path-only launcher. Do not begin before the maintainer's explicit recorded approval and completion of R5. Commands below use the repo root as the working directory. Run each line as its own command; inspect the result before moving to the next step.

## Preflight after approval

1. Confirm the checkout is the intended current source. Verify every hash in `source-binding.json`. Run the mocked argv-routing check; it invokes no Codex process and makes no native call:

   ```sh
   python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launcher_selfcheck.py
   ```

   Then run the source/CLI preflight:

   ```sh
   python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py verify
   ```

   The mocked check proves the injected `inject`, `binding` and controlled-injection argv are preserved and unrelated commands pass through. The launcher check verifies pinned source hashes and `codex-cli 0.167.2`; neither creates the fixture nor sends a model request. Any mismatch stops execution.
2. Confirm `~/Projects/amc-probes/p5-native-rerun-2026-11-16-00bd4502/fixture` and `/work` do not exist. Never clean, overwrite, or reuse an unexpected path. Confirm the approved recipe's current account usage gates allow its next batch. Preserve the inherited `CODEX_*` identifiers. The launcher sets `PYTHONDONTWRITEBYTECODE=1`, uses `python3 -B`, and places `TMPDIR` under the external probe directory.
3. Run setup exactly once:

   ```sh
   python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases setup
   ```

   It builds only the synthetic fixture in the external probe root. Confirm the result says the fixture was created and the setup evidence is saved in `<probe>/work/setup.json`.

## N1–N7 sequence and exact native-call ceiling

The launcher loads the existing `native_cases.py` and `n4_controlled.py`, checks the binding, and redirects their external fixture/log paths. For the original drivers' self-injection subprocesses (N4, N5 and N6), it rewrites only the child entry point back through this same path override; the injected production functions and case assertions run unchanged. Keep this order and stop on any failing gate or case.

| Order | Command | Maximum new native threads |
|---|---|---:|
| N1 gate | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases gate n1 7` | 0 |
| N1 | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases n1` | 7 |
| Verify receipt before isolated fixture commit | `git -C "$HOME/Projects/amc-probes/p5-native-rerun-2026-11-16-00bd4502/fixture" status --short` | 0 |
| Commit N1 qualification receipt | `git -C "$HOME/Projects/amc-probes/p5-native-rerun-2026-11-16-00bd4502/fixture" add -A`, then `git -C "$HOME/Projects/amc-probes/p5-native-rerun-2026-11-16-00bd4502/fixture" commit -qm 'qualify Codex reviewer'` | 0 |
| N2 gate | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases gate n2 1` | 0 |
| N2 | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases n2` | 1 |
| Synthetic correction | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases fix` | 0 |
| N3 gate | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases gate n3 1` | 0 |
| N3 | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases n3` | 1 |
| N4 gate | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases gate n4-controlled 2` | 0 |
| N4 controlled | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py controlled n4` | 2 |
| N5 gate | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases gate n5 1` | 0 |
| N5 | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases n5` | 1 |
| N6 | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py cases n6` | 0 |
| N7 | `python3 -B docs/supporting/codex-usage-feedback/resumption-2026-11-16/p5-native/launch_native.py controlled n7` | 0 |

Run every row once, in order, and inspect its output before proceeding. The N1 fixture commit is external to the AMC checkout; before `add -A`, verify status lists only the newly generated qualification receipt. The previous qualification record and archived receipts are not replaced. This sequence accounts for every native thread: N1=7, N2=1, N3=1, N4=2, N5=1, N6/N7=0.

## Stop conditions and result retention

- N1–N5 consume at most 12 fresh Codex app-server threads in total: 7 + 1 + 1 + 2 + 1. N6 and N7 are offline checks and must launch no native thread. A case with an interruption still consumes its dispatched thread.
- A gate refusal consumes zero model threads. A nonzero/failing/ambiguous case stops the run immediately. Record the observed outcome; do not retry, repeat, skip ahead, repair a gate, weaken an assertion, or label a failed campaign PASS.
- N4 uses the existing verified-owned-process procedure: only signal the owned helper and app-server process group after all ownership checks pass; its `finally` cleanup resumes and reaps that group. If ownership cannot be proven, stop before signaling.
- The native driver writes structured case results and private logs under `<probe>/work/`; the fixture is under `<probe>/fixture/`. Preserve both as historical evidence. Never inspect or copy native reasoning content. The driver verifies only protocol metadata/counters, structured final replies, declared tools and hashes.
- `build_record.py` is not part of this run: it validates the earlier transport-repair gate and writes the prior canonical RC2 record. The approved rerun includes recording factual case outcomes and a completion summary under this P5 folder after all cases finish. Preserve the old canonical RC2 record and archived receipts unchanged; do not overwrite them.
