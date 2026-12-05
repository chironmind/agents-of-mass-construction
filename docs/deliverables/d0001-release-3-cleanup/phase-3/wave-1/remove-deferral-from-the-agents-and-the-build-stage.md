---
type: brief
summary: Take the review policy, triage, deferral and effective-readiness wording out of the builder, checker and writer agents, the build stage and the project guide template, and re-pin the checker's tag line by severity.
phase: 3
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [claude/agents/amc-builder.md, claude/agents/amc-checker.md, claude/agents/amc-writer.md, common/reference/stages/build.md, claude/templates/project-agents.md, claude/tests/test_host_layer.py]
test: "D=~/Projects/amc-probes/remove-deferral-from-the-agents-and-the-build-stage; mkdir -p $D && TMPDIR=$D python3 -m unittest discover -s claude/tests -p test_host_layer.py && TMPDIR=$D python3 -m unittest discover -s common/tests -p test_common_layer.py && TMPDIR=$D python3 -m unittest discover -s common/tests -p test_deliverables.py; rc=$?; rm -rf $D; exit $rc"
status: merged
---

# Remove deferral from the agents and the build stage

## Task

Remove the deferral machinery (`docs/GLOSSARY.md` → "deferral machinery") from the three agents, `stages/build.md` and the project guide template, and make the checker tag each note by severity. Do the six edits under Context and no other. The test folder is outside the worktree (`.git/amc-worktrees/`): a sandbox refusal shows at the first run.

## Context

Line numbers are at `ddf51a43` and are a guide: find each by its text. Where the plan's number moved, the current one is given. Phase 3 plan → `## Approach` sets the wording:
- Severity: a finding or note is blocking when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other is minor. No policy name anywhere. Where the charter (`common/CHARTER.md` → `## Review`) and these words differ, the charter's words hold.
- Every finding and note, minor included, is fixed; it stays open only by the user's recorded decision, which adds a known-issues line.
- Text model: `git show f7e6c6cb^:<path>`, the file before the readiness feature. Adapt it, never copy it: no rule ids (`RULE-<n>`), today's paths, the user's decision for "accepted". Keep every later change unrelated to deferral: the regression and evidence lines of the builder, writer and checker, the candidate issue's five parts (origin included).
- No "triage", "policy", "deferred" or "readiness" in the words you write. Finish with the Leftover check below.

**`claude/agents/amc-builder.md`**
- `:9-10`: drop "and the project's review policy" (the sentence ends after "their ids").
- `:26`: "no deferred issue, hardening or redesign it does not ask for" becomes "no hardening or redesign it does not ask for".
- `:62-65` (plan `:63`): "It is a report for the orchestrator's triage, neither an acceptance nor a task" becomes: a report, neither an acceptance nor a task; the user decides it. Keep "you never add to `docs/KNOWN-ISSUES.md` yourself" and the sentence on removing a fixed issue's line.

**`claude/agents/amc-checker.md`**
- `:7-11`: the task names the kind, `full` or `recheck`, and the gate round r, and gives absolute paths (the model's `:5-6`). Drop the review policy, "You recommend: …" and the `readiness.md` reference.
- `:51-57` "Tag each note": the line becomes `- Tag each note by its severity:` with `[blocking]` and `[minor]` as the severity above defines them; a minor note is fixed too. Drop "recorded and deferred, not fixed now" and the defensive-purpose sentence. Keep `:58-59` (a given note keeps its id and tag) and everything from `:60`.

**`claude/agents/amc-writer.md`**
- `:10-11`: drop "and the project's review policy".
- `:47`: drop "The orchestrator triages it." The candidate-issue sentence ends at "or that it is unknown."; the next sentence follows it directly.
- `:47-49`: write to `docs/KNOWN-ISSUES.md` only when the task names the committed record of the user's decision. "(the user's decision, or a validated policy triage)" goes. The bullet then ends "Never act on it." as before.
- `:50-53`: each issue gets the standing its records give it: accepted or scheduled by the user, or resolved. An accepted issue is not fixed. Drop "deferred under the project's policy" and "a policy deferral is not the user's acceptance".

