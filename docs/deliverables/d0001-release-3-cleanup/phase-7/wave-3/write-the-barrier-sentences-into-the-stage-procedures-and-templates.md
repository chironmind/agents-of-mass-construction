---
type: brief
summary: Write the barrier sentences (G2 to G6 and both plan habits) into the plan, briefs, spec and build stage files, the brief and change-review templates, with a test command that checks each sentence is in its file.
phase: 7
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/split-the-shared-stage-procedures-by-when-they-are-read, wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts]
files: [common/reference/stages/plan.md, common/reference/stages/briefs.md, common/reference/stages/spec.md, common/reference/stages/build.md, common/templates/brief.md, common/templates/review-change.md, common/tests/test_common_layer.py]
test: "T=$HOME/Projects/amc-probes/write-the-barrier-sentences-into-the-stage-procedures-and-templates && mkdir -p $T && echo 'probe folder is outside the worktree' && (TMPDIR=$T python3 -m unittest discover -s common/tests && TMPDIR=$T python3 -m unittest discover -s claude/tests && TMPDIR=$T python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -c 'import sys;t=lambda f:\" \".join(open(f).read().split());S=[(\"common/reference/stages/plan.md\",\"- for each name, file or section a row deletes or renames, it searches the project (`git grep`) and puts every file that names it in that row@s files;\"),(\"common/reference/stages/plan.md\",\"- a row prefers changing or removing code to adding it, and has its brief delete the code the change leaves without a caller;\"),(\"common/reference/stages/plan.md\",\"- a row that adds a guard, a recovery path or a fallback names the incident it answers: what happened, and where;\"),(\"common/reference/stages/briefs.md\",\"- `test` runs only what proves this task is done, not the whole suite: the tests `## New names` lists among them, each expected value from a source independent of the code under test (the spec, a measurement, a value worked out by hand), never from running that code;\"),(\"common/templates/brief.md\",\"the command that proves it is done: it runs the tests ## New names lists, with expected values from a source independent of the code under test\"),(\"common/reference/stages/spec.md\",\"- `checks` runs a formatter in its check mode (such as `--check`), never one that rewrites files, and covers what the project@s CI runs (its CI files, such as `.github/workflows/`); a CI command intake did not give is named in its final message;\"),(\"common/reference/stages/build.md\",\"The checker@s task also gives the builder@s `suppression:` lines, word for word.\"),(\"common/templates/review-change.md\",\"5. Code the change leaves without a caller, or adds where changing or removing existing code would do.\")];bad=[f+\": \"+s for f,s in S if s.replace(\"@\",chr(39)) not in t(f)];bad+=[\"briefs.md: old test bullet still there\"]*(\"not the whole suite;\" in t(\"common/reference/stages/briefs.md\"));print(bad);sys.exit(1 if bad else 0)'); s=$?; rm -rf $T; exit $s"
status: merged
---

# Write the barrier sentences into the stage procedures and templates

## Task

Insert the plan's barrier sentences, word for word, into four stage files and two templates. `common/tests/test_common_layer.py` gets no new test.

## Context

Paths are from the repo root. Lines are as the files stand on this branch before waves 1 and 2; wave 1 repoints some text in `plan.md`, `briefs.md`, `spec.md` and `test_common_layer.py`, and wave 2 edits `build.md` and `spec.md` elsewhere. Find each place by its heading or quoted text, not its line number. Recheck at your own base. Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Barriers" (G2 to G6, two habits); plan: `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` → `## Approach` ("Barriers and habits"), `## Waves` → "Wave 3", row 6. Write each sentence exactly as quoted below; do not reword, and keep each one's list form or numbering. Wrap lines as the file does. Insert nothing else.

Where each sentence goes:
1. `common/reference/stages/plan.md` → "Draft" (`:11-41`). The list under "Tell it, and every later writer of the plan" holds the test-search bullet "- before assigning waves, it searches the project's tests ..." (`:18-20`, ends "different waves;"). Insert these three bullets right after it, in this order:
   - `- for each name, file or section a row deletes or renames, it searches the project (`git grep`) and puts every file that names it in that row's files;` (G3)
   - `- a row prefers changing or removing code to adding it, and has its brief delete the code the change leaves without a caller;` (G2)
   - `- a row that adds a guard, a recovery path or a fallback names the incident it answers: what happened, and where;` (habit)
