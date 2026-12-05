---
type: log
summary: merge-phase-2-candidate-c19-phase-3-covers-untracked-paths: the user's answer, word for word.
---

**Asked:** An undecided issue from phase 2's plan: the leak check (tools/leak_check.py), given a file git does not track, prints "0 files, 0 hits" and passes. I reproduced it just now. Now: phase 2's tests worked around it by asserting the file count, and phase 3 deletes this script for a grep script whose plan isn't written yet. Suggested (plan writer): phase 3 covers it. Recommended: add one line to phase 3's part of the spec (Constraints, the grep script's design): "it never passes silently on a path git does not track: it fails or says so in its output". That's a small change to the approved spec, rechecked before commit, with no known-issue line. The spec is on the progress page. What should happen?

**Options:** Phase 3 covers it (Recommended) — Add that line to the spec's phase 3 grep-script design and commit it as a change you approved. No known-issue line. | Leave it open — Add a known-issue line: the old script passes untracked paths; phase 3 replaces the script. The spec stays unchanged. | Stop — Stop the merge stage here, with everything committed.

**Answer:** Phase 3 covers it (Recommended)

Candidate: C19 (docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md), tools/leak_check.py, tracked_files.
