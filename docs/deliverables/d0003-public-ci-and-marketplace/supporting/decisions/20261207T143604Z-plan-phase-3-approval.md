---
type: log
summary: plan-phase-3-approval: the user's answer, word for word.
---

**Asked:** Approve: phase 3's plan (marketplace), or request changes?

Review coverage: 2 of 5 Codex laps used. Last verdict (lap 2): "ready", no open findings. Lap 1's one blocking finding (row 6 put a "Re-checked" line on every older tool fact, against your tool-facts decision) was fixed and reviewed by lap 2; the placement fix that followed it was also in lap 2's review. Nothing in the plan changed after lap 2. No minor finding was fixed after the last lap, none was left unfixed, and no checker note is open on the plan (gate round 6) or on the risk report (gate round 3). No spec change is proposed.

Risk mitigations (risk report: 0 high, 1 medium, 4 low):
- The release script's commit needs a git identity, and CI's machine has none → evidence: a bare clone copies no repo-local identity, and without one `commit-tree` exits 128 (lookup 8, git 2.43.0; git's source alike at 2.56.1) → change: the script's tests set an identity in the bare clone, every run uses an empty HOME, `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1`, and the script exits non-zero with git's message when there is no identity.
- None left unapplied. Low answers' mitigations are not applied.

Document: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md (300 lines, at its cap). Summary: Phase 3 (marketplace) - author, README and the owner's icon in the plugin, the repo's marketplace file pointing at branch claude-package, tools/release_package.py building that package offline with git plumbing and proving it passes the directory profile, install texts for both routes with project files naming no versioned plugin folder, then the release re-check last (risk questions, CI's Claude Code and Codex pins, tool facts); plus its Codex brief; the owner's six decisions applied.

Approval brief, word for word:

Approval brief: phase 3 (marketplace) plan, d0003. Plan = `phase-3/plan.md` at bc0dcd3, 300 lines (at its cap), status draft, no spec-change proposal.

1. Goal and non-goals
- Goal: make AMC installable from a Claude Code marketplace. Build a package branch `claude-package` with a release script, add the repo's marketplace file, and make the package pass the plugin directory's validation. Then redo the release re-check last (plan:13-18, plan:104-132).
- Non-goals: submitting to the directory, pushing anything, tagging, and a version check in the script (plan:239-242). Nothing is pushed, tagged or opened as a PR (plan:17-18).

2. Work approved: six briefs in three waves (plan:291-300)
- Wave 1, plugin-manifest-readme: adds the author, a plugin README and the owner's icon to the plugin. Updates its Layout rows and the "not in v1" sentence, and adds a test class.
- Wave 1, marketplace-file: adds `.claude-plugin/marketplace.json` pointing at branch `claude-package`, both install lines in the root README, and `tools/test_marketplace.py`.
- Wave 2, release-script: `tools/release_package.py` builds the package offline with git plumbing from a chosen commit, writes only a local branch, and prints the push command. Its tests include a real-content run through the directory validator.
- Wave 2, install-route-texts: rewords the install and restart texts for both routes. Also covers the release steps in `AGENTS.md` and setup step 5, so project files stop naming the versioned plugin folder.
- Wave 3, risk-questions-ci-pin: updates the risk-questions versions and sets CI's Claude Code and Codex pins to 2.1.337 and 0.174.0.
- Wave 3, tool-facts-recheck: marks each older tool fact re-checked or not re-checked, adds a new fact block, and records ideas in `docs/PROPOSALS.md`.
- Codex brief (plan:244-271): written outside the table, files under `codex/` only. It covers a remote-fetchable Codex package on its own branch (never `claude-package`) and `codex plugin marketplace add`. It also covers a look-up of OpenAI's plugin directory requirements and Codex's matching "Project files" wording for the setup change. Claude edits nothing in `codex/`.

3. Important decisions
Owner's six, as applied (plan:213-237):
- Icon: the owner's PNG (1024 px, sha256 pinned) is copied byte for byte to `claude/.claude-plugin/icon.png`. The builder stops if it moved or differs, and the test checks the header, size and sha. Directory findings are then empty and `--strict` passes (plan:215-222).
- Tool facts: re-checked by docs, strings, git, `claude -p` and one small Codex probe. Screen-only facts keep their dates and are marked "needs the owner's session" (plan:223-227).
- Install texts: the four texts name both routes, the marketplace install (plain `claude`) and the local copy (`--plugin-dir`) (plan:228-231).
- C7, plugin path after an update: fixed in this phase (plan:232-233).
- C8, CI's Codex pin: bumped to 0.174.0 (plan:234-235).
- Re-check ideas go to `docs/PROPOSALS.md`, not backlog entries (plan:236-237).
Design choices the owner did not decide:
- The marketplace is named `amc`, so users type `/plugin install amc@amc`. The plugin's own README is `claude/README.md` (plan:106-113).
- The package is built from the `--from` commit's tree, not the working tree. Its one rewrite is `${CLAUDE_PLUGIN_ROOT}/../common` to `${CLAUDE_PLUGIN_ROOT}/common` in skill files. Main keeps `../common` (plan:110-119).
- The commit is made with git plumbing so it works on a bare repo. It is signed only when `commit.gpgsign` is true, and it exits non-zero with git's message if there is no identity (plan:120-126).
- Version bumps stay by hand: users get an update only when `plugin.json` `version` changes. This is said in `AGENTS.md` with no script check (plan:129-132).
- How the project files stop naming the versioned folder (plan:139-149): setup step 5 now says the roots are written "as `<host>` → Project files says". A root inside `plugins/cache/` is never written, and the text names `installPath` from `claude plugin list --json` instead. `project-claude.md` names no root. Text only, no code.
- Row 6 adds a "Re-checked" or "Not re-checked" mark paragraph to each of the 12 older fact blocks (plan:197-203).

4. Exact checks
- Spec checks: the six commands (common tests, claude tests, tools tests, backlog check, `claude plugin validate claude`, leak check), run on every brief and at merge. The Codex suite runs on the phase branch before the merge question. No doc checks (spec → `## Checks`).
- The package build and its directory validation are proved by this phase's own tests, not by `checks`.
- Tests added, all of which fail before the build:
  - Manifest class: author, README facts, icon header, size 512-2048 px, under 2 MB, sha256 (plan:150-152, plan:221).
  - Marketplace file: exact source object, name, owner from the LICENSE holder, no `version`, `validate --strict` exits 0, both install lines in the README (plan:181-186).
  - Release script on a fixture repo: tree equals the mapped source minus tests, modes kept, only the SKILL rewrite, root then child commit, message format, `origin` untouched. With a signing-fail config the script exits non-zero and the branch is unchanged. With no identity and `useConfigOnly` it exits non-zero with `auto-detection is disabled`. Every run uses empty HOME, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1` and `LC_ALL=C` (plan:161-173).
  - Real-content run: a clone of the package branch passes directory validation with no findings and `--strict` exit 0, with 8 skills and 6 agents, no symlink or submodule modes, `amc_check settings` exits 0, and the branch name equals the marketplace `ref` (plan:174-180).
  - Install texts: new step 5 words, `plugins/cache/`, `installPath` and `claude plugin list --json` present, no `<plugin-root>` in `project-claude.md`, and both routes in the four texts (plan:150-152).
  - Tool-facts test: each of the 12 older blocks has a `Re-checked … 2.1.337` or `Not re-checked at 2.1.337:` mark (plan:207-210).
  - Row 5 gets no new test (plan:195-196).

5. Mitigation
- The one medium risk is the missing git identity (risks → `## 4. Missing tools`). `commit-tree` needs an identity. This machine has a global one, but CI's runner has none, and a bare clone copies no repo-local config. The release script's tests would pass here and fail in CI.
- Evidence: lookup 8 showed that without an identity `commit-tree` exits 128 under `useConfigOnly`, and that a bare clone copies none (plan:95-102).
- Change: the tests set the identity in the bare clone, one run uses an empty HOME, and the script exits non-zero with git's message when git has no identity. Applied in commit 2a6e81d (plan:158-159, plan:167-173).

6. Accepted limitations
- None open. Gate round 6 on the plan has no open notes, and the risk gate has none open.
- Candidates C7 and C8 are fixed in scope (C7 in the install-route-texts brief, C8 in risk-questions-ci-pin). C9 was closed by measurement, and C10 was fixed in the plan's own row.
- Phase 2's one known issue (Claude laps on the progress page) is not this phase's (plan:18-20).
- Not tested by design: an unknown key in the marketplace source passes `--strict`, so tests compare the source object exactly (plan:34-35). Symlinks are checked by tree mode, not by the validator (plan:55).
- Facts that need the owner's screen stay marked not re-checked (plan:223-227).

7. Review coverage
- 2 of 5 laps used, 3 left.
- Lap 1 (Codex): not ready, one blocking finding. L1-1 said row 6 required a "Re-checked" mark on every older fact, which contradicted the owner's tool-facts decision. It was fixed in 541e47a.
- Lap 2 (Codex): ready, L1-1 resolved, no new findings. It reviewed bc0dcd3.
- Nothing changed after lap 2 except the outcome record (4270170). So the latest content was reviewed by Codex, not only passed by the checker.
- Plan gate: 6 rounds, all passed, and the last (round 6) found no new notes.
- Risk gate: 3 rounds, no open notes.

8. What approval permits
- The next stages may write the six briefs and the Codex brief. They may then build them in the three waves on `amc/d0003/phase-3`, run the six checks and the Codex suite, and do the local `git merge` into main at the merge question.
- A builder that finds a different Claude Code or Codex version installed, or an icon that moved or differs, must stop and report.
- The `docs/PROPOSALS.md` ideas from row 6 are read into the backlog after the merge.
- Staying with the owner: pushing `main`, pushing `claude-package` (`git push origin claude-package`), the version bump, tagging, the release, and submitting to the plugin directory. The script never pushes, fetches or tags.

Observations for the session to record (I wrote nothing): none new.

candidate issue: none.

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
