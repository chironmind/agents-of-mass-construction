---
type: review
summary: Codex lap 2 on the v1.3 audit plan: not ready; 5 of 6 resolved, L1-2 open, 1 new minor, fixed.
lap: 2
verdict: not ready
codex_session: 01a1a136-3e70-7c30-8633-5e19a052fbe8
---

# Codex lap 2

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository. Read only: <plan> (the plan), CHARTER.md, AGENTS.md, scripts/amc_check.py (its usage, transcript and Codex-session functions), demo/restart.py, tests/test_restart.py and tests/test_amc_check.py (their fixtures), and, read-only, the first 200 lines of any transcript under ~/.claude/projects/-home-user-Projects-project-t/ if you need to see the line shapes. Do not look anywhere else, and change nothing.

What this plan must do: before demo run 3, give the maintainer a way to attribute every context token of a run (by stage, role and category, with turn types) from Claude Code's transcripts, save that audit with each run's archive, keep each run's transcripts outside the repo before Claude Code's 30-day cleanup deletes them, and record the transcript facts it relies on in the release checks, all without changing what `amc_check.py usage` reports, without committing private transcript content, and without risking data on a machine with no backups.

Review as an adversary, but only for what matters:
1. Arithmetic or attribution that would not sum to the recorded totals, double-count, or misattribute (requests, deduplication by message id, windows, subagents vs main sessions, context drops).
2. Steps that could lose or expose data: the keep copy, the restart order, anything committed.
3. Contradictions with the charter, AGENTS.md, or the scripts and tests it changes; gaps that leave the implementer unable to act.
4. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (wrong numbers, lost or exposed data, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

This is lap 2; the plan has changed since lap 1. Read everything the first paragraph lists, in full. These findings were open after lap 1; `resolved` uses their numbers:
1. **L1-1** **BLOCKING** — `<plan>:58` — Deduplicating per transcript double-counts requests copied between main and subagent transcripts. The existing fixture repeats m1 across those files (tests/test_amc_check.py:767-775), while usage deduplicates globally before filtering the window. **Fix:** Use usage's project-wide request ownership, first-occurrence timestamp and synthetic-message filtering, and add an audit assertion against the existing cross-transcript duplicate fixture.
2. **L1-2** **BLOCKING** — `<plan>:64` — Character-weighted allocation reconciles totals but does not measure exact category tokens, because different items have different token densities. Assigning the entire delta to visible items whenever any exist also absorbs unobserved input into those categories, so the reported unrecorded percentage cannot establish attribution completeness. **Fix:** Separate exact recorded totals from explicitly estimated category shares, preserving mixed or unverified deltas as unresolved in the exact accounting.
3. **L1-3** **BLOCKING** — `<plan>:75` — read_codex_sessions returns summary dictionaries without source paths (scripts/amc_check.py:924-971), rather than the files this step expects to copy. The audit CLI also lacks the --codex-sessions override that restart and its fixtures already use, leaving Codex preservation unwired to the selected source. **Fix:** Expose a path-bearing internal Codex selector and add an audit --codex-sessions option forwarded by restart and its fixtures, without changing usage's output.
4. **L1-4** **BLOCKING** — `<plan>:59` — The request rules do not specify retaining all assistant blocks or collecting tool results interleaved between them: the sampled run-2 main transcript has assistant blocks at lines 57 and 59 with a tool result at line 58. Keeping only the first block loses tool classifications, while collecting input only after the last block loses that result. **Fix:** Group every assistant block belonging to each message ID, retain all tool-use mappings, and explicitly include interleaved results in the following request's input with a matching fixture.
5. **L1-5** **BLOCKING** — `<plan>:55` — A single stage per transcript cannot represent main sessions that cross stages without clearing context, as required by CHARTER.md:186-190 and covered by tests/test_amc_check.py:818-843. The transcript-wide multipliers do not specify how retained components are charged to each consuming request's stage. **Fix:** Track stage per request and accumulate each request's complete component vector under its consuming stage and role, testing a stage transition without a context drop while preserving usage's marker semantics.
6. **L1-6** **BLOCKING** — `<plan>:69` — “No tool use, not the last” misclassifies substantive reports as idle. In the sampled run-2 agent-a013c615a69df83e7.jsonl, line 25 contains checker findings and line 28 makes a subsequent SubagentHandback call, so the proposed rule counts the findings as waiting. **Fix:** Reserve idle for positively identified waiting responses and classify substantive text reports and their handback calls explicitly, using this observed sequence as a fixture.
In `resolved`, give each number with RESOLVED or NOT RESOLVED and one sentence of evidence. Then report new problems, at most 5.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:60-64 specifies project-wide first-occurrence ownership, synthetic filtering, timestamp-based windowing and the cross-transcript duplicate fixture.
2. **NOT RESOLVED** — <plan>:81-84 still labels single-category steps exact without establishing that their recorded items explain the entire delta, leaving unobserved input absorbed whenever items exist.
3. **RESOLVED** — <plan>:53-59 adds the Codex source override and shared path-bearing selector, with restart forwarding specified at lines 106-107.
4. **RESOLVED** — <plan>:65-69 groups every response block, retains every tool-use mapping and includes interleaved results through first-line boundaries.
5. **RESOLVED** — <plan>:70-74 assigns each request's complete component vector to its consuming stage and role and requires a transition-without-drop fixture.
6. **RESOLVED** — <plan>:88-92 replaces the nonfinal-text idle rule and explicitly tests the findings-message-to-SubagentHandback sequence.

### Findings

1. **MINOR** — `<plan>:124` — The plan records these transcript facts as verified for Claude Code 2.1.317, but the sampled run-2 main transcript 52fe4f49-a406-4159-a97d-88ba7f518cab.jsonl:34 records producer version 2.1.316. Analysing that transcript does not establish the facts for 2.1.317 as required by RULE-30. **Fix:** Record the transcripts' producer version and require a short 2.1.317 probe before marking the transcript facts verified for that release.

**Verdict:** not ready

## Open findings

1. **L1-2** **BLOCKING** — `<plan>:64` — Character-weighted allocation reconciles totals but does not measure exact category tokens, because different items have different token densities. Assigning the entire delta to visible items whenever any exist also absorbs unobserved input into those categories, so the reported unrecorded percentage cannot establish attribution completeness. **Fix:** Separate exact recorded totals from explicitly estimated category shares, preserving mixed or unverified deltas as unresolved in the exact accounting.
2. **L2-1** **MINOR** — `<plan>:124` — The plan records these transcript facts as verified for Claude Code 2.1.317, but the sampled run-2 main transcript 52fe4f49-a406-4159-a97d-88ba7f518cab.jsonl:34 records producer version 2.1.316. Analysing that transcript does not establish the facts for 2.1.317 as required by RULE-30. **Fix:** Record the transcripts' producer version and require a short 2.1.317 probe before marking the transcript facts verified for that release.
