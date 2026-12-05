---
type: log
summary: Triage of Codex's lap 2 on the reviewer-route removal, the implementation - ready; both lap 1 findings resolved; the two new MINOR findings confirmed and deferred to the known-issues list under the adopted policy.
---

# Lap 2 disposition

The raw verdict is **ready**. Codex reports L1-1 and L1-2 RESOLVED, which closes the two
findings that lap 1's triage held as blocking. The Claude session that implemented the plan
checked both new findings against the code at `3fdae37c`. Both are confirmed, both are
MINOR, and under the adopted policy both are deferred with no fix and no further lap: each
has its line in `docs/KNOWN-ISSUES.md`. Only the maintainer schedules them.

- **L2-1, confirmed.** With the reviewer attempts gone, the four takeover tests that used
  an attempt as the Claude side's pending intent were removed, one of them in a nested
  deliverable. What remains with pending work is
  `test_an_unfinished_brief_refuses_in_either_direction`, in a project without an index;
  the nested tests cover a clear boundary and a missing or wrong installation. No nested
  test with an unfinished brief existed before this change either, so the origin is an
  existing limitation, not a regression. The plan's "Steps 2 to 6" entry already named
  what was not replaced.
- **L2-2, confirmed.** The handover note says that at `codex/scripts/amc_review.py:314` a
  lap without the marker is validated as a legacy record. A restored Claude lap has no
  `.meta.json` sidecar, so `prior_lap` returns at lines 307 to 311 and never reaches line
  314, and `codex/scripts/amc_review_session.py:244` then takes the branch for no earlier
  metadata: a complete fresh baseline. The behaviour is what the note hoped for; the path
  it describes is wrong. The known-issues line carries the right description.

**How the lap ran.** With the exact line the host file now gives, from `<review-dir>`:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`,
then `<check> codex-meta --session 01a1e93a-cf70-7142-a4df-bc52d82be390 --out "$P.meta.json"`,
whose output the common `validate_meta` accepted and the lap record's frontmatter carries.
The session file (Codex CLI 0.167.2) records `gpt-6-astra`, `xhigh`, a read-only sandbox
and a context window of 475,000. It took 3 min 58 s and 1,210,617 tokens: 1,203,896 input,
of which 1,076,480 cached, and 6,721 output. The usage gate had refused the lap
(`codex_weekly 93%`, ceiling 95%); the maintainer chose to run it anyway (the plan's
"Review and approval state"). The reading afterwards was still 93%.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/reviewer-route-removal/review/implementation-lap-2.md",
    "sha256": "cb83c3217b7275eb6af934c4ce601a4db0bb6224faa7cf64b085a873a1abd401"
  },
  "findings": [
    {
      "id": "L2-1",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "existing limitation",
      "issue": "Route removal L2-1: no takeover test with pending work in an indexed deliverable",
      "location": "claude/tests/test_takeover.py",
      "requirement": "RULE-33 and contracts C1: a takeover is refused while either host has pending intent, in a nested deliverable as in a project without an index.",
      "trigger": "A later change to the boundary hooks or the transition that breaks the refusal only for a nested deliverable with an unfinished brief.",
      "impact": "The Claude suite would not catch it; no runtime defect is evidenced.",
      "evidence": "The only remaining takeover test with pending Claude work, test_an_unfinished_brief_refuses_in_either_direction, runs without an index; the nested tests cover a clear boundary and installation failures. The removed nested case used a reviewer attempt, which no longer exists.",
      "reason": "A coverage gap without a regression: no nested test with an unfinished brief existed before this change.",
      "recovery": "When the owner schedules it: add a nested case with an unfinished d0002 brief that refuses in both directions and passes once the brief is settled."
    },
    {
      "id": "L2-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "Route removal L2-2: the handover note to Codex misdescribes how a plain Claude lap is processed",
      "location": "docs/supporting/reviewer-route-removal/codex-handover.md:50",
      "requirement": "A handover note states what the other edition's code does accurately.",
      "trigger": "Codex reads the note's paragraph on codex/scripts/amc_review.py:314 and acts on it.",
      "impact": "It would look for the legacy validation at line 314, which a Claude lap never reaches; the behaviour itself works.",
      "evidence": "A restored Claude lap has no .meta.json sidecar, so prior_lap returns at codex/scripts/amc_review.py:307-311; codex/scripts/amc_review_session.py:244 then takes the branch for no earlier metadata and starts a complete fresh baseline.",
      "reason": "Wording in a note, found by the note's own reader; nothing fails.",
      "recovery": "Read the known-issues line with the note. When the owner schedules it: correct the paragraph to describe the no-sidecar return and the fresh baseline."
    }
  ]
}
```
