---
type: handoff
summary: Claude implements the already-approved RC2 adapter, steps 3–7, after the current-baseline pre-code gates pass.
status: prepared
---

# RC2 product author — steps 3–7

The owner asks: "Ok, are we able to proceed with the rest of the changes?"
Root is continuing the approved local implementation. Read root `AGENTS.md`,
`claude/AGENTS.md`, the active plan at
`docs/supporting/claude-reviewer-continuity/astra-model-amendment/lap-7/candidate.md`,
and the adopted successor requirements, decision and `pre-code-validation.json` in
the parent of this directory. The launcher requires that gate to pass first.

The 2026-11-15 readiness policy supersedes old zero-findings settlement wording.
Read `common/reference/readiness.md` and `docs/supporting/review-policy.md`.
Implement the approved behavior, preserve the current policy integrations, fix actual
required-behavior failures, and report other concerns for root's one triage pass.
Do not begin another sizing/plan review or fix deferred known issues.

## This author turn

Complete plan steps 3–7 only. Do not call a model, reviewer or native qualification
probe in this turn. Root will sign the candidate before step 8's N1–N7 qualification.
Do not commit, stage, merge, install, publish, edit configuration or change any limit.

1. Verify O2 passed and reuse the committed 455-test baseline (common 128, Claude 72,
   Codex 255) in `docs/supporting/review-readiness/final-validation.json`; product
   trees are unchanged by resumption preparation. Perform the plan's targeted
   common/Codex test search for incompatible unbound Claude-host review calls.
2. Apply only the previously approved Claude reviewer-continuity addendum patch:
   `docs/supporting/codex-usage-feedback/reviewer-continuity/claude-protected-wording.diff`,
   SHA256 `75441e90e5a0d4e4a6edcfc6e709bdd4b44fb740c9c3fd20bd15f98c990560bc`.
   Check application first. Write `addendum-applied.json` here with the exact patch,
   before/after hashes and success. Do not alter that file again; root will commit
   the addendum separately while you continue. Do not apply the later lifecycle/Sites
   proposal; it belongs to other stages and has separate authority.
3. Implement transport and its tests first, then host registration, recording wrapper,
   attribution and recovery, then docs and their checks, as plan steps 4–6 specify.
   Keep Astra/xhigh, process window 500000 and observed window 475000 for the PRODUCT
   route. The work review route's Sol setting does not change the product choice.
4. Run the three suites as separate processes, with scratch and bytecode below the
   ignored private work directory. Run `claude plugin validate claude` and
   `claude --plugin-dir claude plugin details amc`, retaining actual outputs and
   distinguishing the known distribution warnings from failures. Verify ownership
   and the two-section limit in `host-claude.md`.
5. Save a compact implementation result and validation JSON here, with commands,
   exit codes/counts, safe output hashes, changed-file inventory, remaining actual
   blockers and the next qualification task. Report exact test outcomes. Native
   qualification and independent implementation review remain pending.

## Allowed files

Only these product files may change, matching plan section 4:

- `claude/CHARTER.md` (the exact approved patch only)
- `claude/scripts/amc_codex_rpc.py` (new)
- `claude/scripts/amc_codex_review.py` (new)
- `claude/scripts/amc_host.py`
- `claude/tests/test_codex_review.py` (new)
- `claude/tests/test_usage.py`
- `claude/tests/test_host_layer.py`
- `claude/reference/host-claude.md` (Review lap and Host-specific files only)
- `claude/GLOSSARY.md`
- `claude/AGENTS.md` (record list and eventual verified facts only; do not claim
  N1–N7 passed before they run)

Work records belong here or under the established
`docs/supporting/claude-reviewer-continuity/implementation/` work folder. Private
scratch/logs belong under
`docs/supporting/codex-usage-feedback/dump/rc2-product-2026-11-15/`.
Do not edit common/Codex source, prior evidence, adopted resumption controls or
other product files. Do not read or change the unrelated
`docs/supporting/claude-usage-feedback/` folder. Root owns Git mutations.

The approved tests are substantial because the transport records native review
evidence. Implement those requirements without speculative defensive additions.
If a real requirement cannot be met within this inventory, report the exact conflict;
do not broaden the plan, reduce checks, or start a new review loop yourself.
