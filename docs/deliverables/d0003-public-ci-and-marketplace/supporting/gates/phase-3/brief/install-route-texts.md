---
type: log
summary: Pre-review gate of phase-3/brief/install-route-texts: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok (no `rm`). The checker was given this repo's `common/CHARTER.md` and `claude/CHARTER.md`, as at phase 2's briefs stage (the release's copies lag the merged phases; maintainer note of 2026-12-07).

Summary: the draft is sound. Its `wave`, title and `files` match plan row 298, and `depends_on` is both wave-1 briefs. It shares no new name or file with `release-script`, and every line-range citation I checked matches the branch. The test fails before the build on each assertion. Nothing else in the repo's tests pins the changed texts: `codex/tests/test_host_layer.py` is unaffected and rightly left out of `files`. Leaving the "Plugin root" wording and the `AGENTS.md` release steps unasserted is consistent with the plan's test list, which names neither. I raise one note.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/install-route-texts.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md, common/CHARTER.md, claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/install-route-texts.md:62-65 — Edit 2's "Project files" bullet contradicts itself. It says a cache root "is never written into a project file", then says `<plugin-root>` "becomes the `installPath` of `amc@amc` in `claude plugin list --json`". Read as the value, that is the versioned cache folder, the thing C7 forbids. `claude/templates/project-agents.md:14` still holds `<plugin-root>` and `<common-root>`, so setup would write that folder into `AGENTS.md`. Evidence: code path, step 5 of `common/reference/session.md` replaces the placeholders and `project-agents.md` stays unchanged. The brief drops the plan's placeholder notation: the plan (`### Project files after an update`) writes the replacement as `<installPath of amc@amc in claude plugin list --json>`, `<that installPath>/common`. The builder cannot tell whether to write the path or the pointer text. Origin: new in this brief; the plan's own wording is terse. Change: say the written text is the literal descriptive placeholder `<installPath of amc@amc in claude plugin list --json>` and `<that installPath>/common`, never the resolved path, and that the agent resolves it when it runs a command.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok (no `rm`)
- Diff: `git diff f205ad7 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/install-route-texts.md`; notes given: G1-1, and L1-1 and L1-2 (review lap 1)

G1-1 resolved: the diff now says setup writes the literal text `<installPath of amc@amc in claude plugin list --json>` for `<plugin-root>` and `<that installPath>/common` for `<common-root>`, never the resolved path, and the agent resolves it when it runs a command. This matches plan line 145-146.
L1-1 resolved: the bump is now committed into the release candidate before its merge, and the script is run on the fetched `origin/release`, which holds the bump. The brief states that the script packages the committed tree, so a later bump is left out. This fits the plan's row 2 steps.
L1-2 resolved for this brief: the `test` value is now `cd claude/tests && python3 -m unittest test_host_layer.InstallRouteTexts`. `claude/tests/test_host_layer.py` exists, so a missing class `InstallRouteTexts` raises AttributeError and the command fails instead of running zero tests. The other three briefs' commands are not part of this diff and were not checked.

No new notes.

pass
