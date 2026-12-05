---
type: review
summary: Codex lap 4 on the v1.4 implementation (step 2 findings and diff only): not ready, 1 of lap 3's 4 resolved, 0 new blocking, 0 new minor.
lap: 4
verdict: not ready
codex_session: 01a1a41c-a6c1-7130-9a97-3060667b2140
---

# Codex lap 4 on the v1.4 implementation

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation in this repository: step 2 of docs/supporting/v1.4-build/plan.md (the plan stop through Claude Code plan mode) and RULE-27's wording in CHARTER.md. The plan-mode behaviour is unverified (probe P1 was waived): assume only what reference/host-claude.md, AGENTS.md's verified facts and the plan's Facts section state. Change nothing.

This is lap 4. These findings were open after lap 3:
1. **BLOCKING** — `reference/host-claude.md:116` — A keep-context approval follows the handoff, which sends /amc:pbbm straight into briefs without clearing context. This contradicts approved step 2 (plan.md:174-175) and RULE-27, and also breaks the fallback when no clear option appears. Fix: Restrict continuation to clear-context acceptance; after a keep-context approval, apply any proposal, record approval, and use Finishing a stage to release the lock and request /clear.
2. **BLOCKING** — `reference/host-claude.md:110` — The handoff is written before acceptance, leaving the selected option as a placeholder, while session.md:147-148 requires committing its Record word for word. The allowed facts do not establish that the exact selection reaches the fresh context, so the clear path can lose or invent the approval answer. Fix: Require the exact observed selection before committing approval, and obtain a recorded user confirmation when the host does not supply it rather than filling the answer by inference.
3. **BLOCKING** — `reference/host-claude.md:118` — After 'No, keep planning', the procedure immediately calls ExitPlanMode again and makes the requested edits conditional on a subsequent approval. A user continuing to request the unapplied changes repeats this cycle indefinitely, without reaching the writer, gate or decision commit required by step 2. Fix: Run the fresh-writer, gate and verbatim decision-recording cycle with the lock reacquired once before presenting another approval prompt, using the ordinary approval flow if plan mode cannot support that sequence.
4. **BLOCKING** — `reference/host-claude.md:115` — The post-clear path assumes both automatic continuation and retained plugin availability, which the Facts section explicitly leaves unverified. There is no manual continuation instruction for an idle fresh context or recovery path when the required amc:amc-* agents are unavailable. Fix: Before ExitPlanMode, provide a manual continuation instruction referencing a committed pending handoff, and have that handoff check plugin availability before taking the lock and direct the user to restart with claude --plugin-dir <absolute plugin root> when necessary.

Read only the files these findings name, reference/session.md, reference/stage-common.md, and the diff below (all of step 2 against the last commit). For each finding, give one `resolved` entry (its number, RESOLVED or NOT RESOLVED, one sentence of evidence citing file and line). Report a new finding only if the diff itself introduces a problem that would change behaviour (a lost or misrecorded approval, a lock held or taken twice, a run unable to continue): BLOCKING; anything else MINOR (RULE-12). No prose style. At most 5 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

The diff:
diff --git a/CHARTER.md b/CHARTER.md
index 967c446e..15e7c97d 100644
--- a/CHARTER.md
+++ b/CHARTER.md
@@ -1,6 +1,6 @@
 # AMC charter
 
-Draft 6, 2026-11-03. Only the maintainer changes this page. Every rule in the plugin names
+Draft 7, 2026-11-04. Only the maintainer changes this page. Every rule in the plugin names
 the rule here that it serves, by its id. An id is never reused, even after its rule is
 retired.
 
@@ -194,8 +194,10 @@ docs/
 - **RULE-27 Context is cleared at every stop.** Each stage reads what it needs from the
   committed records, never from an earlier conversation. Context cannot be cleared
   programmatically, so after intake, after the spec and at each stop, the session commits
