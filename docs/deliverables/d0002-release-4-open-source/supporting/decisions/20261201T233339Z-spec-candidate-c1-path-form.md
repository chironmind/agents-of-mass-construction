---
type: log
summary: spec-candidate-c1-path-form: the user's answer, word for word.
---

**Asked:** A writer raised a candidate issue: since the leak check never flags "project-o", it can't catch a real reference to your project-o folder either; such a line would reach the public repo unflagged. Today no tracked file names it by path (no "Projects/project-o" or "project-o/"); its 120 hits are the ordinary word. What should happen?

**Options:** Catch it in path form (Recommended) — Fix within scope: never-flag words are still flagged as a path segment (Projects/project-o, project-o/…), the way agents quote folders, while the plain word in prose stays. Deterministic, with a synthetic test. | Leave it open — Accept that the check never flags that word; it goes on the known issues list with this decision, to revisit before the public repo is pushed. | Stop — Stop the run here; the spec stays as it is until you decide.

**Answer:** Catch it in path form (Recommended)
