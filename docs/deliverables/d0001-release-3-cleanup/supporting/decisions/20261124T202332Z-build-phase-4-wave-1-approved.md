---
type: log
summary: build-phase-4-wave-1-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 1 of phase 4 is merged into the phase branch. The review texts no longer describe a continued reviewer session or a fallback reviewer, and starting a deliverable no longer takes the controller flock (the run lock stays). Readiness: each change used 1 of 5 review laps, and Codex's verdict was ready with no findings, so nothing was fixed after review and nothing is unreviewed. Each gate's first checker read only part of what it had to, so it was redone with a full read, which passed with no note. Removing the flock was put to you at the plan stop and approved there. Continue to wave 2, writing Codex handoff 1?

Approval brief (a fresh read-only writer, sonnet/medium, at 1f001072), word for word:

Approval brief: phase 4, wave 1 of d0001, branch amc/d0001/phase-4 at 1f001072. Both briefs are merged and ready. Nothing is open.

**Built, and why**
- Brief 1, "Remove continuation and fallback from the review texts" (change e5213c5c, merged 033f64db; 7 files, +10/-40).
  - Goal: cut the Codex-only continuation paragraph, the fallback route and the "review fallback" settings question from the shared texts, and pin the removal with one test word.
  - What changed:
    - `stage-common.md` "Review lap" now opens with the lap-3 sentence alone, and step 1 drops the fallback, route and vendor-switch sentences.
    - The three review templates keep only "Report missing necessary context instead of guessing."
    - `settings.md` loses "review fallback; " and the Review fallback item, leaving four ticks.
    - `AGENTS.md` now says the Claude edition reviews each lap with a fresh Codex session and no other reviewer, and that the Codex edition's route is its own.
    - `"continued reviewer session"` is added to the `gone` tuple in `test_common_layer.py`.
  - Non-goals: no script, no `codex/` file, no `review_fallback` in scripts or `common/defaults.json` (those go in wave 3), and no step or heading change (brief:16-20, 54-55).
- Brief 2, "Drop the controller lock from the deliverable start" (change 4ecbc395, merged 3e72e0ae; 2 files, +27/-18).
  - Goal: `Lifecycle.locked` in `common/scripts/amc_context.py` takes no `controller` parameter and no `.git/amc-controller.lock` flock. `import fcntl` goes. The run lock stays. `start` calls `self.locked()`.
  - Two new tests in `common/tests/test_deliverables.py`. A start succeeds with `id == 'd0001'` while another open file holds the controller flock. A start with `amc-run.lock` present raises `ContextError` ("Project run lock is held") and the file stays.
  - Non-goals: `start`'s and `boundary`'s `controller` parameter and `controller_pid` stay, and nothing under `codex/` changes (brief:42-46).

**Decisions**
- Plan (`plan.md:43-66`): only Codex takes the controller flock, around its whole controller, and starts a deliverable with `controller=True` inside it. Codex can stop passing `controller=True` only once the flock is gone, so the plan removes it first, in wave 1.
- The plan states that removing the flock is its own choice. It goes beyond the spec's words, and no Decision names it. The plan pulls it forward from phase 5's floors, and the plan stop was meant to put it to the owner (`plan.md:53-55`).
- From this merge until phase 5 removes `Lifecycle`, `start`, `recover` and `resolve_boundary` take no flock. All three keep the run lock (`plan.md:56-61`). A Codex controller between stages and a Claude start in another process are no longer kept apart. That needs both editions on one project at once, which phase 5 removes.
- If the owner had declined, row 2 would have moved after Codex's change. The record I read does not show the owner's answer at the plan stop, and I did not search for it.
- Left for wave 4 (brief 2:42-44, `plan.md:192`): `start`'s `controller` parameter, `boundary`'s, `controller_pid` and `self.boundary(current, controller)`. These go after Codex drops `controller=True`.
- Spec (`spec.md` → `## Decisions`, "Reviewer"): the Claude edition keeps a fresh Codex reviewer each lap and no fallback. Brief 1 follows that.
- Review policy: release-readiness-v1, with the owner's standing word that every finding is fixed before merge (spec → "This deliverable's review policy").

**Checks that ran** (all passed; orchestrator, in each change's worktree under `.git/amc-worktrees/d0001/`, with `TMPDIR` under `~/Projects/amc-probes/`; gate records at line 13 of each file)
- Brief 1's `test`: `python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check`.
- Brief 2's `test`: the same, plus `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`, so the Codex suite ran too (gate file 2, line 13).
- Both: `amc_check.py diff <brief> --base amc/d0001/phase-4 --repo <worktree>` returned ok.
- The review outcomes also record the spec's five checks passing. I did not read what they are.
- I ran nothing myself. I read the records and the merge diff stats only.

**Review**
- Gate, brief 1: round 1 was incomplete (the checker read the touched files only through grep and partial reads). Round 2 was a full read and passed with no note. Send-backs 0 of 2 (gate file 1:8-55).
- Gate, brief 2: round 1 was incomplete (the checker did not open the spec's `## Decisions`). Round 2 was a full read and passed with no note. Send-backs 0 of 2 (gate file 2:8-44).
- Codex lap 1 for each: verdict ready, findings none, open findings none. Laps used: 1 of 5 for each. Reviewers: session 01a20f1c… for brief 1 and 01a20f1d… for brief 2, model gpt-6-astra, effort xhigh (`lap-1.md:1-15`, Outcome sections).
- No fix was made, so no fix went unreviewed. No triage record was written and `docs/KNOWN-ISSUES.md` gained nothing.

**Limitations, deferred or accepted issues**
- None deferred or accepted.
- Known and planned: brief 1 leaves the `review_fallback` setting in scripts and `common/defaults.json` until wave 3. It also leaves `SessionMetadata` lines in `test_common_layer.py` and `AGENTS.md:227` (phase 5's).
- Brief 2's run-lock test also passed before the change. That is intended, since it pins behaviour the change keeps.
- Commit 1f001072 added 2 lines to `docs/supporting/amc-notes.md`. I did not read them.

**What approving permits**
- Wave 2 is row 3 alone: "Write Codex handoff 1" at `phase-4/codex-handoff-1.md`. It describes common as wave 1 leaves it (`plan.md:197-222`). Wave 3 (row 4, the check script and defaults) follows only after Codex has worked from the handoff (`plan.md:197-199`).
- Between waves: Codex must do its matching changes in `codex/`, and the wave-3 start condition must be checked. The handoff says Codex runs the start condition's commands before it writes. If one fails, Codex does not start and says so.
- Waves 3 and 4 are outside this approval.

candidate issue: none
proposal: none
amc note: none

**Options:** Continue (Recommended) — Wave 1 is recorded as approved and this run ends. You clear context, and the next /amc:pbbm starts wave 2: writing Codex handoff 1. | Stop — Nothing is approved. A handoff note is committed and the run stops; the next /amc:pbbm asks this again.

**Answer:** Continue (Recommended)
