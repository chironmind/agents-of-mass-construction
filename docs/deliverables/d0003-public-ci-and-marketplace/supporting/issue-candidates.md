---
type: log
summary: Candidate issues raised in d0003's runs, each with its source, where it is, its disposition and any decision.
---

## C1

- Source: the writer's fix of spec review lap 1 (spec stage, 2026-12-05)
- Where: spec → `### Run boundaries`; `docs/GLOSSARY.md` "run boundary"
- Disposition: fix within scope (the user's answer: "Agents' writes only (Recommended)"): the rule covers what AMC's agents, scripts and tests write
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md

candidate issue: The run boundary, now a write rule, does not say whether the hosts' own writes outside the project count (Claude Code's transcripts, Codex's session files and its `/tmp` use) — spec → `### Run boundaries`, `docs/GLOSSARY.md` "run boundary" — outside L1-1's scope, and the intake does not settle it — worth fixing at phase agent-rules' plan. Trigger: a checker or reviewer reading "nothing written outside the project" literally; impact: a finding that no run can meet; evidence: unverified; origin: existing limitation (B16 → "What is still missing": what Codex CLI writes under `/tmp`); recovery: the plan scopes the rule to what agents write.

## C2

- Source: the plan writer's draft of phase 1's plan (plan stage, 2026-12-06)
- Where: `common/reference/stages/briefs.md`
- Disposition: fix within scope (the user's answer: "Fix it in phase 1 (Recommended)"): a row in phase 1's plan adds the step to the briefs stage
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T134746Z-plan-phase-1-candidate-c2-codex-brief-step.md

candidate issue: the briefs stage has no step for writing a Codex brief outside the briefs table; impact: a phase's Codex brief depends on the plan saying so; evidence: code path (`common/reference/stages/briefs.md` has no such step); origin: existing limitation; recovery: the plan names it — common/reference/stages/briefs.md — outside phase 1's rows — when a phase's Codex brief is missed

## C3

- Source: the plan writer's fix of plan review lap 1 (plan stage, phase 1, 2026-12-06)
- Where: phase 1's plan, row 8 (issue-route-at-merge)
- Disposition: fix within scope: the plan's minor fix after lap 2 has row 8 rerun the checks after the issue route's commit on main
- Decision: none: fixed within scope, no question asked (row issue-route-at-merge reruns `checks` on main after that commit; gate 5 on phase-1/plan)

candidate issue: the issue route's commit on main after "Merge" (filed URLs, notes removed) runs no checks; the drafts file and notes on main are left unchecked by the leak and backlog checks; code path; new functionality; recovery: run `checks` on main after that commit — plan row 8 — the fix asked only for pre-approval rechecks — worth fixing when the issue route is first used in another project

## C4

- Source: the approval brief's writer (plan stage, phase 1, 2026-12-06)
- Where: phase 1's plan (its length)
- Disposition: closed by the user's answer at the merge stage, 2026-12-06 ("Close it (Recommended)"): it no longer applies, since every brief of phase 1 is merged and an approved plan is not edited again; no known issues line
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T232833Z-merge-phase-1-candidate-c4-plan-at-cap.md

candidate issue: the plan's cap is reached exactly (300 lines), so a later fix leaves no headroom — plan.md — not urgent — worth fixing when a later lap asks for more text.

## C5

- Source: the writer of wave-1/test-temp-folder-in-project (briefs stage, phase 1, 2026-12-06)
- Where: codex/tests (the Codex suite), run with `TMPDIR` in the project
- Disposition: closed by measurement, 2026-12-06: the session ran `python3 -m unittest discover -s codex/tests` with `TMPDIR` set to a `<check> temp` folder in the project, on git 2.43.0 (this machine) and on the local git 2.56.1 build (CI's version): 315 tests, OK, on both (about 2.5 minutes each); nothing to fix
- Decision: none: no issue found, no question asked

candidate issue: codex/tests untested with TMPDIR inside the repo — codex/tests — a full run exceeded 2 minutes in this agent's shell, so not run — worth fixing before the Codex brief for phase 1 is built (unverified; new functionality; unknown recovery)

## C6

- Source: the plan writer's draft of phase 2's plan (plan stage, phase 2, 2026-12-07)
- Where: `common/scripts/amc_check.py` `_reviews` → status `reviews`; `claude/templates/progress.html`
- Disposition: left open by the user's answer at the plan stage, 2026-12-07 ("Leave it open (Recommended)"); a known issues line
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T072132Z-plan-phase-2-candidate-c6-claude-lap-on-progress-page.md

candidate issue: a lap taken by the Claude reviewer can't be told apart on the progress page; trigger: any Claude lap; impact: the reviews panel shows laps and verdict only, not who reviewed; evidence: code path (`common/scripts/amc_check.py` `_reviews` → status `reviews`); origin: new functionality; recovery: the lap file's `reviewer:` field — `claude/templates/progress.html` and common status — not asked for by the spec — worth fixing when users want to see fallback laps on the page.

## C7

- Source: the plan writer's draft of phase 3's plan (plan stage, phase 3, 2026-12-07)
- Where: `common/reference/session.md` → "Project setup" step 5; `claude/templates/project-agents.md`; `claude/templates/project-claude.md`
- Disposition: fix within scope (the user's answer at the plan stage, 2026-12-07: "Fix in this phase (Recommended)"): phase 3's plan adds it before Codex's first review
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133000Z-plan-phase-3-candidate-c7-plugin-path-after-update.md

candidate issue: setup writes the absolute plugin root into a project's AGENTS.md and CLAUDE.md, and for a marketplace install that is `~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/`, which Claude Code deletes 14 days after an update; trigger: a marketplace install followed by an update; impact: the project's `<check> status` line names a folder that is gone, and setup does not rewrite an existing AMC section; evidence: code path (plugin loading docs, "orphaned"; common/reference/session.md "Project setup" step 5); origin: new functionality; recovery: rewrite the AMC section by hand — common/reference/session.md, claude/templates/project-agents.md, claude/templates/project-claude.md — not in the spec's marketplace phase — worth fixing before the first marketplace release is announced

## C8

- Source: the plan writer's draft of phase 3's plan (plan stage, phase 3, 2026-12-07)
- Where: `.github/workflows/ci.yml` → CI step "Install the CLIs"
- Disposition: fix within scope (the user's answer at the plan stage, 2026-12-07: "Bump in this phase (Recommended)"): phase 3's release re-check brief sets CI's Codex install to 0.174.0
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133122Z-plan-phase-3-candidate-c8-ci-codex-pin.md

candidate issue: CI installs Codex 0.172.0 while 0.174.0 is installed here; trigger: CI's Codex tests step; impact: the Codex suite in CI can differ from local runs; evidence: code path (.github/workflows/ci.yml "Install the CLIs", `codex --version`); origin: existing limitation; recovery: bump the pin — .github/workflows/ci.yml — the spec names only Claude Code's pin — worth fixing when Codex next adapts or at the next release re-check

## C9

- Source: the scout's risk report on phase 3's plan (plan stage, phase 3, 2026-12-07)
- Where: `claude/AGENTS.md` → `## Layout`, the `claude/agents/` row
- Disposition: closed by measurement, 2026-12-07: the repo's `claude/AGENTS.md` Layout row already names six agents, `amc-reviewer` included (phase 2 added it); the scout read the released copy under `~/Projects/amc-release/`, which predates phase 2; nothing to fix
- Decision: none: no issue found, no question asked

candidate issue: `claude/AGENTS.md` Layout says the plugin has five agents, but `claude plugin validate claude --profile directory --json` lists six (`amc:amc-reviewer` is the sixth). Brief 1 already edits that Layout table, so it can fix the count there.

## C10

- Source: the plan writer's fix of gate note N3-1 on phase 3's plan (plan stage, phase 3, 2026-12-07)
- Where: phase 3's plan, row `release-script`, its tests (the missing-identity run)
- Disposition: fixed within scope, 2026-12-07: the plan's row `release-script` sets `GIT_CONFIG_NOSYSTEM=1` on every script run in its tests (gate round 4 on phase-3/plan: "C10 fixed")
- Decision: none: fixed within the plan's own row, no question asked

candidate issue: under `useConfigOnly`, a `user.email` in the runner's system gitconfig still counts as configured, so the identity test would pass `commit-tree` there; the test does not set `GIT_CONFIG_NOSYSTEM=1`; code path; new functionality; recovery is to add `GIT_CONFIG_NOSYSTEM=1` to the test's environment — phase-3 plan, row 3 tests — outside N3-1's wording — worth fixing at the reviewer's first lap or in the brief

## C11

- Source: the writer's fix of the Codex brief for brief-set review lap 1 (L1-3) and gate note G1-1 (briefs stage, phase 3, 2026-12-07)
- Where: phase 3's plan `### Codex brief` and phase 3's files: a repo-root `.agents/plugins/marketplace.json`, outside `codex/` and `claude/`; `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md` Task item 1
- Disposition: fixed within scope by the user's answer, 2026-12-07 ("Codex creates it (Recommended)"), asked when review lap 2 on the brief set still blocked on it: the Codex brief's files gain the repo-root `.agents/plugins/marketplace.json`, as an approved change to phase 3's plan `### Codex brief`
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md

candidate issue: a root-level Codex marketplace file has no owner — plan `### Codex brief` / phase 3 files — it sits outside `codex/` and `claude/`, so neither edition's brief may create it — worth fixing when phase 3 is planned or merged, before the `owner/repo` install line is documented; trigger: `codex plugin marketplace add chironmind/agents-of-mass-construction`; impact: the command fails with "marketplace root does not contain a supported manifest"; evidence: code path (public source on main plus the binary strings); origin: new functionality; recovery: the maintainer or Claude's phase adds root `.agents/plugins/marketplace.json`.

## C12

- Source: the builder of phase 3, wave-3/tool-facts-recheck (build stage, phase 3, 2026-12-07)
- Where: `claude/reference/host-claude.md` → "Scratch"
- Disposition: left open by the user's answer at the merge stage, 2026-12-07 ("Leave it open (Recommended)"); a known issues line
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T165639Z-merge-phase-3-candidate-c12-scratchpad-path.md

candidate issue: claude/reference/host-claude.md → "Scratch" gives the scratchpad only as `/tmp/claude-<uid>/<project>/<session>/scratchpad`; trigger: a subagent on 2.1.337 gets the form `claude-<uid>/s/<12 digits>/scratchpad`; impact: the description is incomplete, but the rule still holds because nothing under `/tmp` is written; evidence: reproduced in this builder's own prompt and in the binary's strings; origin: existing limitation; recovery: name both forms — host-claude.md, outside this brief's files — not in this brief's files — at the next edit of "Scratch"
