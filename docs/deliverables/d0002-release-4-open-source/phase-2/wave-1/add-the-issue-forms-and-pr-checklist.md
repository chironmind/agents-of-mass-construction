---
type: brief
summary: Adds the bug report and feature request issue forms and the PR checklist under .github/, new files only, no code changed.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [.github/ISSUE_TEMPLATE/bug_report.yml, .github/ISSUE_TEMPLATE/feature_request.yml, .github/PULL_REQUEST_TEMPLATE.md]
test: "python3 -c 'import yaml\nT=[\"checkboxes\",\"dropdown\",\"input\",\"markdown\",\"textarea\",\"upload\"]\nN=lambda s:\" \".join(s.split())\ndef load(p,n,l,spec,opts):\n    d=yaml.safe_load(open(p))\n    assert d[\"name\"]==n and d[\"description\"] and d[\"body\"] and d[\"labels\"]==[l],p\n    b=d[\"body\"]\n    for e in b:\n        assert e[\"type\"] in T,p\n        if e[\"type\"]!=\"markdown\":\n            assert e[\"id\"] and e[\"attributes\"][\"label\"],p\n    assert [(e[\"type\"],bool(e.get(\"validations\",{}).get(\"required\")),e[\"attributes\"].get(\"label\")) for e in b]==spec,p\n    assert [e[\"attributes\"][\"options\"] for e in b if e[\"type\"]==\"dropdown\"]==[opts],p\n    return b\nb=load(\".github/ISSUE_TEMPLATE/bug_report.yml\",\"Bug report\",\"bug\",[(\"markdown\",False,None),(\"dropdown\",True,\"Edition\"),(\"input\",True,\"AMC version\"),(\"input\",False,\"Claude Code and Codex CLI versions\"),(\"textarea\",True,\"What happened\"),(\"textarea\",True,\"Steps to reproduce\"),(\"textarea\",False,\"Expected behaviour\"),(\"textarea\",False,\"Relevant records or output\")],[\"Claude Code edition\",\"Codex edition\"])\nm=N(b[0][\"attributes\"][\"value\"])\nassert \"Include no secrets and no personal data (home paths, emails).\" in m and \"SECURITY.md\" in m and \"Report a vulnerability\" in m and \"](\" not in m\nf=load(\".github/ISSUE_TEMPLATE/feature_request.yml\",\"Feature request\",\"enhancement\",[(\"markdown\",False,None),(\"dropdown\",False,\"Edition\"),(\"textarea\",True,\"Problem\"),(\"textarea\",True,\"Proposal\"),(\"textarea\",False,\"Alternatives\")],[\"Claude Code\",\"Codex\",\"Both\"])\nassert \"The owner decides what goes in; an accepted idea becomes a backlog entry that AMC builds through its own process.\" in N(f[0][\"attributes\"][\"value\"])\nt=open(\".github/PULL_REQUEST_TEMPLATE.md\").read()\nL=[x.strip() for x in t.splitlines()]\nC=[\"- [ ] The checks of .github/workflows/ci.yml pass locally (see AGENTS.md, Commands).\",\"- [ ] Files of each edition were edited only by that edition own vendor; one PR may hold both vendors work when the other edition must adapt.\",\"- [ ] No personal data or secrets.\",\"- [ ] I read CONTRIBUTING.md; the owner may rebuild this change through the AMC process.\"]\nassert all(L.count(c)==1 for c in C) and len([x for x in L if x.startswith(\"- [ ]\")])==4 and all(chr(39) not in x for x in L if x.startswith(\"- [ ]\"))\nk=[i for i,x in enumerate(L) if x.startswith(\"- [ ]\")][0]\nw=[i for i,x in enumerate(L) if x==\"## What and why\"]\ng=[i for i,x in enumerate(L) if x.startswith(\"Linked issue:\")]\nassert len(w)==1 and len(g)==1 and w[0]<g[0]<k\n' && out=$(python3 tools/leak_check.py .github/ISSUE_TEMPLATE/bug_report.yml .github/ISSUE_TEMPLATE/feature_request.yml .github/PULL_REQUEST_TEMPLATE.md) && echo \"$out\" && echo \"$out\" | grep -qxF \"leak check: 3 files, 0 hits; run-time names: read\""
status: merged
---

# add-the-issue-forms-and-pr-checklist

## Task

Create three new files: two GitHub issue forms (YAML) and a pull request template with a
checklist. Change no existing file. Do not create `.github/workflows/ci.yml` (another wave-1 brief's
file; the checklist only names it) or `.github/ISSUE_TEMPLATE/config.yml`.

## Context

Plan = `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md`. Spec =
`docs/deliverables/d0002-release-4-open-source/spec.md`.