-  everything and asks the user to type `/clear` before the next command. Between stops, the
-  stages of one command run on in the same context.
+  everything and has the user clear it: by typing `/clear` before the next command or, at a
+  plan stop, by approving the plan with plan mode's clear-context option, after which the
+  run goes on in the fresh context. Between stops, the stages of one command run on in the
+  same context.
 - **RULE-28 Progress is visible.** Each project has a progress page: a private claude.ai
   artifact showing the stages, phases, waves, briefs, review laps, risks, token use, the
   document or question awaiting the user (readable on a phone), the project's proposals
diff --git a/reference/host-claude.md b/reference/host-claude.md
index 67fb5afe..b2cdd928 100644
--- a/reference/host-claude.md
+++ b/reference/host-claude.md
@@ -85,8 +85,50 @@ ArtifactData.
 
 ## Clear (RULE-27)
 
-Only the user can clear context: no tool, hook or skill field does it. At the end of a run,
-say exactly: type `/clear`, then `<next command>`.
+Only the user can clear context: no tool, hook or skill field does it.
+- **End of a run**: say exactly: type `/clear`, then `<next command>`.
+- **The plan stop** (RULE-13, RULE-33): plan mode's approval can approve, clear context and
+  carry on in one answer, when the project's settings have the clear option ("Project
+  files"). Use it for stop `plan`, once "Approval" has composed the question and "Asking the
+  user" steps 1-2 have committed the work and put the question on the page:
+  1. Release the run lock (`session.md` → "Run lock").
+  2. Tell the user in one line: approve with `Yes, clear context …` to go on in a fresh
+     context; if nothing happens after it clears, type `<the command that started the run>`,
+     which resumes the run and shows this stop again.
+  3. Load EnterPlanMode and ExitPlanMode with ToolSearch
+     (`select:EnterPlanMode,ExitPlanMode`) and call EnterPlanMode; the user consents. If
+     they decline or the tools do not load: take the lock again, ask the question as "Ask"
+     says, and go on as "Approval" says.
+  4. Write the plan file plan mode names: `# Approve phase <N>'s plan`, the question with
+     everything "Approval" lists, how to answer (approve: `Yes, clear context …`; request
+     changes: `No, keep planning`, then say what to change),
+     `The plan: docs/phase-<N>/plan.md, on the progress page` (never its text, RULE-1), and:
+     ```
+     ## Handoff (AMC)
+     Command: <the command that started the run: /amc:pbbm or /amc:plan>
+     Plugin root: <absolute plugin root>
+     Host file: <absolute plugin root>/reference/host-claude.md
+     On approval with a clear context: read <plugin root>/reference/session.md and follow
+     "The loop" for that command from step 1, with this handoff (`session.md` → "Plan-stop
+     handoff"). If the amc:amc-* agents are not available, stop and tell the user to restart
+     with `claude --plugin-dir <plugin root>` and type the command.
+     Answer: approve
+     Record: Question: <the question> | Options: plan mode's approval: Yes, clear context …;
+     Yes, keeping context; No, keep planning | Answer: Yes, clear context … (plan mode's
+     clear-context approval: this handoff is followed in a fresh context only after it; the
+     label's percentage and mode are not passed on)
+     ```
+  5. Call ExitPlanMode. By the answer:
+     - `Yes, clear context …`: the fresh context follows the handoff.
+     - Another `Yes …` (context kept): take the lock again, apply any spec-change proposal,
+       and approve as "Approval" says, with the answer as the tool returned it, word for
+       word; then `session.md` → "Finishing a stage": type `/clear`, then the next command.
+     - `No, keep planning`, with the user's words: write the plan file again: "Approve to
+       apply these changes; the plan stop then comes back with the revised plan", the words
+       word for word, and the handoff with `Answer: request changes: <the words>` and a
+       `Record` of the question, the options and those words. Call ExitPlanMode. Any `Yes …`:
+       follow that handoff, in the fresh context or, with context kept, in this one from
+       "The loop" step 4. `No, keep planning` again: add the new words and repeat this step.
 
 ## Design (RULE-34)
 
@@ -94,10 +136,15 @@ The design is a Claude Design artifact, made and revised by the designer
 (`amc:amc-designer`), which needs the Artifact tool; its last line is `url: <url>` or
 `unavailable: <why>`. The offer names it as "a Claude Design artifact".
 
