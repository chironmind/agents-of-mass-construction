---
type: log
summary: spec-grep-script-one-test-file: the user's answer, word for word.
---

**Asked:** At the merge you chose: "grep script replaces the Python tool and its tests".
Now: the draft drops the tests, so nothing proves the script's rules. If a rule breaks, the script finds nothing and CI passes. The checker asks where the script's test cases live.
Suggested: one small test file under tools/ that runs the script on made-up folders: the spec's flagged and not-flagged examples, and names written as two words.
What should prove the grep script?

**Options:** One small test file (Recommended) — The tools suite runs it in the checks and CI, so a broken rule fails. It covers the spec's examples and two-word names on made-up folders. | No test file — The brief that writes the script checks the examples once while it is built. After that, only CI's run of the script on the repo checks it.

**Answer:** One small test file (Recommended)
