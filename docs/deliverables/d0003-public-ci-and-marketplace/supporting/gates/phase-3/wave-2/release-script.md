---
type: log
summary: "Pre-review gate of phase-3/wave-2/release-script: each round's checker notes, word for word."
---

## Round 1 (full, incomplete)

- Checked: 7700f80
- Send-backs: 0 of 2, revision: draft
- Missing: the reply has no `read:` line, so every path under `Must read:` is missing: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/risks.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-3-release-script/tools/release_package.py, .git/amc-worktrees/d0003/phase-3-release-script/tools/test_release_package.py

I read the diff and all the required inputs and found no new note. The diff's two files are new and the same ones the brief names. The script and the nine tests match the brief.

I did not re-run anything, as instructed.

- **Script behaviour:** it matches the brief on every point.
  - It reads the source commit's tree with `ls-tree -r -z`.
  - It keeps the mode of every entry.
  - It rewrites `${CLAUDE_PLUGIN_ROOT}/../common` only in files named `SKILL.md` directly under `skills/<name>/`.
  - It commits by plumbing, using a temp index inside the git dir that a `finally` removes.
  - It passes `-p` with the old tip only when the branch exists, and `-S` only when `commit.gpgsign` is true.
  - The message is `package: <from> <sha>`, and `update-ref` takes the old value or `""`.
  - A failing `commit-tree` (no identity, signing fails) raises, prints git's stderr, exits 1 and writes no ref.
  - A missing `--from` exits 2 through argparse, and an unresolvable ref or a source with no `claude/` exits 1; each writes no ref.
  - It never pushes, fetches or tags.
- **Tests:**
  - All nine are in the one class `ReleasePackageTests`.
  - Every script run gets the isolated env: an empty `HOME`, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1`, `LC_ALL=C`, and no `EMAIL`, `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
  - Each test fails without the script. The only part of the signing test that would pass on its own is the non-zero exit check, and the test also asserts a successful build in that same test.
- **No other findings:** there is no uncalled code, lint suppression, citation by line number, or glossary mismatch.

pass
