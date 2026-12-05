---
type: log
summary: build-phase-1-c12-symlinked-path-left-open: the user's answer, word for word.
---

**Asked:** Another candidate issue in the rewrite mode, raised by the builder that fixed lap 1. An absolute PATH that reaches the repo through a symlinked folder could be rescanned at a path git doesn't select, so the run might exit 0 while hits remain. This is unverified; git may refuse the path instead. Reach: every rewrite in the later briefs passes repo-relative PATHs, and no folder on the repo's own path is a symlink, so no planned run can hit it. The gate checker found it is a separate case, not part of the absolute-PATH finding just fixed, so it's your call. A fix would be about one line (resolve symlinks on both sides) plus a test and a small change to the brief. I recommend leaving it open. What should happen?

**Options:** Leave it open (Recommended) — No code. One line in docs/KNOWN-ISSUES.md links this decision. Lap 2's review goes on as it stands. | Fix it now — The brief gets a small change; the next fix builder resolves symlinks on both sides with a test, then the gate and a review lap. | Stop — Save the work and stop the run here; lap 2 is recorded first.

**Answer:** Leave it open (Recommended)

Scope: candidate C12 (docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md), tools/leak_check.py rewrite(), the rel list, brief wave-2/add-the-leak-checks-rewrite-mode of d0002 phase 1.
