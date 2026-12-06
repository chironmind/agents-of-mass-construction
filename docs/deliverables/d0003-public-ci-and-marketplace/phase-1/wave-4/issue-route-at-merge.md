---
type: brief
summary: Adds the merge stage's "Issue route" (new maintainer notes filed as backlog entries in AMC's own repo, or as drafted issues on the public snapshot elsewhere), the rerun-after-commit rule in "Checks on the phase branch", and a text test.
phase: 1
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/test-temp-folder-in-project, wave-2/run-boundary-procedures, wave-2/plugin-glossary-terms, wave-3/intake-resemble-question]
files: [common/reference/stages/merge.md, common/tests/test_common_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && TMPDIR=\"$T\" python3 -m unittest discover -s common/tests -p test_common_layer.py -k IssueRoute -v && TMPDIR=\"$T\" python3 -m unittest discover -s common/tests -p test_common_layer.py"
status: draft
---

# issue-route-at-merge

## Task

In `common/reference/stages/merge.md` add `## Issue route` (between "Closeout" and "Checks on the
phase branch"; it runs only with `merge` in `stops`), and add to "Checks on the phase branch" the
rule that a phase-branch commit after every check passed reruns them all before "Approval". Add a
text test to `common/tests/test_common_layer.py` first; it must fail before the edit. Delete
whatever the change leaves without a caller.

## Context

Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Decisions` → `### Issue
route` (offered at each merge stop; no new stop; drafts carry none of the project's names or paths;
shown to the user before filing). Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md`
→ `### Rows` 8, `### Decisions the spec left to this plan`, `### Lines that stay`.

Line numbers below are today's; wave 2 and 3 briefs edit merge.md and the test file first, so find
each place by its heading.
- merge.md "Closeout" ends at :49; "Checks on the phase branch" is :51-67; "Approval" :69-85
  (its question carries the check results and minor notes); "Merge" :87-100 (`local`, `pr`).
- Wave 2's `run-boundary-procedures` already made "Checks on the phase branch" set `TMPDIR` to the
  test temp folder: keep that.
- `stage-common.md` → "Commits" says how an answer is recorded; `<host>` → "Ask" is the question
  action (as merge.md already uses `<host>` → "Approval"). Add no other `<host>` action.
- common/tests/test_common_layer.py: :17-23 `HOST_ONLY` (no `/amc:`, `.claude/`, `CLAUDE.md`,
  `claude.ai`, model aliases in `common/reference/`); :80-96 resolves every
  `` `file.md` → "Heading" `` reference, so each one you write must name an existing heading.
  Add a class `IssueRoute(unittest.TestCase)` before `if __name__` (:104); read
  `COMMON / "reference" / "stages" / "merge.md"` with whitespace collapsed (`re.sub(r"\s+", " ", ...)`).

Text of the section (wording is yours; content is fixed):
1. Only with `merge` in `stops`; without it the notes stay in the maintainer notes.
2. New notes: the lines added by `git diff main...<branch-root>/phase-<N> -- docs/supporting/amc-notes.md`.
   None: skip the section. Otherwise ask once (`<host>` → "Ask"), the notes numbered in the question:
   file none, all, or some (typed numbers). Record the answer as `stage-common.md` → "Commits" says.
3. AMC's own repo: the project root's `common/CHARTER.md` starts with `# AMC charter` (a clone or
   fork counts; host-neutral, offline). Each picked note becomes a backlog entry written by a writer
   (`roles.writer`) as the project's `AGENTS.md` → "Backlog" says, the user's answer as its words;
   the picked lines leave the notes; committed on the phase branch before "Approval".
4. Another project: a writer drafts each picked note as an issue (title and body) with none of the
   project's names, paths, files or people (AMC's own file names allowed) into
   `<deliverable-root>/supporting/issues/phase-<N>.md`, committed on the phase branch. The "Approval"
   question carries each draft word for word (add that to "Approval"). After "Merge", per draft:
   `gh issue create -R chironmind/agents-of-mass-construction -t <title> -F <body file> -l bug`;
   each URL goes in the drafts file; filed lines leave the notes; one commit on main; then every
   `checks` command runs on main again (one fails: ask the user, a blocker). A filing failure: say
   what failed; that note stays in the notes.
5. "Checks on the phase branch": a phase-branch commit after every check passed (the issue route's
   included) reruns them all before "Approval".

## Test (write first; expected values from the plan's row 8, not from running merge.md)

Assert on the collapsed text: `## Issue route` appears before `## Checks on the phase branch`;
`merge` in `stops` named in the section; the rerun-on-phase-branch line and the "`checks` on main
again after that commit" line; `chironmind/agents-of-mass-construction`; `# AMC charter`;
`common/CHARTER.md`; `supporting/issues/phase-<N>.md`; the drafts carried word for word in the
approval question (assert `word for word` in the "## Approval" slice); `gh issue create`, `-l bug`;
the failure path (`that note stays`). Do not assert on exact whole sentences: assert key
fragments. No test runs `gh` or touches the network. If a test needs example notes, use neutral
synthetic text only, never a real project's.
Check fail-before: run it against the unedited merge.md and show it failing in your report.

## Tests that pin this behaviour

- `common/tests/test_common_layer.py` (:17-23 host-only tokens, :80-96 reference resolution) pins
  merge.md's neutrality and its references; in `files`.
- `git grep` of merge.md, "Checks on the phase branch" and "maintainer notes" over `common/tests
  claude/tests codex tools` finds no other test pinning the behaviour (the Codex hit,
  `codex/agents/amc-writer.md`, is an agent file, not a test).

## Leftover check and lines that stay

After the change run `checks` from the spec, then the leftover check (`docs/GLOSSARY.md` →
"leftover check") over `common claude codex tools docs AGENTS.md CLAUDE.md`; it returns only the
plan's `### Lines that stay`.

## New names

- `IssueRoute` (class, common/tests/test_common_layer.py): asserts the issue route's text in merge.md.
- `## Issue route` (heading, common/reference/stages/merge.md): the merge stop's offer of new maintainer notes.
- `<deliverable-root>/supporting/issues/phase-<N>.md` (file a run writes, not created by this brief): the drafted issues and their URLs.
