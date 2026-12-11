---
type: log
summary: leak-check-before-push: the user's question and answer, word for word, on keeping the leak check tracked and a check before every push.
---

**Issue:** B118: nothing runs the leak check before a push; the owner can push straight to main and release, past the rule that asks for a PR and CI, and CI runs the check only after a push to main and without the private list, so a commit made by hand can reach the public repo with a private name in it

**Where:** tools/leak-check.sh and .github/workflows/ci.yml (the "Leak check" step)

**Raised by the user:** why can't we add the repo name into that folder? also does it even make sense to have this checked in, as its open source no one else is going to be able to run this script, shouldn't it just be a local gitignore script that run before every push into the repo?

**Asked:** Your "before every push" point is right, though. You can push straight to `main` past the branch rules, and CI only runs after the push, when the leak is already public. Right now nothing on this machine checks before a push. Should I add the two lines to your private file and rerun the check, then set up the hook?

**Options:** a chat question. Now: the check runs at AMC's gates and in CI after a push; nothing runs before a push | Suggested: move it out of the repo to a local pre-push script | Recommended: keep the script where it is, and add a two-line pre-push hook in this clone that runs it

**Answer:** fine, let's keep it and add those two lines. add the "before any push" point to the known issues markdown and find somewhere for it in the roadmap
