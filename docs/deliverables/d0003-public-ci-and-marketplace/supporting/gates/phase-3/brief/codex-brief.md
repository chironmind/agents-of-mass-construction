---
type: log
summary: Pre-review gate of phase-3/brief/codex-brief: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` with the Codex edition's host (`--host ~/Projects/amc-release/codex`, by the user's decision `supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md`): ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok (no `rm`). The checker was given this repo's `common/CHARTER.md` and `claude/CHARTER.md`, as at phase 2's briefs stage (the release's copies lag the merged phases; maintainer note of 2026-12-07).

The Codex brief matches the plan, spec and format. I found one minor gap: it gives Codex no route if the marketplace file has to sit outside `codex/`.

What checked out:
- **Frontmatter:** `type: brief`, `phase: 3`, `wave: 1`, `depends_on: []`, `gpt-6.1-sol` at `high` (both in `codex/defaults.json`), `status: draft`.
- **`files`:** all under `codex/`. The `codex/scripts/amc_package_*.py` glob is acceptable, because the plan leaves the script's place to Codex and the brief allows it in `amc_package.py` instead.
- **`test`:** it names `CodexMarketplacePackage` and `CodexProjectRoots`, so it fails before the change. `amc_check.py temp` prints an absolute folder, so the `cd` after it is safe.
- **Plan coverage:** every item of `### Codex brief` is covered. The branch name, script and marketplace file's place are left to Codex, and what is not Codex's is named.
- **Overlap with wave 1:** it creates nothing a wave-1 brief also creates. The new names are disjoint and the files are `codex/` against `claude/`, root and `tools/`.
- **Test values:** the expected values come from the plan and spec (repo name, branch not `claude-package`, modes `120000`/`160000`, no `tests/`, refs unchanged). None comes from running the code under test.
- **Pinning tests:** `git grep` of `codex/tests` finds no other test reading the marketplace file, `plugin.json`, the README or the template. `test_review_sessions.py:228` writes its own fixture.
- **Citations into `codex/` and `common/`:** all hold on this branch. The one off-by-one is `test_review_budget.py:156`; the `patch.object` call is on line 157 and the import is on 156.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, common/reference/stages/briefs.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md, codex/defaults.json, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/plugin-manifest-readme.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md, common/CHARTER.md, claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, diff

I also read the cited line ranges in `codex/scripts/amc_package.py`, `codex/.agents/plugins/marketplace.json`, `codex/plugin.json`, `codex/README.md`, `codex/reference/host-codex.md`, `codex/templates/project-agents.md`, `common/reference/session.md`, `common/scripts/amc_check.py` (`cmd_temp`) and the `codex/tests` files the brief cites.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md:9 — Trigger: the plan wants `codex plugin marketplace add chironmind/agents-of-mass-construction`, with no `--ref`, to find the marketplace, and the brief leaves the marketplace file's place to Codex. The existing file is `codex/.agents/plugins/marketplace.json`, and today's install points `marketplace add` at the `codex/` folder (`codex/README.md:13`). An `owner/repo` add would need the file at the repo root or on the default branch, outside `codex/`. `files` allows only `codex/` paths, and the brief names no route if the place falls outside. Consequence: Codex could settle on a root-level file, find it is out of its `files`, and have no instruction. Evidence: code path, `codex/README.md:13` and `codex/.agents/plugins/marketplace.json:1-17` against Task item 1 and `files`. Origin: new in this work. — Change: add one sentence to Task item 1. If the marketplace file must sit outside `codex/` (a repo-root `.agents/plugins/marketplace.json`, say), Codex does not create it. It records the path and content in its plan and final message for the maintainer, as it does for root `AGENTS.md`/`README.md` wording, and either meets the install command another way or reports that it can't be met, with the reason.
