---
type: review
summary: Codex lap 3 (scoped): ready; lap 2's finding resolved, no new findings.
lap: 3
verdict: ready
codex_session: 01a19d75-022e-74e3-9a0a-6b7de35fa4eb
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, GLOSSARY.md, AGENTS.md, skills/intake/SKILL.md, scripts/amc_check.py (its `usage` subcommand and `_slug`/path helpers), tests/test_amc_check.py (its git fixtures), docs/supporting/v1.2-build/plan.md (step 11 and "After approval"), and, read-only, the demo repository at ~/Projects/project-t (its .gitignore, git refs and status). Do not look anywhere else, and change nothing.

What this plan must do: make v1.2 plan step 11 (restart the demo repo for demo run 2) a reusable, deterministic script that archives a finished AMC run in the demo repo and starts it with fresh history, safely on a machine with no backups: nothing deleted before its copy is verified, the old main kept as a tag, deletions only after the maintainer confirms. It must also keep the rough-idea prompt in a file outside the demo repo that /amc:intake can take as its argument, and then apply the script to run 1.

Review as an adversary, but only for what matters:
1. Any step that could lose data that is not yet archived or verified, or overwrite a ref other than main, or fail halfway and leave the repo unrecoverable.
2. Git commands that will not work as written (orphan switch behaviour, git archive with exclusion pathspecs, ignored files under archived .gitignore files, signing, clean flags), or that would behave differently on run 2 or later than on run 1.
3. Contradictions with v1.2 plan step 11, the charter or AGENTS.md, or gaps that leave the implementer unable to act.
4. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (lose data, fail, or produce a wrong archive); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

This is lap 3. These findings were open after lap 2; `resolved` uses their numbers:
1. **L2-1** **BLOCKING** — `<plan>:116` — The manifest records status entries such as .venv/ as whole discarded directories, whose contents receive no cleanup comparison. Deleting those entries also deletes files added inside them after --apply, without an archived copy, contradicting line 120's guarantee that newly created files survive. **Fix:** Expand directory leftovers into a fixed per-file manifest during --apply, delete only those recorded files during --clean, and remove directories only when empty.
Instead of the first paragraph's list, read only the plan file's lines 50-70, 88-100, 112-132 and 138-152 (the passages changed to fix them), nothing else. In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence. Then report new problems in those passages, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:58-66 fixes cleanup to a per-file manifest captured during --apply, deletes only recorded files, and removes directories only when empty, preserving later additions.

### Findings

None.

**Verdict:** ready

## Open findings

None.