-## Project files (RULE-35)
+## Project files (RULE-27, RULE-35)
 
-The host's pointer file is `CLAUDE.md`, from `<plugin-root>/templates/project-claude.md`:
-it points to `AGENTS.md` and adds what only Claude Code needs.
+- The host's pointer file is `CLAUDE.md`, from `<plugin-root>/templates/project-claude.md`:
+  it points to `AGENTS.md` and adds what only Claude Code needs.
+- The project settings: `.claude/settings.json` at the project root has
+  `"showClearContextOnPlanAccept": true`, which adds plan mode's clear-context option that
+  the plan stop uses ("Clear"). Add the key, keeping every other key; create the file if it
+  is missing. The user's `~/.gitignore_global` ignores only `settings.local.json`, so the
+  file commits.
 
 ## Models (RULE-8, RULE-31)
 
diff --git a/reference/session.md b/reference/session.md
index f14fef1d..1d63abf4 100644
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
+   alone as `settings: plan stop clear option` (RULE-27).
 7. Run stage `stage` yourself (RULE-1): read `<plugin-root>/reference/stage-common.md` and
    `<plugin-root>/reference/stages/<stage>.md`, and follow them. Run
    `<check> stage <stage>`, with `--phase <N>` for plan, briefs, build and merge, in the same
@@ -128,11 +132,28 @@ Before the run's first stage:
    attributed to it (RULE-32). Ask the user as `stage-common.md` →
    "Asking the user" says.
 8. After the stage's "Finishing" (`stage-common.md`):
-   - a stop was reached and its answer acted on: "Finishing a stage" (RULE-27);
+   - a stop was reached and its answer acted on: "Finishing a stage" (RULE-27), unless the
+     answer came through a plan-stop handoff: then as the next point says;
    - otherwise run `<check> status`. While `stage` is one of the command's stages and
      `active_phase` is still N, go to step 7 for that `stage`, in this context (RULE-27).
      Otherwise the run is complete: "Finishing a stage".
 
+## Plan-stop handoff (RULE-1, RULE-27, RULE-33)
+
+A run that starts from a plan-stop handoff (`<host>` → "Clear") follows "The loop" from
+step 1, taking the lock once at step 4; a change request followed with context kept starts
+at step 4. At step 7 the plan stage goes on from its committed records to its approval
+(`stages/plan.md` step 4) and acts on the handoff's answer instead of asking:
+- `approve`: apply any spec-change proposal, then `<check> approve` with the handoff's
+  `Record` as the body, word for word (`stage-common.md` → "Approval"). The loop then goes on
+  as the command allows: `/amc:pbbm` to briefs in this fresh context; `/amc:plan` to
+  "Finishing a stage".
+- `request changes: <words>`: the words go to a fresh writer as "Approval"'s last point says,
+  then the gate, that round's commit carrying the handoff's `Record`; then the plan stop
+  again.
+A command typed after a clear with no handoff followed (the fresh context stayed idle) finds
+the plan unapproved and shows the plan stop again.
+
 ## Finishing a stage (RULE-27)
 
 The run ends here: after intake, at each stop once the user's answer is acted on (the
diff --git a/reference/stage-common.md b/reference/stage-common.md
index 7e821c39..d9d6cc69 100644
--- a/reference/stage-common.md
+++ b/reference/stage-common.md
@@ -261,13 +261,16 @@ previous lap file is lap k-1's.
 When a stage file says to approve documents:
 - At a stop (the stage's stop name is in `stops`; the spec is always a stop): stage
   anything else the approval commit must include, then ask the user the stage file's
-  question ("Asking the user"), the approve option first.
+  question ("Asking the user"), the approve option first. At stop `plan`, the question is
+  asked as `<host>` → "Clear" says for the plan stop, so one answer can also clear context
+  (RULE-27).
 - On the approve answer: in one Bash call, write the question, its options and the answer,
   word for word, to `B=$(mktemp)` ("Commits"), then run
   `<check> approve <documents> --message "<stage>[ phase <N>]: approved by user" --body-file "$B"`.
   On `FAIL`, show the user that line and ask how to proceed. On `ok`, go on with the stage
   file; once the stage has finished, the run ends (`session.md` → "Finishing a stage",
-  RULE-27).
+  RULE-27), unless the answer came through a plan-stop handoff, whose context is already
+  fresh (`session.md` → "Plan-stop handoff").
 - The question gives Codex's last verdict, the minor findings fixed after the last lap, any
   the user left unfixed, and the minor checker notes still open on the documents approved
   (the last round of each one's gate record, the risk report's included). If the risk check
