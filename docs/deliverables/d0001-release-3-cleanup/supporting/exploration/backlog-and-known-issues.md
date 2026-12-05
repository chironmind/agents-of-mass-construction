---
type: log
summary: Exploration for d0001's intake - every open backlog entry and known-issues line classified against the cleanup.
---

> Written during intake on 2026-11-22, before the owner's answers. Where it differs from `../intake.md`, the intake record decides.

# Backlog and known issues, for the release-3 cleanup

Read: `docs/BACKLOG.md` (61 entries), `docs/KNOWN-ISSUES.md` (64 lines), the entry template, both
PROPOSALS files, `pass-2-scripts.md`, `pass-2-texts.md`, `tools/backlog.py`, and the d0001 intake
record. I checked the code only for the claims below (S1, S6-S12, S15, S28, S34 are all still in
the code; `review.schema.json` still says "One or two sentences."; the Codex checker has no
weakened-test line). "Items 1-6" are the cleanup items in the brief. D1-D3 are the intake's
decisions: D1 minors are fixed (item 2), D2 one deliverable at a time and no host switch partway
(item 4), D3 continuity and fallback leave common (item 3).

## 1. Open entries (50)

Kind: **Rm** removes code or text · **Sh** shrinks what agents read or what a run spends · **Df**
fixes a defect seen in a real run · **Ft** adds a feature, check or setting · **Hk** housekeeping · **Id** idea.

