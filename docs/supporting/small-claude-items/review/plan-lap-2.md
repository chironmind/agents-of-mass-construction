---
type: review
summary: Plan lap 2 of small Claude-edition items (map group 15) - ready; lap 1's four findings resolved (the designer keeps its scratchpad for its Artifact files, the exceptions named, phone screenshots added, the crash cause kept unknown); no new finding.
lap: 2
verdict: ready
reviewer: codex
codex_session: 01a1f4b7-8801-7a92-bc07-f8d733f4013e
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 2

## Prompt

---
type: supporting
summary: The request to Codex for review lap 2 of the plan for group 15 of the map of open work (small Claude-edition items C5, C6, C7) - lap 1's four findings, what the plan changed for each with the diff, and what to judge. Written and run 2026-11-19 under the maintainer's word for the plan's laps.
---

# Review request: plan lap 2

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/small-claude-items/plan.md` in this repository, as it is in the working
tree: the plan, the lap 1 records and this file are not committed. It is a plan: none of
its changes has been made. You run read-only. Write no file, and launch no other agent or
session.

This is lap 2; the plan has changed since lap 1. A fresh session reviewed lap 1
(`docs/supporting/small-claude-items/review/plan-lap-1.md`); its triage is
`review/plan-lap-1-triage.md` beside it.

## What the plan must do

C5 shows each phase's plan summary on the progress page's phase lines (page code only).
C6 tells the session and every AMC agent to write nothing under `/tmp`, Claude Code's
scratchpad included, with scratch in the project's `docs/supporting/temp/`; it does not
move the scratchpad. C7 adds one bullet on brevity to the project `AGENTS.md` template.

Decided by the maintainer and not under review: answer A1 (phase summaries only; no
`common/` change), and that this group stays in `claude/` and `docs/` with nothing Codex
must adapt.

Under review: whether each change resolves its finding without breaking something that
stays, and anything in the plan that lap 1 missed.

## Findings open after lap 1, and what the plan changed

1. **L1-1, BLOCKING: designer authoring.** Design 3's designer line now lets the designer
   write in the scratchpad for the files it authors, reads and publishes with the Artifact
   tool, and in the output folder; nothing else under `/tmp`. The triage gives why
   Codex's remedy (a `<check> temp` folder for `create` and `revise`) is not taken:
   `revise` republishes from the files Artifact `read` saves in the scratchpad, and any
   other folder makes the tool ask the user. The account and choice 3 say the same.
2. **L1-2, MINOR: the overclaim.** The outcome and the host section (design 2) now name
   the exceptions: the designer's Artifact files, and Claude Code's own files, which stay
   where it puts them.
3. **L1-3, MINOR: phone layout.** "At any width" is gone; "Verification" adds Firefox
   headless screenshots at 1080 and 360 pixels wide, with project-a's summaries and one phase
   without a plan.
4. **L1-4, MINOR: the crash cause.** The account and "Not verified" now keep it unknown.

The plan's changes since lap 1, in full:

```diff
--- plan.md at lap 1
+++ plan.md after lap 1's fixes
@@ -18,9 +18,11 @@
 - **C6:** agents write under `/tmp`.
 - **C7:** sessions pad their messages.
 
-Outcome: each phase line on the page says what the phase is for; every AMC agent and the
-session keep scratch out of `/tmp`; a new project's `AGENTS.md` asks for results, not
-filler. Everything stays in `claude/` and `docs/`.
+Outcome: each phase line on the page says what the phase is for; the session and every
+AMC agent keep their own scratch out of `/tmp`, except the designer's Artifact files in
+its scratchpad (design 3), while Claude Code's own files there stay where it puts them; a
+new project's `AGENTS.md` asks for results, not filler. Everything stays in `claude/` and
+`docs/`.
 
 ## Your words
 
@@ -83,8 +85,9 @@
   "Variables that choose where Claude Code stores or writes its own files" that a project
   cannot set. So AMC cannot move the scratchpad per project. "Unsandboxed Bash commands
   inherit your shell's `$TMPDIR`."
