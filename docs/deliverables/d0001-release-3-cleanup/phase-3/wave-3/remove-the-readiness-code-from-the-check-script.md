---
type: brief
summary: Delete the readiness code, the adoption check and the triage branch from common/scripts/amc_check.py, with the tests that pin them, and add MachineryGone, so the script has no deferral machinery left; the Codex suite still passes.
phase: 3
wave: 3
model: sonnet
effort: high
depends_on: [wave-1/restore-the-review-rule-in-stage-common, wave-1/remove-deferral-from-the-stage-files, wave-1/remove-deferral-from-the-agents-and-the-build-stage, wave-1/remove-deferral-from-the-templates, wave-1/remove-deferral-from-the-glossary-and-the-claude-guide, wave-2/remove-the-adoption-check-and-readiness-md, wave-2/write-codex-handoff-1]
files: [common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_readiness.py, common/tests/test_deliverables.py, claude/tests/test_host_layer.py]
test: "D=$HOME/Projects/amc-probes/remove-the-readiness-code-from-the-check-script; mkdir -p $D; (export TMPDIR=$D; python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && python3 -m unittest discover -s codex/tests && claude plugin validate claude && python3 tools/backlog.py check); rc=$?; rm -rf $D; exit $rc"
status: merged
---

# Remove the readiness code from the check script

## Task

Delete the readiness code and every name it leaves without a caller from `common/scripts/amc_check.py`,
and the tests that pin it. Add the class `MachineryGone` to `common/tests/test_amc_check.py`. Edit nothing else.

## Context

- Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` (minors fixed, Codex in step).
  Plan: `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md` → "Approach" (what goes, Codex in step,
  S1 to S4) and row 8. Glossary: `docs/GLOSSARY.md` → "deferral machinery" (what goes), "Codex-only review code" (what stays).
- Line numbers below are at `ddf51a43` and match the plan's. Waves 1 and 2 and Codex's first change have
  merged since the plan: they touched no line of `amc_check.py`, but wave 1 edited `claude/tests/test_host_layer.py`
  (rows 3: the checker test is now `test_the_checker_tags_each_note_by_severity`; the docstring of `AgentReplies`
  reworded) and `common/tests/test_amc_check.py` and `test_common_layer.py` (row 4), so find those lines by name.
  Recheck every number with `grep -n` before editing; delete from the bottom of the file up so numbers hold.
- Codex's change: `codex/` no longer calls `check.readiness_adoption`, `check.review_readiness`, `check.POLICY_PATH`
  or `check._review_hash` (S3 returns nothing). Its fixtures that commit an adoption record remain; they stay
  harmless once `review-admit` needs none. Run, never edit, `codex/tests`.
- `common/scripts/amc_check.py`, remove (current lines):
  - the usage lines `readiness [--review F] [--triage F]` `:20-21` (2 lines);
  - the block `:450-698`: the comment `:450`, `POLICY_PATH`, `POLICY`, `ROW`, `NEEDS`, `ORIGINS`, `_readiness_saved`,
    `_readiness_block`, `readiness_adoption`, `_UNBOUND`, `_readiness_review`, `_readiness_line_in`,
    `_readiness_listed`, `_readiness_in_history`, `_readiness_answered`, `readiness_triage`,
    `readiness_known_issue`, `readiness_effective` (ends `return result` `:698`); keep the two blank lines before `issue_provenance`;
  - `issue_provenance` `:749-754`: the `try: if readiness_known_issue(...)` block and its `except`; the
    decision-roots check (`:755-759`) then runs for every line. Reword its docstring only if it names triage;
  - `review_readiness` and `cmd_readiness` `:770-787`;
  - `_saved_review_text` `:1320`, `_review_hash` `:1329-1342`, `_bound_review_record` `:1345`: whole functions, each
    to its end, found by name. First `grep -n` that nothing else calls them;
  - `review_admission` `:1386-1395`: the docstring's sentence "No lap is admitted without the owner's committed
    adoption of the review policy, read as `status` reads it." and the `if not readiness_adoption(src)['adopted']`
    raise. The `src` variable stays if used below. Keep `committed`, laps, limit and the `_owner_answer` check as they are;
  - `_reviews` `:1415-1441`: the docstring's readiness sentence; the `adopted`/`unreadable` try, the
    `if not adopted` loop part, `effective`. It ends returning `{subject: {"laps": n, "verdict": v}}` per subject;
  - `_phase` `:1492-1493`: the filter becomes `{s: r for s, r in reviews.items() if "/wave-" not in s}`;
    `:1508` the `effective_verdict` line from the wave entry;
  - `_stage` `:1523-1537`: the comment, `reviews` and the loop over it that holds a stage open. Keep the `for phase in status["phases"]` that follows;
  - `compact_status` `:1684-1689`: `reviews`, `unsettled` and `out['unsettled']`; keep the `handoff` lines;
  - parser `:1917-1920` (the plan says `-1919`: the `--root` line `:1920` belongs to `readiness` too) and the dispatch entry `"readiness": cmd_readiness,` `:1967`. After this `python3
    common/scripts/amc_check.py readiness` exits 2 (argparse's invalid choice).
  - Keep: `import amc_review_policy as review_policy` `:65`, the selection-receipt and `policy_config` check
    `:1002-1015` (Codex-only review code), `import hashlib` and `import importlib.util` (still used `:394, 125`).
- Names that must be gone (S2) over `common claude tools AGENTS.md CLAUDE.md`, `git grep -n -w`: `POLICY_PATH POLICY
  ROW NEEDS ORIGINS _UNBOUND readiness_adoption readiness_triage readiness_known_issue readiness_effective
  review_readiness cmd_readiness _review_hash _bound_review_record _saved_review_text gate_complete effective_verdict
  deferred_findings accepted_findings resolved_findings not_re_reviewed POLICY_RECORD LapNeedsThePolicy`; the
  prefix `_readiness_`; `'unsettled'` and `r.unsettled` (a builder's `unsettled:` line is not one). `claude/templates/progress.html`
  reads `effective_verdict` and `unsettled` (`:238, 242, 245`): that is row 10's, not yours; report its hits, do not edit.
- Tests, remove:
  - `git rm common/tests/test_readiness.py` (499 lines; every test pins removed code);
  - `common/tests/test_amc_check.py`: `POLICY_RECORD` `:296-297`; `GitRepo.adopt` `:315-318` and its calls
    `:339` (`ReviewCommand.setUp`), `:766` (`LapPastTheLimit.setUp`), `:914` (`ReviewRecords.setUp`); where a `setUp`
    held only that call and `super().setUp()`, delete the method; `class LapNeedsThePolicy` `:860-905` whole (its `:884, 903` adopts go with it);
    `test_review_hash_is_the_same_before_and_after_a_dated_appendix` `:957-971`;
  - `common/tests/test_deliverables.py:175-186`: `test_nested_policy_deferral_remains_linked_after_next_delivery`
    (it imports `test_readiness`); keep the tests around it;
  - `claude/tests/test_host_layer.py`: `test_candidate_issues_keep_their_four_parts_and_carry_the_evidence`
    (`:166-177`) compares with `amc_check.ORIGINS`; compare with the five origins written out
    (`confirmed regression`, `incomplete earlier fix`, `existing limitation`, `new functionality`, `unknown`),
    and delete the `importlib` loading `:167-169` and the import `:11` if nothing else in the file uses it (`grep -n importlib`).
- Add class `MachineryGone(GitRepo)` to `common/tests/test_amc_check.py` (before `ReviewRecords`; `GitRepo` has no
  `setUp` adopt now). Expected values written out; model the commits on `StatusCommand` (`:576`, spec approved at
  `:619-630`) and the `DecisionsAndKnownIssues` helpers (`:1050-1065`). Four tests:
  1. `review-admit --subject spec --lap 1` with no `docs/supporting/review-policy.md` returns code 0 and
     `{"subject": "spec", "lap": 1, "limit": 5}`.
  2. A committed release-2 adoption record at `docs/supporting/review-policy.md` (any text), an approved spec, and a
     committed `docs/supporting/reviews/spec/lap-1.md` with frontmatter `verdict: ready with edits`, `lap: 1`, and one
     MINOR open: `amc.project_status(...)["reviews"]["spec"] == {"laps": 1, "verdict": "ready with edits"}` and
     `["stage"] == "plan"`.
  3. `run("readiness")` raises `SystemExit` (argparse, code 2) with stderr redirected, as `ApproveCommand` does for its exclusive options.
  4. A `docs/KNOWN-ISSUES.md` line, committed after a base, whose `decision:` links a committed record under
     `docs/supporting/reviews/…` shaped as a triage record (any text): `run("issues")` code 1 and output holds
     `owner answer must be in a project or deliverable decisions directory`.
- Leftover check, after the suites: S2 over `common claude tools AGENTS.md CLAUDE.md` returns nothing (but the
  `progress.html` hits above, if any, named in `unsettled:`); S1's remaining hits in your files are only the import,
  receipt check and `policy_config` (`:925`, `:1054-1103` "Defer" answers) the plan keeps, and the lines of the new class
  `MachineryGone`, which must name `review-policy.md`, `readiness` and a triage-shaped record; no other. `git grep -n -E "check\.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)\b" -- codex` returns nothing.
- Decision records: none. Do not run `git add` or `commit`.

## Tests that pin this behaviour

- `common/tests/test_readiness.py`: the whole removed behaviour (adoption, triage, effective readiness, `readiness`); deleted.
- `common/tests/test_amc_check.py`: `LapNeedsThePolicy` (adoption refusal), `test_review_hash_…`, the `adopt` fixture; edited as above.
- `common/tests/test_deliverables.py:175-186`: nested triage stays linked, reads `review_readiness`; deleted.
- `claude/tests/test_host_layer.py:166-177`: reads `amc_check.ORIGINS`; rewritten.
- `codex/tests/` (not edited): pinned `check.*` calls and "No review policy"; Codex's first change removed them.
  `test_iteration.py` and `test_review_sessions.py` must pass; a failure there is `unsettled:`, never an edit.

## New names

- `MachineryGone` (class in `common/tests/test_amc_check.py`): pins that admission needs no adoption record, `status`
  keeps only `laps` and `verdict`, `readiness` is not a command, and `issues` takes no triage record.
