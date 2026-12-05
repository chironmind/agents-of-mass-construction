---
type: brief
summary: Removes S6, S7, S10 and S12 of d0001 phase 1 - status's review_policy key, six unused names, the settlements reading and the older triage-row fields - after the S6, S7 and S12 handoff 1 searches (four commands), with tests and readiness.md in step.
phase: 1
wave: 3
model: sonnet
effort: high
depends_on: [wave-1/remove-the-demo-tools, wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex, wave-2/close-the-review-bypass-and-drop-unused-options]
files: [common/scripts/amc_check.py, common/scripts/amc_readiness.py, common/scripts/amc_context.py, common/tests/test_readiness.py, common/tests/test_amc_check.py, common/reference/readiness.md]
test: "d=$HOME/Projects/amc-probes/brief-5; mkdir -p $d && TMPDIR=$d python3 -m unittest discover -s common/tests -p 'test_readiness.py' && TMPDIR=$d python3 -m unittest discover -s common/tests -p 'test_amc_check.py' && TMPDIR=$d python3 -m unittest discover -s common/tests -p 'test_deliverables.py' && TMPDIR=$d python3 -m unittest discover -s common/tests -p 'test_common_layer.py' && python3 tools/backlog.py check; s=$?; rm -rf $d; (exit $s)"
status: merged
---

# Remove readiness and status leftovers

## Task

Remove, with no other behaviour change, items S6, S7, S10 and S12 of
`docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md` → `### What each item removes`
(the audit is `docs/supporting/consistency-audit/pass-2-scripts.md`). Run the handoff 1
searches below first.

## Context

Line numbers are at 33a2c68c; briefs 2 and 4 shift them in `amc_check.py` and
`test_readiness.py`: find each by name. Rules: this deliverable's review policy
`release-readiness-v1` (`docs/supporting/review-policy.md`): every minor finding is fixed now.
Use `TMPDIR=~/Projects/amc-probes/<dir>` for every suite, never `/tmp`. Weaken, skip or delete
no test except one that exists only for removed code (`spec.md` → `## Constraints`).

### Step 1: handoff 1 searches, before any change, read-only on `codex/`

Brief 2 wrote `docs/deliverables/d0001-release-3-cleanup/phase-1/codex-handoff-1.md`; Codex's
change is committed on this branch. Run each from the project root; all must return only what is
allowed. A hit not allowed: build nothing, and report a blocker naming the item (S6, S7 or S12).
Never edit `codex/`.
- S6: `git grep -n "[[(][\"']review_policy[\"']" -- codex`. Before Codex's change: `codex/scripts/amc_run.py:813, 850`. Allowed now: nothing.
- S7: `git grep -nw REVIEW_ROOT -- codex`. Before: `codex/tests/test_iteration.py:601`. Allowed now: nothing.
- S12, two searches:
  - `git grep -n "\(original_severity\|requirement\|trigger\|impact\|recovery\)=\|[\"']\(original_severity\|requirement\|trigger\|impact\|recovery\)[\"']:" -- codex`
  - `git grep -n "evidence=\|[\"']evidence[\"']:" $(git grep -l "amc-review-triage\|amc-issue-triage" -- codex)` (no file listed, no hit).
  - Before: only `codex/tests/test_review_readiness.py:30-34`. Allowed now: nothing, but lines of a Codex test that asserts such a row is refused, each named in Codex's commit message (`git log` on `codex/`). A hit in a row meant to validate is a blocker.

### S6: status's `review_policy` key
- Drop the `try`/`except` setting `status['review_policy']` (`amc_check.py:1423-1426`, in `project_status`). Brief 2 changed its call to `readiness_adoption`; the whole block goes.
- No text, template or `progress.html` reads the key (`git grep -n "review_policy" -- common claude tools`: only `amc_check.py` and `test_readiness.py`). Codex's two readers are gone by Step 1.
- Tests (`common/tests/test_readiness.py`, class holding `unsettled`/`status`): drop the three assertions at 466 (`full['review_policy']['policy']`), 507 (`full['review_policy']['unsettled']`) and 517 (`full['review_policy'] == {...}`), keeping every other assertion on `full['reviews']`, `stage` and the compact status. Line 517's comment "a missing record is reported as not adopted, with no error" stays true of `reviews`; keep it only if it still says so.

