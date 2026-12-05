---
type: brief
summary: Remove every RULE-<n> citation from common's schema, three scripts, twelve templates, the fixture host and test_amc_check.py, putting each into words or dropping it.
phase: 2
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/remove-the-rule-citation-tests, wave-2/write-the-lean-charter-and-its-claude-addendum]
files: [common/schemas/review.schema.json, common/scripts/amc_check.py, common/scripts/amc_context.py, common/scripts/amc_review_policy.py, common/templates/brief.md, common/templates/closeout.md, common/templates/glossary.md, common/templates/intake.md, common/templates/known-issues.md, common/templates/plan.md, common/templates/proposals.md, common/templates/review-briefs.md, common/templates/review-change.md, common/templates/review-document.md, common/templates/risks.md, common/templates/spec.md, common/tests/fixture_host/scripts/amc_host.py, common/tests/test_amc_check.py]
test: "mkdir -p ~/Projects/amc-probes/b7 && TMPDIR=~/Projects/amc-probes/b7 python3 -m unittest discover -s common/tests && TMPDIR=~/Projects/amc-probes/b7 python3 -m unittest discover -s claude/tests && TMPDIR=~/Projects/amc-probes/b7 python3 -m unittest discover -s codex/tests; rc=$?; rm -rf ~/Projects/amc-probes/b7; [ $rc -eq 0 ] && ! git grep -nE 'RULE-[0-9]+' -- common/schemas common/scripts common/templates common/tests"
status: merged
---

# Remove rule citations from common's scripts, templates and tests

## Task

Remove every `RULE-<n>` id and every `(RULE-…)` list from the 18 files in `files`. Where a line
means a rule, say what it means in words, or drop the citation when the sentence stands without it.

## Context

- Decision: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Rule ids" (ids
  go from the plugin's scripts, templates and tests; the lean charter renumbers its rules from 1).
  The plan: `docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md` → "Notes for the brief
  writers", Brief 6 to 10 (ids go, inline mentions into words, comments, docstrings and help
  included; no test pins them) and "Leftover checks", row 6, 7, 9, 10: `RULE-[0-9]+` over these
  files, none stay.
- Old-to-new mapping: where a mention needs the rule's meaning, read the lean `common/CHARTER.md`
  (brief 5, merged before this one) and `plan.md` → "The lean charter"; do not look up an old id in
  `archive/*` tags. Never write a lean id in its place: no text cites ids.
- Hits at 6412db28 (`git grep -cE 'RULE-[0-9]+'`), before brief 1 deletes `CharterCitations`
  from `common/tests/test_amc_check.py` (its 1410-1428, with 4 ids): `amc_check.py` 43 (module
  docstring and command help 2-41; `FIELDS` comments 70-84; 115, 178, 313, 419, 436, 450, 524,
  655, 702, 791, 902, 934, 989, 1387-1389, 1583, 1672, 1911); `test_amc_check.py` 17 (docstrings
  and comments at 119, 155, 175, 181, 190, 197, 288, 317, 433, 578, 679, 759, 862, 1052, 1331,
  and the class brief 1 removes); `amc_context.py` 2 (1, 175); `amc_review_policy.py` 1 (1);
  `review.schema.json` 1 (the `$comment`, 2); `fixture_host/scripts/amc_host.py` 1 (the module
  docstring, 1); templates: `brief.md` 4, `closeout.md` 4, `review-briefs.md` 6, `review-change.md`
  4, `review-document.md` 4, `plan.md` 2, one each in `glossary.md`, `intake.md`, `known-issues.md`,
  `proposals.md`, `risks.md`, `spec.md`.
- `amc_check.py` `cmd_decision`'s record summary (`common/scripts/amc_check.py`, 436) becomes
  "the user's answer, word for word"; keep the f-string and the rest of the line otherwise
  unchanged. No test reads it by its ids (checked: `git grep -n "word for word" -- common/tests`
  must show no id in the expected text; if a test does expect the old text, change the test to
  match and name it in the report).
- `common/templates/closeout.md` line 21: the heading `## Changes under RULE-16` becomes a
  heading in words, `## Changes to the approved documents`; no script or test reads the heading
  (`git grep -n "Changes under" -- common claude tools codex` returns nothing outside this file).
  Keep every other heading and every `<…>` placeholder of every template; only the citation goes.
  Brief 6 changes `common/reference/stage-common.md`; do not edit it. If a reference text names
  the closeout heading, report it as a blocker.
- Test comments and docstrings that name a rule keep their other words, as in `test_amc_check.py`
  175: `# releases, not a model`.
- Do not change behaviour: no check, field list, message other than the ones above, template
  placeholder or schema key changes. Keep `$comment`'s other words in `review.schema.json`.
- Suites: run with `TMPDIR=~/Projects/amc-probes/b7` (`AGENTS.md` → `## Commands`), removed after.
  Simulation 3 (plan → Approach) showed the common, Claude and Codex suites pass with this brief's
  ids removed alone. No test weakened, skipped or deleted.
- Leftover check, after the suites: `git grep -nE 'RULE-[0-9]+' -- <the 18 files>` returns nothing.
  A hit in another file is a blocker in the report, never edited.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py`: its docstrings and comments cite ids (edited here); no
  assertion pins an id or a template's citation text (simulation 1: removing every id from `common/`
  broke only `CharterCitations`, which brief 1 deletes).
- `common/tests/test_common_layer.py`, `test_deliverables.py`, `test_readiness.py`: none cite
  ids (checked with `git grep -c -E 'RULE-[0-9]+' -- common/tests`).

## New names

none
