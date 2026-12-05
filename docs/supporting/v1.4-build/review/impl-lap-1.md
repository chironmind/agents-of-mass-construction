---
type: review
summary: Codex lap 1 on the v1.4 implementation (steps 1, 3-8): not ready, 3 blocking findings on known issues, all fixed.
lap: 1
verdict: not ready
codex_session: 01a1a3d1-b3b4-7f51-b5b0-3e43d95115c5
---

# Codex lap 1 on the v1.4 implementation

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation in this repository: branch `v1.4-build` against `main`, which implements the approved plan `docs/supporting/v1.4-build/plan.md`. Read only: that plan, CHARTER.md, GLOSSARY.md, AGENTS.md, the output of `git diff main..v1.4-build -- . ':!docs/supporting'`, `git show main:<path>` for any file the diff changes, and the changed files as they are now. Do not look anywhere else, and change nothing.

Steps 0 (records only), 1 and 3 to 8 are implemented. Step 2 (the plan stop) and step 9 (housekeeping, the charter header) wait for a probe and are not done: do not report their absence.

Review as an adversary, but only for what matters:
1. Step 1 must leave behaviour unchanged: compare each moved step with its text on `main`. Report any step lost, altered in meaning, or now unreachable (a `<host>` → "<action>" whose host-file section lacks what the old text said, a command or flag dropped, a condition changed), and any entry point that lost `${CLAUDE_PLUGIN_ROOT}` or `$ARGUMENTS` substitution.
2. Steps 3 to 8: anything that does not do what the plan says, or that would break a stage (a check that stops a normal run, a commit left out, a file left uncommitted, a wrong path).
3. Scripts: `amc_check.py` (snapshot, stray, known issues in status, the marker regexes) and `demo/audit.py`: wrong results, changed totals, or a test that would pass while the code is wrong.
4. Contradictions with the charter, the glossaries or AGENTS.md.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `agents/amc-builder.md:44` — The unconditional ban on editing docs/KNOWN-ISSUES.md prevents a builder from removing an issue that its approved brief fixes, even when the file is in the brief's files. This contradicts step 6 and reference/stage-common.md:377–379. Fix: Allow removal of resolved entries when explicitly assigned by the brief and included in its files, while keeping newly discovered issues report-only.
2. **BLOCKING** — `reference/stages/spec.md:51` — Resuming a committed pre-v1.4 spec draft skips drafting under the resume procedure, so docs/KNOWN-ISSUES.md can still be absent. Passing it unconditionally to approve then fails with 'cannot read: No such file or directory', blocking approval. Fix: Include the known-issues file in approval only when it exists, preserving initial-draft creation and the planned first-entry migration for older projects.
3. **BLOCKING** — `agents/amc-writer.md:35` — Writers can record limitations only when the known-issues file already exists, but older projects deliberately lack it until their first entry. There is no instruction to report that first limitation to the session for creation, leaving this migration path without the record required by RULE-36. Fix: Require writers to report limitations when the list is absent and have the session create and commit the list with those first entries.

**Verdict:** not ready
