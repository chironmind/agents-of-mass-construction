---
type: risks
summary: Medium - phases 4 to 8 still carry wide edits under a 300-line plan cap, and Codex's direct calls into shared code make the order of Claude briefs and Codex handoffs the main risk; no high risks.
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.330, Codex 0.167.2
high: 0
medium: 2
low: 3
---

# Risk report: the spec (d0001, Release 3: a clean and lean AMC), after revision 1

One section per risk question, in the questions' order (RULE-29).

## 1. Safeguards

- **Risk level:** none
- **Evidence:** read `spec.md`. The subject is the plugin's own texts, scripts and records.
  Nothing sensitive is fetched or generated; fixtures are code and markdown.
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** low
- **Evidence:** `spec.md` `## Checks` lists four local runs plus `tools/backlog.py check`.
  `python3 tools/backlog.py check` ran at HEAD: "61 entries, 0 errors". The only live
  dependency is the Codex reviewer each lap (Decisions → Reviewer), which needs the network and
  Codex's usage limit. The spec keeps no fallback reviewer, so a Codex outage stops review laps.
  Phase 4 (`reviewer`) is the one that removes the review fallback code.
- **Mitigation:** none to the design (a fallback is B13, after release 3). Read Codex's limit
  before each phase's laps, as the usage gate does.

## 3. Secrets

- **Risk level:** none
- **Evidence:** the spec names no key, token or account beyond the existing `gh` and Codex
  logins. Suites are stdlib-only (Constraints). Nothing is pushed until the release
  (Decisions → Merge).
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** `AGENTS.md` → `## Commands` requires `TMPDIR` outside `/tmp` and outside the
  repo; `~/Projects/amc-probes` exists at HEAD. The spec needs the Codex suite on each phase
  branch, and Codex builds in this checkout under `codex/` and its record folders, so a
  sandbox that blocks writes there or the network could stop Codex's handoffs. Phases 4 and 5
  each have their own Codex handoff now, so that happens twice more. No GPU, server, browser or
  fixed port is needed.
- **Mitigation:** each brief and handoff names `TMPDIR=~/Projects/amc-probes/<dir>`. A sandbox
  refusal is a blocker put to the owner.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v` found `git`, `python3` (3.12.3), `claude` (2.1.330) and `codex`
  (0.167.2). The scripts use only the standard library; nothing needs `sqlite3`, `npm` or a
  build tool.
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** medium
- **Evidence:** phase 4's single plan was 322 lines against the 300-line cap, which is why
  revision 1 split it; phase 5 starts with the same deliverables code but no longer shares a
  plan with the reviewer code. Still wide at HEAD: `git ls-files docs/supporting` lists 2761
  files (about 101 MB tracked); `common/CHARTER.md` is 190 lines, the top of the 165 to 190 range. Phase 8
  carries the 225-file record deletion, the backlog changes, known-issues lines and open
  owner questions (B28, B44, B48, B53, unnamed record folders). The `reviewer` phase edits shared code
  Codex calls (`git grep "brief=\|controller"` over `common/scripts` and `codex/scripts`: 49
  lines). Rule citations are far fewer than the spec's 740: a `git grep -c "RULE-"` line count
  over `common`, `claude`, `codex`, `tools`, `docs/BACKLOG.md` and the guides gave 36, 11, 16, 6,
  27 and 2, so the citation work the spec lists is largely done by phase 2.
  No suite looked near 5 minutes, but I did not run them.
- **Mitigation:** plan phases 6 to 8 with the cap in mind from the start (one area per brief,
  the record deletion as one scripted `git rm` brief), and put open owner questions at each
  plan stop, as the spec already lists, rather than inside the plan's length.

## 7. Shared resources

- **Risk level:** medium
- **Evidence:** `spec.md` (Constraints) says release 2 reads `docs/supporting/review-policy.md`,
  `docs/deliverables.md`, `docs/supporting/handoff.md`, this deliverable's folder and
  `docs/KNOWN-ISSUES.md` while it runs; phases 4 to 8 still change or clean around them.
  Codex builds its matching change on the phase branch in the same checkout. The spec's
  sequential-handoff rule covers that. Revision 1 makes the order tighter: Codex's
  `codex/scripts/amc_run.py:709` calls `Lifecycle(check._Core(), self.root).start(..., controller=True)`
  and `codex/tests/test_deliverables.py:13` builds `Lifecycle(check._Core(), ...)`, so in phase 4
  Codex must stop passing `controller=True` and `brief=` before the Claude brief removes the
  parameter, but in phase 5 the direct `start` call is Codex's handoff work. A plan that puts
  a handoff on the wrong side of a Claude brief breaks the Codex suite. `git status` was clean
  at the start; branches `d0001-phase-4-before-split` and `amc/d0001/phase-1` to `3` exist.
- **Mitigation:** the plan for phases 4 and 5 states for each shared call which handoff
  stops it and which brief removes it, with the Codex suite run after each pair; and lists the
  five release-2 reads as files no brief changes beyond the spec's stated edits, with the
  `issues` gate after the phase.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** the spec fetches and republishes no third-party content. The deleted records are
  the project's own and git history keeps them. `archive/*` tags exist (`git tag -l`).
- **Mitigation:** none needed. Because the home disk has no backups, phase 8's record deletion
  is committed on its branch before any merge, so a revert recovers it.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (Claude Code 2.1.317, Codex 0.166.0) differs from
  `checked_with` (Claude Code 2.1.330, Codex 0.167.2); `claude --version` and `codex --version`
  confirm the latter. The spec relies on the same facts in `claude/AGENTS.md` "Verified tool
  facts" as before: worktrees from the phase branch, the `summary.md` write guard, the status-line
  snapshot, and `${CLAUDE_PLUGIN_ROOT}`/`$ARGUMENTS` substitution, whose latest checks are
  mostly 2.1.316 and 0.165.0 (older than `questions_for`), and `codex exec --output-schema`
  (2.1.317, 0.166.0). Phases 4 and 5 add no new dependence on a tool fact; `scripts` and
  `procedures` still do. I did not re-probe any fact.
- **Mitigation:** before phases `scripts` and `procedures` build, probe the substitution rule,
  the `summary.md` write guard and the status-line fields, and note the versions.
