---
type: review
summary: Codex lap 2 (full re-read): not ready; lap 1's 4 findings resolved, 1 new blocking finding fixed.
lap: 2
verdict: not ready
codex_session: 01a19d70-9502-7a12-b72d-d351808fbe01
---

# Codex lap 2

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

This is lap 2; the plan has changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `<plan>:95` — Cleanup verifies only the optional --output arguments but deletes every untracked and ignored path. Omitting those arguments permits deletion of the existing data/ and site/ without verifying their archived copies. **Fix:** Persist a complete cleanup manifest during --apply and restrict --clean to confirmed entries whose committed archive copies have been verified.
2. **L1-2** **BLOCKING** — `<plan>:89` — --apply deletes .git/amc-runs/ before the maintainer's cleanup confirmation and without comparing its archived contents. Checking the tag and RUN.md does not verify this otherwise untracked state. **Fix:** Move Git-state deletion into the confirmed --clean step and compare every source file against its committed archive copy before deleting anything.
3. **L1-3** **BLOCKING** — `<plan>:74` — The usage log is archived but never removed, and git clean does not clean inside .git. Later demo runs therefore retain earlier runs' budget-estimation samples instead of starting with fresh AMC state. **Fix:** Include .git/amc-usage-log.jsonl in the verified, maintainer-confirmed cleanup.
4. **L1-4** **BLOCKING** — `<plan>:136` — The prescribed verification always fails: git tag -a creates an annotated tag, so git rev-parse run-1/amc-v1.1 returns the tag object's SHA rather than 5e21a71's commit SHA. **Fix:** Use git rev-parse 'refs/tags/run-1/amc-v1.1^{commit}' and the equivalent parameterized expression for every comparison against old main.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence. Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:53-61 requires every leftover to be classified and commits the cleanup manifest, removing dependence on repeated --output arguments.
2. **RESOLVED** — <plan>:106-118 defers Git-state deletion until confirmed --clean and requires comparison against committed copies first.
3. **RESOLVED** — <plan>:116-118 explicitly removes .git/amc-usage-log.jsonl during verified cleanup.
4. **RESOLVED** — <plan>:72-73 requires annotated tags to be peeled with ^{commit} for comparisons against old main.

### Findings

1. **BLOCKING** — `<plan>:116` — The manifest records status entries such as .venv/ as whole discarded directories, whose contents receive no cleanup comparison. Deleting those entries also deletes files added inside them after --apply, without an archived copy, contradicting line 120's guarantee that newly created files survive. **Fix:** Expand directory leftovers into a fixed per-file manifest during --apply, delete only those recorded files during --clean, and remove directories only when empty.

**Verdict:** not ready

## Open findings

1. **L2-1** **BLOCKING** — `<plan>:116` — The manifest records status entries such as .venv/ as whole discarded directories, whose contents receive no cleanup comparison. Deleting those entries also deletes files added inside them after --apply, without an archived copy, contradicting line 120's guarantee that newly created files survive. **Fix:** Expand directory leftovers into a fixed per-file manifest during --apply, delete only those recorded files during --clean, and remove directories only when empty.