-- `/tmp` here is on the root volume (3.6 TB, 2.7 TB free), not in memory;
-  `/tmp/claude-1000` holds 6 MB now. What crashed the laptop is still unexplained.
+- `/tmp` here is on the root volume (3.6 TB, 2.7 TB free) today, not in memory;
+  `/tmp/claude-1000` holds 6 MB now. That says nothing about the conditions of the
+  crashes, whose cause is still unknown.
 
 **C6, what project-a did** (its 767 transcripts): 240 tool calls used the scratchpad (153 by
 writers), 250 named other paths under `/tmp/claude-1000` (186 of them background
@@ -94,8 +97,9 @@
 of 169 subagents told, 1 used the scratchpad; of 565 not told, 23 did. AMC's text already
 sends all of the session's scratch to `<check> temp` (`docs/supporting/temp/`, which ignores
 itself); its one pointer into the scratchpad is the designer's
-(`claude/agents/amc-designer.md:47`), which needs it: Artifact `read` saves there by
-default, and saving elsewhere asks the user. `ArtifactData` reads return inline unless
+(`claude/agents/amc-designer.md:47`), which needs it for its Artifact files: it authors,
+reads and republishes them there, Artifact `read` saves there by default, and saving
+elsewhere asks the user. `ArtifactData` reads return inline unless
 given `out_dir`.
 
 **C7.** `claude/templates/project-agents.md` is the project's `AGENTS.md` section. Project
@@ -110,7 +114,8 @@
 - `renderLines`: after a phase's row is built, when `p.plan && p.plan.summary`, append
   `el("p", "psum", p.plan.summary)` to that row.
 - CSS beside `.line`: `.line .psum { grid-column: 1 / -1; color: var(--muted); font-size: 14px; max-width: 78ch; }`
-  — the summary spans the row under the stations, at any width.
+  — the summary spans the row under the stations; the screenshots in "Verification"
+  check it at desktop and phone widths.
 - `renderBoard` (line 394): the header becomes `"Phase " + p.n + " · " + p.name`; the
   summary now sits on the phase line above it.
 
@@ -123,12 +128,13 @@
 
 > ## Scratch (RULE-22)
 >
-> Nothing goes under `/tmp`, the scratchpad directory Claude Code names included: by
-> default it is `/tmp/claude-<uid>/<project>/<session>/scratchpad`. This session's scratch
-> is the folder `<check> temp` makes, as the procedures say; an `ArtifactData` read returns
-> its document inline when given no `out_dir`. Each agent's file says the same for it.
-> Claude Code's own files there, such as a background command's output, are read where it
-> puts them.
+> This session writes nothing under `/tmp`, the scratchpad directory Claude Code names
+> included: by default it is `/tmp/claude-<uid>/<project>/<session>/scratchpad`. Its
+> scratch is the folder `<check> temp` makes, as the procedures say; an `ArtifactData` read
+> returns its document inline when given no `out_dir`. Each agent's file says what it may
+> write; only the designer uses the scratchpad, for its Artifact files. Claude Code's own
+> files there, such as a background command's output, stay where it puts them and are read
+> there.
 
 ### 3. C6: the agents, `claude/agents/`
 
@@ -151,10 +157,15 @@
 - `amc-scout.md`, appended to its first bullet: "Write nothing under `/tmp`, the
   scratchpad directory Claude Code names included (RULE-22)."
 - `amc-designer.md:47` becomes:
-  > - Write only in the output folder, and in the scratchpad directory Claude Code names
-  >   only what Artifact `read` saves there by default (`save`, step 3); nothing else under
-  >   `/tmp`, nothing elsewhere in the project, and never in the plugin's folder (RULE-22,
-  >   RULE-24).
+  > - Write only in the scratchpad directory Claude Code names, for the files you author,
+  >   read and publish with the Artifact tool (it saves reads there and publishes from
+  >   there without asking the user), and in the output folder; nothing else under `/tmp`,
+  >   nothing elsewhere in the project, and never in the plugin's folder (RULE-22, RULE-24).
+
+  The designer's use stays as it works now: in project-a, `create` wrote its files in the
+  scratchpad and published them, and `revise` edited and republished the files Artifact
+  `read` saved there (`agent-a4611ee9b1c50693e`, `agent-a8c746b8171694588`). The added
+  clause stops what else it did: `create` first wrote to `/tmp/claude/project-a-design/`.
 
 ### 4. C6: the verified facts, `claude/AGENTS.md`
 
