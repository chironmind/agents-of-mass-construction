---
type: review
summary: Codex lap 1 on the vendor-split plan: not ready, 5 blocking; all 5 fixed.
lap: 1
verdict: not ready
codex_session: 01a1b11f-1b4a-7632-942d-7007bdb690d6
---

# Codex lap 1

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC repository in the current directory. Read only: <plan> (the plan; its interview section holds the maintainer's decisions word for word), CHARTER.md, GLOSSARY.md, AGENTS.md, CLAUDE.md, defaults.json, everything under reference/, skills/, agents/, templates/, scripts/, tests/ and demo/, .claude-plugin/plugin.json, and, for comparison only, everything under codex/ (the Codex edition). Do not read docs/supporting/ except docs/supporting/codex-plugin/claude-handoff.md and docs/supporting/codex-plugin/review-followup/validation.md.

What this plan must do: split the repository into common/ (shared, host-neutral), claude/ (the Claude Code edition) and codex/ (the Codex edition, owned by Codex). This plan is stage A, Claude's half: build common/ with the behaviour the maintainer decided (D1-D26, E1-E3 in the interview), move the Claude edition into claude/ so it loads common/ and adopts the decided common behaviour, never edit codex/, and hand Codex a list for stage B (rewiring codex/ onto common/). Ownership: Claude never edits codex/, Codex never edits claude/; both may edit common/, the root and docs/; a common/ change lands only when every suite passes.

Review as an adversary, but only for what matters:
1. Steps that would break the Claude edition when loaded with `claude --plugin-dir claude`: path resolution between claude/ and common/, the `--host` interface of the common check script, the defaults split, tests that would stop running or lose coverage.
2. Places where the plan misstates or contradicts a maintainer decision in the interview (D1-D26, E1-E3, Q1-Q9), puts behaviour in the wrong area (common vs per vendor), or leaves a decided common behaviour without the script, template or host support the Claude edition needs.
3. Anything in stage A that would edit codex/ or that stage B could not implement from the handoff (for example the host interface not fitting how the Codex package is installed).
4. Contradictions with the charter, the glossaries, AGENTS.md's verified tool facts, or the scripts and tests; gaps that leave the implementer unable to act.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `<plan>:179` — The ignore rule is added only through project setup, which existing Claude projects with committed amc.json skip (reference/session.md:29). Their first temp-backed snapshot therefore becomes an untracked file that its own stray check rejects, and review scratch remains eligible for accidental commits. **Fix:** Initialize and verify the committed temp ignore rule before any allocation on every entry or resume, with a regression case for an existing project.
2. **BLOCKING** — `<plan>:84` — The new command spelling breaks CHECK_CALL/STAGE_CALL/LOCK_TAKE in scripts/amc_check.py:902–904, which expect the subcommand immediately after amc_check.py; an in-memory probe confirms that the proposed build command remains attributed to session. demo/audit.py:52 uses the same pattern and also loses bookkeeping classification. **Fix:** Update the transcript and audit parsers for the --host argument, preserving historical spellings, and test the exact commands emitted by the rewritten procedures.
3. **BLOCKING** — `<plan>:86` — The declared adapter exposes no effective-settings hook, although stage B assigns one-shot effective settings to that adapter. Codex currently applies the grant overlay inside load_settings (codex/scripts/amc_check.py:161), so merging defaults and registering commands alone would restore routine stops during authorized one-shot runs. **Fix:** Define a host effective-settings callback used by both CLI and imported settings loaders, retaining a raw-settings mode for transitions and the existing grant-expiry tests.
4. **BLOCKING** — `<plan>:226` — Giving the adapter a dirty command does not preserve D21 inside common checks: snapshot/stray call _dirty directly, while diff and approve use internal Git calls. Codex currently routes these through amc_state.git_process for archive exclusion and protected commits; the proposed interface has no corresponding hook. **Fix:** Add host Git execution and dirty-scope hooks covering common checks and approval commits, with the existing Codex archive regressions required at stage B.
5. **BLOCKING** — `<plan>:203` — Combining D8 decision files with D10's deferred intake commits conflicts with the retained Claude design-save check at reference/stages/intake.md:82–84, which permits dirty files only under docs/design/ and the intake record. Saved interview decisions would consequently make an otherwise successful design save stop as stray work. **Fix:** Update the Claude design-save check to compare against a pre-designer snapshot, preserving pending intake decisions while rejecting unrelated designer writes.

**Verdict:** not ready
