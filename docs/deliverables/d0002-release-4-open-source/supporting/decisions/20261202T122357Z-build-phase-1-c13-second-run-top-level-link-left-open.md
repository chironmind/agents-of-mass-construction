---
type: log
summary: build-phase-1-c13-second-run-top-level-link-left-open: the user's answer, word for word.
---

**Asked:** One more rewrite-mode candidate issue, from the builder that fixed lap 2. Take a link to a file at the repo's top level that is named after one of your projects. The first run now keeps that link working and exits 1, reporting the name it couldn't rewrite. The gate checker found exit 1 matches the brief. A second run on the same file would relabel the link and break it. Reach: no top-level file or folder in this repo carries a project name or a private-list word (I checked), so no run here can hit it. The checker found it is separate from the finding just fixed, and the brief doesn't say what such a link should become. I recommend leaving it open, with no code. What should happen?

**Options:** Leave it open (Recommended) — No code. One line in docs/KNOWN-ISSUES.md links this decision. Lap 3's review goes on as it stands. | Fix it now — The brief gets a small change saying what such a link becomes; the next fix builder makes it with a test, then the gate and a review lap. | Stop — Save the work and stop the run here; lap 3 is recorded first.

**Answer:** Leave it open (Recommended)

Scope: candidate C13 (docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md), tools/leak_check.py Rewriter.text, brief wave-2/add-the-leak-checks-rewrite-mode of d0002 phase 1.
