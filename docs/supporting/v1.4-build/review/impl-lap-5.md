---
type: review
summary: Codex lap 5 on the v1.4 implementation (every stage ends with the plan-mode clear): not ready, 1 blocking, 0 minor.
lap: 5
verdict: not ready
codex_session: 01a1a431-183d-72f2-bddb-875c0eee119f
---

# Codex lap 5 on the v1.4 implementation

## Prompt

You are the adversarial reviewer (RULE-3) of a small change in this repository (branch v1.4-build): every AMC stage now ends the run, and the run's last step opens Claude Code plan mode's approval with "Next: <command>"; picking "Yes, clear context" starts the next command in a fresh context (reference/host-claude.md → "Clear"). The maintainer chose this design and waived any probe; plan mode's behaviour is untested, and the fallback is typing /clear and the next command. Read only: CHARTER.md, AGENTS.md, reference/session.md, reference/stage-common.md, reference/stages/*.md, reference/host-claude.md, skills/*/SKILL.md, and the uncommitted diff below. Change nothing.

Report only what would break a run: a stage that no longer ends or starts correctly, work left uncommitted at a stage end, the run lock left held or taken twice, a stop's approval or change request lost, a command (/amc:intake, /amc:spec, /amc:plan, /amc:briefs, /amc:build, /amc:merge, /amc:pbbm) that no longer reaches its next stage, a fallback that would not work, or a contradiction between the changed files and the charter. Suggest no speculative edge cases and no redesign.

A finding is BLOCKING only if it would change behaviour; anything else is MINOR (RULE-12). No prose style. At most 5 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

The diff:
diff --git a/CHARTER.md b/CHARTER.md
index 72c3c1dc..f14d1430 100644
--- a/CHARTER.md
+++ b/CHARTER.md
@@ -92,7 +92,8 @@ asks what was done and why, an agent can find the answer in the project's docume
 - **RULE-13 The user is asked only** during intake (the design offer included, RULE-34),
   when they change the settings, at the spec, at the stops the settings name, for a change
   under RULE-16, for a usage stop (RULE-32), for a held run lock or uncommitted work found at
-  resume (RULE-33), and for a blocker the orchestrator cannot resolve. The stops are any of:
+  resume (RULE-33), for the clear at the end of each stage (RULE-27), and for a blocker the
+  orchestrator cannot resolve. The stops are any of:
   each plan, each brief set, each wave, each phase's merge into main. By default they are
   each plan and each merge. Anything the user must read to decide is in the question itself
   or on the progress page, never only as a file path.
@@ -191,12 +192,11 @@ docs/
 
 ## Context, progress and releases
 
-- **RULE-27 Context is cleared at every stop but the plan's.** Each stage reads what it needs
-  from the committed records, never from an earlier conversation. Context cannot be cleared
-  programmatically, so after intake, after the spec and at each stop but the plan's, the
-  session commits everything and asks the user to type `/clear` before the next command. At
-  the plan stop, once the user approves, the run goes on in the same context. Between stops,
-  the stages of one command run on in the same context.
+- **RULE-27 Every stage starts in a fresh context.** Each stage reads what it needs from the
+  committed records, never from an earlier conversation. Context cannot be cleared
+  programmatically, so at the end of each stage the session commits everything and has the
+  user clear it: by approving the next step with plan mode's clear-context option, which
+  carries the run on in the fresh context, or by typing `/clear` before the next command.
 - **RULE-28 Progress is visible.** Each project has a progress page: a private claude.ai
   artifact showing the stages, phases, waves, briefs, review laps, risks, token use, the
   document or question awaiting the user (readable on a phone), the project's proposals
@@ -227,7 +227,8 @@ docs/
   batch that would not fit is not started. A stop saves the work: it commits the work in
   progress with a handoff note and gives the one-line command that resumes it.
 - **RULE-33 One command runs a phase.** Plan, briefs, build and merge run in order from one
-  command, pausing only where RULE-13 says. A run lock keeps two runs from working at once.
+  command, pausing only where RULE-13 says and for each stage's clear (RULE-27). A run lock
+  keeps two runs from working at once.
   An interrupted run resumes where it stopped, from the committed records and per-brief
   markers; uncommitted work found at resume goes to the user, never discarded.
 - **RULE-34 Design is optional.** When the project has a user interface and the settings
diff --git a/reference/host-claude.md b/reference/host-claude.md
index 67fb5afe..03e4cfe3 100644
--- a/reference/host-claude.md
+++ b/reference/host-claude.md
@@ -85,8 +85,29 @@ ArtifactData.
 
 ## Clear (RULE-27)
 