**`common/reference/stages/build.md`**
- `:10-11`: the sentence "When this changed the branch, run `session.md` → "Adoption check" parts 2 and 3 …" goes. Row 6 deletes that heading.
- `:18-19` (Markers): "`fixing` before a send-back, selected blocker-fix builder" becomes "`fixing` before a send-back or a fix builder".
- `:27-32` the `fixing` marker: from the model (`:25-32`), adapted: reuse a saved fix and its gate while unchanged; run a follow-up lap that is due instead of repeating the fix; carry the user's recorded decisions to leave a finding unfixed (a decision record each); otherwise a fresh builder with the open findings of the brief's last lap file and the gate's open notes, then step 4. Drop "authorized blocking-fix", "recorded deferrals" and "effective readiness".
- `:56` (plan `:54`) Report: "(a send-back, selected blocker-fix builder's too)" becomes "(a send-back or fix builder's too)". Keep the backticked line names `commits:`, `test:`, `checks:`, `permission:`, `unsettled:` unchanged; `AgentReplies` reads them.
- `:68-79` (plan `:69-75`) steps 5-6, from the model (`:69-79`): every finding is fixed, a fix goes to a fresh builder in the same worktree with the gate's open notes, then the gate again (a recheck), then the next lap within the laps left; past the limit, as `stage-common.md` → "Review lap" says. Merge once `stage-common.md` → "Review lap" step 8 says the review is done and the required checks pass. Keep "Preserve required behaviour with before/after evidence and existing tests" and `review-change`, `--reviewed`.
- `:89-90` "Phase branch first": "a selected blocker fix" becomes "a fix".
- Row 1 rewrites "Review lap" step 8 in the same wave; cite it by that name only.

**`claude/templates/project-agents.md:28-29`**: the list holds what the user decided to leave open, each with its decision record; not fixed until the user moves one into work. Drop "deferred under the project's recorded review policy or accepted by the user". Line 28 has no fixed record path; `:117-128` of the test needs "legacy" only on a line with one.

**`claude/tests/test_host_layer.py`**
- `AgentReplies` docstring `:149-150`: reword to say the agents' replies carry the evidence in the shape the shared procedures and checks read. No S1 term.
- Rename `test_the_checker_tags_each_note_under_the_one_policy` (`:179-183`) to `test_the_checker_tags_each_note_by_severity`. Keep its `G<r>-<n> [blocking|minor] …` line and `assertNotIn("legacy", text)`; replace the `release-readiness-v1` line with `assertIn("Tag each note by its severity:", text)`, `assertIn("breaks behaviour that worked", text)` unless your checker text words it otherwise (pin the words you wrote), and `assertNotIn("release-readiness-v1", text)`. That `assertNotIn` is the only S1 term allowed in the new name, docstring or assertions.
- `:155-164` (build Report lines) and `:166-177` (candidate issue parts) keep passing unedited.

**Leftover check** (last step, after the test): `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption" -- claude/agents/amc-builder.md claude/agents/amc-checker.md claude/agents/amc-writer.md common/reference/stages/build.md claude/templates/project-agents.md claude/tests/test_host_layer.py` returns only the `assertNotIn("release-readiness-v1", …)` line. Also `git grep -n -E "selected blocker|effective readiness|authorized" -- <those files>` returns nothing. A hit in another file goes in `unsettled:`. Run the spec's other `checks` with `TMPDIR` in the same folder.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` → `AgentReplies`: the builder's report lines against `build.md` → Report (`:155-164`), candidate issue parts (`:166-177`), the checker's tag line (`:179-183`, re-pinned here).
- `claude/tests/test_host_layer.py:117-128` ("legacy" on a fixed record path line in agents and templates); `:255-263` (`/tmp` line in every agent); `:265-269` (brevity line of `project-agents.md`). All stay true.
- `claude/tests/test_host_layer.py` → `References` (`:54`) and `common/tests/test_common_layer.py` → `References` (`:76`): every `` `<file>.md` → "<heading>" `` resolves. Removing the `readiness.md` and "Adoption check" references adds none to a removed heading.
- `common/tests/test_deliverables.py:140`: reads `project-agents.md` to check the guidance block survives; unaffected.
- No test names the `fixing` marker, the build Report's send-back words or `KNOWN-ISSUES` in these files; `claude/tests/test_usage.py` names the agents only as labels.

## New names

none
