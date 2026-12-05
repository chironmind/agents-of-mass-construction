---
type: log
summary: Triage of Codex's lap 1 on the plan to remove the Claude edition's Codex-reviewer route - both findings confirmed against the code and fixed in the plan; nothing deferred.
---

# Plan lap 1 disposition

The Claude session that wrote the plan checked both findings against the code at
`530ffffe` before changing the plan. Both are confirmed and fixed in `../plan.md`. Nothing
is deferred, so this triage adds no line to `docs/KNOWN-ISSUES.md`. The raw verdict stays
**ready with edits**.

- **L1-1, confirmed.** `claude/tests/test_takeover.py:229` asserts
  `"Only a reviewer attempt"` in the output of a withdrawal through the Claude host, and
  `test_brief_markers_and_worktrees` (`claude/tests/test_codex_review.py:1024`), which the
  plan moves to `test_host_layer.py`, asserts the same text on the hook's `ValueError`.
  The plan replaced that refusal and did not say these two assertions change. The plan's
  "Kept" list now says so, and that both keep their checks that the unfinished brief
  stays pending.
- **L1-2, confirmed, and classified higher than the reviewer did.** `_lap_sessions`
  (`claude/scripts/amc_host.py:402`) falls back to `_review.REVIEWS` when the deliverable
  index cannot be read; its own comment says an unreadable index must not break usage.
  The plan removed `_review` and named only the sidecar lookup in that function. The
  reviewer called it MINOR because it touches only recovery from an invalid index. It is
  recorded here as BLOCKING for one reason: implemented as written, the plan would turn a
  working fallback into a `NameError`, which is an unintended regression of working
  behaviour, and the line cannot stay as it is once `_review` is gone. The plan's removal
  list now names it, with the path `main` used (`main:claude/scripts/amc_host.py:299`).

**How the lap ran.** With the line the plan restores, from `<review-dir>`:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`.
Its session file (`01a1e90e-f3cf-7d70-9a21-1ed4265d4d5f`, Codex CLI 0.167.2) records
`gpt-6-astra`, `xhigh`, a read-only sandbox and a context window of 475,000, so the window
flag takes effect on `codex exec`. It took 4 min 38 s and 1,289,523 tokens: 1,282,705
input, of which 1,150,976 cached, and 6,818 output. The usage gate had refused the lap
(`codex_weekly 92%`, ceiling 95%); the maintainer chose to run it anyway (the plan's
"Review and approval state"). The reading afterwards was 93%.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/reviewer-route-removal/review/plan-lap-1.md",
    "sha256": "e7747c552a455d6ac6a399f8521cbdeb02867fb622d701e18ad342c1878b0240"
  },
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "Route removal plan L1-1: two kept assertions expect the refusal text the plan replaces",
      "location": "docs/supporting/reviewer-route-removal/plan.md (Kept; The withdrawal hook); claude/tests/test_takeover.py:229; claude/tests/test_codex_review.py:1024",
      "requirement": "The plan's verification: the Claude suite passes after the route is removed.",
      "trigger": "Running the Claude suite after step 3 with the withdrawal hook's new refusal message.",
      "impact": "Two kept tests fail on the old text 'Only a reviewer attempt', so the suite the plan requires does not pass.",
      "evidence": "test_takeover.py:229 assertIn('Only a reviewer attempt', out); test_codex_review.py:1024 assertRaisesRegex(ValueError, 'Only a reviewer attempt') in the boundary test the plan moves.",
      "reason": "A required check would fail as planned; no code has changed yet.",
      "recovery": "Fixed in the plan: both assertions change to the new refusal and keep their checks that the unfinished brief stays pending."
    },
    {
      "id": "L1-2",
      "original_severity": "MINOR",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "Route removal plan L1-2: the removal list omits the _review.REVIEWS fallback in _lap_sessions",
      "location": "docs/supporting/reviewer-route-removal/plan.md (Removed); claude/scripts/amc_host.py:402",
      "requirement": "Usage reporting keeps working when the deliverable index cannot be read, as the code's own comment at amc_host.py:401 requires.",
      "trigger": "Running usage on a project whose deliverable index is unreadable, after _review is removed and line 402 is left as it is.",
      "impact": "usage raises NameError where it falls back to the legacy reviews folder today.",
      "evidence": "amc_host.py:402 reads _review.REVIEWS inside the except branch; the plan removes _review and named only the sidecar lookup in that function.",
      "reason": "Raised from the reviewer's MINOR: implemented as written it is an unintended regression of working behaviour, and the line cannot stay once _review is gone. No code has changed yet.",
      "recovery": "Fixed in the plan: the removal list names the fallback and replaces it with docs/supporting/reviews, the path main used."
    }
  ]
}
```
