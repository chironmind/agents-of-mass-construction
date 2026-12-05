---
type: brief
summary: Remove the continuation paragraph, the fallback route and the review-fallback question from the shared review texts, settings.md and AGENTS.md; pin the templates' removal in one test.
phase: 4
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/reference/stage-common.md, common/templates/review-document.md, common/templates/review-briefs.md, common/templates/review-change.md, common/reference/settings.md, AGENTS.md, common/tests/test_common_layer.py]
test: "P=$HOME/Projects/amc-probes/remove-continuation-and-fallback-from-the-review-texts; mkdir -p $P; export TMPDIR=$P; python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; r=$?; rm -rf $P; exit $r"
status: merged
---

# Remove continuation and fallback from the review texts

## Task

Cut the Codex-only continuation and fallback wording from the shared review texts and from
`AGENTS.md`, and add one assertion to the template test. Texts and one test only: no script, no
`codex/` file.

## Context

Line numbers are at `861aafe4`; find each with `git grep -n` and recheck before editing. The wording
was added by 301d8388 "qualified reviewer continuity". The Claude edition uses a fresh Codex reviewer
each lap and no fallback (`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`,
"Reviewer"). No step number and no `##` heading changes.

- `common/reference/stage-common.md` → "Review lap":
  - First paragraph (`:245-257`, from "A subject starts with a fresh independent reviewer" to "Follow the
    host's continuation availability and recovery instructions.") becomes this sentence alone: "From lap 3,
    a lap reads only the earlier findings and the fix's diff, with the affected-boundary evidence it needs."
  - Step 1 (`:267-271`): keep "Check usage for one lap." and continue straight into "Fill the matching
    template (`review-document`, ...". Delete the sentences from "If the preferred provider's gate stops"
    to "failed attempts do not consume a lap." (fallback, route, vendor switch, unknown usage). The rest of
    step 1 and every later step stay.
  - The paragraph starting "k is the lap's number" stays.
- `common/templates/review-document.md:5-8`, `review-briefs.md:6-9`, `review-change.md:6-9`: delete the
  paragraph "When the host identifies this as a continued reviewer session ... or to consume an
  allowance." but keep its sentence "Report missing necessary context instead of guessing." as a
  paragraph of its own, at the same place (a barrier against guessing).
- `common/reference/settings.md`: in "Which to change" (`:21`) delete "review fallback; ", leaving four
  ticks for "two to four options" (`:17`); delete the **Review fallback** item (`:37-40`, "- **Review
  fallback**: `usage-only` ... Unknown readings do not prove exhaustion.").
- `AGENTS.md:10-12`: replace "Both editions prefer cross-vendor review and permit an independent
  same-vendor reviewer under the charter's reviewer rule when usage blocks the preferred reviewer." with
  two sentences: the Claude edition reviews each lap with a fresh Codex session and no other reviewer
  (`claude/CHARTER.md`); the Codex edition's reviewer route is its own (`codex/reference/host-codex.md` →
  "Review lap"). Use none of: fallback, continuation, retained, receipt, same-vendor, same-provider,
  native, vendor switch. Nothing else in `AGENTS.md` changes.
- `common/tests/test_common_layer.py` → `TemplatesFollowReviewRules.test_review_templates` (`:69-74`): add
  `"continued reviewer session"` to the `gone` tuple (`:72`). It fails on the old templates and passes on
  the new.
- Not touched: `review_fallback` in scripts and `common/defaults.json` (row 4); `codex/**`;
  `claude/CHARTER.md` and `claude/reference/host-claude.md` ("no fallback reviewer" stays).
- `test` runs outside the worktree: `TMPDIR` is a folder under `~/Projects/amc-probes/`, not
  `.git/amc-worktrees/`, removed after.
- Last step, after the suites (plan → `## Approach`, "Leftover check"), over this brief's files:
  `git grep -n -i -E "fallback|continuation|continued review|retained|receipt|same-vendor|same-provider|switch providers|vendor switch|\bnative\b" -- common/reference/stage-common.md common/reference/settings.md common/templates AGENTS.md common/tests/test_common_layer.py`
  returns only `AGENTS.md:227` (phase 5's), the new `gone` entry and the four `SessionMetadata` lines of
  `test_common_layer.py` (`:115, 132, 143, 148`; row 4 removes the class). The same files under
  `git grep -n -w` for `amc_review_policy|review_policy|validate_receipt|policy_hash|review_fallback|review_session|review_scope|bundle_hash`
  return only `SessionMetadata` lines. A hit elsewhere goes in `unsettled:`.

## Tests that pin this behaviour

- `common/tests/test_common_layer.py` → `TemplatesFollowReviewRules.test_review_templates`: bans listed
  strings in the three review templates and requires the BLOCKING sentence; edited here (in `files`).
- `common/tests/test_common_layer.py` → `References` and `claude/tests/test_host_layer.py` →
  `References`: resolve every `` `<file>.md` → "<heading>" ``; no heading goes, so they stay green. Not edited.
- `claude/tests/test_host_layer.py:193-198, 210-216`: pin "no fallback reviewer", "Every lap is a fresh
  session", "No fallback reviewer" in `claude/CHARTER.md` and `host-claude.md`; both stay. Not edited.
- `common/tests/test_deliverables.py:156, 159` names "continuation guidance" but pins a host template's
  AGENTS.md block, not these texts. Not edited.
- No other test pins the removed wording (`grep -rn -i -E "continuation|fallback|vendor|retained"
  common/tests claude/tests tools`: the above and row 4's `test_amc_check.py:1262`, a script setting).

## New names

none
