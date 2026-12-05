---
type: supporting
summary: A Claude pre-review of group 15's build (B6), 2026-11-20, ahead of Codex's implementation lap 1, at the owner's request. Ready, 4 MINOR - two fixed (the phase summary's overflow-wrap, the agent-list test), two deferred into B16 (TMPDIR inside the worktree for test runs, and the Scratch section's /tmp claim), which settles the shared /tmp rule. $2.91 at Opus list, measured. Not a review lap of record.
---

# Pre-review of group 15 (small Claude-edition items)

- **Asked by the owner (2026-11-20):** "Can we get opus sub agents to review what codes
  needs to review, to catch the obvious things out first, so that the codex tub is quick
  and hopefully doesn't return anything big".
- **Reviewer:** a fresh, read-only Opus 5.5 subagent. Its instructions were
  `implementation-lap-1-request.md` beside this file.
- **Cost, measured from its transcript (60 requests):** $2.91 at list price.
  - re-reads: 6.09M tokens, $1.22
  - newly cached: 156k tokens, $0.78
  - output: 46k tokens, $0.91
- Not a lap of record. Codex's implementation lap 1 still runs, and reads the fix commit.

## The reply, as returned

```json
{"verdict": "ready", "resolved": [], "findings": [{"severity": "MINOR", "file": "claude/agents/amc-builder.md", "line": 18, "problem": "The builder must run the brief's test and every check until they pass (RULE-9), and the gate reruns the same commands with the session's default TMPDIR (common/reference/stage-common.md:133-134); the new step-1 text sets TMPDIR to a folder under docs/supporting/temp/ inside the worktree 'for a test run', i.e. inside a git work tree that a fresh worktree does not even ignore, so a test that assumes its temp folder is outside any repository (or a check that scans untracked files) fails for the builder only, and the builder loops until stuck, reports test: fail, or edits code to chase a failure the gate never sees. Evidence: reproduced mechanism in this repo, common/tests/test_amc_check.py:515 fails with TMPDIR inside the repo (docs/supporting/backlog/plan.md:488-492; code path common/scripts/amc_check.py:1401), the writer's line (amc-writer.md:30) has the same exposure in the main checkout; MINOR because no reachable run is shown affected: project-a's tests use CARGO_TARGET_TMPDIR (crates/cuda-core/tests/build_cache.rs:14) and AMC is not built with AMC before v1 (B7).", "fix": "Have the builder (and writer) run the brief's test and the spec's checks exactly as the gate runs them, keeping the scratch-folder TMPDIR for their other commands such as a compiler, and add a docs/KNOWN-ISSUES.md line for what those test commands still write to the default temp directory, for group 14's shared /tmp rule."}, {"severity": "MINOR", "file": "claude/reference/host-claude.md", "line": 22, "problem": "C6 says the session writes nothing under /tmp, but the session itself runs the brief's test and the spec's checks in the gate (stage-common.md:133-134) and the checks at merge (stages/merge.md:60) with Claude Code's default TMPDIR, /tmp here per the new claude/AGENTS.md entry, and 'Scratch' gives it no rule for them while the builder's step 1 sets one for the same commands; so either those runs keep writing under /tmp, contradicting the section's first sentence, or a session reading it literally improvises a TMPDIR (grep: no TMPDIR anywhere in common/reference or host-claude.md). MINOR: an overclaim and a gap in the text, nothing that worked breaks.", "fix": "Add one sentence to 'Scratch' saying how the session runs project commands (the brief's test, the checks), matching whatever the builder's line settles on in the finding above."}, {"severity": "MINOR", "file": "claude/templates/progress.html", "line": 95, "problem": "The new .line .psum rule has no overflow-wrap, unlike .st .sub (line 107) and .data .sm, so a plan summary with a long unbroken token (a path or URL) sets the min-content width of the row's single 1fr column under 720 px and can push the page sideways at phone width. Unverified (not rendered here): project-a's four summaries' longest token is 17 characters, so the build's 360 px screenshots could not show it; MINOR, defensive.", "fix": "Add overflow-wrap: anywhere; to the .line .psum rule."}, {"severity": "MINOR", "file": "claude/tests/test_host_layer.py", "line": 257, "problem": "The build's choice 1 says the exact five-agent list makes 'an agent added later fail it until it carries the line', but the loop over the globbed agents (lines 258-261) already does that; the assertEqual instead fails any new agent even when it carries the line, until the test's list is edited, so the test claims a reason it does not need. MINOR: test design, no behaviour affected.", "fix": "Drop the assertEqual on the agent names and let the loop over claude/agents/*.md check every agent, or correct the stated rationale in the lap request and plan record."}]}
```

## Triage (the orchestrator's, by context)

| # | Disposition |
|---|---|
| 1 | Deferred into B16 (run boundaries, Next). This is where the owner's "/tmp is out of bounds" meets the rule that a run writes nothing outside its project, and the fix (which TMPDIR a project command gets) is B16's shared rule. No run is shown affected. It is recorded in B16's "What is known". |
| 2 | Deferred into B16 with finding 1: the "Scratch" sentence for project commands follows B16's rule. |
| 3 | Fixed: `overflow-wrap: anywhere` on `.line .psum`. |
| 4 | Fixed: the test requires the five agents to exist, without fixing the list. The loop still makes every agent, an added one included, carry the line. |