-Only the user can clear context: no tool, hook or skill field does it. At the end of a run,
-say exactly: type `/clear`, then `<next command>`.
+Only the user can clear context: no tool, hook or skill field does it. Plan mode's approval
+can clear it and carry on in one answer, when the project's settings have the clear option
+("Project files"). So each stage ends this way (RULE-13, RULE-33), once its work is committed
+and the run lock released (`session.md` → "Finishing a stage"):
+1. Tell the user in one line: pick `Yes, clear context …` to go on to `<next command>` in a
+   fresh context.
+2. Load EnterPlanMode and ExitPlanMode with ToolSearch (`select:EnterPlanMode,ExitPlanMode`)
+   and call EnterPlanMode.
+3. Write the plan file plan mode names:
+   ```
+   # Next: <next command>
+   <one line: the stage just finished, and the stage that comes next>
+   Plugin root: <absolute plugin root>
+   Host file: <absolute plugin root>/reference/host-claude.md
+   On approval: read <plugin root>/reference/session.md and follow "The loop" for
+   <next command> from step 1. If the amc:amc-* agents are not available, tell the user to
+   restart with `claude --plugin-dir <plugin root>` and type <next command>.
+   ```
+4. Call ExitPlanMode. Any `Yes …` answer: follow the plan file, in the fresh context or, with
+   context kept, in this one.
+
+Plan mode declined, not loaded, or answered `No, keep planning`, or no clear option in the
+settings: say exactly: type `/clear`, then `<next command>`.
 
 ## Design (RULE-34)
 
@@ -94,10 +115,15 @@ The design is a Claude Design artifact, made and revised by the designer
 (`amc:amc-designer`), which needs the Artifact tool; its last line is `url: <url>` or
 `unavailable: <why>`. The offer names it as "a Claude Design artifact".
 
-## Project files (RULE-35)
+## Project files (RULE-27, RULE-35)
 
-The host's pointer file is `CLAUDE.md`, from `<plugin-root>/templates/project-claude.md`:
-it points to `AGENTS.md` and adds what only Claude Code needs.
+- The host's pointer file is `CLAUDE.md`, from `<plugin-root>/templates/project-claude.md`:
+  it points to `AGENTS.md` and adds what only Claude Code needs.
+- The project settings: `.claude/settings.json` at the project root has
+  `"showClearContextOnPlanAccept": true`, which adds the `Yes, clear context …` option to plan
+  mode's approval that each stage ends with ("Clear"). Add the key, keeping every other key;
+  create the file if it is missing. The user's `~/.gitignore_global` ignores only
+  `settings.local.json`, so the file commits.
 
 ## Models (RULE-8, RULE-31)
 
diff --git a/reference/session.md b/reference/session.md
index 28b4eb74..f60f6903 100644
--- a/reference/session.md
+++ b/reference/session.md
@@ -46,6 +46,8 @@ Every project has a committed `amc.json`. `/amc:intake` runs this with the defau
    - otherwise ask the user: `<file>` exists; add an AMC section to it, or leave it? Options:
      add an AMC section; leave it. On add, append the template from its `## Built with AMC`
      line to the end of the file.
+   Then the host's project settings (`<host>` → "Project files"): if they are missing, add
+   them and tell the user once, in one line, what they enable.
    Commit what this step wrote, with each question, its options and the answer in the body
    (`stage-common.md` → "Commits"; `--allow-empty` when it wrote nothing), as
    `intake: AGENTS.md and <pointer file>` from intake, or
@@ -119,7 +121,9 @@ Before the run's first stage:
 5. Run `<check> status`. The command runs only when `stage` is one of its stages (for
    `/amc:spec`, unless its skill says otherwise). Otherwise name the next command, as
    "Finishing a stage" step 2 finds it, release the lock and stop. N = `active_phase`.
-6. "Resume".
+6. "Resume". Then, in a project set up before the host's project settings existed: if they
+   are missing (`<host>` → "Project files"), add them, tell the user once, and commit them
+   alone as `settings: clear option` (RULE-27).
 7. Run stage `stage` yourself (RULE-1): read `<plugin-root>/reference/stage-common.md` and
    `<plugin-root>/reference/stages/<stage>.md`, and follow them. Run
    `<check> stage <stage>`, with `--phase <N>` for plan, briefs, build and merge, in the same
@@ -127,23 +131,19 @@ Before the run's first stage:
    shell variable: it marks the stage in this transcript, so the session's token use is
    attributed to it (RULE-32). Ask the user as `stage-common.md` →
    "Asking the user" says.
-8. After the stage's "Finishing" (`stage-common.md`):
-   - a stop was reached and its answer acted on: "Finishing a stage" (RULE-27), except the
-     plan stop: once the plan is approved, go on as the next point says;
-   - otherwise run `<check> status`. While `stage` is one of the command's stages and
-     `active_phase` is still N, go to step 7 for that `stage`, in this context (RULE-27).
-     Otherwise the run is complete: "Finishing a stage".
+8. After the stage's "Finishing" (`stage-common.md`), go to "Finishing a stage": every stage
+   ends the run, so the next one starts in a fresh context (RULE-27).
 
 ## Finishing a stage (RULE-27)
 
