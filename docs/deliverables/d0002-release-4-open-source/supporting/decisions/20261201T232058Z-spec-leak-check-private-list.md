---
type: log
summary: spec-leak-check-private-list: the user's answer, word for word.
---

**Asked:** The leak check reads your Projects folder names at run time and flags them in tracked files. One folder, project-o, is an ordinary word: 120 tracked files use "project-o" (the charter among them), so the check can't pass as the spec stands. Codex wants a fixed rule that commits no private name. Separately, short names like project-a match no folder, so after the cleanup nothing would stop one coming back. How should the check handle this?

**Options:** Private list (Recommended) — The check also reads a small file outside the repo on this machine: words it never flags (project-o) and extra names it always flags (project-a and other short names). Nothing private is committed, and it closes the short-name gap. In CI only the committed patterns run. | Skip project-o in code — The check's code skips project-o by name. Simplest, but the public repo then names one of your folders, and short names stay unguarded. | Move the folder — You move project-o out of ~/Projects, so the check never sees it. No exemption needed, but short names stay unguarded.

**Answer:** Private list (Recommended)
