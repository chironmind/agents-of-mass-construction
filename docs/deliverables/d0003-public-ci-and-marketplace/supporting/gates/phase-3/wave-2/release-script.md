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

## Round 2 (full)

- Checked: 7700f80
- Send-backs: 0 of 2, revision: draft

I found no new notes. I checked the diff against the brief and the plan rows. I did not rerun anything, since the gate already ran the tests and checks.

Script, checked against the brief:
- **Tree and modes:** the package tree mapping, the `tests/` exclusions and `LICENSE` all match. The script keeps modes and reuses every blob by sha except the `skills/<name>/SKILL.md` rewrite, which `is_skill_file` limits to that exact depth.
- **Commit path:** it commits through a temporary index in the git dir, removed in a `finally`. It passes `-p <tip>` only when the branch exists, adds `-S` when `commit.gpgsign` is `true`, and writes the message `package: <from> <full sha>`. `update-ref` takes the old tip, or an empty string when there is none.
- **Failures:** any failure of `commit-tree` raises `Failed`. The script prints git's stderr, exits 1 and writes no ref. An unresolvable `--from` or a source with no `claude/` also exits non-zero with no ref written.
- **No stray network or tag calls:** it never pushes, fetches or tags.

Tests, checked against the brief:
- **Nine tests:** all nine are in one class, `ReleasePackageTests`. Their expected values are hand-written rather than taken from the script's output.
- **Environment and no-identity case:** every script run gets the isolated environment (empty `HOME`, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1`, `LC_ALL=C`, no `EMAIL` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`). The no-identity test sets `user.useConfigOnly`.
- **Signing test:** it covers both the first run and a run on top of an existing tip.
- **Real-content test:** it asserts the validator JSON shape and `--strict`, the 8 skills and 6 agents, the tree modes and the README equality. It also covers the SKILL rewrite, the `amc_check.py` run and that the branch name equals `source.ref`.

I saw no unused code and no lint suppressions.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/risks.md, docs/GLOSSARY.md, diff, .git/amc-worktrees/d0003/phase-3-release-script/tools/release_package.py, .git/amc-worktrees/d0003/phase-3-release-script/tools/test_release_package.py

pass