-The run ends here: after intake, at each stop but the plan's once the user's answer is acted
-on (the approval committed, or the merge done), and once the loop's run is complete. After
-the plan's approval, `/amc:pbbm` goes on to briefs in the same context (RULE-27, RULE-33).
+The run ends here, at the end of every stage: after intake, at a stop once the user's answer
+is acted on (the approval committed, or the merge done), and after any other stage once its
+work is done. The user's clear carries it on to the next stage (RULE-27, RULE-33).
 1. Commit everything the command produced: `git status --porcelain` in the main checkout
    shows nothing. Once context is cleared, the next stage reads only the committed records.
 2. The next command, from `<check> status`: `/amc:pbbm` when `stage` is plan, briefs, build
    or merge, otherwise `next`; none when `stage` is `done`.
 3. Update the progress page, with the next command as the activity.
 4. "Run lock" → release, when this run holds it.
-5. Have the user clear context before `<next command>`, as `<host>` → "Clear" says. When
-   `stage` is `done`, say instead that every phase in the spec is done. End the run.
+5. Have the user clear context and go on to `<next command>`, as `<host>` → "Clear" says.
+   When `stage` is `done`, say instead that every phase in the spec is done. End the run.
diff --git a/reference/stage-common.md b/reference/stage-common.md
index 1dd7edba..7e821c39 100644
--- a/reference/stage-common.md
+++ b/reference/stage-common.md
@@ -267,8 +267,7 @@ When a stage file says to approve documents:
   `<check> approve <documents> --message "<stage>[ phase <N>]: approved by user" --body-file "$B"`.
   On `FAIL`, show the user that line and ask how to proceed. On `ok`, go on with the stage
   file; once the stage has finished, the run ends (`session.md` → "Finishing a stage",
-  RULE-27), except at stop `plan`, after which the loop goes on (`session.md` → "The loop"
-  step 8).
+  RULE-27).
 - The question gives Codex's last verdict, the minor findings fixed after the last lap, any
   the user left unfixed, and the minor checker notes still open on the documents approved
   (the last round of each one's gate record, the risk report's included). If the risk check
@@ -304,7 +303,7 @@ Ask where a step says to ask the user; a blocker is a problem you cannot resolve
    `## User decision` section.
 5. At a stop (the spec, or a stop the settings name: plan, briefs, wave, merge): once the
    answer is acted on and the stage has finished, the run ends (`session.md` → "Finishing a
-   stage", RULE-27), except at the plan stop, after which the loop goes on. Any other question: go on in this context. A "stop" answer: "Stopping".
+   stage", RULE-27). Any other question: go on in this context. A "stop" answer: "Stopping".
 
 ## Commits (RULE-1, RULE-13, RULE-15, RULE-18)
 
diff --git a/reference/stages/plan.md b/reference/stages/plan.md
index 2be6466c..2d4f4b18 100644
--- a/reference/stages/plan.md
+++ b/reference/stages/plan.md
@@ -72,6 +72,5 @@ and every later writer of the plan (a send-back, a fix, the minor fix):
    what "Approval" lists (the spec-change gate record's open minor notes included) and each
    change of the proposal, one line each: document, section, current text, proposed text.
    Awaiting: `docs/phase-<N>/plan.md`, and the proposal when it exists. On approval, the
-   proposal is applied before `approve` runs ("Changes to approved documents"). Once it is
-   approved, `/amc:pbbm` goes on to briefs in this context; `/amc:plan` ends here (RULE-27).
+   proposal is applied before `approve` runs ("Changes to approved documents").
 5. "Finishing".
diff --git a/skills/pbbm/SKILL.md b/skills/pbbm/SKILL.md
index 34d9fe25..48424488 100644
--- a/skills/pbbm/SKILL.md
+++ b/skills/pbbm/SKILL.md
@@ -1,5 +1,5 @@
 ---
-description: AMC pbbm - plan, briefs, build and merge in one command. Runs the active phase's four stages in order in one context, pausing at the stops the settings name: after you approve the plan it carries on; after any other stop, /clear and run it again. Each stage also has its own command.
+description: AMC pbbm - plan, briefs, build and merge in one command. Runs the active phase's next stage; each stage ends with Claude Code's plan approval, where 'Yes, clear context' starts the next stage in a fresh context, so the phases run on from one command. Pauses for approval at the stops the settings name. Each stage also has its own command.
 disable-model-invocation: true
 ---

## Reply

### Findings

1. **BLOCKING** — `reference/host-claude.md:106` — A “Yes” answer that keeps context explicitly starts the next stage in the existing context, violating CHARTER.md:195–199 (RULE-27 requires every stage to start in a fresh context). Fix: Continue automatically only after the clear-context approval; for a context-preserving approval, end the run with the `/clear` and next-command fallback.

**Verdict:** not ready

Fixed: only `Yes, clear context …` carries on; every other answer ends with the `/clear` fallback (`reference/host-claude.md` → "Clear").
