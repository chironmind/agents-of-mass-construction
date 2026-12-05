---
type: risks
summary: Brief 5 (a whole new charter from a 386-line one) and briefs 6 and 7 (30 and 24 files) are large for one subagent; no high risks
phase: 2
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.330, Codex 0.167.2
high: 0
medium: 1
low: 3
---

# Risk report: phase 2's plan (charter)

## 1. Safeguards

- **Risk level:** none
- **Evidence:** The plan's briefs edit markdown, Python tests and the backlog about the plugin's own rules. No fetched content, no fixtures of sensitive subject matter (`phase-2/plan.md`, `## Briefs`).
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** none
- **Evidence:** Every check in the plan is a local suite, `git grep` or `backlog.py check` (`plan.md` → "Leftover checks", "Notes for the brief writers"). Nothing names a network call or third-party content. Reviews stay read-only.
- **Mitigation:** none needed.

## 3. Secrets

- **Risk level:** none
- **Evidence:** The plan names no key, token or account. Codex's work is by a handoff file, not a login the plan creates.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** `claude/` edits cannot touch `codex/` (`~/Projects/amc/CLAUDE.md`: `.claude/settings.json` denies Edit and Write there), so the Codex part waits for a separate Codex session reading `phase-2/codex-handoff-1.md` (`plan.md` → "Codex handoff 1"). Every brief writes suite scratch to `~/Projects/amc-probes/<dir>`, outside the repository; that path exists as a folder the sandbox must allow. Probing showed no other need: no GPU, port, server or browser.
- **Mitigation:** each brief names `TMPDIR` and its removal in its text (the plan's "Every brief" note already does); the handoff is a file, as the plan has it.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v python3 git rg` found `/usr/bin/python3` (3.12.3), `/usr/bin/git` and `/usr/bin/rg`. The plan uses `git grep`, `python3 tools/backlog.py` and the suites; the plan names no other tool. `sqlite3` is absent but not used.
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** medium
- **Evidence:** `plan.md` → `## Briefs`: brief 6 lists 30 files holding 458 ids, brief 7 lists 24 files (221 ids), brief 8 two glossaries (87 ids), and brief 9 `docs/BACKLOG.md` (1963 lines; 65 ids, `git grep -oE` count). Brief 5 drafts a ~165 to 190 line charter and an addendum from a 386-line `common/CHARTER.md`, the 51-line `claude/CHARTER.md`, the intake and an exploration file, and reports every release-2 rule's fate. Each of these reads large files and edits many places. The suites are small by the plan's own simulations (run in a copy); none is expected over 5 minutes.
- **Mitigation:** split brief 6 (reference and stages, then scripts, templates and tests) into two briefs, and brief 7 into three, all in wave 3 with no shared file: one brief holds `claude/agents/amc-checker.md`, `claude/reference/host-claude.md` and `claude/tests/test_host_layer.py`, so each pinned string (`test_host_layer.py` 183, 199-202, 256) and its test edit land together and the suite stays green at that brief's gate; the other agents, skills, `PROPOSALS.md` and templates form a second brief and the scripts with `test_usage.py`, `test_amc_statusline.py` and `test_takeover.py` a third. For brief 5, add to the plan's brief 5 note that the builder writes the rule-by-rule table into its report and that the gate's checker reads the report with the two charter files (the plan has no stage where a checker reads partial output).

## 7. Shared resources

- **Risk level:** low
- **Evidence:** Wave 3 runs briefs 6 to 9 in parallel; the plan says they share no file. Brief 5 and brief 7 both edit `claude/tests/test_host_layer.py`, and briefs 5 and 6 both edit `common/reference/session.md`; the plan serializes them across waves (`### Wave 3`). Codex edits the same branch between waves 2 and 3, and the Codex suite fails from brief 5's merge until Codex commits (`plan.md` → "What each simulation broke", (2)). The plan already forbids a start in that window: wave 3 starts once Codex's change is committed, `git status` is clean and both suites pass ("Codex handoff 1"), and wave 2 is brief 5 alone, so the risk is low. The one gap: the plan's `TMPDIR=~/Projects/amc-probes/<dir>` is per brief but not stated as distinct, so two parallel briefs could share a folder.
- **Mitigation:** in the plan's "Every brief" note, state that `<dir>` is unique per brief (named by the brief's number).

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** The project's own files, no third-party content republished.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `claude --version` gave 2.1.330 and `codex --version` 0.167.2, against 2.1.317 and 0.166.0 in `questions_for`. The plan relies on facts in `claude/AGENTS.md` → "Verified tool facts", each in a dated block: a worktree from the phase branch (`git worktree add`; 2.1.316 and 0.165.0, the oldest), the `amc:amc-*` agent names (rechecked 2026-11-03, 2.1.317) and `.claude/settings.json` denying `codex/` writes (2026-11-06, 2.1.318). No probe here re-ran them. The plan itself changes "At each new Claude Code or Codex release" only by moving RULE-30's text there, which does not depend on a tool.
- **Mitigation:** the maintainer re-checks first the worktree fact, then the other two, and these questions, for the newer releases (the checklist in `claude/AGENTS.md`); this phase's waves do not wait for it.

candidate issue: owner stop on the charter wording asks for approval "word for word" of files the session may not hold in full in the question; the plan requires the full text, so a long charter (~190 lines) in an AskUserQuestion call may not fit, and the progress page is then the carrier.