2. `common/reference/stages/briefs.md` → "Draft" (`:12-33`). Replace the bullet at `:24`, "- `test` runs only what proves this task is done, not the whole suite;", with (G4):
   - `- `test` runs only what proves this task is done, not the whole suite: the tests `## New names` lists among them, each expected value from a source independent of the code under test (the spec, a measurement, a value worked out by hand), never from running that code;`
3. `common/templates/brief.md:10`, the `test` line. Replace `test: "<the command that proves it is done>"` with (G4):
   - `test: "<the command that proves it is done: it runs the tests ## New names lists, with expected values from a source independent of the code under test>"`
4. `common/reference/stages/spec.md` → "Draft" step 2 (`:29-40`). The bullets under "Tell it:" include the `checks` bullet (`:36-38`, "- `checks` holds the exact commands from intake, ... in build order;"). Insert right after it (G6):
   - `- `checks` runs a formatter in its check mode (such as `--check`), never one that rewrites files, and covers what the project's CI runs (its CI files, such as `.github/workflows/`); a CI command intake did not give is named in its final message;`
5. `common/reference/stages/build.md` → "Waves" step 4, "**Gate.**" (`:62-64`). Add as a sentence after its first sentence (the one ending "`--repo <worktree>`.") and before "A send-back goes to a fresh builder" (G5; a change's checker gets no builder report, `stage-common.md` → "Pre-review gate" step 2):
   - `The checker's task also gives the builder's `suppression:` lines, word for word.`
6. `common/templates/review-change.md`, the numbered list after "Review as an adversary, but only for what matters:" (`:8-12`; item 4 is "Keys, tokens or other secrets in the diff." at `:12`). Add after item 4 (G2):
   - `5. Code the change leaves without a caller, or adds where changing or removing existing code would do.`

Constraints from the tests you leave passing:
- `common/tests/test_common_layer.py` `SharedFiles.test_no_host_only_step` (`:46-53`) scans every `common/reference/**/*.md`: the sentences hold none of its `HOST_ONLY` words (`:17-23`) and no model alias; they do not. Do not add a `<host>` or `file.md` → "Section" reference.
- `claude/tests/test_host_layer.py` (`:159-171`) reads `build.md` from "**Report.**" to "Without them"; step 4's new sentence is after that span. Do not edit step 3's report text.

In `common/tests/test_common_layer.py`: add nothing. The existing `TemplatesFollowReviewRules.test_review_templates` (`:64-69`) pins `review-change.md`; keep it passing. Change it only if item 5 makes it fail, and then update its expected value to the item 5 wording above. The `test` line's own check holds the eight sentences (expected values copied from the plan, not read from the files) and that the old `test` bullet ("not the whole suite;") is gone from `briefs.md`. Wave 1 may have added tests to this file: keep them.

## Tests that pin this behaviour

- `common/tests/test_common_layer.py` `TemplatesFollowReviewRules.test_review_templates` (`:64-69`): `review-change.md` lacks the removed policy words and holds the BLOCKING sentence; item 5 touches neither. Also `SharedFiles.test_no_host_only_step` and `References.test_common_references_resolve_in_common` (`:88-101`) read every file this task changes.
- `claude/tests/test_host_layer.py` `test_the_builder_report_has_every_line_the_build_stage_reads` (`:159-171`): reads `build.md`'s "**Report.**" span; kept passing. `References.test_every_section_reference_resolves` (`:53-69`) reads the same common files for section references.
- Codex's, read only, never in `files`: `codex/tests/test_host_layer.py` `References.test_shared_named_actions_and_host_rules_are_defined` (`:52-56`) reads `<host>` references in `common/reference`; the new sentences hold none, so it is unaffected.
- `common/tests/test_deliverables.py` `ScopedProcedures` (`:19-27`) reads `plan.md` for the spec-change path; unaffected by these sentences.

## New names

none
