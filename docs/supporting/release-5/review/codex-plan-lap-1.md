---
type: review
summary: Codex's lap 1 of the review of the plan for release 5 by hand, 2026-12-11, on the three files as they stood in 01347d2 after the Opus 5.5 reviewer's lap - ready with edits; 4 minor findings (the history check's coverage, the fetch that a new package destination needs, Codex's permissions in step 6, a tag verification with no tag named), all checked true and all fixed in plan.md. Holds the history check as run with the whole leak-check script.
lap: 1
verdict: ready with edits
reviewer: codex
codex_session: 01a262c0-9980-7a43-a80e-54c010ea44a6
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 01347d2
---

# Codex's review of the plan for release 5, lap 1

- **Why:** the owner's answer "Both" to who reviews the plan, and the plan's step 1.
- **The usage gate:** `<check> budget --codex-laps 1` printed `ok`; Codex's week read 51%,
  resetting 2026-12-17.
- **The lap:** one fresh read-only `codex exec` session with the review-lap flags of
  `claude/reference/host-claude.md` and `common/schemas/review.schema.json`, from
  `<review-dir>`. The prompt as sent is `codex-plan-lap-1-request.md` beside this file. The
  model and effort above are what `<check> codex-meta` read from the session file. It ran
  5 min 38 s and its closing event counts 1,715,190 input tokens, 1,602,176 of them cached,
  and 12,045 output tokens. The reply validates against the schema.

## Triage

Each finding was checked before it was fixed. All 4 are true.

| Finding | Checked | Fixed by |
|---|---|---|
| 1: the history check misses a path whose blob is reused, and the script's line-break rule | `git rev-parse main:codex/assets/amc.png` gives the icon's blob, `e449a2e`; `git rev-list --objects origin/main..main` names no `codex/assets/amc.png`; the script's `$pats` holds no part of its line-break rule (`brk`) | step 3's gate holds the commands: the script itself runs in a scratch repository with every new blob, every path of every commit's tree, the messages and the identities. Run today, below |
| 2: the guide's text leaves the fetch's destination ref open | `codex/scripts/amc_package_release.py:19` and `:123`: the previous tip is `refs/heads/codex-package` in the destination; a fetch through `remote add`'s default refspec writes `refs/remotes/origin/*` only | step 7's proposed bullet names the fetch with its refspec |
| 3: step 6 says nothing of the permissions its outside writes and network commands need | `.codex/config.toml`: `default_permissions = "amc-maintainer"`, which `extends = ":workspace"`; `docs/supporting/release-3/codex-session-2.md:106-112` | step 6's closing paragraph, carried into `codex-session-2.md` |
| 4: `git tag -v` names no tag | `plan.md`, step 4, command 5 as in `01347d2`; `git config --get tag.gpgsign`: `true` | `git tag -v release-<date>`, which must verify before the push is asked |

The fix for finding 2 changes the proposed text for `AGENTS.md` that the owner approved, as
lap 1's fix for L1-5 did. Step 7 shows the owner every changed line before it is committed.

## The history check

Run on 2026-12-11 at `01347d2` by the commands now in `plan.md` → step 3, "the history
check": the leak-check script itself, in a scratch repository under `<review-dir>`.

| What the scratch repository held | Count |
|---|---|
| Commits in `origin/main..main` | 448 |
| Blobs new in that range, one file each | 689 |
| `paths.txt`: every path of every commit's tree | 3,732 paths |
| `messages.txt`: the commit messages, without the 234 lines starting `Co-Authored-By: Claude ` | 2,924 lines |
| `identities.txt`: authors and committers | 1, the GitHub noreply identity |

The script printed one hit, `ff8d16f9a35ae71820f18c46d8227286c3bd30ca:2960`, then
"leak check: 1 hits; run-time names: read", and exited 1. That blob is the first version of
`claude/.claude-plugin/icon.png` (commit `8999503`, re-encoded in `77d5a32`): three bytes of
its compressed image data that happen to spell a three-letter folder name
(`plan-lap-1.md` → "The history check"). No path, no message, no identity and no other blob
is flagged, by the ordinary patterns or by the line-break rule.

## The reply

Word for word, as Codex wrote it to `<review-dir>/codex-plan-lap-1.md.json`:

```json
{
  "verdict": "ready with edits",
  "resolved": [],
  "findings": [
    {
      "severity": "MINOR",
      "file": "docs/supporting/release-5/plan.md",
      "line": 190,
      "problem": "L1-4's fix does not cover every historical path as claimed. The path pass in review/plan-lap-1.md:65 uses names from `git rev-list --objects`, which lists reused objects only once: against `origin/main..01347d2`, it omits the newly added `codex/assets/amc.png`, listing its blob under `claude/.claude-plugin/icon.png` instead. The documented `$pats` alternation also omits the separate cross-line check in tools/leak-check.sh:44-53 and 70-71. MINOR because these are verified coverage gaps; the omitted cross-line pass was checked separately across 689 blobs and found no hits.",
      "fix": "Document a runnable history scan that enumerates every commit's paths independently of blob deduplication and applies both the ordinary and cross-line leak checks, stopping on scan errors."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/release-5/plan.md",
      "line": 313,
      "problem": "The proposed guide tells a new machine to fetch the published package history but leaves its destination ref unspecified. An ordinary fetch does not establish `refs/heads/codex-package`, the only previous tip read by codex/scripts/amc_package_release.py:123-129; without that local branch, the builder creates unrelated history and the subsequent push is rejected. MINOR because the instruction is ambiguous rather than explicitly prescribing the wrong refspec, and step 6's first publication has no existing history.",
      "fix": "Specify `git -C codex/.package/release.git fetch origin refs/heads/codex-package:refs/heads/codex-package` when preparing a new destination after the branch has been published."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/release-5/plan.md",
      "line": 273,
      "problem": "Step 6 omits the host-permission handoff for its external writes and network commands. When `.codex/config.toml:3-9` is effective, its inherited workspace profile permits `codex/.package/` writes but does not grant network access or writes under `~/Projects/amc-probes/` and the release checkout; see the [permission-profile documentation](https://learn.chatgpt.com/docs/permissions). Release 3's codex-session-2.md:106-112 explicitly provides the permission request or owner-terminal route. MINOR because rule 5 already prevents working around a refusal, but the generated prompt lacks the instructions needed to continue.",
      "fix": "Add a paragraph carried into codex-session-2.md requiring scoped host permission for those commands, or exact owner-terminal commands followed by their results, while preserving the isolated trial configuration."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/release-5/plan.md",
      "line": 223,
      "problem": "`git tag -v` has no tag argument, so it verifies nothing. On installed Git 2.43.0 it returned exit 0 with empty output; the [matching implementation](https://github.com/git/git/blob/v2.43.0/builtin/tag.c#L545-L549) verifies only supplied names. The release could therefore record successful signature verification without performing it. MINOR because tag creation still uses the enabled signing configuration.",
      "fix": "Replace the command with `git tag -v release-<date>` and require successful verification before asking to push that tag."
    }
  ]
}
```
