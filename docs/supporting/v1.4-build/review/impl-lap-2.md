---
type: review
summary: Codex lap 2 on the v1.4 implementation (findings and diff only): ready, lap 1's 3 resolved, no new findings.
lap: 2
verdict: ready
codex_session: 01a1a3d6-3cb3-7201-b0d8-654b76cb362d
---

# Codex lap 2 on the v1.4 implementation

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation in this repository (branch `v1.4-build`, plan `docs/supporting/v1.4-build/plan.md`). Change nothing.

This is lap 2. These findings were open after lap 1:
1. BLOCKING — agents/amc-builder.md:44 — The unconditional ban on editing docs/KNOWN-ISSUES.md prevents a builder from removing an issue that its approved brief fixes, even when the file is in the brief's files. This contradicts step 6 and reference/stage-common.md:377–379. Fix: Allow removal of resolved entries when explicitly assigned by the brief and included in its files, while keeping newly discovered issues report-only.
2. BLOCKING — reference/stages/spec.md:51 — Resuming a committed pre-v1.4 spec draft skips drafting under the resume procedure, so docs/KNOWN-ISSUES.md can still be absent. Passing it unconditionally to approve then fails with 'cannot read: No such file or directory', blocking approval. Fix: Include the known-issues file in approval only when it exists, preserving initial-draft creation and the planned first-entry migration for older projects.
3. BLOCKING — agents/amc-writer.md:35 — Writers can record limitations only when the known-issues file already exists, but older projects deliberately lack it until their first entry. There is no instruction to report that first limitation to the session for creation, leaving this migration path without the record required by RULE-36. Fix: Require writers to report limitations when the list is absent and have the session create and commit the list with those first entries.

Read only the files these findings name and the fix's diff below. For each finding, give one `resolved` entry (its number, RESOLVED or NOT RESOLVED, one sentence of evidence citing file and line). Report a new finding only if the diff itself introduces a problem that would change behaviour (a broken stage, a lost record, a failing run): BLOCKING; anything else MINOR (RULE-12). No prose style. At most 5 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

The fix's diff:
diff --git a/agents/amc-builder.md b/agents/amc-builder.md
index d7319b91..9e0094e4 100644
--- a/agents/amc-builder.md
+++ b/agents/amc-builder.md
@@ -41,4 +41,5 @@ known issue: <issue> — <where> — <why not now> — <worth fixing when>
 ```
 One `permission:` line per such command; none when the brief names none. One `known issue:`
 line per limitation you found outside your task and did not fix, none when there are none;
-you never edit `docs/KNOWN-ISSUES.md` yourself (RULE-36).
+you never add to `docs/KNOWN-ISSUES.md` yourself. When your brief fixes a known issue and has
+that file in its `files`, remove that issue's line (RULE-36).
diff --git a/agents/amc-writer.md b/agents/amc-writer.md
index 5844588d..0e454159 100644
--- a/agents/amc-writer.md
+++ b/agents/amc-writer.md
@@ -32,9 +32,11 @@ a send-back, a checker or a review.
 - You may add an idea outside your task to the project's `docs/PROPOSALS.md`, one line:
   `- YYYY-MM-DD — idea — why it is not planned`. Never act on it (RULE-24).
 - You may add a limitation you find outside your task to the project's
-  `docs/KNOWN-ISSUES.md`, if it exists, one line:
-  `- YYYY-MM-DD — <issue> — <where> — <why not now> — <worth fixing when>`. Never act on it
-  (RULE-36).
+  `docs/KNOWN-ISSUES.md`, one line:
+  `- YYYY-MM-DD — <issue> — <where> — <why not now> — <worth fixing when>`. If that file does
+  not exist, don't create it: end your final message with the line
+  `known issue: <issue> — <where> — <why not now> — <worth fixing when>` instead. Never act on
+  it (RULE-36).
 - A problem with AMC itself (a template, procedure or script): add one line
   `- YYYY-MM-DD — <where> — <problem>` to the project's `docs/supporting/amc-notes.md`. If it
   is missing, create it with frontmatter `type: log` and
@@ -42,4 +44,5 @@ a send-back, a checker or a review.
   Never write to the plugin's folder (RULE-24).
 - Do not invent what the inputs leave open. Name the gap in your final message instead.
 
-End with the path you wrote, any split you propose, and anything you could not settle.
+End with the path you wrote, any split you propose, anything you could not settle, and any
+`known issue:` lines.
diff --git a/reference/stage-common.md b/reference/stage-common.md
index 9040d075..7e821c39 100644
--- a/reference/stage-common.md
+++ b/reference/stage-common.md
@@ -370,7 +370,8 @@ Ask where a step says to ask the user; a blocker is a problem you cannot resolve
 `- YYYY-MM-DD — <issue> — <where> — <why not now> — <worth fixing when>`.
 - You add a line when the user leaves a finding unfixed ("Codex lap" step 7) or approves a
   RULE-16 change that drops behaviour, and for each `known issue:` line in a builder's
-  report (`stages/build.md`). A writer may add one itself (its stray check allows it).
+  report (`stages/build.md`) or a writer's final message. A writer may add one itself when
+  the file exists (its stray check allows it).
 - A project started before the list existed has no file: create it from
   `<plugin-root>/templates/known-issues.md`, replacing its `<…>`, only when its first line is
   added, and commit it with that line, so no stage meets it uncommitted.
diff --git a/reference/stages/spec.md b/reference/stages/spec.md
index f7d481e1..b7154799 100644
--- a/reference/stages/spec.md
+++ b/reference/stages/spec.md
@@ -48,7 +48,8 @@ Follow `<plugin-root>/reference/stage-common.md` throughout. The spec has no pha
    intake question it came from (RULE-6); with `docs/design/`, its choices as decisions
    (RULE-34). Subject: `spec`, or this run's revision subject.
 4. Approve as `stage-common.md` → "Approval" says; the spec is always a stop. The
-   documents are `docs/spec.md docs/GLOSSARY.md docs/PROPOSALS.md docs/KNOWN-ISSUES.md`:
+   documents are `docs/spec.md docs/GLOSSARY.md docs/PROPOSALS.md`, and
+   `docs/KNOWN-ISSUES.md` when it exists (a spec drafted before it existed has none):
    `approve` sets the spec's `status` and commits the glossary, the proposals list and the
    known issues list unchanged in the same commit, `spec: approved by user`. The question: approve `docs/spec.md`, or request
    changes, with what "Approval" lists. Awaiting: `docs/spec.md`.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — agents/amc-builder.md:44–45 permits removing an issue fixed by the brief when the file is in its files, while prohibiting additions.
2. **RESOLVED** — reference/stages/spec.md:51–52 includes docs/KNOWN-ISSUES.md in approval only when it exists.
3. **RESOLVED** — agents/amc-writer.md:36–38 requires reporting limitations when the file is absent, and reference/stage-common.md:371–377 directs the session to create and commit the list with those entries.

### Findings

None.

**Verdict:** ready