| Id | Title | Prio, status | Kind | Lines | Cleanup effect | Recommendation |
|---|---|---|---|---|---|---|
| B9 | Minor findings by context | Next, paused | Rm text | ~22 edits | conflicts: item 2 rewrites the same 22 places the other way | moot (D1): replaced by "minors are fixed" |
| B10 | Status: Git reads once, smaller compact form | Next, approved (step 0 only; Codex lap never ran) | Sh (compact ~40% smaller) + Ft (tree cache) | its revision is S7, S29, S33-symlink, S36 | easier: same functions as steps 1, 4, 6, 9 | R3: compact trim and the revision items; cache only if re-measured (owner) |
| B11 | A clear after each wave, what the session says | Next, approved (step 0 only) | Sh (project-a, F13) + Ft (new "Telling the user") | + text | conflicts with item 6 (same sections) | keep; re-plan after R3 (T4's dead bullet can go now) |
| B12 | Hand-ins 9b: each subagent its slice | Next, open | Sh (S12: 65% of plan/spec reading is in briefs) + Ft (hand-in writer) | + code | easier with B29 or item 6 | keep; its T11 (one line) nearly free in R3 |
| B13 | Reviewer kept across laps, same-vendor reviewer, inputs | Next, open | Ft | + ; item 3 moves ~178-208 out of common | conflicts with item 3 | keep, re-scope at D3 (owner) |
| B14 | Lap rules | Next, open | Df (project-a: 7 laps, S6) + Ft | + text | easier after D1 | keep |
| B15 | Refused brief names, optional interrogation | Next, open | Ft (S8 check, S9 step) | + | unaffected; S9 overlaps B58's summary section | keep; S9 could join B58 |
| B16 | Run boundaries | Next, open | Df (owner's laptop and /tmp; cross-vendor launch 11-15) | + few | unaffected | keep |
| B17 | One charter sitting | Next, open | Rm/Hk charter | ± | moot as written if item 6 rewrites the charter | R3 if item 6 (it becomes the sitting); else keep |
| B19 | Shell text | Later, open | Sh (project-a: commands $27.1, cat $14.7) | unknown | unaffected | keep |
| B20 | Unused script code | Later, open | Rm | −37 | is step 1 | **R3** |
| B21 | Leftovers after group 4 | Later, open | Rm | −34 | S10, S12 moot if readiness goes; S11 is item 3's | **R3** (what items 2-3 leave) |
| B22 | Merge duplicated readers | Later, open | Rm (+ page `when` fix, S26) | −90 to −110 | is step 4; readiness parts moot under item 2 | **R3**, after items 2-4 |
| B23 | Close the bypass in `review` | Later, open | Rm (a branch) | ~0 + git test fixture | easier: no adopted-policy fixture after D1 | **R3**; clears known issue L4-1 |
| B24 | A start is one commit | Later, open | Rm | −170 + tests | is item 4 | **R3**; owner chose "Drop it, close group 10" (11-20); Codex adapts by handoff |
| B25 | Index guards | Later, open | Rm | −45 | is item 4 | R3 if D2 |
| B26 | Usage by deliverable | Later, open | Rm | −55 | is item 4 | R3 if D2 |
| B27 | Small text fixes (14 T items) | Later, open | Rm/Hk text | small − | T20, T21, T27, T28, T29 moot under items 2-4 | **R3**: T5-T7, T10, T12, T13, T15, T31 |
| B28 | Step-8 tidy list, D5's record | Later, open | Hk | touches unknown | its R3 L2-1, L2-3 and "the list" are the known-issues sweep | R3 inside the sweep, or moot (inferred) |
| B29 | Split stage-common, host-claude by use | Later, open | Sh (~30k of 115k chars a build wave reads) | ±0, text moves | same lines as item 6 | R3 if item 6; else keep |
| B30 | Release re-check, newer tool versions | Next, open | Hk | small | unaffected | keep (or with B32) |
| B31 | Every hard-coded value configurable | Later, open | Id/Ft | + | against "lean" | drop: no incident, more settings |
| B32 | Trim the risk questions | Later, open | Sh (drop 3, merge 2) + Ft (version check) | − text, + check | same file as item 6 | R3 trim if item 6 and one project's data is enough; no new check |
| B33 | Dense agent-only format | Later, open | Id | unmeasured | unaffected | drop (or keep behind B12) |
| B34 | `claude plugin eval` suites | Later, open | Ft | + files | unaffected | drop: entry says no rule needs them |
| B35 | SessionStart hook on /clear | Later, open | Ft | + | unaffected | drop: entry says closing lines already name the next command |
| B36 | Lower effort for routine roles | Later, open | Sh (reasoning ~46% of project-a output) | settings | unaffected | keep (needs a measurement) |
| B39 | What a full round reads | Next, open | Df (project-a 11-08 to 11-11, 4 rounds) | + | unaffected | keep |
| B40 | Gate time limits, commands still running | Next, open | Df (project-a waves 16, 24) | + | unaffected | keep |
| B41 | Brace globs, same-wave dependencies | Next, open | Df (project-a phase 1, 18 rows) | + small | unaffected | keep |
| B42 | Pinning tests | Next, open | Df (project-a 11-10, 11-12) | + | unaffected | keep |
| B43 | Approved plan at its cap | Next, open | Df (project-a 11-10, 11-11) | + | unaffected | keep |
| B44 | Known-issue lines `issues` accepts | Next, open | Df (project-a merges, phases 1-3) | + | conflicts: item 2 changes `issue_provenance` and the rules it adds to | keep; re-check after item 2 (part may be moot, inferred) |
| B45 | Merge: CI, check results, PR body | Next, open | Df (project-a PR #19 merged on red CI) | + | unaffected | keep |
| B46 | More than 20 subagents | Next, open | Df (project-a 25-brief phase) | + small | unaffected | keep |
| B47 | Worktree commands that `cd` | Next, open | Df (project-a 11-11) | + small | unaffected | keep |
| B48 | Checker notes outside the change | Later, open | Df (project-a 11-07, 11-11) | + | easier after D1 (premise "minor notes are deferred") | keep |
| B49 | Stale risk report | Later, open | Df (project-a phase 1) | + | unaffected | keep |
| B50 | Spec revision mid-phase | Later, open | Df (project-a 11-10) | + | unaffected | keep |
| B51 | Lock label, stale handoff note | Later, open | Df (project-a 11-10, 11-11) | + small | easier: B22's S27 rewrites the lock writer | keep (could ride with B22) |
| B52 | Defect the approval writer reports | Later, open | Df (project-a 11-10) | + | unaffected | keep |
| B53 | Known-issue fixes, checks reading the list | Later, open | Df (project-a 11-10, 11-11) | + | partly moot after item 2 (inferred) | keep; re-check after item 2 |
| B54 | The builder's `unsettled:` line | Later, open | Df (project-a 11-11) | + | unaffected | keep |
| B55 | Design save: `support.js` | Later, open | Df (project-a 11-07) | ± | unaffected | keep |
| B56 | Remote Control after a clearing approval | Later, open | Df (project-a 11-10) | ±1 | unaffected (B11's section) | keep |
| B57 | Quoted frontmatter values | Later, open | Df (project-p 11-10) | +~3 | unaffected | keep |
| B58 | Project list, plan summaries | Next, open | Ft | + | conflicts: `_proposals` shares S26's reader; RULE-24 | keep (next deliverable) |
| B59 | The Codex edition builds with AMC | Next, open | Hk (Codex) | unknown | unaffected | keep |
| B60 | Overlap tracking, release line in the process | Next, open | Ft | + | unaffected | keep (owner) |
| B61 | A brief built by the other vendor | Next, open | Ft | + | touches the review laps item 3 changes | keep |

## 2. Totals and a release-3 set

- **R3: 13** — unconditional 6 (B20, B21, B22, B23, B24, B27); conditional 7 (B10 owner, B25 and
  B26 on D2, B28 on D1, B17, B29 and B32 on item 6). **Moot: 1** (B9, on D1). **Keep: 32.**
  **Drop: 4** (B31, B33, B34, B35).
- Script lines the R3 entries name: about −430 to −450 (B20, B21, B22, B24, B25, B26), plus about
  300 test lines for item 4. Items 2 and 3 are not entries; their size is measured at planning.
- Real-run defects with tiny fixes but not on cleanup lines: B41 (one template sentence), B57
  (~3 lines). Out of the set unless the owner adds them.

Proposed order (my judgement: it differs from the intake brief, which merges readers before
removing features; S22, S24 and S25 sit partly in code items 2 and 4 delete):

1. B20 and B23. No decision needed.
2. Item 2 (D1): the policy machinery goes. B9 closes, and B21's S10 and S12 go with it.
3. Item 4 (D2): B24 (already chosen), then B25, B26 and the takeover hooks. Codex adapts
   `Controller.recover` from a handoff note.
4. Item 3 (D3): Codex moves the provenance, then Claude deletes the branches in common. B21's S11 goes with it.
5. B22 and S35 on what is left, then B10's compact trim with S36.
6. B27's remaining text fixes, and B12's T11 line.
7. If item 6: B17 (the charter at one sitting), B29, and B32's trim.
8. Last, the known-issues sweep, with B28 inside it. It comes last because items 2-4 make 37
   lines vanish.

## 3. Entries against the test

- **Machinery with no named incident:** B31, B33, B34 and B35 (from the PROPOSALS files, words
  "none recorded"). B36 (unmeasured). B15's S9 interrogation (owner's ask F23, no incident). B32's
  new version check. B12's new hand-in writer (the cost is measured, the script is new). B60 (its
  incident is this repo's overlaps, not a project run). B61 (the owner's design; B58 is to supply
  its evidence).
- **Entries that contradict each other:**
  - B9 against B44, B48 and B53, which assume deferral.
  - B58 keeps touches and overlap checks as repo tooling. B60 asks that again for the process
    (the entry says so).
  - B15's S9 and B58's "Decisions this plan made without you" are two routes to the same aim.
  - One cleanup is split over four entries: S7 is in both B10 and B20, S29 is in B10 rather than
    B22, and S33 is split between B10 and B25.
  - B17 waits for wordings from B9, B11 and B13-B15. Item 6 would rewrite the charter first.
- **Entries that contradict the owner's words above:**
  - B9 ("the AI decides") and B28's D5 ("stay in the known-issues list as minor") both go against
    "Minor issues are supposed to be fixed".
  - B13's own quotes (F21, D1: "keep a reviewer session alive") go against item 3, unless
    continuity stays for the Codex edition only.
  - B31 goes against "clean and lean".
- **Data bent to fit the tool:** B7 is closed, but its priority moved from Known gap to Next
  "only because the check wants a known-issues line for every Known gap entry".

## 4. Done and closed entries

11 entries (B1-B8, B18, B37, B38) take **429 lines, 22% of the file**. Only these need them:
- `check` wants a `docs/KNOWN-ISSUES.md` line naming each Known gap entry. B37 and B38 are named
  at KNOWN-ISSUES lines 114 and 116. The rule binds only while the entries exist.
- Live citations: AGENTS.md:50 (B8) and CLAUDE.md:30 ("known gap B38"). Records in
  `docs/supporting/` cite many ids; that is history, and git keeps it.
- `check` wants increasing ids. Deleting done entries keeps that, but "never reused" relies on the
  highest id staying in the file. It does today: B61 is open.
- `commits` and `drift` read done entries' fields. They matter only right after a build.
  `tools/test_backlog.py` uses fixtures, not the real file.
- The only content left is B5's line "Not yet seen: whether the orchestrator passes the longer
  label" (minor, inferred).

## 5. The backlog's own weight

- 1,967 lines. About 32 lines per entry: open 30, done 39. About 86k characters, split as:
  "What is known" 34k (40%), Touches 17k (20%), "Your words" 16.6k (19%), the 8 header fields
  12.7k (15%; 488 lines), "still missing" 5.2k (6%).
- **Fields only for tooling:**
  - Touches (about 306 item lines): read by `overlaps`, `drift` and `commits`; `check` checks every
    section exists.
  - Plan: set in 9 of 61 entries; read by `list` and by `overlaps` for "Shared with".
  - Approved at: set in 9; read by `drift` only.
  - Commits: set in 7, all done; read by `commits`.
  - "Shared with": 7 lines (5 of them in done entries, plus B10 and B11); read by the
    planned-pairs part of `overlaps`.
  - Area: only checked; no command uses it.
  - In 48 of 50 open entries, Plan, Approved at and Commits are placeholders: 144 lines.
- AGENTS.md:198 says `approved`, `built` and `drift` are "for plans made by hand". Only B10 and
  B11 have such plans now.
- 32 of 61 entries' "Your words" are "none recorded", so the word-for-word check has nothing to
  check in them.

## 6. Known issues (64 lines; 60 say "policy-deferred"; 9 are "carried at lap 2" copies)

The file's own summary says "deferred under the adopted policy; not individual owner
acceptances". AGENTS.md:151 calls it "the list of accepted gaps".

| Class | Count | Lines |
|---|---|---|
| About code or text the cleanup deletes (vanishes) | 37 | D1: L1-1 to L1-5, L1-7, L1-8, A1, A3, Impl L1-3, Impl L1-4, Readiness L1-6, Codex adaptation L1-5 (13). D2: R3 L1-5 ×2, R4 ×7, RI ×6 (15). D3: RC integration ×5. Already stale: L1-6 (AGENTS.md:151 now points to the list), Impl L1-5 (split reviews were removed in B3), R3 L1-3 ×2 (acceptance receipts gone, inferred) (4) |
| Real defect, small fix | 6 | see below |
| Accepted by the owner individually | 3 | Phone/Remote Control; progress-page permission prompt; B38 status line |
| Minor finding deferred under the policy, not deleted | 16 | RC3-LOCAL-2 and R6 ×9 (Codex: `amc_usage.py`, `amc_sites.py`); R3 L2-1, L2-2 (common, B28's list); R7 L1-1, L1-2, L1-3, L1-5 (wording of a frozen record, `final-handoff.md`: nothing to fix in the plugin) |
| Release condition | 2 | R7 L1-4; B37 |

- **Caveat on the 37.** 17 of them point at `codex/` files (R4, RI, RC, Codex adaptation L1-5).
  Moving code out of common does not remove them. They vanish only when the Codex edition drops
  the same features, by handoff. 2 (RI/Claude L1-4, RI/Codex L1-2) go with
  `claude/tests/test_takeover.py`.
- **Release conditions:**
  - R7 L1-4: before any release, RC3 settlement must be completed or deferred by a recorded
    owner decision.
  - B37: that deferral (2026-11-20), which meets R7 L1-4. It says to revisit when B13 decides
    where continuity lives.
  - Conditional, for no planned release: R6 L1-4 ×2, "expand redaction before a hosted release"
    (Codex Sites).
- **Real defects:**
  - L1-9: `review.schema.json` `problem` says "One or two sentences.", against the templates (T6, B27).
  - Impl L1-7: the Codex checker has no weakened-test line; Claude's has it at `amc-checker.md:36`.
    The fix is Codex's.
  - Impl L1-8: the glossary's "blocker" reads as needing a user question (inferred small).
  - R3 L2-3: glossary rows keep legacy deliverable paths (T9; the maintainer's glossary rows).
  - Readiness records L4-1: `review` can write over a committed record outside the ledger (B23).
  - Progress page: a station's name sits a few pixels off (`.st` in `progress.html`, cosmetic,
    cause untested).
  - Also: B38's line and its entry still say "dev", which was deleted on 2026-11-22.
- **D5 (2026-11-17, "Accept all three"):** the owner accepted RI/Codex L1-1, R7 L1-1 and one
  RC-integration blocker as minor. The acceptance is recorded only in `findings.md` (B28).

## 7. The PROPOSALS files

- `common/PROPOSALS.md` and `claude/PROPOSALS.md` are 11-line pointers. They say this repo's ideas
  are B31-B33 and B34-B36, and that RULE-24's sentence changes at B17.
- **What reads them:**
  - common's: `test_amc_check.py` → `test_log_and_the_plugins_own_list_pass` (a frontmatter
    check), and `codex/scripts/amc_package.py`, which copies `PROPOSALS.md` from common and from
    the host into Codex's package (`codex/PROPOSALS.md` holds "No open Codex-only proposals").
  - Claude's: no code. It is named by `claude/AGENTS.md:38`, CLAUDE.md:24, AGENTS.md:151,
    CHARTER RULE-24 (:276) and the glossary's "proposals list" row.
- A project's own `docs/PROPOSALS.md` is a separate, live list: `_proposals`, `progress.html`, the
  writers and `spec.md` all use it, and B58 would replace it.
- Deleting the two plugin files means: RULE-24's wording (maintainer), the glossary row, three
  guides, one common test, and Codex's package list (by handoff).

## Questions only the owner can answer

1. D1: are minor findings always fixed? If yes, B9 closes and the policy machinery goes. If no,
   B9 is planned.
2. D2: one deliverable at a time, with no host switch partway? If yes, B25, B26 and the takeover
   hooks go in release 3. If no, they stay. Does "Drop it" for B24 (2026-11-20) still stand?
3. D3: do continuity and the fallback leave common? If yes, B13 shrinks to the same-vendor
   reviewer and the review inputs. If no, B13 builds a kept reviewer for Claude too (your F21).
4. Item 6: shorten the charter and procedures now? If yes, B17, B29 and B32's trim join release
   3. If no, they wait.
5. B10: fold its revision into the cleanup and drop the Git-read cache, or keep its plan and
   build it after?
6. B11: re-plan it after the cleanup, or take only T4's dead bullet now?
7. The 16 deferred minors: fix them in release 3, or accept them one by one? Codex's 10 lines go
   to Codex either way. R7's 4 lines about a frozen record: accept them, or delete them?
8. B31, B33, B34 and B35: drop them, or keep them as Later?
9. Done and closed entries: remove them from the file (git keeps them), or keep them? B37 and B38
   would go together with their known-issues lines.
10. Tooling fields: keep Plan, Approved at and Commits in every entry, or only once an entry has
    a plan?
11. The two plugin PROPOSALS pointers: delete them (RULE-24's wording at the charter work, and
    Codex's package by handoff), or keep them?
