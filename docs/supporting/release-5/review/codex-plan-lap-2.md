---
type: review
summary: Codex's lap 2 of the review of the plan for release 5 by hand, 2026-12-11, on lap 1's four findings and the fix commit 9628328 only - ready with edits; three findings resolved, the history check not resolved (a failed preparation command did not stop it) and one new minor finding (a commit count put at the wrong point); both checked true and fixed in plan.md, the commands tested with failures injected.
lap: 2
verdict: ready with edits
reviewer: codex
codex_session: 01a262c8-9ee7-71c0-9feb-ad99861110b8
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 9628328
---

# Codex's review of the plan for release 5, lap 2

- **Why:** lap 1's four fixes get a lap of their own (`common/CHARTER.md` → RULE-12), and
  the plan's step 1 repeats laps until "ready".
- **The usage gate:** `<check> budget --codex-laps 1` printed `ok`; Codex's week read 52%.
- **The lap:** one fresh read-only `codex exec` session, flags and schema as in lap 1, from
  `<review-dir>`. The prompt as sent is `codex-plan-lap-2-request.md` beside this file. The
  model and effort above are what `<check> codex-meta` read from the session file. It ran
  2 min 21 s and its closing event counts 177,335 input tokens, 155,648 of them cached, and
  5,590 output tokens. The reply validates against the schema.

## Triage

| Finding | Checked | Fixed by |
|---|---|---|
| Lap 1's finding 1, not resolved, and this lap's finding 1: a preparation command that fails does not stop the history check | the commands of `9628328` had no failure check; the first repair tried here, `set -euo pipefail` in a subshell, did nothing when the commands' output was piped to `tail` (bash ignores `-e` in a pipeline's earlier parts) | step 3's gate: every preparation command is chained with `&&`, both loops leave with `exit 2`, `set -o pipefail` covers the pipelines, three files must be non-empty and the staged count must equal the blobs plus three; a failure prints "preparation failed" and "exit 2" and the scan does not run. Tested below |
| This lap's finding 2: 448 commits was the count at `01347d2`, not at the end of step 1 | `git rev-list --count origin/main..01347d2`: 448; `…origin/main..9628328`: 449 | the bullet reads "448 at `01347d2`, during step 1" |

Lap 1's findings 2, 3 and 4 are resolved, by the reply.

## The history check

The commands now in `plan.md` → step 3, "the history check", were copied out of the plan by
script and run as written, on 2026-12-11 at `9628328`:

| Run | Result |
|---|---|
| As written: 449 commits, 693 blobs, 3,734 paths, 2,937 message lines (235 attribution lines dropped), 1 identity | one hit, `ff8d16f9a35ae71820f18c46d8227286c3bd30ca:2960`; "leak check: 1 hits; run-time names: read"; "exit 1" |
| With `git ls-tree` replaced by a command that fails | "history check: preparation failed (2)"; "exit 2"; no scan |
| An earlier form of the same chain, its output piped to `tail`: a range that does not exist | "preparation failed (128)"; no scan |
| The same: `git cat-file blob` failing | "preparation failed (2)"; no scan |
| The same: `git add` failing | "preparation failed (4)"; no scan |

The one hit is the chance bytes in the first icon's image data
(`plan-lap-1.md` → "The history check").

## The reply

Word for word, as Codex wrote it to `<review-dir>/codex-plan-lap-2.md.json`:

```json
{
  "verdict": "ready with edits",
  "resolved": [
    {
      "finding": 1,
      "status": "NOT RESOLVED",
      "evidence": "docs/supporting/release-5/plan.md:195–200 now covers every commit's paths, new blobs, messages and identities through the script's ordinary, path and line-break checks, and all 235 excluded attribution lines currently have the expected form, but preparation failures are not reliably propagated."
    },
    {
      "finding": 2,
      "status": "RESOLVED",
      "evidence": "docs/supporting/release-5/plan.md:338 explicitly fetches into refs/heads/codex-package, the previous-tip ref read by codex/scripts/amc_package_release.py:123."
    },
    {
      "finding": 3,
      "status": "RESOLVED",
      "evidence": "docs/supporting/release-5/plan.md:298–304 supplies the scoped permission or owner-terminal handoff, preserves the isolated CODEX_HOME and requires inclusion in the second session's prompt."
    },
    {
      "finding": 4,
      "status": "RESOLVED",
      "evidence": "docs/supporting/release-5/plan.md:237–238 names release-<date> in the verification command and requires successful signature verification before requesting its push."
    }
  ],
  "findings": [
    {
      "severity": "MINOR",
      "file": "docs/supporting/release-5/plan.md",
      "line": 195,
      "problem": "The replacement history commands still do not stop reliably on preparation errors: lines 194–199 leave collection, extraction and staging failures unchecked before invoking the scanner. A read-only failure-injection check made git ls-tree return 2, yet the documented path pipeline returned 0. The scanner can therefore inspect incomplete input without reporting the preparation failure as exit 2. MINOR because current history enumeration succeeded; this is an incomplete error-detection fix.",
      "fix": "Run preparation in a guarded subshell with pipeline failure propagation and explicit failure checks for collection, extraction and staging, exiting 2 before scanning if any operation fails."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/release-5/plan.md",
      "line": 187,
      "problem": "The new text attributes 448 outgoing commits to the end of step 1, but git rev-list --count reports 448 at 01347d2 and 449 already at the fix commit 9628328. This misstates the history-check snapshot; MINOR because the commands compute the actual range dynamically.",
      "fix": "Attribute the 448-commit count explicitly to 01347d2 instead of the end of step 1."
    }
  ]
}
```
