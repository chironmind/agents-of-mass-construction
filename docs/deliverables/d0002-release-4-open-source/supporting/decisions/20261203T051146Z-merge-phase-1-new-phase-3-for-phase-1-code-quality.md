---
type: log
summary: merge-phase-1-new-phase-3-for-phase-1-code-quality: the user's answer, word for word.
---

**Asked:** You said "a grep followed by some rules would be able to do the same and be more reliable", and the measurement agrees: a 17-line grep script matches the 1,150-line Python check line for line. Phase 1's real output is the cleaned records (6,141 hits on main down to 0). Now: phase 1 is ready to merge with the Python tool and its tests in it. Suggested: merge phase 1 for the records, then through /amc:spec change phase 2 (which builds CI anyway) to replace the Python tool and its tests with the grep script, add an AGENTS.md line telling agents to keep paths and personal data out, and run the script in the checks and CI. Fixing AMC's hand-ins to pass repo-relative paths goes on the backlog. How do you want to go on?

**Options:** Merge, grep in phase 2 (Recommended) — Merge phase 1 for the cleaned records; then /amc:spec changes phase 2: grep script replaces the Python tool and its tests, AGENTS.md line added, script in checks and CI. Hand-in paths go on the backlog. | Merge as is, backlog rest — Merge phase 1 unchanged and keep phase 2 as planned; the grep replacement, the AGENTS.md line and the hand-in fix go on the backlog for later. | Drop phase 1 — Don't merge. Reverse intake's answer on old records through /amc:spec, leave the records out of the public snapshot, and fix the 4 plugin lines and the backlog by hand.

**Answer:** We need a new phase that is to fix all the bad quality code that was introduced in phase 1, let's leave phase 2 to do what it is going and we'll have a phase 3 to fix all of this
