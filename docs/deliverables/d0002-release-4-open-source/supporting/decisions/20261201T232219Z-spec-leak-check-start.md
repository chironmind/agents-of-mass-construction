---
type: log
summary: spec-leak-check-start: the user's answer, word for word.
---

**Asked:** When does the leak check start running? The cleanup phase builds the check first, while 567 tracked files still hold personal data. The intake says the check runs on every brief once it exists, but run on the whole repo it fails every cleanup brief until the last one. The spec today adds it to the checks only at the phase's end, which Codex says skips the agreed checks during the cleanup.

**Options:** Own area, then whole (Recommended) — Each cleanup brief's test runs the leak check on the files it cleaned, and must pass there. The phase's last brief runs it on the whole repo. Its command joins the checks at the phase's end, for phase 2 and after. | Shrinking dirty list — The check runs on the whole repo from the first brief, skipping a committed list of not-yet-clean files (paths only). Each cleanup brief removes its files from the list; the list is empty at the end. More machinery, but the whole-repo check runs throughout. | Build the check last — The cleanup briefs come first, each proved by its own search test. The leak check is built last, passes on the whole repo, and joins the checks.

**Answer:** Own area, then whole (Recommended)
