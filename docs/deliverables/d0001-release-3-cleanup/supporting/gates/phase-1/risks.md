---
type: log
summary: Pre-review gate of phase-1/risks: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): no blocking note. All five minor notes, G1-1 to G1-5, go to a fresh scout and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed.

I re-ran the evidence for every answer, the medium and low ones first. Most of it holds, and none of the five problems I found blocks the plan stage. All five are minor, and the owner's recorded decision on this deliverable is to fix minor notes as well.

**Checked and holding**
- **Frontmatter:** `questions_for` and `checked_with` match the task. The counts (0 high, 2 medium, 3 low) match the sections.
- **7, build pause:** `~/Projects/amc/amc.json` has `stops: [plan, merge]`. `build.md` → `## Waves` pauses after a wave only "With `wave` in `stops`".
- **7, Codex lines:** all still present.
  - `amc_run.py:813, 850` read `status['review_policy']`.
  - `test_iteration.py:601` uses `check.REVIEW_ROOT`.
  - `amc_policy_adoption.py:15, 38, 136` call `check.readiness_policy`.
  - `test_review_sessions.py:174` does the same.
  - `test_review_readiness.py:30-34` still carries the older triage fields.
- **7, which test breaks:** `codex/tests/test_review_policy.py:268-278` writes `authorizations`, `split` and `source_revision`, then calls `review.verify_lap` and `prior_lap`. `verify_lap` (`codex/scripts/amc_review.py:338-339`) calls `core.validate_review_scope`, which `amc_check.py:620-627` handles today. I take it from the plan, not from reading the post-S11 code, that this fails once S11 lands.
- **7, file sharing:** waves 1 and 2 share no file, going by the plan's brief table.
- **6, line counts:** all five match: 1759, 269, 518, 1338, 519.
- **6, splitting brief 6:** "no extra handoff" follows from the plan. Brief 2's `readiness_adoption` and `POLICY_PATH` forwards exist before both halves. Codex switches to them in handoff 1, which sits before wave 2. The plan's wave-4 handoff worry applies only without those names. Level medium follows.
- **9:** `claude/AGENTS.md:110` has the 2026-11-01 header on 2.1.316 / 0.165.0, and line 143 (the `summary.md` write guard) is 2026-11-02 on the same versions. Both are older than `questions_for`. Low follows. `claude --version` gives 2.1.330 and `codex --version` gives 0.167.2, matching `checked_with`. `~/Projects/amc-probes` exists.
- **Leftover-check line numbers:** `claude/AGENTS.md` lines 37, 53, 54, 180, 197, 198 and 311 hit, as does `docs/GLOSSARY.md:18`. `codex/README.md:173, 209` name `amc_audit.py`, a different file, and `codex/skills/status/SKILL.md:24` also names it.
- **Residue named in the report:** `docs/KNOWN-ISSUES.md:22, 28, 32` and `docs/BACKLOG.md:1439` name `amc_readiness.py`.
- **Unchecked items:** the report marks Codex's limit, the suites and build times as unchecked. I did not re-run `backlog.py check` ("61 entries, 0 errors") because the task said not to.
- **"None" answers (1, 3, 5, 8):** each names what was inspected, and the inspection supports "none". I did not re-run the `command -v` check in 5, only the two version commands.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/risks.md:117 — The leftover check says a `git grep` of `restart.py`, `audit.py` and their tests finds `claude/tests/test_host_layer.py:215`. It does not (evidence: reproduced). Line 215 is `for folder in [..., "demo"]`, which names neither tool. The real hits are the `claude/AGENTS.md` lines the report lists, `docs/BACKLOG.md:909` (`test_restart.py`) and `docs/GLOSSARY.md:18`. Consequence: the section's "this matches the plan's list for brief 1" rests on a wrong hit. The plan does list that line for brief 1, but by the `"demo"` scan. Origin: new in this work. — Say that `test_host_layer.py:215` and the root `AGENTS.md` lines 23 and 146 ("demo tools") come from the plan's list, not from the grep. Give `docs/BACKLOG.md:909` as the grep's BACKLOG hit.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/risks.md:62-63 — The report says brief 6 re-points "five `docs/BACKLOG.md` Touches lines". The plan says brief 6 re-points the `amc_readiness.py` lines of B20, B21 and B22 and three B3 items, and "B4 stays". In `BACKLOG.md` those are lines 796, 824 and 852 (B20, B21, B22) and 128 (B3), four lines, and B4's line 189 stays (evidence: reproduced). Brief 1 drops the other B20 and B21 items. Consequence: the size evidence for brief 6 is overstated by one line and does not match the plan. Origin: new in this work. — Say four lines (B3, B20, B21, B22), or name the fifth.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/risks.md:90 — The mitigation says "take the plan's option (a): add `wave` to `stops`". It treats a settings change as decided. The plan puts it to the owner at the plan's stop (option a recommended, option b keep `stops` and stop by hand), and a settings change is the owner's decision. Consequence: the writer applying mitigations may edit `amc.json` before the owner has chosen. Origin: new in this work. — Word it as a recommendation: "recommend option (a); the owner chooses between (a) and (b) at the plan's stop". Also state the fallback if the owner chooses (b).
G1-4 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/risks.md:30-32 — The report says "I did not read that limit" for Codex's usage limit and mitigates with "Read Codex's limit before the handoff and before the review laps". An agent can look the limit up (the `usage` command and Codex's session files, `claude/AGENTS.md` "Codex sessions"), and RULE-32's usage gate already does it before each batch. Consequence: the fact stays unchecked, and the mitigation leaves a lookup open without saying who does it. Origin: new in this work. — Read the reading and put it in the evidence, or mark it unchecked and say the usage gate covers it, with no mitigation line assigning a read.
G1-5 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/risks.md:71-74, 121-122 — The mitigation's final `git grep` expects only `docs/KNOWN-ISSUES.md`, B44's prose and records to remain, and the leftover section lists only `KNOWN-ISSUES.md:22, 28, 32` and `BACKLOG.md:1439` as residue. After brief 6, `docs/BACKLOG.md:189` (B4's Touches line `common/scripts/amc_readiness.py → effective; known_issue; policy`) still names `amc_readiness.py`, because the plan says "B4 stays" (evidence: code path, plan "S22 and S35" last-but-one bullet and `BACKLOG.md:189`). The stated grep scope (`common`, `claude`, `codex`, `tools`, guides) also leaves out `docs/`, where all the named residue sits. Consequence: a later leftover grep that expects only the listed residue will misread B4's line as a leftover. Origin: new in this work. — Add `docs/BACKLOG.md:189` (B4) to the residue, and put `docs/` in the grep's scope or say it is excluded.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): pass. All five notes of round 1 are reported settled and no new note is raised; none is open, deferred or accepted. The checker says what it did not recheck (root `AGENTS.md` line 23, `docs/GLOSSARY.md:18`, and the usage gate's `ok` reading).