@@ -303,7 +306,8 @@ Ask where a step says to ask the user; a blocker is a problem you cannot resolve
    `## User decision` section.
 5. At a stop (the spec, or a stop the settings name: plan, briefs, wave, merge): once the
    answer is acted on and the stage has finished, the run ends (`session.md` → "Finishing a
-   stage", RULE-27). Any other question: go on in this context. A "stop" answer: "Stopping".
+   stage", RULE-27), unless it came through a plan-stop handoff (`session.md` → "Plan-stop
+   handoff"). Any other question: go on in this context. A "stop" answer: "Stopping".
 
 ## Commits (RULE-1, RULE-13, RULE-15, RULE-18)
 
diff --git a/reference/stages/plan.md b/reference/stages/plan.md
index 2d4f4b18..14c9e1db 100644
--- a/reference/stages/plan.md
+++ b/reference/stages/plan.md
@@ -68,7 +68,9 @@ and every later writer of the plan (a send-back, a fix, the minor fix):
    current text word for word and proposed text, and none changes goals, non-goals or
    phases (RULE-16). Subject: `phase-<N>/plan`.
 4. Approve `docs/phase-<N>/plan.md` on `amc/phase-<N>` as `stage-common.md` → "Approval"
-   says, with stop name `plan`. The question: approve the plan, or request changes, with
+   says, with stop name `plan`, asked through the plan stop (`<host>` → "Clear"); after a
+   plan-stop handoff, its answer is used (`session.md` → "Plan-stop handoff"). The
+   question: approve the plan, or request changes, with
    what "Approval" lists (the spec-change gate record's open minor notes included) and each
    change of the proposal, one line each: document, section, current text, proposed text.
    Awaiting: `docs/phase-<N>/plan.md`, and the proposal when it exists. On approval, the
diff --git a/skills/pbbm/SKILL.md b/skills/pbbm/SKILL.md
index f408f2af..f11c8944 100644
--- a/skills/pbbm/SKILL.md
+++ b/skills/pbbm/SKILL.md
@@ -1,5 +1,5 @@
 ---
-description: AMC pbbm - plan, briefs, build and merge in one command. Runs the active phase's four stages in order in one context, up to the next stop the settings name; after each stop, /clear and run it again. Each stage also has its own command.
+description: AMC pbbm - plan, briefs, build and merge in one command. Runs the active phase's four stages in order in one context, up to the next stop the settings name. At the plan stop, approving with plan mode's clear-context option carries straight on to briefs; after any other stop, /clear and run it again. Each stage also has its own command.
 disable-model-invocation: true
 ---

## Reply

### Earlier findings

1. **RESOLVED** — reference/host-claude.md:123-125 now requires keep-context approval to reacquire the lock, apply any proposal, record approval verbatim, and finish with /clear.
2. **NOT RESOLVED** — reference/host-claude.md:116-119 prewrites an inferred, abbreviated approval answer that reference/session.md:147-148 commits without requiring the exact observed selection or a recorded user confirmation.
3. **NOT RESOLVED** — reference/host-claude.md:126-131 still calls ExitPlanMode again before applying requested changes, requires a subsequent Yes to reach the writer cycle, and repeats on another No.
4. **NOT RESOLVED** — reference/host-claude.md:95-97 provides only the original command for manual continuation, while the plugin-restart instruction at lines 107-114 remains inside an uncommitted handoff, leaving recovery unsupported when the fresh context stays idle and the plugin is unavailable.

### Findings

None.

**Verdict:** not ready
