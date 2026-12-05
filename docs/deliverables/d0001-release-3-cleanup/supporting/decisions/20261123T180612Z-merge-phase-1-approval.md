---
type: log
summary: merge-phase-1-approval: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Merge phase 1 of d0001 (`unused-code`) into `main`, by a local merge?

Readiness: Codex reviewed every change of the phase in the build stage, one lap each, plus a second lap for the two changes fixed after they merged (C12, C13). Every raw verdict was ready, effective readiness is ready, and no lap went past the limit of 5. The corrections to the briefs' own text (RULE-16 small corrections) passed only the checker. The closeout has no Codex lap, because the merge stage has none. Its gate passed in round 4: round 1 incomplete (2 of 61 entries read), round 2 a full read with 2 minor notes, round 3 a recheck with 1 new minor note, round 4 pass. Send-backs: 2 of 2. Every note is fixed.

Checks on the phase branch at `c3a95632` (the closeout's commit; only records came after) all pass: common 158 tests OK, claude 67 OK, tools 33 OK, `claude plugin validate claude` passed with warnings (1 warning, 1 plugin directory warning), `backlog.py check` 61 entries with 0 errors, and the Codex suite 299 tests OK (158 s). `issues --base main`: ok.

Limitations: nothing is deferred under the policy, nothing was accepted by you individually, and the known issues list gains nothing. Left as it is after your "Continue" at the wave stops:
- `deliverable-resolve` on the Claude host refuses with no next step (C14), as the plan orders.
- 56 of the 64 known-issues lines name an older-field record, so a later edit of one fails the check until phase `backlog-and-records`.
- Backlog B3, B4 and B44 and three known-issues lines still name the deleted `amc_readiness.py`.
- A stale line number in the plan and the wave 4 brief, for a file that no longer exists.

One doubt is left as it is: closeout line 122 says the `issues` check is not shown run. It ran after the closeout was written, in each gate round, and printed `ok` every time.

Settings: the plan leaves the choice to you, at this merge, of whether `wave` leaves `stops` (`amc.json`: plan, wave, merge). Approving does not change it, so phase 2's build would also stop after every wave. `/amc:settings` changes it.

Merge: `local`. `main` (`33a2c68c`) is the branch's merge base. The branch changes 102 files (+6,423/−2,335), 25 of them outside `docs/` (+612/−2,314). The review-policy record is the same on both. No mitigation applies at this stage. The closeout is on the progress page: `docs/deliverables/d0001-release-3-cleanup/phase-1/closeout.md`.

Approving records your answer and merges `amc/d0001/phase-1` into `main` with `--no-ff` ("merge phase 1: approved by user") in the fresh context. Phase 2's plan stage (`charter`) follows. Declining changes nothing.

The approval brief, word for word:

**Approval brief: merge phase 1 (`unused-code`) of d0001 into `main`**
Source: closeout = `<D>/phase-1/closeout.md`; D = `~/Projects/amc/docs/deliverables/d0001-release-3-cleanup`.

**Goals and non-goals of the phase**
- Goal: remove unused code (B20), leftovers of removed features (B21) and the `review` bypass (B23), plus the demo tools and every line naming them. Source: `<D>/spec.md` → `## Phases`, `unused-code`.
- Release goal: a clean and lean AMC. Source: `spec.md` → `## Goals`.
- Not in this phase: the lean charter, the deferral machinery, Codex-only review code, one reader per record, the procedure text, and the backlog tool and records. These are later phases. Source: `spec.md` → `## Phases`.
- Non-goals of the release: B13, B11, compatibility with earlier releases, thinning the records. Source: `spec.md` → `## Non-goals`.

**The work approved (what merging brings into `main`)**
- Merging brings 102 files (+6,423 / -2,335 lines). Outside `docs/` it is 25 files (+612 / -2,314). `main` (`33a2c68c`) is the merge base. Source: `git diff --stat main HEAD`.
- Brief 1, demo tools: deletes `claude/demo/restart.py`, `claude/demo/audit.py` and their two tests, and the lines naming them. Source: closeout 15.
- Brief 2, Codex handoff 1: adds `POLICY_PATH` and `readiness_adoption` (removes nothing), writes `codex-handoff-1.md`, repairs one stage test. Source: closeout 23.
- Brief 3, host code: removes `cli_version` from `codex-meta`, the hidden path options of `usage`/`budget`/`codex-meta`, and `resolve_deliverable_boundary`. Source: closeout 36.
- Brief 4, review bypass: `review` always checks the ledger and admission. Removes the `deliverables` subcommand, `context --deliverable`, the three review reviewer/session options, and four saved-scope keys. Source: closeout 45.
- Brief 5, leftovers: removes status's `review_policy` key, `REVIEW_ROOT`, the settlements reading and `OLDER`. Source: closeout 54.
- Brief 6, committed checks: four copies become one `committed()`; error texts kept; 7 new tests. Source: closeout 63.
- Brief 7: `amc_readiness.py` is deleted and moved into `amc_check.py`; four functions renamed `readiness_*`. Source: closeout 76.
- The Codex side (handoff 1) is already on the branch in `5017ddc6`. Source: closeout 30.

**Important decisions (the owner's, with what each permitted)**
- Every minor finding is fixed now. This is why no minor is deferred. Source: `<D>/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`.
- No compatibility with earlier releases. It permits removing old record shapes. Source: closeout 92.
- "Remove all demo logic". It became spec Change 4; the three notes citing a past demo run stay. Source: closeout 99.
- The two tidy-ups (S22, S35) are both built in this phase. The owner asked not to be left with leftover code. Source: closeout 97.
- Stop after every wave: `stops: [plan, wave, merge]`. Source: closeout 100.
- Plan approved with S12's consequence disclosed. Source: closeout 102.
- Repair the failing common test inside the handoff brief. Source: closeout 103.
- "Finish the reading" after two half-read gate rounds. Source: closeout 104.
- "Let's stick to the plan" on the fourth committed check. Source: closeout 105.
- Waves 1 to 5 each approved with "Continue (Recommended)". Source: closeout 106.
- Open for this merge stop: whether `wave` leaves `stops`, and whether the stop after every wave stays for later phases. Source: closeout 108.

**The exact checks**
- On `c3a95632`, run by the session, all exit 0. Source: the task's facts, not a record I could open.
  - common 158 tests OK, claude 67 OK, tools 33 OK.
  - `claude plugin validate claude`: passed with 1 warning and 1 plugin directory warning.
  - `backlog.py check`: 61 entries, 0 errors.
- The Codex suite is running; the session reports it. I state no result.
- The closeout (line 9) quotes the Codex suite at 299 tests as of wave 5. That is an older reading, not the one running now.
- Closeout gate: round 4 passed; it ran `frontmatter`, `caps` and `issues --base main`. Source: `<D>/supporting/gates/phase-1/closeout.md`, Round 4.
- `docs/KNOWN-ISSUES.md` is unchanged against `main`; `issues --base main` prints `ok` (task facts).

**Mitigations**
- No risk check runs at the merge stop, so none was applied here.
- Earlier mitigations, already applied to the spec and plan: size and time (brief 6 split in two, leftover searches added) and shared resources (Codex's start condition put in handoff 1, stop after each wave). Source: closeout 83, 88.

**Policy-deferred limitations and accepted risks**
- Policy-deferred: none. Source: closeout 11.
- Accepted by the owner: none. Source: closeout 11.
- Left as it is after the owner chose "Continue". This is not deferral and not acceptance (closeout 11).
  - C14, wave 2. `deliverable-resolve` through the Claude host now refuses with "Host lacks resolve_deliverable_boundary". It no longer names `/amc:pbbm`. `host-claude.md` still says to settle through the build. Practical effect: a user hitting the refusal gets no next step. The spec's `reviewer-and-deliverables` phase removes host takeover. Source: closeout 41.
  - S12, wave 3. A check that reads one of 27 committed triage records with older-field rows now refuses it. 56 of 64 known-issues lines name such a record. The `issues` check flags them only if a line is new or edited, and no brief does that. Practical effect: editing any such line later fails until `backlog-and-records` fixes them. Source: closeout 59.
  - Wave 3: the one saved settlements file is no longer read. Source: closeout 59.
  - Wave 4: the plan and brief cite `amc_readiness.py` line 61 for a check that sits at 62. The file is deleted, so the effect is none. Source: closeout 72.
  - Wave 5: B3, B4 and B44 in the backlog, and three known-issues lines, still name the deleted `amc_readiness.py`. The checks pass. Practical effect: stale locations until `backlog-and-records`. Source: closeout 81, 120.
- Consequences the plan ordered and the owner was told of (wave 2: `review` now refuses a lap outside a ledger, and refuses a saved lap scope with the old keys as an invalid budget). Source: closeout 50.

**Review coverage and laps used**
- Spec: 3 laps. Plan: 3. Briefs: 2. Each wave's brief: 1, except the wave 1 handoff brief and the wave 2 host-code brief (2 each). Limit 5, none extra. Source: closeout 127.
- Each wave's build was reviewed by a Codex lap 1 (all ready); waves 1 and 2 also had a lap 2 (ready). Source: closeout 17, 28, 29, 38.
- Gate attempts beyond the automatic ones, both by the owner's answer: wave 1 handoff brief round 3 and the wave 4 brief extra attempt. Source: closeout 128.
- The closeout had no Codex lap, because the merge stage has none. Its gate ran 4 rounds with 2 of 2 send-backs. Round 1 was incomplete (2 of 61 entries read). Round 2 was a full read, no blocking note, 2 minor notes. Round 3: both resolved, 1 new minor (G3-1). Round 4: pass, no new note. Every note is fixed. Source: gate record lines 8-112.
- Known issues added by the phase: none; `KNOWN-ISSUES.md` and `PROPOSALS.md` are unchanged. Source: closeout 119.

**What approving permits, and what it does not**
- Permits: the local merge of the phase branch into `main` (spec `merge: local`). Nothing on `main` is missing from the branch.
- It does not start phase 2 (`charter`). That needs its own plan.
- It does not accept or defer any finding or limitation; the "Left as it is" items stay open for later phases.
- It does not change `stops`, unless the owner says so at this stop (closeout 108).
- It does not decide the Codex suite result; that comes with the session's question.
- It does not give the `amc:spec` line for `common/demo/rough-idea.md` (closeout 108).

doubt: closeout 11 says 56 of 64 `KNOWN-ISSUES.md` lines name an older-field record. The file has 118 lines now. I did not recount the 64 or the 56; they come from the plan's S12 row, which I read only through the closeout and the gate's quote.
doubt: closeout 9, "Codex suite passes (299 tests)" and "no input shows a check run after that". The session's fresh runs cover the other five checks. The Codex rerun is pending.
doubt: closeout 30, "Codex kept three optional review attributes; whether it later dropped them the inputs do not show". I did not check `codex/`.
doubt: closeout 122 says the `issues --base main` command is not shown run. The gate's round 4 and the session's facts show it passed (`ok`), so line 122 is now only stale.

candidate issue: none

(The four doubts, as the session checked them: 56 of 64 recounted and confirmed (15 records); the Codex suite ran at `c3a95632`, 299 OK; `5017ddc6` is the only commit on the branch that touches `codex/`, so the attributes stand; line 122 is left as above. Recorded in `supporting/issue-candidates.md`, last block.)

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
