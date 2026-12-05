---
type: review
summary: Codex lap 4 on the v1.3 audit plan, scoped: ready, L1-2 resolved, nothing new.
lap: 4
verdict: ready
codex_session: 01a1a13e-6983-7220-8161-3d49be742f76
---

# Codex lap 4

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. The plan is <plan>. Change nothing.

What this plan must do: before demo run 3, give the maintainer a way to attribute every context token of a run (by stage, role and category, with turn types) from Claude Code's transcripts, save that audit with each run's archive, keep each run's transcripts outside the repo before Claude Code's 30-day cleanup deletes them, and record the transcript facts it relies on in the release checks, all without changing what `amc_check.py usage` reports, without committing private transcript content, and without risking data on a machine with no backups.

A finding is BLOCKING only if it would change behaviour (wrong numbers, lost or exposed data, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

This is lap 4. These findings were open after lap 3; `resolved` uses their numbers:
1. **L1-2** **BLOCKING** — `<plan>:64` — Character-weighted allocation reconciles totals but does not measure exact category tokens, because different items have different token densities. Assigning the entire delta to visible items whenever any exist also absorbs unobserved input into those categories, so the reported unrecorded percentage cannot establish attribution completeness. **Fix:** Separate exact recorded totals from explicitly estimated category shares, preserving mixed or unverified deltas as unresolved in the exact accounting. (Lap 3: NOT RESOLVED — unrecorded input still disappears into categories whenever the combined delta falls below the character-based cap, allowing zero unresolved tokens despite incomplete attribution.)
Read only the files this finding names and the fix, which is the plan's lines 1-5 (summary) and 76-92 (the plan is not in git, so these line ranges are the fix's diff); nothing else. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence. Then report new problems in that fix, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:80-88 separates estimated category shares from exact accounting and explicitly states that mixed unrecorded input can enter those estimates, leaving category completeness unproven.

### Findings

None.

**Verdict:** ready

## Open findings

None.
