---
type: engineering-handoff
summary: RC2 step 2 is blocked before code. The complete first RC2-code packet measures 853,165 bytes against the 600,000 ceiling. A measured split proposal is prepared for the owner. No product edits, no native calls.
status: blocked
---

# RC2 step 2: engineering handoff

## Scope and identity

- **What this was.** A native Claude builder session ran only step 2 of the active plan `astra-model-amendment/lap-7/candidate.md` (`b6ee785a…`), under authority `adoption.json` (`80f9032d…`). Session id `460e0361-d4ff-402b-a90e-a761ff4491d1`.
- **Pinned starting HEAD:** `ef7094d7e19096a617dedae0861316272d0d2713`.
  - HEAD at measurement time was `deb7c432`, the root's "Save running sizing session". It changed only `implementation/step-2-attempt-1/metadata.json` and `session-handoff.md`, and neither is a measured input.
  - Every measured input equals `git show ef7094d7:<path>`, `git show HEAD:<path>` and its working bytes. The script asserts this.
- **What was not done.**
  - No product edits under `common/`, `claude/` or `codex/`; no plan, charter, addendum, approval, observer or O2 edits.
  - No commits, no native model calls, no observations, no quota refresh.
  - The foreign `docs/supporting/claude-usage-feedback/` notes were not read.
  - Step 3 and product code were not started.

## Result: blocked

| Gate | Measured | Result |
|---|---|---|
| Estimate, S + 12,000 ≤ 600,000 | 841,165 + 12,000 = **853,165** | FAIL, over by **253,165** |
| Actual-request projection | 857,915 (6 maximal chunks) | over |
| Context at the 475,000 window | the complete packet runs out of chunk room at 3.699 and at 3.0 bytes/token | stop |
| Forecast L1–L5 (current plan) | 857,915 / 917,816 / 544,527 / 593,537 / 642,546 | HIGH, HIGH, MEDIUM, HIGH, HIGH |

A single leaner packet is not enough. Even its leanest form (complete new files and O2, everything else excerpted) gives 589,492 at L1, which is HIGH, and about 649,392 at L2, which is over (proposal §2).

**Concrete proposal:** `implementation/step-2-attempt-1/sizing-decision-proposal.md`, with the per-child inventory in `split-proposal-manifest.json`. It splits RC2-code into:

| Child | Lap allocation | L1 | L2 | L3 |
|---|---|---|---|---|
| `RC2-code/transport` | 3 | 510,117, LOW | 570,018, MEDIUM | 407,859, LOW |
| `RC2-code/host` | 2 | 482,767, LOW | 542,668, MEDIUM (575,341 conservative) | — |

- The allocations come out of RC2-code's unchanged 5 laps; nothing resets.
- Both children fit the context window.
- There is a shared integration gate.
- The proposal lists exactly which §12 requirements would change.

It is not adopted, reviewed or approved, and the active plan was not edited.

## Files

**Durable outputs**

- `docs/supporting/claude-reviewer-continuity/rc2-code-estimate.json`: the §12 estimate. It holds:
  - every component's bytes, sha256 and serialized size;
  - the actual `wc -c` and `sha256sum` commands and their outputs;
  - allowances marked as allowances;
  - the framing measurements and driver bindings;
  - the excerpt line ranges and revision;
  - the diff bound arithmetic;
  - advisory items excluded from the total.
- `docs/supporting/claude-reviewer-continuity/rc2-code-forecast.json`: the §12 forecast. It holds:
  - L1–L5 for the current plan;
  - per-child forecasts for the proposal;
  - a context simulation;
  - the usage projection;
  - sensitivities and recorded risks.
- Under `implementation/step-2-attempt-1/`:
  - `measure_rc2_code.py` and `build_outputs.py`: the reproducibility scripts;
  - `rc2-code-lap-1-instructions.draft.txt`: the measured draft framing;
  - `excerpts/`: attributed excerpts with revision and line ranges, the O1 substitution, and the split excerpts;
  - `sizing-decision-proposal.md`;
  - `split-proposal-manifest.json`;
  - this handoff.

**Private:** `docs/supporting/codex-usage-feedback/dump/rc2-implementation/step-2-attempt-1/` holds the mirror with placeholders, the assembled packets and `measurement.json`, 5.3 MB in total.

## Method

- **Framing.** It is the work review driver's own.
  - `native-entry-amendment/packet_lossless_amendment.py` `assemble`, sha256 `43341f47…`, run against a scratch mirror at logical paths, so each file is framed as its real kind.
  - S is `encoded()` with the Codex-edition adapter's ROLE (`codex/scripts/amc_review_codex.py` `15a1252c…`, constants read by `ast`, nothing imported).
  - The actual requests follow `request_bytes.serialized` (`2301159…`).
- **Longest-safe sizes.** These are:
  - JSON-RPC id 999999 and a UUID-length thread id;
  - Astra `model`, `effort` and `environments: []` on every `turn/start`;
  - `thread/start` taken as the larger of the computed size and lap 7's actual 967 bytes;
  - O2's 440-byte preflight.
- **Placeholders.**
  - They are exact-size, cycled from the author's own sources (`amc_host.py` for modules, `test_usage.py` for tests, `host-claude.md` for prose).
  - The receipt is unique JSON, so it gets no value sharing.
  - Growth in L2 and later laps uses the largest measured expansion factor, 1.0891.
- **Items.**
  - The receipt is counted once: §12 items 3 and 7 name the same bytes.
  - O1 carries only the allowed substitution (manifest sha256 plus 24 adapter-file hashes). Its schema excerpts are counted once.
  - The `claude/CHARTER.md` growth (+591) comes from applying the approved diff mechanically.
  - The diff bound is 2 × 30,591 + 7,645 + 15,000 = 83,827.
- **Readings** (no refresh):
  - Codex weekly: 22.0% at the O2 budget gate, 23% native at O2.
  - Claude weekly: 6%, from the status-line snapshot at 23:39:27Z.
  - Lap 7: 578,454 bytes for 165,545 final tokens, with O2's 9,178-token Astra preflight. That gives 3.699 bytes/token.

## Checks

- `measure_rc2_code.py`, then `build_outputs.py`. Re-running both gave byte-identical estimate, forecast, manifest and excerpts.
- Both scripts compile.
- The inventory rows sum exactly to S: 825,067 + 14,179 + 1,919 = 841,165.
- `git status` shows only the allowed new files, plus the two foreign untracked notes, which were left untouched.

## Next action for the root

1. Inspect and sign these outputs.
2. Put the sizing decision to the owner, using the figures in `sizing-decision-proposal.md`.
3. Product code stays gated. Step 3 starts only after either an approved, reviewed amendment that fits, or another owner decision.
