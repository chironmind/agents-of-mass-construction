---
type: log
summary: "Pre-review gate of phase-2/wave-2/write-the-readme-and-contributing-guide: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: 3a6fb361
- Send-backs: 0 of 2, revision: draft

I found no notes. Both files match the brief's Task and Context.

- **Fixed strings:** the slogan stands alone on its line. All eight `/amc:` commands, `$amc:intake`, the five install strings and the four links are in `README.md`. The eight required strings are in `CONTRIBUTING.md`.
- **Brief and spec:** the order matches the brief's list. The `/amc:` one-liners condense each `SKILL.md` description. The Codex install steps match `codex/README.md` lines 7-15 and the stage commands match its `## Run a deliverable` section. The area-rule sentence matches `AGENTS.md` word for word, and the "How changes are made", "Areas and who edits them" and `## Commands` sections exist there.
- **Check commands:** neither file writes one. `CONTRIBUTING.md` only says CI has a leak check and points to `.github/workflows/ci.yml` and `AGENTS.md` → `## Commands`, which the brief allows. The workflow file exists.
- **Links:** `SECURITY.md`, `CODE_OF_CONDUCT.md` and `LICENSE` exist, and `LICENSE` is MIT with holder ChironMind. Neither file links the issue forms or the PR checklist.
- **Personal data:** none in either file. No absolute path, user name, email or other project's name appears, and there are no version numbers or badge.
- **Glossary:** the terms deliverable, phase, stage, brief, builder and reviewer are used as `docs/GLOSSARY.md` defines them.

read: the brief, plan.md (Every brief, Brief 4, Readings sections), spec.md (Constraints, Decisions), AGENTS.md (lines 1-145), claude/.claude-plugin/plugin.json, claude/skills/{intake,spec,plan,briefs,build,merge,pbbm,settings}/SKILL.md (description lines only), codex/README.md, LICENSE (head), SECURITY.md (head), CODE_OF_CONDUCT.md (head), .github/workflows/ci.yml, docs/GLOSSARY.md, README.md, CONTRIBUTING.md, diff (stat only)

pass

## Round 2 (recheck)

- Checked: cc351ed0
- Send-backs: 0 of 2, revision: minor fix of lap 1
- The reply's `read:` line quoted an absolute path under the home folder; it is written from `~`.

L1-1 [minor] resolved. README.md lines 6-7 now say "In the Claude Code edition, Claude Code orchestrates and builds through subagents and Codex reviews; in the Codex edition the roles swap", which agrees with lines 14-16 (Claude builds/Codex reviews in the Claude edition; Codex builds/Claude reviews in the Codex edition).

Diff touched only the introduction. Every string the brief's `test` asserts for README.md is still present: the slogan line (line 3), eight `/amc:` commands (lines 31-40), `$amc:intake` (line 53), the four links (lines 56, 60, 62-64), the repo URL (line 24), `claude --plugin-dir <path>/claude` (line 28), and the three Codex install commands (lines 47-49). No new problem was brought by the diff.

read: diff, ~/Projects/amc/.git/amc-worktrees/d0002/phase-2-write-the-readme-and-contributing-guide/README.md (the brief's `test` line was seen through a grep of the brief)

pass
