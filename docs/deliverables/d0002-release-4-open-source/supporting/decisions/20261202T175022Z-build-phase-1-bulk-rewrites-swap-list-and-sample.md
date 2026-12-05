---
type: log
summary: build-phase-1-bulk-rewrites-swap-list-and-sample: the user's answer, word for word.
---

**Asked:** Four of wave 4's five cleanup changes are bulk rewrites too big to read whole: 123 to 198 files each, with diffs of 0.6 to 3.7 MB. Their tests and the five checks pass. Now: the procedure has the checker read every touched file and Codex the whole diff, which neither can finish. Suggested: give both a generated list of every distinct text swap the rewrite made (11 to 230 per change, with counts and an example file each, plus the few one-sided edits), and have them read the full diff of a sample of files. How should the gate and the review read these four?

**Options:** Swap list + sample (Recommended) — Checker and Codex read the brief, the swap list, the one-sided edits and a sample of files in full. The gate record and the review prompt say so, and an AMC note records the gap in the procedure. | Split across checkers — Several checkers per change each read a slice of the files in full, about 30 to 40 checkers in all. Codex reads as much of the diff as it can. | Procedure as written — Tell each checker to read every touched file. An incomplete round reruns once, then the run asks you again. | Stop the run — Save the work and a handoff note. Nothing from wave 4 merges yet.

**Answer:** Swap list + sample (Recommended)
