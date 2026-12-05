# RC2 N1 bounded fixture correction — same Claude author

Resume your native qualification author session ccf6b9d7-594c-4b5b-b2ca-f79abe6f0cb6. Root has triaged the actual failure in qualification-attempts/attempt-1/orchestrator-triage.md. Implement this scoped correction now. It is within the approved implementation, not a new plan or sizing review.

Only product edits allowed: claude/scripts/amc_codex_review.py (fixtures function only) and claude/tests/test_codex_review.py (meaningful focused tests). Do not edit any other product file, charter, AGENTS, common/, codex/, control/admission code, review controls or foreign docs/supporting/claude-usage-feedback/. Do not mutate Git. Root signs the result.

Problem: Q1 compares differences between replacement content with different token densities and escaping, as though the byte difference represents added content. The actual hex growth failed although every per-turn admission proof passed.

Correction: preserve the baseline fixture byte for byte. Each other Q1 case (prose, code, hex, unicode, structured) must contain that identical baseline file/body first, followed by its original typed fixture file/body. Do not duplicate the baseline within itself. Preserve Q2's exactly two defect files byte for byte. Keep the qualify() growth predicate unchanged. Keep model, limits, output/host reserves, Q1/Q2 instructions, number of cases and all transport/admission behavior unchanged. No arbitrary padding or suppression of failures. If this cannot be done as specified, report concrete evidence without broadening scope.

Write a focused regression test first that fails on the existing fixtures, showing each non-baseline Q1 case preserves the exact common baseline and retains its original meaningful typed payload. Preserve or add focused coverage that the growth predicate still rejects excessive growth and existing admission failures remain failures. Do not weaken existing fake negative scenarios to pass.

Run the focused tests, then all three full suites per AGENTS.md once on the final source. Native calls, qualification reruns, reviewer calls and model subprocesses are NOT authorized in this correction turn. These wait for root's signed candidate. No exploratory audit or further refactoring.

Write fixture-correction/result.md and validation.json with actual commands, nonzero counts, outcomes, exact hashes of the two edited files, a brief description of the red/green evidence and unchanged boundaries. Put raw logs in docs/supporting/codex-usage-feedback/dump/rc2-n1-fixture-correction/. Report any genuine failure directly. Then return so root can sign and run qualification attempt 2. This task should remain a small fixture correction.