@@ -217,6 +228,10 @@
   script run with a stub DOM and a stub `window.claude` db serving that status; each
   phase line prints its name, stations and plan summary, and the board header its phase
   and name. No artifact is published.
+- The layout: the same page and stub, as a local file, screenshotted with
+  `firefox --headless --screenshot` at 1080 and 360 pixels wide, with project-a's summaries and
+  one phase without a plan; the screenshots are looked at for wrapping, the stations and
+  the board, and deleted with the probe folder.
 - `claude plugin validate claude` passes; `plugin details` still lists 8 skills and 5
   agents.
 
@@ -251,8 +266,9 @@
    from the board header so it is not shown twice.
 2. C6 is text only. Moving the scratchpad needs `CLAUDE_CODE_TMPDIR` in your shell or
    user settings, outside any project: your machine's choice, not AMC's.
-3. The designer keeps the scratchpad only for Artifact `read`'s default landing; any other
-   folder makes the tool ask the user, which a subagent cannot answer.
+3. The designer keeps the scratchpad for its Artifact files, as it uses it now: Artifact
+   `read` saves there by default and any other folder makes the tool ask the user, which a
+   subagent cannot answer.
 4. The read-only roles (checker, scout) get a clause on their existing rule, not a scratch
    folder; the writer and builder get the folder, `TMPDIR`, and its removal.
 5. C7's bullet is worded from your example and placed before the reviewer bullet.
@@ -267,7 +283,7 @@
 - A project's existing page and `AGENTS.md` keep their old text: setup publishes the page
   once and never replaces an AMC section. project-a gets C5 and C7 only if its page is
   republished and its `AGENTS.md` line added, at your word, in a project-a session.
-- What crashed the laptop: not `/tmp` filling memory here.
+- What crashed the laptop: unknown; C6 does not depend on it.
 - S4 (a shared group) will word what the session says per lap; C7's bullet is the
   general rule meanwhile.
 
```

## Read

- The plan, in full.
- Lap 1 and its triage.
- `claude/agents/amc-designer.md`, whole; `claude/reference/host-claude.md` "Design"
  (from line 288).
- To check L1-1's evidence, as far as you choose, project-a's designer transcripts
  `agent-a4611ee9b1c50693e.jsonl` and `agent-a8c746b8171694588.jsonl` under
  `~/.claude/projects/-home-user-Projects-project-a/`.
- Anything else the first request named, as far as you need it.

## How findings are classed

As in lap 1: AMC's own work is under `release-readiness-v1`
(`docs/supporting/review-policy.md`). A finding is BLOCKING only when evidenced impact
prevents this change from working as planned or the next authorized step from proceeding,
violates an essential release constraint, or is an unintended regression of previously
working required behaviour. Other defects and defensive improvements are MINOR. Report at
most 10 findings, most important first, each with its file, its line (null if none) and
one concrete remedy in `fix`; in `problem`, the workflow, trigger, impact, evidence and the
reason for the severity. Label anything you could not check.

## Reply

List in `resolved` the ids of lap 1's findings this plan resolves (L1-1 to L1-4). Verdict:
"ready", "ready with edits" or "not ready". Use "ready" when no blocking edit is required,
even with MINOR findings. The reply must match the JSON schema you were given.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/small-claude-items/plan.md:160 permits designer authoring, reads and publication files in the named scratchpad, preserving the create/revise workflows confirmed in both cited project-a transcripts.
2. **RESOLVED** — docs/supporting/small-claude-items/plan.md:21 and :131 explicitly distinguish the session's restriction from the designer's Artifact exception and Claude Code's own files.
3. **RESOLVED** — docs/supporting/small-claude-items/plan.md:231 requires browser screenshots at 1080px and 360px with project-a summaries and a phase without a plan; these checks remain planned and were not executed during this read-only review.
4. **RESOLVED** — docs/supporting/small-claude-items/plan.md:88 and :286 keep the crash cause unknown and avoid inferring historical conditions from current disk observations.

### Findings

None.

**Verdict:** ready

## Open findings

None.
