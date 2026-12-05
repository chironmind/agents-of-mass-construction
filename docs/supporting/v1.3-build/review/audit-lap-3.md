---
type: review
summary: Codex lap 3 on the v1.3 audit plan, scoped: not ready; L2-1 resolved, L1-2 open, fixed by stating the limit.
lap: 3
verdict: not ready
codex_session: 01a1a13b-ee0a-7bf2-8d72-7fcf39bb0c14
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. The plan is <plan>. Change nothing.

What this plan must do: before demo run 3, give the maintainer a way to attribute every context token of a run (by stage, role and category, with turn types) from Claude Code's transcripts, save that audit with each run's archive, keep each run's transcripts outside the repo before Claude Code's 30-day cleanup deletes them, and record the transcript facts it relies on in the release checks, all without changing what `amc_check.py usage` reports, without committing private transcript content, and without risking data on a machine with no backups.

A finding is BLOCKING only if it would change behaviour (wrong numbers, lost or exposed data, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

This is lap 3. These findings were open after lap 2; `resolved` uses their numbers:
1. **L1-2** **BLOCKING** — `<plan>:64` — Character-weighted allocation reconciles totals but does not measure exact category tokens, because different items have different token densities. Assigning the entire delta to visible items whenever any exist also absorbs unobserved input into those categories, so the reported unrecorded percentage cannot establish attribution completeness. **Fix:** Separate exact recorded totals from explicitly estimated category shares, preserving mixed or unverified deltas as unresolved in the exact accounting. (Lap 2: NOT RESOLVED — single-category steps were still labelled exact without establishing that their recorded items explain the entire delta.)
2. **L2-1** **MINOR** — `<plan>:124` — The plan records these transcript facts as verified for Claude Code 2.1.317, but the sampled run-2 main transcript records producer version 2.1.316. Analysing that transcript does not establish the facts for 2.1.317 as required by RULE-30. **Fix:** Record the transcripts' producer version and require a short 2.1.317 probe before marking the transcript facts verified for that release.
Read only the files these findings name and the fix, which is the plan's lines 76-100, 123-132 and 138-145 (the plan is not in git, so these line ranges are the fix's diff); nothing else. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence. Then report new problems in that fix, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **NOT RESOLVED** — <plan>:80–84 labels category allocations as estimates, but unrecorded input still disappears into categories whenever the combined delta falls below the character-based cap, allowing zero unresolved tokens despite incomplete attribution.
2. **RESOLVED** — <plan>:127–131 records the sampled transcripts' 2.1.316 producer version, requires checking a 2.1.317 transcript before verification for that release, and includes producer versions in audit reports.

### Findings

None.

**Verdict:** not ready

## Open findings

1. **L1-2** **BLOCKING** — `<plan>:64` — Character-weighted allocation reconciles totals but does not measure exact category tokens, because different items have different token densities. Assigning the entire delta to visible items whenever any exist also absorbs unobserved input into those categories, so the reported unrecorded percentage cannot establish attribution completeness. **Fix:** Separate exact recorded totals from explicitly estimated category shares, preserving mixed or unverified deltas as unresolved in the exact accounting.
