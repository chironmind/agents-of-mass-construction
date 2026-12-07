---
type: closeout
summary: Phase 3 (marketplace) delivered the Claude package route (marketplace file, plugin author, README and icon, tools/release_package.py, install texts for both routes, C7 fix) and the release re-check at Claude Code 2.1.337 and Codex 0.174.0; six briefs built in 3 waves, Codex's half approved not built; one known issue left open.
phase: 3
---

# Phase 3 closeout

All six Claude briefs passed their build gate and Codex lap 1 (laps used: 1 of 5 each), except tool-facts-recheck (lap 1 "ready with edits", one minor finding fixed, lap 2 ready). Plan: 2 of 5 laps (lap 1 not ready, one blocking finding, fixed; lap 2 ready). Brief set: 3 of 5 laps (laps 1 and 2 not ready, lap 3 ready). Nothing was pushed, tagged or opened as a PR. No `## User decision` section exists in any lap or gate record; the user's decisions are under `## User decisions`.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md

- **Built:** `.claude-plugin/marketplace.json` (name `amc`, owner, description, one `github` plugin entry for `chironmind/agents-of-mass-construction` with `ref` `claude-package`); the root `README.md` "Claude Code edition" gains both marketplace install lines before the clone route; `tools/test_marketplace.py` (`MarketplaceFileTest`) pins the file's exact content and validates it.
- **Why:** the spec's marketplace phase needs a repo marketplace file that serves the package branch (plan → `### The package and its branch`, lookup 1).
- **Findings that changed something:** brief stage only: gate note G1-1 (whitespace collapse versus per-line anchors in the README test) fixed, resolved in round 2; review lap 1 of the brief set L1-2 (test command ran zero tests if the file was absent) fixed by naming the class in `test`. Build: gate pass, lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/plugin-manifest-readme.md

- **Built:** `claude/.claude-plugin/plugin.json` `author`; new `claude/README.md` (one-step install line, commands, Codex as reviewer, licence); `claude/.claude-plugin/icon.png`, the user's icon losslessly re-encoded (same IHDR and pixels, one IDAT at zlib level 6; 1,437,475 bytes, sha256 `03e906c7…dc768`); `claude/AGENTS.md` Layout rows and the "Commands" sentence ("not in v1" replaced by what `--profile directory` reports); test class `PluginManifest` in `claude/tests/test_host_layer.py`.
- **Why:** the directory profile flagged author, README and icon; the plan's row 3 expects no directory findings and `--strict` exit 0 (plan → decision 1, lookups 2 and 7).
- **Findings that changed something:** the icon copied byte for byte failed `bash tools/leak-check.sh` (one false-positive hit in compressed data); by the user's decision below the plan's icon decision and the brief changed (9219485) and send-back 1 re-encoded it (77d5a32). Gate round 1 incomplete (test file read in part, no notes), round 2 pass. Brief stage: L1-2 (class named in `test`). Lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/release-script.md

- **Built:** `tools/release_package.py` (`--from <ref>`): reads the commit's tree, keeps every blob under `claude/` at the package root and `common/` as `common/` (not the `tests/` folders) plus `LICENSE`, modes kept, rewrites `${CLAUDE_PLUGIN_ROOT}/../common` to `${CLAUDE_PLUGIN_ROOT}/common` in `skills/*/SKILL.md` only, commits by git plumbing to local branch `claude-package` (temp index removed, `-S` only when `commit.gpgsign` is true, no ref written when `commit-tree` fails), prints the sha then `git push origin claude-package`; never pushes, fetches or tags. `tools/test_release_package.py` (`ReleasePackageTests`, nine offline tests, one proving the real package passes `--profile directory`). New glossary row "release script" in `docs/GLOSSARY.md`.
- **Why:** the package branch the marketplace file points at has to be built reproducibly without a push (plan → `### The package and its branch`, lookups 4 and 8).
- **Findings that changed something:** brief stage: G1-1 to G1-3 (line-range claim, output order, fixture wording) fixed, resolved in round 2; L1-2 (class named in `test`). Build: gate round 1 incomplete because the checker's reply had no `read:` line, so a second full round ran (pass); noted for the maintainer in the project's `docs/supporting/amc-notes.md` (commit 79cd1bb). Lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-2/install-route-texts.md

- **Built:** both install routes (marketplace install with plain `claude`; local copy with `claude --plugin-dir <plugin root>`) in `claude/reference/host-claude.md` ("Clear", "Plugin root", "Project files"), `claude/reference/host-claude-stops.md` ("Approve form"), `claude/templates/project-claude.md`, `claude/GLOSSARY.md` "plugin root"; root `AGENTS.md` (`tools/` row, how an edition reaches `common/`, release steps: bump `version` and commit it, `git fetch`, `python3 tools/release_package.py --from origin/release`, `git push origin claude-package`); `common/reference/session.md` "Project setup" step 5 writes the roots "as `<host>` → "Project files" says"; "Project files" never writes a `plugins/cache/` root. Test class `InstallRouteTexts`.
- **Why:** C7 (below) and the user's install-texts decision: no project file may name a versioned plugin folder, which Claude Code deletes 14 days after an update.
- **Findings that changed something:** brief stage: G1-1 (a self-contradicting "Project files" bullet: setup now writes the literal `<installPath of amc@amc in claude plugin list --json>`, never the resolved path); lap 1 L1-1 (version bump placed after the merge, so the package, built from committed files, would omit it; the bump is now committed before the merge); L1-2 (class named in `test`). Build: gate pass, lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md

