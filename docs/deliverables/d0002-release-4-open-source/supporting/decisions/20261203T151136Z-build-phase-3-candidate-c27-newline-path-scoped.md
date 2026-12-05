---
type: log
summary: build-phase-3-candidate-c27-newline-path-scoped: the user's answer, word for word.
---

**Asked:** The fix builder raised a new limitation in the grep leak check.
Now: if a tracked file's path contains a newline, the check stops with "the scan failed" (exit 2). It never passes silently. None of the repo's 3480 tracked paths has a newline, and the script is at its 80-line limit.
Suggested (by the builder): rename such a path when one appears; fix it then.
I recommend leaving it open as a known issue. It can't happen today, it fails loudly, and a fix would push the script past the brief's 80-line limit.
What should happen?

**Options:** Leave it open (Recommended) — Add one line to the known issues list, linked to this decision: revisit when a tracked path with a newline appears. | Fix it now — A fresh builder handles such paths within this brief. It must stay within 80 lines or report that it can't, and then goes through the gate and Codex again. | Stop — Save the work, write the handoff note and end this run.

**Answer:** Leave it open (Recommended)
Scope: candidate C27 (docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md): a tracked file whose path holds a newline makes the leak check stop with "leak check: the scan failed" (exit 2) instead of checking it; in tools/leak-check.sh, its path list (tr and cut of the git grep output); brief wave-1/add-the-grep-leak-check of d0002 phase 3.
