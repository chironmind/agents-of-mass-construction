---
type: log
summary: "Pre-review gate of phase-2/wave-1/add-the-ci-workflow: each round's checker notes, word for word."
---

## Round 1 (full, incomplete)

- Checked: cf1df2aa
- Send-backs: 0 of 2, revision: draft
- Missing: docs/GLOSSARY.md
- Recorded through the leak check's rewrite, run on this record alone: the reply's `read:` line quoted absolute paths under the home folder; each is written from `~`.

read: ~/Projects/amc/.git/amc-worktrees/d0002/phase-2-add-the-ci-workflow/docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md, docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md, AGENTS.md, diff, .github/workflows/ci.yml

I did not read `docs/GLOSSARY.md`. I only counted its lines, so the `Must read` list is not fully met. The change uses no project-specific terms, so I don't expect that to change the result.

The workflow matches the brief and the plan's `### Brief 3: the CI workflow` section:
- The name is `CI`.
- `on` has `push` with `branches: [main]` and `pull_request` with no filter.
- `permissions` is `contents: read`, and the file has no `secrets.` text.
- There is one job, `checks`, on `ubuntu-24.04`.
- There are 11 steps in the pinned order, and the seven check steps each carry `if: ${{ !cancelled() }}`.
- Each `run` holds only its command on one line.
- No other file is touched.
- The file has no absolute path, user name or email.

pass

## Round 2 (full)

- Checked: cf1df2aa
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md, docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md, AGENTS.md, docs/GLOSSARY.md, diff, .github/workflows/ci.yml

I found nothing to note. `.github/workflows/ci.yml` matches every pinned value in the brief, and the diff touches only that file.

- Triggers and permissions: `push` on `main` and an unfiltered `pull_request`, with `permissions: contents: read`. The file has no `secrets.` text.
- Job: one job `checks`, named `checks`, on `ubuntu-24.04`, with no matrix.
- Steps: there are 11. Checkout `v7`, setup-node `v7` with `"24"`, the `TMPDIR` step and the two pinned CLI installs come first. Then come the seven check steps in the brief's order, each with `if: ${{ !cancelled() }}`.
- Commands: each `run` is one line and exact. The leak check is `python3 tools/leak_check.py`, and no other file names it.
- Glossary and spec: the workflow uses "Codex suite" and "leak check" as the project glossary defines them. It agrees with the spec's `## Checks` and with `AGENTS.md` → `## Commands`.

pass
