---
type: log
summary: Pre-review gate of phase-3/brief/give-repo-relative-paths-in-the-common-procedures: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the staged draft found 0 hits; after the checker returned, the orchestrator's whole-repo `git grep` over test files for `absolute`, `Hand-in`, `Give it B` and `stage-common` found no Codex edition test pinning the text this brief changes (the checker's unverified part of check 7)

read: ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-agent-files.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Not done: I did not read the Codex edition's tests. The sandbox denied my one search that named that folder, and the task said not to read it. Item 7's Codex check is therefore unverified. A whole-repo `git grep` for "absolute path", "Hand-in" and "Give it B" in test files found no test in `common/`, `claude/` or `tools/` pinning the changed text. `common/tests/test_common_layer.py:17-53` should pass: I found none of its HOST_ONLY tokens or model aliases in the text to be written.

The other checks pass:
- Check 1: `wave`, title and `files` match the plan row.
- Check 2: brief 3 creates no name that another brief of the wave also creates.
- Check 3: nothing to check.
- Checks 6 and 7: the added text is host-neutral and keeps `session.md`'s `<plugin-root>` and `<common-root>`. `depends_on`, `model` and `effort` are sound, and the pinning-tests section is complete.
- Check 8: no `rm` in `test`, and scratch and `TMPDIR` are under the home `Projects/amc-probes/` folder.
- Check 9: the brief holds no absolute home path, user name, email or other project's name.
- Check 10: all three of the writer's readings are consistent with the plan and spec.

notes:
G1-1 [blocking] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md:10 — The Context says the Hand-in paragraph's "line breaks free". But `test` checks multi-word strings with `in` on the raw section text, which a line break inside the string defeats. The strings are: "form to the template", "by path in the form below", "Never an absolute path.", "starts at the project root", "keep paths out of what it writes", "as the task gives it", "`Must read:` line takes the" and "path from the project root, the worktree". The files hard-wrap at about 90 columns, and each replacement is longer than the line it replaces, so a builder re-wrapping naturally will split some of them. A correct build then fails its own test. Evidence: code path in `test` (`t[i:...]` then `in`); the original lines `stage-common.md:51`, `:84` and `build.md:45` are wrapped. Origin: new in this work. Brief 4's `test` avoids the problem with `tr '\n' ' ' | tr -s ' '`. — Collapse whitespace in each extracted section before the checks, for example `re.sub(r"\s+"," ",...)` in `sec`.
G1-2 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md:10 — `test` leaves some items the Task tells the builder to write unchecked, so a minimal build could pass. The unchecked items are:
- the file-tool clause ("a file tool that asks for an absolute path gets the working directory's path, or the home folder for `~`, joined in that call only");
- the list of what the subagent keeps paths out of (document, record, report, final message, commit message, `read:` line);
- the gate sentence that "the session's `read:` check still matches because the checker is told to quote each path as given".
A counterexample: a paragraph with only the form words and "Never an absolute path." passes. Evidence: code path in `test`, `checks` list. Origin: new in this work. — Add exact-text checks for those three items, again on whitespace-collapsed sections.
G1-3 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md:42 — The file-tool clause in this brief and in brief 4 (`give-repo-relative-paths-in-the-agent-files`, its Paths sentence) is worded differently. This brief says "gets the working directory's path, or the home folder for `~`, joined in that call only". Brief 4 says "gets the output of `pwd` (or the home folder for `~`) joined to it in that call only". The plan's C18 paragraph says "`pwd`'s output". The meaning is the same, but check 2 asks for agreeing words in the two briefs. No rename is needed; they create no shared name. Evidence: both briefs' text. Origin: new in this work. — Use the plan's `pwd` wording here, or accept the difference with a stated reason.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits

G1-1 [blocking] resolved. `sec` now returns `re.sub(r"\s+"," ",…)` of each extracted section. I made the brief's four edits by hand in a scratch copy under `~/Projects/amc-probes/d0002-p3-b3-recheck2/good/`. The copy split "to the template", "keep paths out of what it writes", "`read:` check still matches because the checker is told to quote each path as given." and "(document, … its `read:` line)" across lines, with leading indentation. I decoded the `test` with `json.loads` and ran its Python part under `bash -c`. It printed `ok` and exited 0. The `bash tools/leak-check.sh` step was skipped, because the script does not exist until brief 1 merges. The unittest step was skipped too.

G1-2 [minor] resolved. The `test` now has three new checks: the file-tool clause, the keep-out list, and the gate's `read:` sentence. I dropped the keep-out list's tail from the `bad/` scratch copy, and the run printed `FAIL: ['hand-in keep-out list']` and exited 1. Each new check also fails on today's files, since those lack the new text. The check strings match the Task's wording exactly.

G1-3 [minor] resolved. The brief's clause is now "gets the output of `pwd` (or the home folder for `~`) joined to it in that call only". That is word for word the Paths sentence in `./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-agent-files.md`. The plan's C18 paragraph words it as "`pwd`'s output", but brief 4's sentence is the same as this brief's, so they agree.

No new notes. The diff changes only the `test` and Task items 2 and 4's text. Nothing in it contradicts brief 4 or the plan.

read: git diff 92e91a32 (the diff), ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-agent-files.md (Paths sentence only), ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md (the C18 grep line only), common/reference/stage-common.md (the lines the brief touches), common/reference/stages/build.md (the lines the brief touches)

pass
