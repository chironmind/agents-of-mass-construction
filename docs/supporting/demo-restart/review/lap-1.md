---
type: review
summary: Codex lap 1 on the demo restart plan: not ready, 4 blocking findings, all accepted and fixed.
lap: 1
verdict: not ready
codex_session: 01a19d6a-990b-7592-a4f9-f7c0217c79c4
---

# Codex lap 1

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

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `<plan>:95` — Cleanup verifies only the optional --output arguments but deletes every untracked and ignored path. Omitting those arguments permits deletion of the existing data/ and site/ without verifying their archived copies. **Fix:** Persist a complete cleanup manifest during --apply and restrict --clean to confirmed entries whose committed archive copies have been verified.
2. **BLOCKING** — `<plan>:89` — --apply deletes .git/amc-runs/ before the maintainer's cleanup confirmation and without comparing its archived contents. Checking the tag and RUN.md does not verify this otherwise untracked state. **Fix:** Move Git-state deletion into the confirmed --clean step and compare every source file against its committed archive copy before deleting anything.
3. **BLOCKING** — `<plan>:74` — The usage log is archived but never removed, and git clean does not clean inside .git. Later demo runs therefore retain earlier runs' budget-estimation samples instead of starting with fresh AMC state. **Fix:** Include .git/amc-usage-log.jsonl in the verified, maintainer-confirmed cleanup.
4. **BLOCKING** — `<plan>:136` — The prescribed verification always fails: git tag -a creates an annotated tag, so git rev-parse run-1/amc-v1.1 returns the tag object's SHA rather than 5e21a71's commit SHA. **Fix:** Use git rev-parse 'refs/tags/run-1/amc-v1.1^{commit}' and the equivalent parameterized expression for every comparison against old main.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `<plan>:95` — Cleanup verifies only the optional --output arguments but deletes every untracked and ignored path. Omitting those arguments permits deletion of the existing data/ and site/ without verifying their archived copies. **Fix:** Persist a complete cleanup manifest during --apply and restrict --clean to confirmed entries whose committed archive copies have been verified.
2. **L1-2** **BLOCKING** — `<plan>:89` — --apply deletes .git/amc-runs/ before the maintainer's cleanup confirmation and without comparing its archived contents. Checking the tag and RUN.md does not verify this otherwise untracked state. **Fix:** Move Git-state deletion into the confirmed --clean step and compare every source file against its committed archive copy before deleting anything.
3. **L1-3** **BLOCKING** — `<plan>:74` — The usage log is archived but never removed, and git clean does not clean inside .git. Later demo runs therefore retain earlier runs' budget-estimation samples instead of starting with fresh AMC state. **Fix:** Include .git/amc-usage-log.jsonl in the verified, maintainer-confirmed cleanup.
4. **L1-4** **BLOCKING** — `<plan>:136` — The prescribed verification always fails: git tag -a creates an annotated tag, so git rev-parse run-1/amc-v1.1 returns the tag object's SHA rather than 5e21a71's commit SHA. **Fix:** Use git rev-parse 'refs/tags/run-1/amc-v1.1^{commit}' and the equivalent parameterized expression for every comparison against old main.
