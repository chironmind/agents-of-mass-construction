---
type: log
summary: Triage of Codex's lap 1 on the plan for the readiness records - verdict not ready; all eight findings confirmed against the code; the five blocking ones and, at the maintainer's choice, two minor ones are fixed in the plan; L1-6 is deferred under the adopted policy.
---

# Plan lap 1 disposition

The raw verdict is **not ready**: five BLOCKING findings and three MINOR. The Claude
session that wrote the plan checked each against the code at `6870f1d9` before changing
the plan. All eight are confirmed, and none changes severity.

## Blocking: fixed in the plan

Under the adopted policy a blocking finding is fixed and the fix is reviewed. The fixes
are in `../plan.md`, each marked with its finding's ID; lap 2 reviews them.

- **L1-1, confirmed.** `review_admission` calls `_split_declarations`
  (`common/scripts/amc_check.py:1550`), which the plan's step 3 deleted while its step 4
  rewrote the caller: the commit between them could not pass the common suite. And
  `common/tests/test_readiness.py:185` borrows `ReviewPartitions.owner`
  (`common/tests/test_amc_check.py:707`) from the class step 3 deleted. Fix: steps 3 and 4
  are one step, and step 2 rewrites that test.
- **L1-2, confirmed.** `known_issue` (`common/scripts/amc_readiness.py:207`) reads
  `item['issue']` and `item['location']` before `item['disposition']`, so a small
  `blocking` row with neither field raises `KeyError`, and the `issues` check with it. The
  plan had not listed `known_issue` among what changes. Fix: it reads the disposition
  first; a test through `issue_provenance`.
- **L1-3, confirmed.** `effective` applies a triage row to the subject's last lap whenever
  the finding's ID, severity and text are unchanged (`amc_readiness.py:267-270`), which is
  right for a deferral and wrong for a fix: a later lap reporting the finding NOT RESOLVED
  would still be settled by the old `fixed` row. Today's settlement row is tied to one
  review by `review_sha256` (`:260-262`); the plan had dropped that tie. Fix: a `fixed` row
  counts only for the review its triage binds.
- **L1-4, confirmed.** `render_lap` copies the prompt into the lap file
  (`amc_check.py:841`), and from lap 2 the prompt carries every standing decision
  (`common/reference/stage-common.md:280-281`). A search of the whole file for
  `## User decision` could therefore find an earlier answer. Fix: only a section after the
  lap's final `## Open findings` counts. Checked the same day in `project-a`:
  its six decision sections are all after that point, headed with a date, so the check
  also accepts `## User decision (<date>)`.
- **L1-5, confirmed.** `project_status` reads the adoption record on its own
  (`amc_check.py:1817`) and `_reviews` reads it once per subject before `effective`; both
  go through `_saved` (`amc_readiness.py:16-17`), which raises on an uncommitted edit. The
  plan caught only `effective`. Fix: the policy read is caught in both places and reported
  as unsettled, gates closed.

## Minor: the maintainer's choice

Asked on 2026-11-18 which minor findings to fix in the plan, "any left unticked gets a
known-issues line and no fix, as the policy says", the maintainer ticked L1-7 and L1-8
(the question and every option are word for word in `../plan.md` → "Review and approval
state", interview 2).

- **L1-7, confirmed, fixed in the plan.** An accepted finding's known-issues line linked
  the `<check> decision` record, which holds the question, options and answer
  (`amc_check.py:416-440`) and not the finding's ID or its review. Fix: the line links the
  triage, like a deferred row's, and the row names the answer's record.
- **L1-8, confirmed, fixed in the plan.** The list of what Codex adapts missed
  `codex/scripts/amc_review_session.py:188`, `:328-332` and `:435`,
  `codex/scripts/amc_preflight.py:39`, `codex/tests/test_review_budget.py:291` and `:400`
  and `codex/tests/test_review_sessions.py:220`. All seven places exist as described; the
  two `test_review_budget.py` tests load the shared `ReviewPartitions` class. Fix: added
  to the plan's "Codex's side".
- **L1-6, confirmed, deferred.** A known-issues line reworded without its triage row
  would be reported as resolved: its old wording is in the history and no longer in the
  list. Nothing sure identifies a reworded line, and the finding stays allowed either
  way, so it is deferred with no fix. The plan now says so where the rule is described.

## Why there is no `amc-review-triage` block

A block must account for every open finding, and a row is `blocking` or `deferred`: a
`deferred` row needs a known-issues line, which the maintainer chose against for L1-7 and
L1-8 by having them fixed. So `readiness` on this lap lists all eight as open. Lap 2
reports each as resolved or not. L1-6's known-issues line links the triage of the
subject's last lap, `plan-lap-3-triage.md`, which has a valid block.

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`,
then `<check> codex-meta --session 01a1ec68-c9d0-71a1-b1ce-52f9b0d55e54 --out "$P.meta.json"`.
The prompt was `plan-lap-1-request.md`, whole. The plan and the request were not
committed: the reviewer read the working tree, so the lap file has no `reviewed` commit.
The session (Codex CLI 0.167.2) records `gpt-6-astra` and `xhigh`. It ran from 02:07:32 to
02:14:29 UTC, 6 min 57 s, and took 1,546,425 tokens: 1,532,824 input, of which 1,403,264
cached, and 13,601 output. The estimate given to the maintainer beforehand was 1.0M to
1.3M.

**The usage gate.** Before: `stop: codex_weekly 94% resets 2026-11-21T10:22:29+00:00
(needs 39.5% + reserve 3%, max 95%)`. The maintainer had chosen "Run the plan lap now",
knowing the reading. After: the same line, still 94%.

The lap file's SHA-256 when this was written:
`00f3d9c05b43ac3f14e2bb94bb8099629c4f9e66a1da79a280c69984ac205bb1`.
