---
type: handoff
summary: RC2 qualification attempt 2 at 42fdc224. N1, N2 and N3 passed. N4 did not demonstrate `running`, because the app-server exited about 50 ms after its helper's SIGTERM; replacement and a single fresh lap followed. The batch stopped for root's triage, and N5, N6 and N7 were not run.
status: stopped-for-triage
---

# RC2 native qualification, attempt 2: result

The details are in [validation.json](validation.json) and [cases.json](cases.json). Raw streams stay private, listed by sha256 in `<private>/private-manifest.txt` (105 files).

## Before any model call

- All 10 product hashes in `fixture-correction/implementation-validation.json` equal the working tree and HEAD (`42fdc224`).
- The driver equals the earlier one except for its paths.

## Cases

| Case | Result | Facts |
|---|---|---|
| N1 | **PASS** | `qualified …32770e6d….json`; receipt sha256 `ea2ecee6…`, committed in the fixture as `bff2873`. 7 distinct threads, matching the 7 new rollouts, with no independent problem on any thread. Each thread showed the same sealed 10 tools (`f6aebfc1…`), `thread.environments` `[]`, only allowlisted items, complete history, unchanged rollout bytes, every window 475,000 and `config/read` at 500,000. Q1 was ready in all six cases; Q2 found exactly the two BLOCKING defects. |
| N2 | **PASS** | The 209,974-byte packet went out as two acknowledgement turns of 160,000 and 62,099 request bytes. Every admission record matches the native counters. The largest aggregate was 236,896 and the largest context check 425,178. Every `turn_context` named `gpt-6-astra` at `xhigh`. The seal and recheck passed. The lap was recorded once with its sidecar; the reply found both defects. |
| N3 | **PASS** | A new directory and thread, with `--previous` `lap-1.md` and the fix diff. The carried `L1-1` and `L1-2` were both RESOLVED, no finding is open, and the sidecar was written. |
| N4 | **NOT PASSED** | See below. |
| N5–N7 | NOT RUN | The batch stopped for triage. |

## N4, exactly

1. **The kill.** At 9.04 s, ack-1 had completed and ack-2's turn id was persisted, so ack-2 was in flight. Only the driver's own helper got SIGTERM, and it exited with −15.
2. **The process group ended on its own.** The attempt's app-server group was gone by 9.09 s. It was not alive when the rerun started at 9.07 s. So `codex-review` had nothing live to report and printed no `running`. The plan's "prints `running` while the processes live" was not demonstrated at this kill point.
3. **Replacement.** The rerun marked the old attempt `replaceable`. It made no native call on that thread, whose rollout was unchanged after its processes ended. The same invocation then launched one fresh attempt and printed `ok`. The only new rollout was the fresh attempt's own. Because the product replaces and launches in one invocation, a separate "replaceable with no new rollout file" step can't be observed through the CLI.
4. **The fresh attempt.** It recorded lap 1 once (ready). A further dispatch printed `FAIL lap already recorded` with no native call. The fresh thread had no independent problems.

No case was repeated or retried.

## Not changed

- `docs/supporting/claude-reviewer-continuity/rc2-native-qualification.json` is still attempt 1's FAIL.
- `claude/AGENTS.md` is unchanged.
- No product file changed.
- Nothing in the AMC checkout was committed or staged.

## Usage

10 of the 12 permitted native threads were used. The gates read Codex weekly at 54–55%.

## For root

N4's `running` clause needs your triage. At this binding, the app-server ends when its client dies, so no process outlives the helper.

If you accept N4's evidence, or adjust the case without a product change, the binding is unchanged. N5 (1 thread), N6 and N7 can then continue at the same binding and in the same fixture.
