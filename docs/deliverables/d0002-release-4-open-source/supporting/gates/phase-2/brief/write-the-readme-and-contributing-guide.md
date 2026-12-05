---
type: log
summary: Pre-review gate of phase-2/brief/write-the-readme-and-contributing-guide: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the draft found 0 hits (all ok).

read: ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-licence-code-owners-security-policy-and-code-of-conduct.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md, ./codex/README.md, ~/Projects/amc-release/common/templates/brief.md, ./AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

I also ran read-only `sed` and `git grep` on `claude/.claude-plugin/plugin.json`, the `claude/skills` folder listing and the test folders. `plugin.json` line 4 is the `description` the brief cites. `claude/skills` holds exactly the eight skills. The pin search finds no test that reads these root files, so "none" is right.

Extra checks:
- 1. Row match: wave 2, title and `files` match the plan row.
- 2. Name overlap: none. This brief creates only `README.md` and `CONTRIBUTING.md`, and the wave-1 briefs create other files.
- 3. Test: every check fails today, because `test -f README.md` fails first. No `rm`, no `git diff HEAD` or `git status`. The link check uses `git ls-files`. The leak check requires `2 files, 0 hits; run-time names: read`.
- 4. Values: the slogan, the eight commands, `$amc:intake`, the three install commands, the links and the `codex/README.md` line ranges (7-15 and 36-79) match the plan, spec and `codex/README.md`. No check command is copied, and the files point to `.github/workflows/ci.yml` and `AGENTS.md` → `## Commands`.
- 5. Durability: the text stays true after the other briefs merge and after phase 3, since it names no check command.
- 6. Writer's readings: none contradicts the plan or spec.

notes:
G1-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md:20-21 — The Task says "The test makes a scratch folder at `~/Projects/amc-probes/d0002-p2-b4`... remove it by hand afterwards." The `test` only runs `export TMPDIR=$HOME/Projects/amc-probes/d0002-p2-b4`. It has no `mkdir -p`, so nothing creates the folder. Trigger: the builder runs the test on a correct build. Consequence: if `claude plugin validate` writes under `TMPDIR`, it may fail on a folder that does not exist, and the instruction to remove a folder that was never created is wrong. Evidence: code path (the `test` value); unverified whether `claude` fails on a missing `TMPDIR`. Origin: new in this work. — Add `mkdir -p $HOME/Projects/amc-probes/d0002-p2-b4;` before the `export` in `test`, which also makes the Task sentence true. Alternatively, drop the Task sentence and the `export`.
G1-2 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-2/write-the-readme-and-contributing-guide.md:69-71 — The Context says "`.github/PULL_REQUEST_TEMPLATE.md` (wave-1 brief) names `CONTRIBUTING.md`... keep `CONTRIBUTING.md` consistent. This brief does not depend on the issue forms." The PR template belongs to the issue-forms brief, which is absent from `depends_on`. Trigger: the builder follows "keep consistent" with a file the brief says it does not depend on. Consequence: the instruction rests on a file whose presence the frontmatter does not guarantee. It is present only because the whole of wave 1 merges first. Evidence: code path (`depends_on` versus the Context bullet); the plan's Brief 2 section confirms the PR template belongs to that brief. Origin: new in this work. — Either drop the "keep consistent" instruction and rely on the CONTRIBUTING requirements already written in Task (lines 47-54), or add `wave-1/add-the-issue-forms-and-pr-checklist` to `depends_on`. The first keeps the writer's reading that the brief does not depend on the forms.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits (all ok).

L1-3 [blocking] resolved: the test now requires the five install strings in README.md and the eight strings in CONTRIBUTING.md, so an empty CONTRIBUTING.md or a README.md with no install commands fails; I reran the content checks in the probe folder, where the ok sample passes and both counterexamples (bad1, bad2) fail.
G1-1 [minor] resolved: `mkdir -p $HOME/Projects/amc-probes/d0002-p2-b4;` now comes before the `export` in the test, and the Task sentence says "`mkdir -p`", so it is true.
G1-2 [minor] resolved: the PR-template "keep consistent" bullet is gone; the Context now says the brief depends on neither the issue forms nor the PR checklist.

Checks on the changed lines, no new notes:
- Install strings: the three Codex commands match codex/README.md lines 12-14 character for character. The spec line 123 gives `claude --plugin-dir <path>/claude` and the plan gives the repo URL. In the test, `'$amc:intake'` and the `"$PWD/codex"` string sit inside single quotes, so the `$` is literal; the ok sample passes them.
- CONTRIBUTING.md strings: `How changes are made`, `Areas and who edits them` and `## Commands` are current AGENTS.md headings. `becomes a backlog entry` is the plan's wording. The links and `.github/workflows/ci.yml` come from the plan. The vendor-boundary sentence is not verbatim in any source: it paraphrases the AGENTS.md area table and the plan's "each edition's area", and the brief tells the builder to write it word for word, so the builder can act on it.
- Every added check fails before the build, because the test begins with `test -f` and neither file is tracked today, and passes on the ok sample.
- No required string is a check command.

read: diff, plan.md, spec.md, AGENTS.md, codex/README.md, probe content.sh

pass
