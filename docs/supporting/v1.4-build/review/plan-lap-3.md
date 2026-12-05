---
type: review
summary: Codex lap 3 on the v1.4 plan (findings and diff only): ready, lap 2's 3 resolved, no new findings.
lap: 3
verdict: ready
codex_session: 01a1a3c1-448d-74c2-aaae-1ff15ef3c8d8
---

# Codex lap 3

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation plan for the AMC Claude Code plugin in this repository: <plan>. Change nothing.

This is lap 3. These findings were open after lap 2:
1. BLOCKING — <plan>:182 — The existing-project migration writes and commits settings during Setup, which precedes Codex preflight, lock acquisition and Resume (reference/session.md:118-125). It can therefore mutate a checkout held by another run or commit pre-existing settings edits before the required resume decision. Fix: Run the migration after preflight, lock acquisition and resolution of resume edits, committing it before the first stage's clean-tree check.
2. BLOCKING — <plan>:240 — Creating KNOWN-ISSUES.md in any stage has no corresponding initialization commit outside the spec stage. An existing project entering build is consequently left dirty for either its entry check or its builder-return stray check, both of which stop the run (reference/stages/build.md:7-9,52-53). Fix: Specify an initialization commit under the run lock before stage clean-tree checks and before spawning builders.
3. MINOR — <plan>:164 — Including the complete plan text in the plan-mode handoff loads that document into the fresh orchestrator context, contrary to RULE-1's prohibition on the session reading whole documents (CHARTER.md:15-18). Draft 7 changes RULE-27 but provides no exception to RULE-1. Fix: Keep the handoff to the approval question, options, required decision details and continuation instructions, referencing the committed plan by path.

Instead of the whole plan, read only the files these findings name (the plan, reference/session.md, reference/stages/build.md, CHARTER.md) and the fix's diff below. For each finding, give one `resolved` entry (its number, RESOLVED or NOT RESOLVED, one sentence of evidence citing file and line). Report a new finding only if the diff itself introduces a problem that would change behaviour (a broken stage, a lost record, a failing run): BLOCKING; anything else MINOR (RULE-12). No prose style. At most 5 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

The fix's diff:
--- plan (lap 2)	2026-11-03 23:31:39.137924637 +0000
+++ plan (now)	2026-11-03 23:31:45.287392926 +0000
@@ -161,7 +161,8 @@
 - `host-claude.md` → **Clear** gains the plan stop: after the plan's laps, with the approval
   question composed (`stage-common.md` → "Approval"): commit, update the page, release the
   lock, load and call EnterPlanMode, and write the plan file: the question with everything
-  "Approval" lists, its options, the plan's text, and a handoff: the originating command
+  "Approval" lists, its options, the plan's path and that it is on the progress page (never
+  its text: RULE-1), and a handoff: the originating command
   (`/amc:pbbm` or `/amc:plan`), the absolute plugin root and host file, and "follow
   `session.md` → "The loop" for that command from step 1, using the answer below at the plan
   stop instead of asking". Then ExitPlanMode.
@@ -179,7 +180,8 @@
 - Project setup (`session.md` step 5): if the project's `.claude/settings.json` lacks
   `showClearContextOnPlanAccept`, add `true` (`<host>` → Project files), tell the user once,
   and commit it in that step's commit, before any designer or clean-tree check. A project set
-  up before v1.4 gets it at the next run's "Setup", committed at once as
+  up before v1.4 gets it in "The loop" after step 6 (preflight passed, lock held, resume
+  decisions acted on) and before step 7's first stage, committed at once as
   `settings: plan stop clear option`.
 - Charter RULE-27 text above.
 
@@ -237,8 +239,9 @@
 - `templates/known-issues.md`: frontmatter `type: known-issues`, one-line summary, format
   `- YYYY-MM-DD — <issue> — <where> — <why not now> — <worth fixing when>`.
 - `stages/spec.md` copies it to `docs/KNOWN-ISSUES.md` beside `PROPOSALS.md`, and `approve`
-  commits it unchanged with them; any stage creates it from the template if missing (projects
-  started before v1.4).
+  commits it unchanged with them. In a project started before v1.4, the file is created from
+  the template only when its first line is added, in that line's own commit, so no stage
+  meets it uncommitted.
 - Lines: the session adds one when the user leaves a finding unfixed (`stage-common.md` →
   "Codex lap" step 7) or approves a RULE-16 change that drops behaviour; a writer may add one
   for a limitation outside its task (`agents/amc-writer.md`). A builder never edits it (its
@@ -364,3 +367,7 @@
   snapshot (6); the settings key committed in project setup (7); the handoff carries the
   originating command (8); project files and models as host actions (9); moved sections
   retargeted and all cross-references tested (10).
+- Lap 2 (Codex session `01a1a3bb-a85a-7ed2-b757-5025caf27c93`): not ready; lap 1's 10
+  resolved; 2 blocking, 1 minor, all fixed: the settings migration runs after preflight, the
+  lock and resume (1); `KNOWN-ISSUES.md` is created only with its first line, in that commit
+  (2); the plan-mode handoff names the plan by path, never its text (3).

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — <plan>:183-185 requires migration after preflight, lock acquisition and resume decisions are acted on, with its commit before the first stage.
2. **RESOLVED** — <plan>:241-244 defers existing-project initialization until the first issue is added and commits the file with that issue.
3. **RESOLVED** — <plan>:164-168 preserves the approval details and continuation instructions while explicitly replacing the plan text with its path.

### Findings

None.

**Verdict:** ready
