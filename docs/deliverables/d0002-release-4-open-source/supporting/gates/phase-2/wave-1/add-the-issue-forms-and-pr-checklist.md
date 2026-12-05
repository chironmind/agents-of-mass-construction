---
type: log
summary: "Pre-review gate of phase-2/wave-1/add-the-issue-forms-and-pr-checklist: each round's checker notes, word for word."
---

## Round 1 (full, incomplete)

- Checked: 6006803f
- Send-backs: 0 of 2, revision: draft
- Missing: .github/ISSUE_TEMPLATE/bug_report.yml, .github/ISSUE_TEMPLATE/feature_request.yml, .github/PULL_REQUEST_TEMPLATE.md
- Recorded through the leak check's rewrite, run on this record alone: the reply's `read:` line quoted absolute paths under the home folder; each is written from `~`.

read: ~/Projects/amc/.git/amc-worktrees/d0002/phase-2-add-the-issue-forms-and-pr-checklist/docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md, docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md, AGENTS.md, docs/GLOSSARY.md, diff

The diff adds exactly the three files the brief lists and matches the brief on every point I checked:

- **Bug form:** element order, types, labels, required flags, dropdown options and the `bug` label.
- **Feature form:** element order, types, labels, required flags, dropdown options and the `enhancement` label.
- **PR template:** the four checklist lines are word for word and each appears once, with `## What and why` and `Linked issue:` before them.
- **Constraints:** no `config.yml` or `ci.yml` is created. The text names `SECURITY.md` and `CONTRIBUTING.md` without links, names no check command, and holds no absolute path.

pass

## Round 2 (full)

- Checked: 6006803f
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md, docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, docs/deliverables/d0002-release-4-open-source/spec.md, AGENTS.md, docs/GLOSSARY.md, diff, .github/ISSUE_TEMPLATE/bug_report.yml, .github/ISSUE_TEMPLATE/feature_request.yml, .github/PULL_REQUEST_TEMPLATE.md

I read docs/GLOSSARY.md only as far as its section headings, because the three new files use no glossary term.

pass