All five round-1 notes are settled by the diff, and I found no new note.

- G1-1: the leftover section now gives `docs/BACKLOG.md:909` (`test_restart.py`) and `docs/GLOSSARY.md:18` as grep hits. It says `test_host_layer.py:215` and root `AGENTS.md` lines 23 and 146 come from the plan's list, not the grep. I confirmed `BACKLOG.md:909` is `claude/tests/test_restart.py` and root `AGENTS.md:146` reads "demo tools". I did not recheck line 23 or `GLOSSARY.md:18`.
- G1-2: the text now says four lines (B3, B20, B21, B22) at 128, 796, 824 and 852, with B4's line 189 staying. A `git grep` of `amc_readiness` in `docs/BACKLOG.md` shows exactly those lines, plus 189 and 1439.
- G1-3: the text now recommends option (a) and leaves the choice to the owner at the plan's stop, with no one editing `amc.json` before then. It gives the fallback under (b): stop the build by hand after wave 1 merges. The plan (lines 233 and 241) offers (a) and (b) as written.
- G1-4: the "did not read" line is gone. The evidence now holds the usage gate's snapshot (`budget --codex-laps 1` printed `ok`), and the mitigation assigns no read, pointing to RULE-32's gate instead. I did not rerun the command or check the `ok` reading.
- G1-5: the residue list and the final grep's scope now include `docs/` outside `docs/supporting`, and B4's line 189 is in both. The current `docs/` grep also hits `docs/GLOSSARY.md:17`, which is not listed as residue. The plan (lines 135 and 155) applies that change at the plan's approval, so it will not remain after brief 6.

read: diff

pass
