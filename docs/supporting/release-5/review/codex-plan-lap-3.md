---
type: review
summary: Codex's lap 3 of the review of the plan for release 5 by hand, 2026-12-11, on lap 2's two open findings and the fix commit 8291faf only - ready with edits; the commit count resolved, the history check not (its last count comparison dropped a failed command's status); checked true and fixed in plan.md, the commands run from the plan's text with Codex's own stand-in.
lap: 3
verdict: ready with edits
reviewer: codex
codex_session: 01a262cd-73a1-70c3-85a9-bd9557745e61
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 8291faf
---

# Codex's review of the plan for release 5, lap 3

- **Why:** lap 2's fix gets a lap of its own (`common/CHARTER.md` → RULE-12); from the third
  lap, a lap reads only the earlier findings and the fix's diff.
- **The usage gate:** `<check> budget --codex-laps 1` printed `ok`; Codex's week read 53%.
- **The lap:** one fresh read-only `codex exec` session, flags and schema as in lap 1, from
  `<review-dir>`. The prompt as sent is `codex-plan-lap-3-request.md` beside this file. The
  model and effort above are what `<check> codex-meta` read from the session file. It ran
  1 min 28 s and its closing event counts 189,465 input tokens, 156,160 of them cached, and
  3,587 output tokens. The reply validates against the schema.

## Triage

| Finding | Checked | Fixed by |
|---|---|---|
| Lap 2's finding 1, not resolved, and this lap's finding 1: the last count comparison reads a command substitution's output and drops its status | `plan.md` as in `8291faf`: `test "$(git -C "$S" ls-files \| wc -l)" -eq …`; the status of a command substitution inside `test`'s arguments is never read | the two counts are assignments chained with `&&` (`n="$(…)" && m="$(…)" && test …`), so either command's failure ends the preparation. Also: the chain starts with `test -d "$T"`, so a failed `temp` command stops it, and the scan's subshell leaves with 2 if it cannot enter the scratch repository |

Lap 2's finding 2 is resolved, by the reply.

## The history check

The commands in `plan.md` → step 3, copied out of the plan by script and run on 2026-12-11
at `8291faf`:

| Run | Result |
|---|---|
| As written | one hit, `ff8d16f9a35ae71820f18c46d8227286c3bd30ca:2960`; "leak check: 1 hits; run-time names: read"; "exit 1" |
| Codex's stand-in: `git ls-files` prints every line and returns 7 | "history check: preparation failed (7)"; "exit 2"; no scan |
| The same, the output piped to `tail` | the same |
| The `temp` command failing | "history check: preparation failed (1)"; "exit 2"; no scan |
| The count of `blobs.txt` failing | "history check: preparation failed (1)"; "exit 2"; no scan |

## The reply

Word for word, as Codex wrote it to `<review-dir>/codex-plan-lap-3.md.json`:

```json
{
  "verdict": "ready with edits",
  "resolved": [
    {
      "finding": 1,
      "status": "NOT RESOLVED",
      "evidence": "docs/supporting/release-5/plan.md:204 discards the command substitution’s failure status: a read-only stand-in emitting the expected count but returning 7 still reached the scan in both direct and piped execution."
    },
    {
      "finding": 2,
      "status": "RESOLVED",
      "evidence": "docs/supporting/release-5/plan.md:187–188 now attributes 448 commits to 01347d2, matching the verified git rev-list count."
    }
  ],
  "findings": [
    {
      "severity": "MINOR",
      "file": "docs/supporting/release-5/plan.md",
      "line": 204,
      "problem": "The final count comparison checks the substitution’s output but ignores its exit status, despite pipefail. When the git ls-files stand-in printed the expected four lines and returned 7, preparation returned 0 and reached the scan instead of skipping it and printing exit 2; this occurred with and without piping the caller’s output. MINOR because normal enumeration succeeds and coverage remains intact, but the required preparation-failure handling is incomplete.",
      "fix": "Capture both counts using explicitly checked assignments inside the pipefail subshell before comparing them, so either counting command’s failure aborts preparation."
    }
  ]
}
```