- **Built:** `common/reference/risk-questions.md` frontmatter `claude_code: 2.1.337`, `codex: 0.174.0`, `reviewed: 2026-12-07`; `.github/workflows/ci.yml` "Install the CLIs" pins `@anthropic-ai/claude-code@2.1.337 @openai/codex@0.174.0` (was 2.1.333 and 0.172.0). The six questions were re-read; none needed a change.
- **Why:** the spec's marketplace re-check pins Claude Code's version in CI; C8 (below) adds Codex's.
- **Findings that changed something:** brief stage: G1-1 (the `reviewed:` pattern broke after 2026-12) and G1-2 (`depends_on`) fixed, resolved in round 2. Build: gate pass, lap 1 ready, no findings.
- **Findings the user chose to leave unfixed:** none.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md

- **Built:** `claude/AGENTS.md` → "Verified tool facts": each of the 12 older blocks gets a mark paragraph (`Re-checked 2026-12-07 with Claude Code 2.1.337 and Codex CLI 0.174.0.` or `Not re-checked at 2.1.337: <reason>`); seven facts found changed are rewritten (the plugin has 6 agents; a marketplace install copies the `claude-package` branch; an Edit deny rule no longer stops `cat` or `sed` from reading that folder; others); 2026-11-06's "not in v1" is gone; phone facts and plan mode's clear-context approval are marked as needing the user's session; a new `Checked 2026-12-07` block records this phase's lookups. Test `ReviewLapFallback.test_the_tool_facts_are_rechecked_at_phase_3` and an extended existing test. Three lines added to `docs/PROPOSALS.md` (CI pins in the release procedure; stale versions in `codex/AGENTS.md` and `host-codex.md`, Codex's to plan; Agent-tool build worktrees with `worktree.baseRef: "head"`).
- **Why:** the release re-check runs last, over the final content (plan → `### The release re-check`, row 6).
- **Findings that changed something:** brief stage: G1-1 (three unproved plan items) and G1-2 (a file-removing step) fixed; lap 2 L2-1 (completion test could pass without the work; new method named in `test`). Build: lap 1 "ready with edits", L1-1 (minor, the 2026-11-01 and 2026-11-04 clear-context bullets lacked the user-session caveat) fixed in c6f6a22, resolved in lap 2 (ready).
- **Findings the user chose to leave unfixed:** none. Candidate C12 (a builder's note) was left open by the user; see `## Known issues`.

## docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md

Not built yet: Codex builds it after this phase merges. Status `approved`; wave 1, `gpt-6.1-sol` at `high`, outside the briefs table.

- **Built:** nothing. It is the brief for `codex-marketplace-package`: a Codex package a remote marketplace fetches from its own branch (never `claude-package`); the repo-root `.agents/plugins/marketplace.json`, which Codex creates; a read-only look-up of OpenAI's plugin directory, met in `codex/plugin.json` or recorded as none; `codex/reference/host-codex.md` "Project files" naming the roots by how to find them (matching C7); tests `CodexMarketplacePackage`, `CodexMarketplaceDiscovery` (the real root file, found ahead of `.claude-plugin/marketplace.json`, and a nested-only file rejected) and `CodexProjectRoots`.
- **Why:** the spec's Codex half of the marketplace phase; `codex plugin marketplace add chironmind/agents-of-mass-construction` reads only the repo root (lookups of 2026-12-07, codex-cli 0.174.0).
- **Findings that changed something:** brief gate G1-1 (no route for a root marketplace file); lap 1 L1-3 (discovery layout unverified; fixed with a "Discovery layout" fact and a required discovery test); lap 2 L1-3 not resolved (brief forbade creating the root file), fixed by the user's decision below (change to the plan's `### Codex brief`, gate 7 on the plan, brief gate round 3 pass); lap 3 ready.
- **Findings the user chose to leave unfixed:** none.

## Before this phase

Not phase 1; none.

## Changes to the approved documents

- Plan `### Codex brief` (ea7e18f, after review lap 2 of the briefs, by the user's answer "Codex creates it (Recommended)"): files gain the repo-root `.agents/plugins/marketplace.json`, which Codex creates; Claude edits nothing in `codex/`. Plan gate round 7 pass. Candidate C11.
- Plan decision 1 and brief plugin-manifest-readme (9219485, build stage, by the user's answer "Re-encode losslessly (Recommended)"): the icon is a lossless re-encode, not a byte copy; the test pins its size and sha256 `03e906c7…dc768`. Plan gate round 8 pass.
- Plan-stage changes before approval, from the user's six decisions (below): C7 fix, C8 Codex pin, icon, tool facts marked not re-checked, install texts for both routes, ideas to the proposals list. No spec change was proposed.

## User decisions

- Plan stage (2026-12-07), each answered "(Recommended)" except the icon:
  - C7, plugin path after an update: "Fix in this phase (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133000Z-plan-phase-3-candidate-c7-plugin-path-after-update.md`).
  - C8, CI's Codex pin: "Bump in this phase (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133122Z-plan-phase-3-candidate-c8-ci-codex-pin.md`).
  - Icon: "I'll give a PNG", path given at the approval (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134515Z-plan-phase-3-icon.md`); the user then said the downloads folder has `amc-icon.png` (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T135132Z-plan-phase-3-icon-path.md`).
  - Tool facts: "Mark them not re-checked (Recommended)": screen-only facts keep their dates with `needs the owner's session` (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134515Z-plan-phase-3-tool-facts.md`).
  - Install texts: "Reword for both routes (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134516Z-plan-phase-3-install-texts.md`).
  - Re-check ideas, gate note N1-2: "Proposals list (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T140002Z-plan-phase-3-gate-note-n1-2-ideas-route.md`).
- Plan approval (0e66b8f): approved through plan mode's dialog, answer "Implement the following plan:", at 300 lines, 2 of 5 laps, risk report 0 high, 1 medium, 4 low, its one mitigation applied (the release script's tests set a git identity in the bare clone, use an empty `HOME`, `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1`, and the script exits non-zero with git's message when there is no identity) (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T143604Z-plan-phase-3-approval.md`).
- Briefs stage: Codex root marketplace file, "Codex creates it (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md`). The briefs' approval (442be67) has no answer text in its commit body.
- Build stage: icon leak-check hit, "Re-encode losslessly (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T154136Z-build-phase-3-icon-lossless-reencode.md`). README banner, "By hand after phase 3 (Recommended)": once phase 3 merges, the logo-free banner JPG and one README image line are committed by hand as their own commit, no plan change and no Codex lap; the user uploads the social preview in GitHub settings (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T160056Z-build-phase-3-readme-banner.md`). Wave approvals, each "Continue (Recommended)": wave 1 (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T155052Z-build-phase-3-wave-1-approved.md`), wave 2 (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T160134Z-build-phase-3-wave-2-continue.md`), wave 3 (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T163634Z-build-phase-3-wave-3-continue.md`).
- Merge stage: C12, "Leave it open (Recommended)" (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T165639Z-merge-phase-3-candidate-c12-scratchpad-path.md`).
- No checker note or finding was accepted by the user, left unfixed by the user, or sent to an extra lap or attempt.

## Known issues

One line added to `docs/KNOWN-ISSUES.md` by this phase:
- 2026-12-07: `claude/reference/host-claude.md` → "Scratch" gives the scratchpad only as `/tmp/claude-<uid>/<project>/<session>/scratchpad`; on Claude Code 2.1.337 it is `/tmp/claude-<uid>/s/<12 digits>/scratchpad`. In practice only the example path is out of date; the rule (write nothing under `/tmp`) still holds. Left open by the user (candidate C12); worth fixing at the next edit of "Scratch". Decision: `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T165639Z-merge-phase-3-candidate-c12-scratchpad-path.md`.

Candidates decided in this phase (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/issue-candidates.md`):
- C7 (setup writes the versioned plugin root): fixed in this phase by the user's answer; text only (install-route-texts). Decision: `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133000Z-plan-phase-3-candidate-c7-plugin-path-after-update.md`.
- C8 (CI's Codex pin 0.172.0): fixed by the user's answer; pin now 0.174.0 (risk-questions-ci-pin). Decision: `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133122Z-plan-phase-3-candidate-c8-ci-codex-pin.md`.
- C9 (agent count in `claude/AGENTS.md`): closed by measurement; the repo's Layout row already names six agents, the scout read the older released copy; no question. The stale "5 agents" tool fact was rewritten by tool-facts-recheck.
- C10 (identity test under a system gitconfig): fixed within the plan's release-script row (`GIT_CONFIG_NOSYSTEM=1` on every run); no question.
- C11 (root Codex marketplace file has no owner): fixed by the user's answer; Codex creates it. Decision: `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md`.
- C12 (Scratch path form): left open by the user; the known-issues line above. Decision: `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T165639Z-merge-phase-3-candidate-c12-scratchpad-path.md`.

Open, outside the phase's records: the Codex brief is unbuilt, so `codex plugin marketplace add chironmind/agents-of-mass-construction` finds the root `.claude-plugin/marketplace.json` fallback until Codex adds the root `.agents/plugins/marketplace.json`.

## Extra review laps

None beyond the limit (most used: the brief set, 3 of 5).