### S7: six unused names
- `DECISIONS` (`amc_check.py:412`): no reader in common, Claude or tools. Codex's own `DECISIONS` (`codex/scripts/amc_policy_adoption.py:20`) is its own and stays.
- `REVIEW_ROOT` (`amc_check.py:1024`): used only by `test_readiness.py:64, 72, 119, 212`; there, use the literal `'docs/supporting/reviews/'` (`+ 'phase-1'` at 212).
- `review_readiness`'s `ref` (516-518): signature `(root, review, triage=None)`, `Source(root)`; its docstring stays. `git grep -n "review_readiness(" -- common claude tools codex` first: no caller passes `ref`; Codex passes two arguments (`codex/scripts/amc_review_session.py:547`).
- `effective`'s `allowed_parent` (`amc_readiness.py:187, 216-217`): the condition becomes `Path(bound).parent != Path(review_path).parent`; no caller passes it, and Codex never calls `effective`.
- `index`'s `hasattr` fallback (`amc_context.py:138`): `raw = source.read_bytes(INDEX)`; every caller passes a `Source`.
- The unused `import base64` in `Lifecycle.recover` (`amc_context.py:434`; body 433-469 uses none). `start`, `_resume` and `_abandon` import their own (293, 392, 472): leave them.

### S10: settlements
- In `amc_readiness.py` `effective`: drop the settlements reading (219-236: from the comment "A settlement saved before…" through the `for item in data.get('findings'…)` loop) and its skip at the head of the `for fid, severity, body in findings` loop (239: `if fid in result['accepted_findings'] or any(r['id'] == fid for r in result['not_re_reviewed']): continue`). The `result` keys `accepted_findings` and `not_re_reviewed` stay: the triage rows fill them below.
- In `amc_check.py` drop `_saved_review_json` (1072-1079); its only caller is the line removed. Leave `_saved_review_text` and `_review_bytes`. Brief 1 (`wave-1/remove-the-demo-tools`) already dropped `_saved_review_json` from B21's Touches in `docs/BACKLOG.md`, so `tools/backlog.py check` passes after the deletion; a `check` failure naming it is a blocker for the report, not an edit (`docs/BACKLOG.md` is not in `files`).
- Tests that exist only for the removed reading, so they go: in `test_readiness.py`, `test_existing_explicit_acceptance_remains_owner_acceptance` (187-197), `test_saved_settlement_still_counts_without_its_proofs` (415-439) and `test_saved_settlement_of_a_work_record_names_its_review_directory` (441-449, to its last assertion). No Codex hit for `settlements` or `_saved_review_json`.

### S12: the older triage-row fields
- `amc_readiness.py`: drop `OLDER` (15-17 and its comment) and its use at 138. `triage` then allows `required | {'reason'}` (`reason` stays: line 153 reads it). Rule: a row has only `id`, `severity`, `disposition`, `origin`, what its disposition's row adds (`NEEDS`), `reason` when the severity differs and, in issue triage, `quote`; any other field, `issue`/`location` on a blocking or fixed row included, is refused with "Invalid or duplicate attributed triage finding".
- `common/reference/readiness.md` → `## Committed triage records`: replace the sentence at 88-90 ("A row saved with the earlier fields (…) stays valid: they are allowed and not checked. Any other field is refused.") with one that says only that any field not listed above is refused, naming no earlier field. Keep the line break and wording of 93-94, "That legacy field name" (`common/tests/test_common_layer.py:66-69` refuses a new "legacy"), and add no `pre-v1` (brief 4 rewords 103) or other word the scans of `test_common_layer.py`, `claude/tests/test_host_layer.py` check. No test pins 88-90's wording.
- `test_readiness.py`, in `Records.triage` (38-58): build the small row: `id`, `severity`, `disposition`, `origin`, and `issue`/`location` only for a `deferred` row, as `Records.small` (233-245) does; no `original_severity`, `requirement`, `trigger`, `impact`, `evidence`, `reason` or `recovery`. The known-issues lines it writes at 54-57 stay for deferred rows.
- Rows built through its `changes` that add older fields: line 77 and 89's `'impact'` (drop that key; keep `origin`/`disposition`/`severity`), 100's `'evidence'` (drop it; keep `reason`, needed as the severity changes); 103's `original_severity` assertion on `deferred_findings[0]` (drop it; the raw label is still asserted at 104). Row at 162-164 (`test_issue_candidate_quote_and_deferred_provenance`): `id`, `severity`, `disposition`, `origin`, `issue`, `location`, `reason`, `quote` (drop `original_severity`, `requirement`, `trigger`, `impact`, `evidence`, `recovery`). The `saved` call at 362 (`self.triage(saved)`) then builds a small row, which still validates.
- `test_saved_13_field_row_still_validates_and_an_unknown_field_does_not` (262-271) pins the removed acceptance: rename it to `test_a_row_with_the_older_fields_is_refused`; first `triage(path)` small rows validate (`gate_complete`), then a row with `original_severity`, `requirement`, `trigger`, `impact`, `evidence`, `recovery` and `reason` added through `changes` raises "Invalid or duplicate", then its `fix_commit` and `note` rows still raise. This is the one place those names stay in common.
- Read nothing else: the 27 committed triage records with older rows and `docs/KNOWN-ISSUES.md` are the spec's accepted loss (plan, S12 row); no file here changes them.

