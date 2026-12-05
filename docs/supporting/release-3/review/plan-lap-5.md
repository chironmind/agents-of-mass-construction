---
type: review
summary: Lap 5, the last, of the review of the plan for release 3 by hand, 2026-11-30, by a fresh read-only Claude subagent on Opus 5.5, on lap 4's findings and the fix commit 643975c4 only - ready; L4-1 and L4-2 resolved; 1 new minor finding (a command wrapped inside its backticks), checked true and fixed, not re-reviewed because the limit of five laps is reached.
lap: 5
verdict: ready
reviewer: claude
reviewer_model: claude-opus-5-5
reviewed: 643975c4
---

# Review of the plan for release 3, lap 5

- **Why:** the owner's answer "Yes, the last review (Recommended)" (2026-11-30, after lap 4).
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5`, effort not set.
  Its instructions: `plan-lap-5-request.md` beside this file.
- **Cost:** 71,185 subagent tokens, 13 tool calls, about 2 minutes.
- **The reply** is below, word for word, copied from the subagent's transcript by script.

## Triage

| Finding | Checked | Fixed by |
|---|---|---|
| L5-1: the `gh pr list` command wraps inside its backticks | `plan.md`, step 4's stop paragraph: the command ended one line at `--json` | the command is on one line; the only lines of `plan.md` with an odd number of backticks are the two code-fence lines around rule 1's resume prompt (a first reading of this check, "no line", was wrong) |

**Not re-reviewed.** Lap 5 is the limit of five, so this fix had my check only.

## The reply

Verdict: ready
(not ready when there is at least one BLOCKING finding)

## Earlier findings
- L4-1: resolved — plan.md:247-252 now splits the resumed session's first read. "With a PR number" runs `gh pr view <n> --json state,mergeCommit`, which covers a stop at command 3 or 4, where rule 7 (:105-106) puts the number in the prompt. "While command 2 is owed" runs `gh pr list --base release --head main --state open --json number,url` and goes on from command 3 if a PR is open, which covers a stop at command 2. Run today, the list prints `[]` and exits 0. `--state open` correctly leaves out release 2's merged PR 235, which `--state all --json number,state,url` prints. `gh pr view 235 --json state,mergeCommit` prints `{"mergeCommit":{"oid":"11c7ac85…"},"state":"MERGED"}` and exits 0.
- L4-2: resolved — summary.md:43-44 reads "laps 1 and 2 not ready (13 findings, then 6; 1 blocking each), laps 3 and 4 ready (3 minor, then 2). All true and fixed". That matches plan.md:352, :368-369, :386-387 and :401-402, and the template's "<Lap, reviewer, verdict…>" (docs/templates/plan-summary.md:33). summary.md:46 matches the plan's "Next" (:406-409). `awk 'NR>6' docs/supporting/release-3/summary.md | wc -l` prints 40.

## Findings
### L5-1 · MINOR · plan.md → Step 4, "If a command fails or is declined"
- What is wrong: The new `gh pr list` command is split across two lines inside its backticks, ending one line at `--json` and starting the next with `number,url``. The resumed session reads the raw file, and if it copies the command as written, it runs `gh pr list … --json` with no fields, which fails, and then runs `number,url` as a separate command. In every other place, plan.md keeps a command on one line, even one 130 characters long (:216).
- Evidence: plan.md:251-252. `awk '{n=gsub(/`/,"`"); if (n%2==1) print NR}' docs/supporting/release-3/plan.md` prints only 251 and 252. `gh pr list --base release --head main --state open --json` prints "Specify one or more comma-separated fields for `--json`:" and the field list, and exits 1.
- Suggested fix: Put the whole command on one line, for example:
  `  - while command 2 is owed:`
  `    \`gh pr list --base release --head main --state open --json number,url\`; if a PR is`
  `    open, it goes on from command 3 with that number`
  (the middle line is 88 characters, the bullet's widest).

## Not checked
- What `gh pr list --base release --head main --state open --json number,url` prints when a PR is open, and what `gh pr view <n> --json state,mergeCommit` prints for an OPEN or a CLOSED, unmerged PR. The repository has no such PR: `gh pr list --state open --json number,state` prints `[]`, and among closed PRs, none is in a state other than MERGED. Making one would be outward.
- Whether a failed command 2 can leave an open PR on GitHub for the new list command to find (L4-1's case), and whether `gh pr create` would refuse a second one. Testing either needs a PR, which is outward.