- Plan → `### Brief 2: the issue forms and PR checklist` fixes the three files; the content below
  restates it. Plan → `### Every brief` (the bullets on the test, the leak check, and "No file holds an absolute
  path" / no check command outside the workflow) binds this brief.
- Issue forms are YAML: top-level `name`, `description`, `body`, optional `labels` and `title`.
  Element types are `checkboxes`, `dropdown`, `input`, `markdown`, `textarea`, `upload`. Every
  element that is not `markdown` carries an `id` and `attributes.label` (plan → `### Facts looked
  up`, "Issue forms"). A `validations: required: true` entry makes a field required.
- `.github/ISSUE_TEMPLATE/bug_report.yml`: `name: Bug report`, a `description`, `labels: [bug]`.
  `body`, in order:
  - `markdown` note (the privacy warning): no secrets and no personal data (home paths, emails); a
    vulnerability goes to the private reporting `SECURITY.md` describes (**Security** → **Report a
    vulnerability**), never an issue. Name `SECURITY.md`, no relative link. The note's text must hold
    the sentence `Include no secrets and no personal data (home paths, emails).` and the words
    `SECURITY.md` and `Report a vulnerability` (the test checks them; whitespace is normalised).
  - required `dropdown`, label `Edition`: options `Claude Code edition`, `Codex edition`.
  - required `input`, label `AMC version` (a release tag or a commit).
  - `input`, label `Claude Code and Codex CLI versions`.
  - required `textarea`, label `What happened`; required `textarea`, label `Steps to reproduce`.
  - `textarea`, label `Expected behaviour`; `textarea`, label `Relevant records or output`.
- `.github/ISSUE_TEMPLATE/feature_request.yml`: `name: Feature request`, a `description`,
  `labels: [enhancement]`. `body`, in order:
  - `markdown` note (the acceptance notice) (spec → `## Decisions`, the contributing-guide
    bullet; plan → `### Brief 2: the issue forms and PR checklist`, the feature_request.yml bullet).
    The note's text must hold the sentence `The owner decides what goes in; an accepted idea becomes
    a backlog entry that AMC builds through its own process.` (the test checks it; whitespace is
    normalised).
  - `dropdown`, label `Edition`: options `Claude Code`, `Codex`, `Both`.
  - required `textarea`, label `Problem`; required `textarea`, label `Proposal`; `textarea`, label
    `Alternatives`.
- `.github/PULL_REQUEST_TEMPLATE.md` (plan → `### Brief 2: the issue forms and PR checklist`, the PULL_REQUEST_TEMPLATE.md bullet): a short what-and-why section (the
  heading line `## What and why`), a linked issue line (starts `Linked issue:`), in that order, then a checklist of `- [ ]` items, one per line, at least these four:
  - the checks of `.github/workflows/ci.yml` pass locally (`AGENTS.md` → `## Commands` says how to
    run the suites). Write word for word: `- [ ] The checks of .github/workflows/ci.yml pass locally (see AGENTS.md, Commands).`;
  - each edition's files were edited only by its own vendor, so one PR may hold both vendors'
    work when the other edition must adapt (`AGENTS.md` → `## Areas and who edits them`). Write
    word for word: `- [ ] Files of each edition were edited only by that edition own vendor; one PR may hold both vendors work when the other edition must adapt.`;
  - no personal data or secrets. Write word for word: `- [ ] No personal data or secrets.`;
  - read `CONTRIBUTING.md`, by name, not a relative link (a relative link does not resolve in a PR
    body); it says the owner may rebuild the change through AMC's process. Write word for word:
    `- [ ] I read CONTRIBUTING.md; the owner may rebuild this change through the AMC process.`
  - these four are the only `- [ ]` lines (each once, no apostrophes).
- Reading: "forms" are GitHub issue forms, not markdown templates (plan → `### Readings where the spec and intake are open`, "Forms"). No
  `config.yml`.
- Text must hold once the phase's other briefs merge: `SECURITY.md` and `CONTRIBUTING.md` are
  named, never linked; the workflow is named by path only. Name no check command and not the leak
  check's script: the checks live in the workflow and `AGENTS.md` → `## Commands` (plan → `### Every brief`, the
  bullet that says no file but the workflow names a check command).
- No absolute path, user name, email or other project's name in any file; `~/…` and `<path>` stand
  for paths. Do not copy from the archive tag.
- Test: runs from the repo root; PyYAML loads each form and checks each element's type, its order,
  its required validation, its label and the dropdown options as listed above, the privacy
  warning and acceptance notice sentences and the reporting note's words, no `](` link in the bug note,
  the `## What and why` and `Linked issue:` lines before the checklist, no apostrophe in the checklist
  lines, and the four checklist lines above, each present once. The leak check (project glossary
  term) is run on the three files and its line `leak check: 3 files, 0 hits; run-time names: read`
  is required: the file count shows the files are tracked, so commit them in the worktree before
  the test runs. Run with `TMPDIR` outside `/tmp` and outside the repo (`AGENTS.md` → `## Commands`).
  If you make a probe folder, make it with `mkdir -p` under `~/Projects/amc-probes/<slug>` and
  remove it by hand afterwards.

## Tests that pin this behaviour

none (`git grep` of `ISSUE_TEMPLATE`, `PULL_REQUEST`, `.github` over `common/tests`, `claude/tests`,
`codex/tests` and `tools`: the only hits are `tools/leak_check.py` and `tools/test_leak_check.py`,
which match GitHub noreply email domains, not these files).

## New names

- `.github/ISSUE_TEMPLATE/bug_report.yml`: the bug report issue form, label `bug`.
- `.github/ISSUE_TEMPLATE/feature_request.yml`: the feature request issue form, label `enhancement`.
- `.github/PULL_REQUEST_TEMPLATE.md`: the PR description template with its checklist.
