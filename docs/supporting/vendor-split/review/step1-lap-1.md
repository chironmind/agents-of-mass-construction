---
type: review
summary: Codex lap 1 on vendor-split step 1 (c156b18d): not ready, 2 blocking; 1 fixed, 2 accepted as is by the maintainer.
lap: 1
verdict: not ready
codex_session: 01a1b143-a839-7f00-8c7e-9bc362b8cf7b
reviewed: c156b18d
---

# Codex lap 1 on step 1

## Prompt

You are the adversarial reviewer (RULE-3) of one implementation step in the AMC repository in the current directory. This is lap 1 on step 1 of the vendor split. Read only: docs/supporting/vendor-split/plan.md (the approved plan; read "Target layout", the host interface, and "Step 1"), the step's diff (`git show c156b18d --stat` and `git show c156b18d -- <path>`; renames: `git show -M c156b18d`), and any file under common/, claude/ and codex/ as it now stands. Do not read docs/supporting/ beyond the plan.

What step 1 must do: move the repo into common/ (shared, host-neutral) and claude/ (the Claude Code edition, plugin root claude/) with NO behaviour change for the Claude edition, never touching codex/; add the `--host <plugin root>` interface to common/scripts/amc_check.py (common then host defaults; hooks COMMAND_PREFIX, register, usage_status, effective_settings, git from <host>/scripts/amc_host.py); move the usage/budget code to claude/scripts/amc_host.py; keep stage token attribution working with the new command spelling; split the tests without losing any; add the Edit deny for codex/**.

Review as an adversary, only for what matters:
1. Anything that changes the Claude edition's behaviour when loaded with `claude --plugin-dir claude`: a path a procedure, skill, agent, template or script can no longer resolve; a `<check>` call that now fails (for example a command that reads settings without --host, or a host command missing); settings that merge differently from the old single defaults.json; status/next/usage output that changed.
2. Lost coverage or behaviour: a test, check or code path that existed before c156b18d and is gone or weaker.
3. Any edit under codex/, or a host-interface detail stage B (Codex rewiring codex/ onto common/) could not implement.
4. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `common/reference/session.md:37` — The status-line repair runs only during Project setup, which existing projects skip when resuming a stage. Their installed command still points to the removed scripts/amc_statusline.py, so snapshots become stale and the budget gate admits work as unknown even when Claude usage exceeds its limits. **Fix:** Run the host's idempotent Usage setup at session entry before the first usage gate.
2. **BLOCKING** — `common/reference/session.md:49` — Existing generated AGENTS.md and CLAUDE.md sections retain the old status and launch commands because this branch skips them unconditionally. Those commands reference the removed scripts/amc_check.py and the former plugin root, and even rerunning settings leaves them broken. **Fix:** Migrate existing generated AMC sections on resume or setup to the common check script with --host and the claude plugin root, preserving user-owned text.

**Verdict:** not ready

## Open findings

1. **S1-L1-1** **BLOCKING** — The status-line repair runs only during Project setup, which existing projects skip when resuming a stage. Their installed command still points to the removed scripts/amc_statusline.py, so snapshots become stale and the budget gate admits work as unknown even when Claude usage exceeds its limits.
2. **S1-L1-2** **BLOCKING** — Existing generated AGENTS.md and CLAUDE.md sections retain the old status and launch commands because this branch skips them unconditionally. Those commands reference the removed scripts/amc_check.py and the former plugin root, and even rerunning settings leaves them broken.

## User decision

Finding S1-L1-2, 2026-11-06.

**Asked:** Codex's step-1 review (blocking): projects set up before the split keep an AGENTS.md/CLAUDE.md section with the old Claude commands (`…/amc/scripts/amc_check.py status`, `claude --plugin-dir ~/Projects/amc`), which no longer exist. Now: setup leaves an existing `## Built with AMC` section alone. Suggested: migrate those sections on every resume/setup. On this machine no project has them (project-t's section is Codex's, from run 6, and demo restarts start fresh), and RULE-20 says an edge case is handled only once it has happened. What should I do?

**Options:** "Don't build it now (Recommended)" — "Record it in the Codex handoff and the step-1 lap outcome as accepted by you, per RULE-20; step 6's E3 markers already make setup able to replace AMC's section once a real case appears." | "Refresh at setup only" — "In step 6, project setup (intake/settings) replaces an existing AMC section (markers or the legacy heading) with the current template, keeping the user's own text; no per-run check." | "Migrate on every run" — "As Codex suggests: every run checks the AMC section and refreshes it when it differs, committed as its own settings commit."

**Answer:** While fair nothing has been built using AMC so this can be ignored

## Outcome

2026-11-06. Laps used: 1 of 5.
- S1-L1-1 fixed: `common/reference/session.md` → "Setup" step 3 sets up usage as `<host>` → "Usage" says on every command, before any usage gate; the Claude host's `amc_statusline.py --install` repoints a moved AMC status line ("updated", tested in `claude/tests/test_amc_statusline.py`). The maintainer's own status line was repointed with their approval. Fix commit: the step-1 fix commit after c156b18d.
- S1-L1-2 accepted as is by the maintainer (User decision above): no project has been built with AMC's Claude edition, so no generated section names the old paths.
- follow-up review: due (lap 2, on the fix)
