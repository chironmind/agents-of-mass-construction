---
type: review
summary: Codex lap 3 on the vendor-split plan (lap 2's findings only): ready; both resolved.
lap: 3
verdict: ready
codex_session: 01a1b12f-0081-7232-b1de-210813e1f006
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC repository in the current directory. This is lap 3: check only the earlier findings and the fixes below (RULE-12). The plan is <plan>; you may read it, scripts/amc_check.py, reference/ and the files the findings name. Do not read docs/supporting/.

Lap 2's open findings, verbatim:
1. BLOCKING plan:197 — The temp-ignore initialization still misses entry paths: intake and settings bypass "The loop," while approval resume runs at loop step 4, before the proposed host-settings insertion at step 6. Existing projects without the rule therefore reach the new temp command before initialization and fail. Fix: Define shared initialization invoked before any scratch allocation by intake, settings, normal stage entry and approval resume, and cover each path with an existing-project regression.
2. BLOCKING plan:228 — The unquoted docs/design/** allowance expands in Bash before stray receives it; for the documented project/ design subtree, it becomes docs/design/project without a trailing slash. scripts/amc_check.py:286 consequently rejects legitimate nested saved files as outside the task's files.  Fix: Use --allow docs/design/ and verify that nested design assets pass while unrelated designer writes fail.

The fixes, now in the plan (Step 3 and Step 5):
- Finding 1: `<check> temp --label <x>` itself writes `docs/supporting/temp/.gitignore` containing `*` when missing, before allocating `docs/supporting/temp/<label>-<UTC>/`. This ignores the folder and the file itself, changes no tracked file and needs no commit, so it holds on every entry path (intake, settings, any stage, a resumed approval) and in existing projects with a committed amc.json. A project's own .gitignore rule (such as Codex's committed one) stays compatible. Regression: in a repo with no rule, `<check> temp` then `git status --porcelain` shows nothing, and a snapshot/stray pair using the folder passes. The earlier "The loop adds the rule and commits it" approach was removed.
- Finding 2: the design save's stray check is `<check> stray --since <snapshot> --allow docs/design/` (the trailing-slash prefix form `_allowed` matches, never a shell glob), still requiring at least one file in docs/design/; a test shows a nested design asset passes and an unrelated designer write fails.

For each finding in order, say RESOLVED or NOT RESOLVED with evidence. Report a new finding only if one of these fixes itself introduces a problem that would change behaviour. Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour; anything else is MINOR (RULE-12). Report at most 5 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:193-202 moves ignore initialization into temp before allocation, covering every entry path independently of setup and specifying clean-status and snapshot/stray regressions.
2. **RESOLVED** — <plan>:226-232 uses --allow docs/design/ and specifies both regressions; direct checks of scripts/amc_check.py:286-289 confirmed nested assets pass and unrelated paths fail.

### Findings

None.

**Verdict:** ready
