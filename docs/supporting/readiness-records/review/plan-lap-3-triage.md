---
type: log
summary: Triage of Codex's lap 3 on the plan for the readiness records - verdict ready; the blocking finding L2-1 resolved; L1-6 deferred as before; L2-2 with L3-1, and L3-2, confirmed and fixed in the plan at the maintainer's choice. This triage carries the subject's four open findings and is the provenance of their known-issues lines.
---

# Plan lap 3 disposition

The raw verdict is **ready**. It was a narrow lap on the fix to L2-1 (RULE-12, from the
third lap). Codex reports L2-1 RESOLVED, which closes the one finding lap 2's triage held
as blocking: it traced the readers and modelled the fix in memory for plain and
`selection` metadata, "pending implementation validation". No blocking finding is open.
The Claude session that wrote the plan checked the new findings against the saved records.

- **L1-6, MINOR, deferred as before.** NOT RESOLVED with its standing deferral; no
  changed evidence. Its line is in `docs/KNOWN-ISSUES.md`.
- **L2-2 with L3-1, MINOR, confirmed, fixed in the plan at the maintainer's choice.** One
  matter in two findings. The verification list as corrected after lap 2 still sent "P5
  implementation I1-2" to `readiness --review`. Its triage,
  `docs/supporting/deliverables-claude/review/implementation-lap-1-triage.md`, is a review
  triage, but the review it binds, `implementation-lap-1.md` beside it, has no
  `## Open findings` section: `readiness` cannot read it. The other five review triages
  bind reviews that have one. "Verification" now names five review triages for seven
  lines and checks both P5 lines in the list's Git history.
- **L3-2, MINOR, confirmed, fixed in the plan at the maintainer's choice.** The plan said
  that recognising a dated heading changes no saved hash. It changes the hash computed for
  any saved lap that already has a dated appendix, such as
  `phase-1/wave-24/check-parity-coverage/lap-5.md` in `project-a`, whose dated
  section begins at line 61. No saved record binds such a hash: none of AMC's 22 review
  triages, not the review bound by its one `settlements.json`, and the live projects hold
  no triage or settlement. The plan now says which hashes change and what was checked.

Asked on 2026-11-18, the maintainer chose "Fix both in the plan (Recommended)" over "Defer
both" (word for word in `../plan.md` → "Review and approval state", interview 4), then
approved steps 1 to 7. Neither fix has been read by Codex: both are minor, the policy asks
for no further lap, and Codex's review of the change is where they are next seen.

**Why the three fixed findings have `deferred` rows.** Today's row is `blocking` or
`deferred`, and a block must account for every open finding. So L2-2, L3-1 and L3-2 are
`deferred` rows whose known-issues lines say they were scheduled by the maintainer and
fixed, as group 1's two route-removal lines do. The plan's step 6 removes those three
lines with the others; the plan's `fixed` row is what replaces this arrangement.

