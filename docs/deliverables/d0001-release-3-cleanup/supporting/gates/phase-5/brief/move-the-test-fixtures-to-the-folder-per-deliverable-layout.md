---
type: log
summary: Pre-review gate of phase-5/brief/move-the-test-fixtures-to-the-folder-per-deliverable-layout: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): G1-1 is blocking, as the checker tagged it, and goes to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence: the brief's `test` (line 10) filters with `grep -v -E "test_usage.py:(539|540|542):"`, and lines 44 and 48 name `test_usage.py:539, 540, 542`, so the exemption is by line number. The `read:` line holds every path under the task's `Must read:`. The `test` value parses as YAML and `bash -n` accepts it.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/make-the-deliverable-start-one-commit.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

I also read the code and tests the brief names, read-only, to verify its claims. Those were common/tests/test_amc_check.py, claude/tests/test_usage.py, common/tests/test_deliverables.py and sections of amc_check.py, amc_context.py and amc_host.py.

The wave, title and `files` match the plan row. Nothing else I read contradicts the brief. The extra checks pass:
- It creates nothing the other wave-1 brief also creates. That brief's files are `amc_context.py`, `amc_check.py`, `test_deliverables.py` and `test_takeover.py`, and its only new name is `start_deliverable`. This brief's new names are two fixture-writing helpers in separate test files.
- No design check applies.

The one finding is a defect in the brief's own `test`.

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/move-the-test-fixtures-to-the-folder-per-deliverable-layout.md:10 — The `test` and "Done when" (`:48`) exempt the `Boundary` lines by fixed line numbers: `grep -v -E "test_usage.py:(539|540|542):"`. The brief also makes `UsageCommand` write the index and intake files, and rewrites the lap at `test_usage.py:166-167`. Both edits come before `Boundary` (`:506`). Trigger: any correct implementation adds lines above 539. Consequence: the three `Boundary` lines (`amc/brief/phase-1/c`, `amc/phase-1`, `worktree:amc/brief/phase-1/c`) move to other line numbers and no longer match the filter. The grep then reports them, `( ! grep . )` fails, and the brief's `test` exits non-zero on a correct change. The builder cannot pass its own gate unless it keeps the file's line count exactly unchanged above `:542`. Evidence: code path. The S5 hits in `test_usage.py` are `:166, 167, 539, 540, 542, 630`, and the new fixture lines sit before 539. Origin: new in this work. Change: filter on content, not line numbers. For example, `grep -v -E 'amc/brief/phase-1/c|"amc/phase-1"'` covers all three `Boundary` lines. Reword "Done when" `:48` and the `Boundary` bullet (`:44`) to say "the `Boundary` lines" instead of `:539, 540, 542`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): pass. G1-1 is reported resolved and no new note is raised; no note of this subject is open. Commands: `frontmatter` and `caps` ok; the `test` value parses as YAML and `bash -n` accepts it.

G1-1 [blocking] resolved. The diff replaces the fixed line numbers with a content filter, `grep -v -E "amc/brief/phase-1/c|[\"]amc/phase-1[\"]"`.

Checked against `~/Projects/amc/claude/tests/test_usage.py`:
- It exempts the three `Boundary` lines. `:539` and `:542` contain `amc/brief/phase-1/c`, and `:540` contains `"amc/phase-1"`.
- It still reports the lap lines at `:166`, `:167` and `:630`, because they match neither alternative.
- The `Boundary` bullet and "Done when" now say "the `Boundary` lines" instead of line numbers.

I found no new note on the changed lines.

read: diff, ~/Projects/amc/claude/tests/test_usage.py (grep of matching lines only)

pass
