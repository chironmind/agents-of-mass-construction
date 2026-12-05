---
type: log
summary: Triage of Codex's lap 4 on the implementation of the readiness records (map group 4) - verdict ready; plan findings L2-2, L3-1 and L3-2 resolved, L1-6 standing as deferred; two new minor findings, decided by the session - L4-2 (a lap's metadata file that is not valid JSON stopped status) fixed with a test, L4-1 (review can write over a committed record outside the review ledger) deferred as a known issue. In prose, with no machine block. No further lap.
---

# Implementation lap 4 disposition

The raw verdict is **ready**. It was the first lap on the change: `03e1d119` to `80bc8c1d`
and the pre-review fix `7b055e16`, read at `15ede20c`. No blocking finding is open.

## The carried findings

- **L1-6, NOT RESOLVED, stays deferred**, as triaged at plan lap 3. `_listed` still matches a
  known-issues line by its issue and location text, so a line reworded without its triage
  row is reported as resolved. Its line "Readiness records L1-6" stays in
  `docs/KNOWN-ISSUES.md`.
- **L2-2, L3-1 and L3-2, RESOLVED.** The plan's verification sends five records to
  `--review` and two to `--triage`, and checks both P5 lines in Git history only. Its part 4
  says that a saved lap with a dated appendix computes a different hash while the audited
  triage and settlement bindings stay as they are.

## The new findings

Both are MINOR, so the session decided each by context (RULE-36).

- **L4-2, fixed.** `_saved_review_text` read a lap's `.meta.json` with `json.loads` and let
  its error through, and `_reviews` catches only a check error. With such a file committed
  beside a subject's latest lap, `status` stopped with a traceback. Step 4 of the plan, and
  the docstring of `_reviews`, say that `status` reports a subject whose records cannot be
  read and carries on, so the change did not yet do what it says. `_saved_review_text` now
  raises "Invalid review JSON: <file>", as `_saved_review_json` beside it already did.
  `UnsettledStatus.test_lap_metadata_that_is_not_json_is_reported` commits such a file and
  expects the subject reported, the stage held and exit 0. Without the fix it fails with the
  JSON error.
- **L4-1, deferred.** `cmd_review` checks the lap number and the admission only for an
  `--out` under a review ledger (`docs/supporting/reviews/`). An `--out` that names an
  already committed file anywhere else is written over. In a project every lap is in the
  ledger. Only AMC's own records, kept in `docs/supporting/<work>/review/` since before v1,
  are written outside it. The reviewer calls it "not a regression of the former writer". It
  needs an operator's mistake, it has not happened, and Git restores the file. RULE-20
  handles an edge case in the plugin's own scripts after it has happened. It is the
  known-issues line "Readiness records L4-1".

Codex has not read the fix to L4-2. The verdict was ready and the policy asks for no
further lap.

## How the lap ran

Before the lap its request was updated (`15ede20c`): it names the change's own commits in
place of a diff to `HEAD`, and names as context Codex's nine adaptation commits and the
later work on the same files.

The lap ran with the line in `claude/reference/host-claude.md` → "Review lap", from the
repository root. The prompt was `implementation-lap-4-request.md` without its frontmatter,
as committed at `15ede20c`, and the working tree was clean. Then
`<check> codex-meta --session 01a1fef7-4718-7203-af81-2d198c83460a` and `<check> review`
with `--lap 4 --previous plan-lap-3.md --reviewed 15ede20c`.

- **Model:** the session records `gpt-6-astra`, `xhigh` and a context window of 475,000,
  with Codex CLI 0.167.2.
- **Time:** 5 min 38 s, from 16:36 UTC on 2026-11-21.
- **Tokens:** 2,436,836. That is 2,426,180 input, of which 2,266,624 cached, and 10,656
  output. The estimate given beforehand was 1.2M to 2.0M.
- **The usage gate:** `ok` before the lap. Codex's weekly reading was 3% before and 3%
  after; it resets on 2026-11-28 at 12:53 UTC.
- **Cost at list:** about $4.40, at $10, $1 and $50 per million tokens of input, cached
  input and output. Those rates for `gpt-6-astra` come from secondary sources and were not
  checked on OpenAI's own pricing page. The estimate given beforehand was $3 to $5.

## After the fix

- **Suites**, each as its own process with `TMPDIR` under `~/Projects/amc-probes/release-1/`:
  common 151, Claude 104, Codex 297 and `tools` 31, all passing.
- **Shared sections** (`AGENTS.md` → "Backlog", rule 4): `drift B4` and `drift B6` since
  `15ede20c` show no change to a section either shares with B3.