**One triage for the subject.** This file carries all four open findings and is the
provenance of all four lines. Lap 2's triage keeps its account in prose and no block.

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`,
then `<check> codex-meta --session 01a1eceb-184b-7852-a6ab-da7a38e9f36b --out "$P.meta.json"`
and `<check> review` with `--lap 3 --previous plan-lap-2.md`. The prompt was
`plan-lap-3-request.md`, whole. Nothing was committed when it ran: the reviewer read the
working tree, so the lap file has no `reviewed` commit. The session (Codex CLI 0.167.2)
records `gpt-6-astra` and `xhigh`. It ran from 04:29:52 to 04:32:56 UTC, 3 min 4 s, and
took 463,972 tokens: 456,634 input, of which 376,960 cached, and 7,338 output. The
estimate given to the maintainer beforehand was 0.5M to 0.9M.

**The usage gate.** Before: `stop: codex_weekly 95% resets 2026-11-21T10:22:29+00:00
(needs 39.5% + reserve 3%, max 95%)`. The maintainer had chosen "Third plan lap now",
knowing the reading and that it is the gate's ceiling. After: the same line, still 95%.

The three plan laps together took 3,297,261 Codex tokens and moved its weekly reading from
94% to 95%.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/readiness-records/review/plan-lap-3.md",
    "sha256": "8b1ca08b326de96aed276591c2c6fe14fde5b966baf28fd7f47c5e01411677ff"
  },
  "findings": [
    {
      "id": "L1-6",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "Readiness records L1-6: a known-issues line reworded without its triage row is reported as resolved",
      "location": "docs/supporting/readiness-records/plan.md",
      "requirement": "RULE-36: a deferred issue is told apart from a resolved one, and a deferred issue is never called fixed.",
      "trigger": "Someone corrects the wording or the location of a listed line and leaves its triage row as it was.",
      "impact": "readiness reports the finding under resolved_findings while its limitation is still listed. The gate is not affected: the finding was already allowed as deferred or accepted.",
      "evidence": "The planned rule (the plan, The design, part 2) takes a line as removed when its issue and location are in the list's Git history and absent now; a reworded line meets both.",
      "reason": "The reviewer's severity stands. Deferred with no fix by the maintainer's answer of 2026-11-18 (the plan, interview 2): nothing sure identifies a reworded line.",
      "recovery": "Reword a line together with its triage row. A line reworded alone can still be found by its decision path."
    },
    {
      "id": "L2-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "Readiness records L2-2: the plan's verification expected readiness --review to show all 16 removed lines as resolved",
      "location": "docs/supporting/readiness-records/plan.md",
      "requirement": "The plan's verification must be something the implementer can run and read.",
      "trigger": "Step 6 of the plan: checking AMC's own records after the 16 lines are removed.",
      "impact": "Nine of the 16 removals could not be shown that way; the removals themselves were implementable.",
      "evidence": "Seven lines belong to two amc-issue-triage records, P5 links a plan with no triage block, and P5 implementation I1-2 binds a review with no Open findings section.",
      "reason": "The reviewer's severity stands. The maintainer chose on 2026-11-18 to have it fixed in the plan (interviews 3 and 4); Verification now lists each kind of record. A deferred row is the only one today's format has for a MINOR finding; its known-issues line says it is fixed.",
      "recovery": "None needed: the verification list is corrected."
    },
    {
      "id": "L3-1",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "incomplete earlier fix",
      "issue": "Readiness records L3-1: the corrected verification still sent P5 implementation I1-2 to readiness --review",
      "location": "docs/supporting/readiness-records/plan.md",
      "requirement": "The plan's verification must be something the implementer can run and read.",
      "trigger": "Step 6 of the plan: running readiness --review on the review that the P5 implementation I1-2 triage binds.",
      "impact": "That one check would fail with no Open findings section; the line's removal itself was implementable.",
      "evidence": "docs/supporting/deliverables-claude/review/implementation-lap-1.md has no Open findings heading; the other five bound reviews have one.",
      "reason": "The reviewer's severity stands. It is the remainder of L2-2 and was fixed with it at the maintainer's choice of 2026-11-18 (interview 4). Its known-issues line says it is fixed.",
      "recovery": "None needed: both P5 lines are now checked in the list's Git history."
    },
    {
      "id": "L3-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "Readiness records L3-2: the plan claimed that recognising a dated heading changes no saved hash",
      "location": "docs/supporting/readiness-records/plan.md",
      "requirement": "The plan's statement of what the change leaves untouched must match the evidence checked.",
      "trigger": "A saved lap that already has a dated appendix, read after the change.",
      "impact": "Its computed review hash differs from the one computed today. No saved triage or settlement binds such a hash, so nothing stops validating.",
      "evidence": "project-a, docs/supporting/reviews/phase-1/wave-24/check-parity-coverage/lap-5.md, has a dated section from line 61 that today's hash includes.",
      "reason": "The reviewer's severity stands. Fixed in the plan at the maintainer's choice of 2026-11-18 (interview 4): part 4 now says which hashes change and what was checked. Its known-issues line says it is fixed.",
      "recovery": "None needed: no saved record binds an affected hash."
    }
  ]
}
```

The lap file's SHA-256 when this was written:
`8b1ca08b326de96aed276591c2c6fe14fde5b966baf28fd7f47c5e01411677ff`.
