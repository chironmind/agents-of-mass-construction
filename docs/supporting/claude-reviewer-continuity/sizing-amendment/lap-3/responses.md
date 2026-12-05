---
type: review-responses
summary: Lap-3 author responses to the six canonical open findings after rc2-sizing-plan lap 2.
status: draft
---

# Responses to rc2-sizing-plan lap 2

This is the same cycle, lap 2 of 10, with nothing reset. L1-2, L1-4 and L1-6 were resolved at lap 2. Lap-1 finding texts are verbatim in `reviews/rc2-sizing-plan-lap-1/reply.json`. `fix-map.json` maps every lap-2 file to its fate.

## L1-1 (BLOCKING), carried

**Lap-2 status, verbatim:** L1-1 remains unresolved: the work ledger avoids canonical admission, but sizing-amendment/lap-2/rc2_code_split.py:85 checks only the presence of candidate and evidence fields without verifying their source bindings.

**Fix:** See L2-1.

## L1-3 (BLOCKING), carried

**Lap-2 status, verbatim:** L1-3 remains unresolved because sizing-amendment/lap-2/measure_lap2.py:47 excludes module-level contract values and does not implement the declared candidate-reference and contract-token selections.

**Fix:** See L2-2.

## L1-5 (BLOCKING), carried

**Lap-2 status, verbatim:** L1-5 remains unresolved because sizing-amendment/lap-2/measure_lap2.py:98 always synthesizes the requirements placeholder, and its inventories omit the authoritative selection.json.

**Fix:** See L2-3.

## L2-1 (BLOCKING) `rc2_code_split.py`:85

**Problem:** record() accepts arbitrary candidate and evidence values, while gate() compares them only against caller-supplied dictionaries; neither verifies the committed snapshot or packet inputs. The acceptance fixtures consequently pass with no candidate commit and nonexistent evidence, so they do not establish A2's authoritative source binding.

**Requested fix:** Bind the committed candidate and complete input manifest before dispatch, verify those bindings at recording and settlement, and add rejection fixtures for missing or mismatched commits and stale or omitted inputs.

**Fix:** `rc2_code_split.bind` binds the candidate (commit, whole `claude/` tree, pinned `common/` and `codex/` trees) and every packet input's committed path, sha256 and bytes at one commit. The required inputs are `selection.json` `fixed` plus `generated`. `record` and `gate` recompute this from git and never trust metadata. `gate` takes only the final revision and the input lists. Real temporary git fixtures in `test_lap3.py` refuse: a missing or fabricated commit; an altered digest; a nonexistent evidence path; an omitted required input; a reviewed head other than the bound commit; stale inputs; a changed tree; and a changed `common/` tree. A metadata-only commit still settles. Zero canonical open findings and the 3+2 accounting are kept.

## L2-2 (BLOCKING) `measure_lap2.py`:47

**Problem:** The selector includes only functions/classes and direct-call dependencies; its generated host selection already omits SNAPSHOT_MAX_AGE, which the supplied read_windows body uses. It also never executes the declared candidate-reference/contract-token rules, leaving shared constants, paths and record definitions outside the promised complete interface selection.

**Requested fix:** Implement the declared candidate selectors with the required module-level contract values and dependency context, and test successful selection plus omission and over-allowance failures.

**Fix:** `select_sources.py` runs the declared rules on committed source: declared names, the other part's `mod.X` and from-import references, and string-constant contract tokens. It quotes complete direct function references and the transitive closure of module-level values, imports and classes; deeper bodies are named by range. A missing root, an unquoted read or an over-allowance selection is refused. On current source the host selection includes `SNAPSHOT_MAX_AGE` (20 definitions). The synthetic git fixture proves references, tokens, omission and over-allowance refusal.

## L2-3 (BLOCKING) `measure_lap2.py`:98

**Problem:** Regeneration always pads the draft requirements instead of reading the adopted amended-requirements.md, so A2's post-adoption replacement gate cannot be performed as specified. Both child inventories also omit selection.json despite A4 making it authoritative, leaving part of the governing amended contract unestimated and unavailable to the child reviewers.

**Requested fix:** Include selection.json in both inventories and consume the committed adopted requirements instead of their placeholder, verify their adoption bindings, and regenerate the complete estimates and forecasts before code.

**Fix:** Both packets now include `selection.json`. Requirements are no longer padded. Draft mode uses the proposal's exact marked part. Adopted mode uses the committed `amended-requirements.md`, after `rc2_code_split.adopted` verifies the adoption record's sha256 bindings for the requirements, declaration, selection, proposal, decision and base plan, and that the requirements equal the reviewed text. Fixture records are refused outside tests. A synthetic git fixture shows adopted, draft, tampered and drifted cases. The estimates are regenerated, and the refinement above keeps both children MEDIUM.

## Author corrections before lap 3 (root integration checks)

**ROOT3-1. The surface wrapper silently dropped names** (`authoring/root-probe.json`).
- **The fix.** `measure_lap3.surface` now resolves every declared root and every consumer reference first, partitioned by module through `select_sources.references_by_module` and the `modules` map in `selection.json`. It refuses:
  - an unresolved or misattributed name, such as `amc_codex_rpc.cmd_codex_review`;
  - a partly written surface;
  - an absent module that is not a declared `not_yet_written` file;
  - roots or references to a source that does not exist yet;
  - a selection over its allowance.
- **Placeholders.** Only the plan §4 new files, all absent together and only in pre-code estimation, are placeholders.
- **Tests,** through the actual wrapper:
  - real draft coverage, `SNAPSHOT_MAX_AGE` included;
  - the root's exact probe, `required_but_missing_root_probe`, refused;
  - a synthetic valid partition;
  - unresolved and misattributed references;
  - absent modules and over-allowance.

**ROOT3-2. No post-adoption entry existed.**
- **The fix.** `measure_lap3.py --mode adopted --revision R` reads every input, `selection.json` and the lap-3 files from commit R, without editing the reviewed selection.
  - Baseline trees are checked separately from R.
  - Working lap-3 copies must equal R.
  - `rc2_code_split.adopted` and the binding paths (selection, proposal, declaration, base plan; requirements and decision beside the record) must verify.
  - It refuses a missing revision, a missing adoption, a synthetic record and any mismatch, and never falls back to draft.
- **Draft mode** is labelled DRAFT.
- **Synthetic records** are allowed only with an explicit test-only path and output, never the real estimates.
- **Tests.** A later-commit git fixture (baseline trees archived from the pin, lap-3 files, synthetic adoption under `fixture-only/`) runs the actual `run()`. It builds both complete child packets in adopted mode, and refuses no adoption, a wrong digest, the wrong file, a missing revision, a working-copy edit and a synthetic record outside test mode. On the real repository, `--mode adopted` without a revision, and at HEAD with differing working copies, both refuse.
- **Forecast.** Further attributed excerpt refinements keep both children MEDIUM. All 20 tests pass.
