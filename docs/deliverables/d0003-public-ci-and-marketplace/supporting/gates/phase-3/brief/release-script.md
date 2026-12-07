---
type: log
summary: Pre-review gate of phase-3/brief/release-script: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok (145 lines, cap 150); the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok (no `rm`). The checker was given this repo's `common/CHARTER.md` and `claude/CHARTER.md`, as at phase 2's briefs stage (the release's copies lag the merged phases; maintainer note of 2026-12-07).

Round 1 (full) on `phase-3/brief/release-script`: no blocking note and three minor ones.

What checked out:
- The brief's `wave`, title and `files` match plan row 297, and `depends_on` matches the plan's `## Waves`.
- The other wave-2 brief, `wave-2/install-route-texts`, creates none of the script's names. It says outright that it creates neither file.
- The nine tests cover every item the plan fixes: tree, modes, SKILL rewrite only, root then child, message, `origin` untouched, signing fails, no identity, the env pins, and the real-content run. All of them fail before the build, because the script file does not exist.
- The risk report's medium mitigation is carried in full.
- The script writes only a local branch and never pushes, fetches or tags. The test scratch stays under `TMPDIR`.
- The "Tests that pin this behaviour" section is correct. `git grep` shows no test reads `tools/` beyond `tools/test_*.py`, and `claude/tests/test_host_layer.py:21,85` pins `../common` on main.
- I checked the citations against the branch. Those that hold are `claude/reference/host-claude.md:12`, `claude/tests/test_host_layer.py:21,85`, `tools/test_backlog.py:1-12`, `claude/tests/test_usage.py:51-62`, `.github/workflows/ci.yml:37-38` and `claude/skills/intake/SKILL.md:8,13,14`.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/install-route-texts.md, common/CHARTER.md, claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md:47 — The brief says the `../common` lines are "lines 7 and 12-14 in each" of the 8 SKILL files. The files differ, as shown by `git grep -n -F '../common' -- claude/skills`:
  - `briefs`, `build`, `merge`, `pbbm` and `plan` have lines 7 and 12.
  - `settings` has 7, 12 and 13.
  - `intake` has 8, 13 and 14.
  - `spec` has 8 and 13.
  A builder who trusts the blanket range could write a hand-checked list that is wrong. Evidence: code path (`git grep`). Origin: new in this work. — Change the text to say the lines vary by file (7-14), keeping the `intake` example, or drop the range.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md:36 — The CLI paragraph says the script "Prints the new commit's full sha and the line `git push origin claude-package`". Test 4 (line 104) asserts that "the printed first line is that commit's sha". The script spec fixes no order or line layout, so a build that prints both on one line, or the push line first, fails the test. Evidence: code path (the two lines of the brief). Origin: new in this work. — Say in the script section: stdout line 1 is the sha, line 2 is the push line.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md:87-89 and 102-103 — Fixture A has a bare clone with "remote `origin` to a second `git init --bare` repo", and test 4 needs "a source change and a second run". Two things are unspecified:
  - `git clone --bare` already creates `remote.origin.url`, so `git remote add origin` would fail; the brief does not say whether to `set-url`.
  - The script never fetches, and the bare clone's `origin` is the second bare repo. So the brief does not say how the source change reaches the repo the script runs in (for example, commit in the source and `git push <bare clone> main`).
  Evidence: code path (`git clone --bare` config; the script's no-fetch rule). Origin: new in this work. — Say that `origin` is repointed with `remote set-url`, and that the second-run source change is committed in the source repo and pushed to the bare clone's `main` by path.
