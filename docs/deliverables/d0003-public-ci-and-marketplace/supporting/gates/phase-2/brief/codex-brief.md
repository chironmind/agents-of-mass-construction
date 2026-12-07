---
type: log
summary: Pre-review gate of phase-2/brief/codex-brief: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` with the Codex edition's host (`--host ~/Projects/amc-release/codex`, by the user's decision `supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md`): ok; with this edition's host it fails only on `model` (not on Claude's list), as that decision expects; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

I found five minor notes and no blocking ones. The line-range claims I checked in codex/ match today's files, and the new key appears nowhere in codex/ today.

The frontmatter (check 1) is in order, and checks 2, 3, 6, 8 and 9 raise nothing. The plan's `### Codex brief` is covered. The brief never has Codex read or offer `claude_reviewer` or `roles.reviewer`. It never uses `review_fallback` for the every-lap choice. The two choices left to Codex (the key name and the trigger set) are stated as Codex's, with facts. The `test` command removes nothing, and `temp` returns an absolute path, so the `cd` is safe.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-1/reviewer-settings.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, common/CHARTER.md, claude/CHARTER.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md:58-60,75,79 — The brief cites `codex/reference/host-codex.md` by line numbers (`:180-185`, `:183-184`, `:185-190`, `:210-215`, `:396-405`). That is a document, not code or a test. The plan says "Documents are cited by section; line numbers are for code and tests only". Trigger: Codex edits `host-codex.md`, or an earlier edit shifts it, and the lines point at the wrong text. Evidence: code path (the brief's text against `host-codex.md`, whose headings are "Review lap" at 129, "Usage" at 200 and "Settings" at 396). Origin: new in this work. Change: cite those spans as `host-codex.md` → "Review lap", → "Usage" and → "Settings". Keep line ranges for the `.py` and test files.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md:81-82 — The leftover check says `git grep -n -e 'claude_reviewer' -e 'roles.reviewer' -- codex` "must return nothing". The brief's own required `CodexReviewerSettings` test (lines 98-100) asserts that "Settings" and "Review lap" hold neither string, so `codex/tests/test_host_layer.py` will contain both literals. Trigger: Codex builds as told and runs the check. Consequence: the check returns hits that the brief itself requires, so "must return nothing" cannot hold and the builder cannot tell a real leak from the test. The dot in `roles.reviewer` also matches any character in a grep pattern. Evidence: code path (the brief's two requirements against each other). Origin: new in this work. Change: say the check returns only the assertion lines in `codex/tests/test_host_layer.py`, as the plan's `### Lines that stay` allows for a row's own tests, and anchor the second pattern as `roles\.reviewer`.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md:25-31,86-103 — Task item 1 says the new key "travels in the review receipt and `policy_config` so a recorded lap proves it", and the Context lists `amc_review_records.py` and `amc_preflight.py` as places to change. The `test` asserts neither: nothing checks the key in `policy_config`, a `validate_receipt` round trip (the receipt rebuilds from `basis`), the records check at `amc_review_records.py:125-142` accepting an `always` lap, or `review_budget_preflight` not reading Claude's window under `always`. Trigger: a builder skips the receipt, `policy_config` and preflight work. Consequence: the `test` still passes with an unprovable lap or a preflight that still reads Claude (check 7). Evidence: code path (`amc_preflight.py:20-32` and `amc_review.py:764-830` both call `budget(root,'claude',...)`). Origin: new in this work. Change: add to `CodexReviewerChoice`: the `policy_config` and receipt basis of an `always` lap carry the key, and `validate_receipt` and the lap-record check accept that lap; `review_budget_preflight` under `always` does not call `budget` for `claude` and selects the Codex binding `reviewer_fallback`.
G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md:94-95 — The test bullet has the lap's receipt "name provider `codex`, role `reviewer_fallback`". A receipt holds only `provider`, `route`, `reason`, `basis` and `policy_hash` (`amc_codex_review_policy.py:32-35`). The role is derived in `amc_review_records.py:138` as `reviewer` for route `preferred`, else `reviewer_fallback`. Trigger: the builder looks for a `role` in the receipt. Consequence: the assertion is unwritable as stated, or it pushes an invented field into the receipt. Evidence: code path. Origin: new in this work. Change: say the `always` route must not be `preferred`, so `policy_config` holds the Codex binding `reviewer_fallback` and the records check passes; give the new route value as Codex's choice.
G1-5 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md:25-31,10 — Two points. (a) Two cases under `always` are neither settled nor named as Codex's choice (check 6): `always` together with `review_fallback: never`, and the Codex reviewer's own usage admission giving `stop:`. `select()` today stops on a `stop:` fallback usage. The brief says only "bound by `reviewer_fallback`", a model-and-effort key easily confused with `review_fallback`. (b) The `test` omits `test_review_policy.RoutedReview` and `test_review_sessions`, which the brief names as pinning the receipt and trigger. A new `basis` field or a changed `select` signature can break them and the `test` still passes. Evidence: code path (`amc_codex_review_policy.py:12-45`; `test_review_sessions.py:130-132` builds `routing.receipt('claude','usage-only','ok','ok')` and the `policy` dict by hand). Origin: new in this work. Change: (a) state both interactions as Codex's to settle, with the `select()` facts, and test them. (b) Add `test_review_policy.RoutedReview` and `test_review_sessions` to `test`, or say why `discover` alone covers them.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` with the Codex edition's host: ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok
- Diff: `git diff 7bf6061 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md`; notes given: L1-1 (review lap 1) and G1-1 to G1-5

G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved
L1-1 [minor] resolved

pass