### Leftover check, the last step after the suites
`git grep -n` of these over `common claude codex tools AGENTS.md CLAUDE.md docs`, less `docs/supporting`, `docs/deliverables` and `docs/deliverables.md`:
- with `-wF`: `REVIEW_ROOT`, `allowed_parent`, `settlements`, `_saved_review_json`, `OLDER`, `DECISIONS`, `original_severity`;
- with `-F`: `['review_policy']`, `earlier fields`, `requirement=`, `trigger=`, `impact=`, `evidence=`, `recovery=`, `'impact': '`, `'evidence': '`;
- over `common/scripts/amc_context.py`: `hasattr`, `import base64`.

What stays: Codex's own `DECISIONS` (`codex/scripts/amc_policy_adoption.py:20, 88, 92`; `codex/tests/test_review_readiness.py:124, 183, 339`); the `import base64` of `start`, `_resume` and `_abandon`; the field names only in the refused row of `test_a_row_with_the_older_fields_is_refused`; the reviewer-reply `'evidence': '` of `resolved` entries (`test_readiness.py:111-112, 124-125, 218, 338`; `test_amc_check.py:725, 737, 799`; `codex/tests/test_review_sessions.py:245`); Codex's own `evidence=` (`codex/scripts/amc_pbbm.py:208, 223, 229`; `codex/tests/test_iteration.py:128`, `test_review_budget.py:165`, `test_review_policy.py:112`); Codex's test lines asserting an older row is refused, named in its commit message. Any other hit in this brief's files: remove it. Any other hit, `codex/` included: a blocker in your report, never edited. A hit in a Codex row meant to validate is a blocker.

## Tests that pin this behaviour

- `common/tests/test_readiness.py`: `review_policy` in status (466, 507, 517); `REVIEW_ROOT` (64, 72, 119, 212); the three settlement tests (187-197, 415-449); the 13-field fixture `Records.triage` (38-58) and its callers (77, 89, 100, 103, 162-164, 362); `test_saved_13_field_row_still_validates_and_an_unknown_field_does_not` (262-271).
- `common/tests/test_amc_check.py`: in `files` by the plan; no test there pins these items (`git grep -n "REVIEW_ROOT\|settlements\|original_severity\|review_policy\|allowed_parent" common/tests/test_amc_check.py` has no hit; re-run it). It passes unchanged.
- `common/tests/test_common_layer.py:66-69` and the section/host-token scans of `common/reference` read `readiness.md`: they pass unchanged if the new words add none of what they check. `common/tests/test_deliverables.py` runs `index` and `recover` and passes unchanged.
- No test in `claude/tests`, `tools` or `codex/tests` pins S6, S7 (`ref`, `allowed_parent`), S10 or S12 beyond Codex's, handled by Step 1.

## New names

none
