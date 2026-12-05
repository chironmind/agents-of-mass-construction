---
type: review
summary: Codex lap 3 on the v1.5 plan: not ready, lap 2's 3 resolved, 1 blocking, fixed.
lap: 3
verdict: not ready
codex_session: 01a1a9e4-7bc6-7451-8fde-2ac0765819e9
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository, lap 3. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, defaults.json, everything under reference/, skills/ and agents/, scripts/amc_check.py and tests/. Do not look anywhere else, and change nothing.

What this plan must do: release v1.5 of the plugin from demo run 4: (a) plan mode's approval dialog is a stop's approval, and after an approved merge that cleared context the fresh context goes on to the next phase's plan (Draft 8, RULE-27), with a working Remote Control path; (b) the Codex preflight alone and denied paths kept from the session and subagents; (c) full checker rounds read their required inputs and show it, with one automatic redo; code rounds read the brief, its inputs and the project glossary (Draft 8, RULE-11); (d) a measured default_spawn_pct; (e) the design's support file saved. The interview record at the end of the plan is the maintainer's words; do not review it.

Lap 2 raised these findings; the plan's "Codex review of this plan" section gives what was done with each. Check each: resolved, or still open.
1. [BLOCKING] The approve form's Next was the command before the approval (/amc:spec at the spec stop), so the fresh context would stop after recording.
2. [BLOCKING] The automatic full retry did not carry the incomplete round's notes, so a pass could drop a blocking note.
3. [MINOR] Leaving the plugin glossary out of code-checker tasks contradicted RULE-14.

Review only the lap-2 fixes and anything they break, for what matters: a lost or misrecorded approval or note, a held or doubled run lock, a stage that cannot continue, a contradiction with the charter (including Draft 8), the glossaries, the scripts or tests. Suggest no speculative edge cases: a failure that has not happened and is no different from today's is not a finding.

A finding is BLOCKING only if it would change behaviour; anything else is MINOR (RULE-12). At most 5 new findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` lists each lap-2 finding by number with RESOLVED or OPEN and one line of evidence.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:87 now sets Next to /amc:pbbm after approval and separately preserves Resume.
2. **RESOLVED** — <plan>:143-146 requires the full retry to carry prior notes verbatim with their IDs and settle each before new notes.
3. **RESOLVED** — <plan>:139 restores giving code checkers the plugin glossary, satisfying RULE-14.

### Findings

1. **BLOCKING** — `<plan>:139` — The restored plugin glossary is explicitly optional to read, but step 2a declares a round incomplete whenever read: omits any path the task gave. A compliant code checker omitting that glossary therefore triggers an unnecessary redo and, if repeated, a user blocker. Fix: Make step 2a compare read: only against explicitly required reading paths, excluding the optional plugin glossary.

**Verdict:** not ready
