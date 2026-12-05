---
type: review
summary: Codex lap 2 (final) on the v1 build plan: lap-1 findings resolved, 1 new blocking finding settled by the user.
lap: 2
verdict: not ready
---

# v1 build plan, Codex lap 2

## Prompt

You are reviewing a build plan for a Claude Code plugin called AMC: PLAN.md in this folder,
against CHARTER.md (the authority) and GLOSSARY.md. This is the SECOND AND FINAL review lap.
Read only CHARTER.md, GLOSSARY.md, PLAN.md, lap1/review-lap1.md (your first lap's findings)
and lap1/PLAN.md (the version lap 1 reviewed; lap 1's line numbers refer to it). Do not look
anywhere else. Diffing PLAN.md against lap1/PLAN.md shows exactly what changed.

AMC's purpose: when building complex projects with AI, keep an audit trail and drive
spec-driven development, so every decision stays queryable later. A previous attempt failed
by over-engineering: review loops that never converged, very long documents, and every edge
case turned into a rule. Do not push this one the same way.

All six lap-1 findings were accepted and fixed. After the fixes the orchestrator re-read the
whole plan and made two small wording changes: the brief-set review now says each lap covers
every brief up to the lap limit, and the merge stage spells out the local and PR merge
styles. The decisions table (P1-P3, Q1-Q8) still records the user's own choices; do not
re-raise them unless the plan's wording causes a concrete misbehavior.

Your task:
1. For each lap-1 finding, state RESOLVED or NOT RESOLVED, with one sentence of evidence
   and the line.
2. Report any NEW problem the changes introduced, using the same bar as lap 1: BLOCKING only
   if it would change how the plugin or an agent behaves; otherwise MINOR. No prose style,
   formatting or wrapping, and nothing about text that did not change. At most 5 new
   findings, each with file and line, the problem in one or two sentences, and a
   one-sentence fix.

End with a one-line verdict: "ready", "ready with edits" or "not ready".

## Reply

1. **RESOLVED** — Goal, non-goal and phase changes explicitly require renewed spec review and user approval ([PLAN.md:113](<review-dir>/PLAN.md:113)).
2. **RESOLVED** — Phase selection follows completion on main and directs an unfinished phase with an approved plan to its next stage ([PLAN.md:133](<review-dir>/PLAN.md:133)).
3. **RESOLVED** — The brief test, project checks and diff check explicitly repeat after every revision, including a user-selected final-lap fix ([PLAN.md:92](<review-dir>/PLAN.md:92)).
4. **RESOLVED** — A merged fix brief restarts the merge stage, refreshing the summary and rerunning checks before approval ([PLAN.md:157](<review-dir>/PLAN.md:157)).
5. **RESOLVED** — Each invoking skill supplies the resolved plugin root for substitution before commands execute ([PLAN.md:56](<review-dir>/PLAN.md:56)).
6. **RESOLVED** — Skill discovery is checked as skills are added in steps 4–7, with all six required after step 7 ([PLAN.md:195](<review-dir>/PLAN.md:195)).

One new finding:

- **BLOCKING — [PLAN.md:96](<review-dir>/PLAN.md:96).** The revised send-back rule covers the entire gate but permits “review as it is” after retries run out, including when tests or allowed-files checks still fail, contradicting RULE-9 and the must-pass requirement immediately above. **Fix:** Limit that fallback to whole-read readiness concerns; unresolved mandatory-check failures go to the user as blockers.

not ready
