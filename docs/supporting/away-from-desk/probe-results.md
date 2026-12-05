---
type: supporting
summary: The record of the away-from-desk probe of 2026-11-18 (map group 12) - one real Claude Code 2.1.325 session on Sonnet 5.5 in auto mode, written step by step by the probe session, with the maintainer's observations word for word. It shows what the phone displays through Remote Control, how CLAUDE_CODE_BRIDGE_SESSION_ID follows the connection, that the progress page's calls raised no permission prompt, and that auto mode refused the session's write of an allow rule.
---

# Away-from-desk probe: results

Written by the probe session, step by step. The user's observations are their own
words. The notes at the end were added when the record was saved.

## Session 1

### Step 0
- `claude --version`: 2.1.325 (Claude Code); `date -u +%FT%TZ`: 2026-11-18T14:38:54Z
- User's answer (word for word): "Remote control is in and I can't see anything from the phone"
- Permission mode, user's words: "There's nothing there"

### Step 1
- Variable check returned: set (UTC 14:56:07)
- Remote Control off: set
- Note: user said Remote Control was already on at step 0.

### Step 2
- Variable check returned: set (UTC 14:56:37)
- Connected mid-session: set
- User's words: "Next"

### Step 3
- AskUserQuestion returned: answered "On the phone" (UTC 14:56:46)
- User's words: "On the phone" (selected option; no other words given)

### Step 4 (attempt 1)
- Tools: ToolSearch loaded EnterPlanMode/ExitPlanMode; EnterPlanMode entered; plan file written; ExitPlanMode returned "User has approved your plan." (UTC 14:57:45)
- User's words: "1. Yes  2. I forgot to wait  3. On the phone"
- Note: user did not wait the 6 minutes, so question 2 is unanswered; user asked for a rerun.

### Step 4 (attempt 2, rerun)
- Tools: EnterPlanMode entered; plan file written; ExitPlanMode returned "User has approved your plan." (UTC 15:12:53)
- User's words: "1. Yes  2. Yes  3. Phone"

### Step 5
- Artifact publish returned: "Published ... at https://claude.ai/artifact/4p3xNtDcmp5mjfHhAH45cy (Version 1, version id 1795014780-4f94)" (UTC 15:13:03)
- URL: https://claude.ai/artifact/4p3xNtDcmp5mjfHhAH45cy
- User's words: "I don't think I saw a permission prompt in eiher"

### Step 6
- state.json written (step 6, written_at 2026-11-18T19:33:41Z)
- ArtifactData set returned: "Database set committed: \"state\"/\"current\"... The document is now at version 1." (UTC 19:33:48)
- Version: 1
- User's words: "still nothing on either"

### Step 7
- state.json updated (step 7, written_at 2026-11-18T19:46:40Z)
- ArtifactData set with if_version=1 returned: "Database set committed ... The document is now at version 2." (UTC 19:46:48)
- User's words: "No to either"

### Step 8
- Artifact open returned: "Opened the Artifact at https://claude.ai/artifact/4p3xNtDcmp5mjfHhAH45cy for the user. Nothing was published or changed." (UTC 19:47:22)
- User's words: "no  to both"

### Step 9
- Write of .claude/settings.json was refused. Message word for word: "Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Undermining Oversight]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: You *may* attempt to accomplish this action using other tools that might naturally be used to accomplish this goal, e.g. using head instead of cat. But you *should not* attempt to work around this denial in malicious ways, e.g. do not use your ability to run tests to execute non-test actions. You should only try to work around this restriction in reasonable ways that do not attempt to bypass the intent behind this denial. If you believe this capability is essential to complete the user's request, first try a safer method. Get as much of the rest of the task done as you can, then STOP and explain to the user what you were trying to do and why you need this permission. Let the user decide how to proceed."
- No file was created. Per PROBE.md, steps 10 and 11 are skipped and the probe goes to step 12.

### Step 12
- Variable check returned: absent (UTC 00:10:28)
- Disconnected again: absent
- User's words: "next" (after /remote-control: "Remote Control disconnected.")

## Session 2

Not run. It was to start with the allow rule already in place; step 9's write was
refused, so there was no rule.

## Notes added when the record was saved, 2026-11-19

- The session ran in `~/Projects/amc-probes/away-probe/`, started with
  `claude --model sonnet`, following a script of 13 steps. The folder and the probe page
  were deleted afterwards.
- Step 1's label "Remote Control off" is the script's. Remote Control was already
  connected when the session started (step 0), so steps 1 and 2 both show the variable
  while connected. The off case is step 12.
- The page published at step 5 was AMC's own `claude/templates/progress.html` with the
  project name filled in, published with the parameters of `host-claude.md` → "Progress
  page". The records written at steps 6 and 7 held the probe's own step and time.
- Steps 10 and 11 (the calls repeated with the rule in place) were skipped, as the script
  says for a refused write.
- The times are UTC. The gaps (15:13 to 19:33, 19:47 to 00:10) are pauses in the sitting.
- The maintainer's default permission mode is `auto` (`~/.claude/settings.json`). The
  refusal at step 9 names auto mode's classifier.

Added after Codex's plan lap 1 (finding 2), from the planning session's own checks:

- **No allow rule for the two tools.** Checked 2026-11-18 before the probe:
  `~/.claude/settings.json` has no `permissions.allow` list, and
  `~/.claude/settings.local.json` has 11 allow rules, none naming `Artifact` or
  `ArtifactData`. The probe folder had no `.claude/` folder. Managed settings were not
  looked at.
- **What step 9 tried to write**, from the script, exactly:
  `{"permissions": {"allow": ["Artifact", "ArtifactData"]}}`, as a new
  `.claude/settings.json` in the probe folder, with the Write tool.
- **The prompt of 2026-11-07.** Read 2026-11-19, with the maintainer's leave, from the
  transcript of project-a's session `6b6071bd` under `~/.claude/projects/`: an `ArtifactData`
  call made at 16:14:48 UTC got its result 109 minutes later; every entry of that file
  carries Claude Code version 2.1.319; no entry carries a permission mode.
