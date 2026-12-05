---
type: log
summary: Pre-review gate of spec/risks: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

Checked the risk report against the spec, the questions file, the template, both glossaries and both charters. Counts match (high 0, medium 2, low 4) and the sections follow the questions' order. Most evidence holds. I confirmed these:
- CI pins `@anthropic-ai/claude-code@2.1.333` and `@openai/codex@0.172.0` on `ubuntu-24.04`.
- This machine has Claude Code 2.1.337, git 2.43.0 and Codex 0.172.0, and `gh` is logged in.
- `claude plugin validate claude --profile directory` exits 0 here and takes README.md and LICENSE from the repo root. The spec's "exits 1" is therefore stale, as the report says.

I did not re-count the "2933 lines" of test code. My count command was refused, so that figure is unverified.

Three notes:

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/risks.md:22 — Section 2 says the temp folder's ignore status could not be confirmed and recommends adding an ignore rule if it is missing. `git check-ignore -v docs/supporting/temp/probe` shows it is ignored, by `docs/supporting/temp/.gitignore` (`*`). That nested file, not the root `.gitignore`, is why the folder is ignored. Evidence: code path, reproduced with the command. Origin: new in this work. — Change: state that the folder is ignored through its own `.gitignore`. Drop or narrow the mitigation to a test that the nested ignore file stays tracked.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/risks.md:22 — The report cites "AGENTS.md lines 145-147" by line numbers. The path is ambiguous too, since both the root `AGENTS.md` and `claude/AGENTS.md` exist. Evidence: code path, since the reference is in the draft. Origin: new in this work. — Change: cite the section heading in the root `AGENTS.md` (the "Run every suite with `TMPDIR` outside…" paragraph) and name the file.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/risks.md:34 — Section 4 says the directory-profile validation "exits 0 here with one warning (no `author`)". I reproduced it and there are two warnings: the missing `author`, and a plugin directory warning `ICON_MISSING` (no icon). The spec's list of what the package must meet does not mention an icon. Section 6 also says "Verified tool facts" were "checked on 2.1.316 and Codex 0.165.0". The facts section has later entries, up to Codex 0.172.0 (2026-12-03) and Claude Code 2.1.328 (2026-11-19). Evidence: reproduced for the warnings, code path for the facts dates. Origin: new in this work. — Change: list both warnings, and say phase marketplace's plan must decide whether to add an icon. Give the latest dated checks in section 6, so the set of facts that may have drifted is accurate.

read: docs/deliverables/d0003-public-ci-and-marketplace/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc-release/common/templates/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md
