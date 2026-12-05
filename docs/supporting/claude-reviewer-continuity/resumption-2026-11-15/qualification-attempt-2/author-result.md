Attempt 2 stopped at N4 for your triage: N1, N2 and N3 passed, N4 did not show `running`, and N5–N7 were not run. Before any model call I confirmed all 10 product hashes in the signed validation equal HEAD `42fdc224` and the working tree.

| Case | Result | What happened |
|---|---|---|
| N1 | PASS | `qualified …claude-edition-codex-32770e6d….json`, receipt sha256 `ea2ecee6…`, committed in the synthetic fixture as `bff2873`. 7 distinct threads, matching the 7 new rollouts, and my independent per-thread check found no problems. Each had the same sealed 10 tools (`f6aebfc1…`), `thread.environments` `[]`, no tool activity, complete history and window 475,000. Q1 was ready in all six cases; Q2 found exactly the two BLOCKING defects. |
| N2 | PASS | The 209,974-byte packet went out as two acknowledgement turns (160,000 and 62,099 request bytes). The admission records match the native counters: largest C+B+R+12,000 was 236,896 and largest P+B+256,000 was 425,178. Every `turn_context` named `gpt-6-astra` at `xhigh`, and `config/read` showed 500,000. The lap and sidecar were recorded once. |
| N3 | PASS | New directory and thread. Lap 1's `L1-1` and `L1-2` were carried and both resolved, nothing is open, and the sidecar was written. |
| N4 | **Not passed** | The `running` part wasn't demonstrated (details below). |
| N5–N7 | Not run | Stopped for triage. |

**N4.** I sent SIGTERM only to the driver's own helper, at 9.04 s, with ack-1 done and ack-2 in flight. The helper exited with −15.
- **No `running`:** the app-server's process group ended on its own by 9.09 s and was already gone when the rerun started at 9.07 s. With nothing alive, `codex-review` correctly printed no `running`. At this kill point the app-server dies with its client, so nothing outlives the helper.
- **Replacement:** the rerun marked the old attempt `replaceable` without touching its thread; that rollout stayed unchanged. The same command then launched one fresh attempt and printed `ok`, and the only new rollout was the fresh attempt's own.
- **Fresh attempt:** it recorded lap 1 once, and another dispatch printed `FAIL lap already recorded` with no native call.

Because the product replaces and relaunches in one command, "replaceable with no new rollout file" can't be shown as a separate step from the command line. I didn't repeat or retry the case.

**Usage:** 10 of the 12 allowed threads; the gates read Codex weekly at 54–55%.

**Unchanged:** the canonical `rc2-native-qualification.json` (still attempt 1's FAIL, `625447d5…`), `claude/AGENTS.md`, every product file and attempt 1's records. I didn't commit or stage anything in the AMC checkout.

**Next:** if you accept N4's evidence, or adjust the case without a product change, the binding stays the same. N5 (1 thread), N6 and N7 can then continue in the same fixture.

Evidence:
- **Fixture:** `~/.local/share/amc/rc2-native-qualification-attempt-2/fixture`, clean at `1bb39ed`. Its 11 reviewer directories are empty.
- **Private logs:** `docs/supporting/codex-usage-feedback/dump/rc2-native-qualification-attempt-2/work/`, listed in `private-manifest.txt` (105 files, `4949c016…`).
- **Native rollouts:** they stay in `~/.codex/sessions`; their hashes are in `cases.json`.

Files are in `docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/qualification-attempt-2/`:
- result.md
- validation.json
- cases.json
- record_progress.py
