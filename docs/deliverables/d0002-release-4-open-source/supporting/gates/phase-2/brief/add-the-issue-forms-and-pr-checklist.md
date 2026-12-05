---
type: log
summary: Pre-review gate of phase-2/brief/add-the-issue-forms-and-pr-checklist: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the draft found 0 hits (all ok).

I checked the draft against the six extra checks and found one problem, a minor note on line-number citations. I ran `git grep` over the test folders and `tools` for the pin check, and it matches the brief: the only hits are in `tools/leak_check.py` and `tools/test_leak_check.py`. `.github/` does not exist today, so every check in `test` fails before the build.

- **Check 1:** Wave, title and files match the plan row.
- **Check 2:** No shared names with the other two wave-1 briefs. The brief itself leaves out `ci.yml` and `config.yml`.
- **Check 3:** The `test` has no `git diff HEAD`, `git status` or `rm`. It requires the exact `3 files` leak-check line, and the brief says to commit the files first.
- **Check 4:** The form fields, labels and the four PR boxes match plan lines 134-151.
- **Check 5:** The text the builder writes holds after the other briefs merge and after phase 3. Both forms and the PR template name no check command and not `tools/leak_check.py`; `SECURITY.md` and `CONTRIBUTING.md` are named, never linked.
- **Check 6:** None of the writer's readings contradicts the plan.

read: ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-licence-code-owners-security-policy-and-code-of-conduct.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-ci-workflow.md, ~/Projects/amc-release/common/templates/brief.md, ./AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:46 — The brief cites the plan by line numbers alone: "plan lines 141-145" (line 47), "plan lines 146-151" (line 50), "plan lines 217-218" (line 60) and "plan lines 104-106" (lines 64-65). It also gives bare line ranges for `AGENTS.md` (lines 125-136 and 18-32; both are paired with a section heading) and for the plan's `### Every brief` (95-110). Citing another document by line number breaks if the plan or `AGENTS.md` shifts. Evidence: code path, a read of the brief. Origin: new in this work. — Cite by section heading only: the plan's `### Brief 2: the issue forms and PR checklist`, `### Every brief` (the bullet that says no file but the workflow names a check command) and `### Readings where the spec and intake are open` ("Forms"). Drop the line ranges from the `AGENTS.md` and `### Every brief` citations.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits (all ok).

L1-2 [blocking] resolved. The test now asserts each element's type and required flag in order, the dropdown options, the reporting note's words (SECURITY.md, Report a vulnerability) and the four checklist lines word for word, each once, with exactly four `- [ ]` lines. The old one-markdown-element counterexample fails the order/required assertion.

G1-1 [minor] resolved. No line-number citation of the plan or AGENTS.md remains in the brief; each citation now names its section heading, and a grep for line-range patterns found none.

Checks on the changed lines:
- Every added check fails before the build and passes on files written as the Context says. Before the build the files are missing, so open() fails.
- Each expected value comes from the plan's Brief 2 section or the brief's own Context, which the plan supports:
  - the field order and required flags;
  - the options `Claude Code edition`, `Codex edition` and `Claude Code`, `Codex`, `Both`;
  - the four checklist lines, whose wording the plan fixes only as topics, and whose exact text is the brief's own Context.
- No added check names a check command or tools/leak_check.py. Only the test command itself runs the leak check, as the plan's brief 2 test requires.

No new notes.

read: diff, plan.md (### Brief 2 section), brief (grep only)

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 2
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits (all ok).

L1-2 resolved: the test now asserts all eleven field labels with their types and required flags, the dropdown options, the bug form's privacy sentence plus the `SECURITY.md` and `Report a vulnerability` words with no `](` link, the feature form's acceptance sentence, the four exact checklist lines, and the `## What and why` and `Linked issue:` lines before the checklist. I reran its Python on the fix writer's probe samples. The correct sample passes, and the all-"Details" counterexample, the wrong-label sample and the samples missing the privacy or acceptance sentence all fail. Before the build every check fails, because the files do not exist.

Other checks on the changed lines:
- Expected values: the eleven labels, the two quoted sentences, `## What and why` and the `Linked issue:` line are the brief's own fixing of wording the plan gives only as ideas. The plan asks for the content, not these exact strings. They sit in the brief's Context, so a builder can follow them. The `](` check is backed by the brief's "named, never linked" and by plan `### Every brief`.
- No added check names a check command or `tools/leak_check.py`. The only mention is the existing leak-check step, which the brief's test already ran.
- Apostrophe check: it covers the whole template, not only the four checklist lines (`chr(39) not in t`). The plan does not support it, since the plan's brief 2 section says nothing about apostrophes. The Context says only "(each once, no apostrophes)", attached to the four lines. A builder who follows the Context and writes "what's" or "don't" in the what-and-why part would fail the test on correct text. The Test paragraph does say "no apostrophe in the PR template", so it is stated, but it asks more than the plan or the Context's checklist bullet.

notes:
L1-2 [blocking] resolved
G3-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-2/wave-1/add-the-issue-forms-and-pr-checklist.md:10 — The check `chr(39) not in t` rejects an apostrophe anywhere in the PR template, though the Context attaches "no apostrophes" only to the four checklist lines and the plan asks for no such check. Trigger: a builder writes ordinary text such as "what's" in the what-and-why part. Consequence: the test fails on text the Context allows (code path: the `chr(39)` assertion; reproduced only by reading the assertion). Origin: new in this fix. — Test only the four checklist lines: replace `chr(39) not in t` with `all(chr(39) not in x for x in L if x.startswith("- [ ]"))`. Also reword the Test paragraph's "no apostrophe in the PR template" to "no apostrophe in the checklist lines".

read: diff, add-the-issue-forms-and-pr-checklist.md (whole brief), plan.md (### Brief 2: the issue forms and PR checklist), probe pycode.py and samples in d0002-p2-fix2-b2

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 3
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits (all ok).

G3-1 [minor] resolved. The diff replaces the whole-template check with `all(chr(39) not in x for x in L if x.startswith("- [ ]"))`, where `L` is still `[x.strip() for x in t.splitlines()]` from the line above it. A correct template with an apostrophe outside the checklist lines therefore passes, and an apostrophe in a checklist line still fails. The test still fails before the build, because `open(".github/PULL_REQUEST_TEMPLATE.md")` raises when the file is missing. The Test paragraph now says "no apostrophe in the checklist lines". I read the diff only and did not rerun the assertions. No new note.

pass
