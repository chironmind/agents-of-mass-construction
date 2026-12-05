---
type: log
summary: Exploration for d0001's intake - amc_check.py, amc_readiness.py and amc_review_policy.py: who calls what, the outside review checked, cost by premise, a floor.
---

> Written during intake on 2026-11-22, before the owner's answers. Where it differs from `../intake.md`, the intake record decides.

# Audit: `amc_check.py`, `amc_readiness.py`, `amc_review_policy.py` and their tests

Read-only. Nothing was edited, created or run except `grep` and `git`, plus `python3 -I` with `ast` to get function line ranges. Line ranges come from `ast` and are **verified**. How shared helpers are split between features is my reading, so those numbers are **inferred** and rounded.

**State changed during the audit (verified).** HEAD moved from 28194b48 to 39b859f0 "intake: start deliverable d0001" (14:38 today). The scripts did not change. But the repo now has `docs/deliverables.md` with a nested `d0001`, and a finished start journal of 82 KB in `.git/amc-deliverable-starts/`. So `deliverable-start` has now run outside tests once. The audit's S32 and the plan's evidence for premise D2 ("no index here") are out of date. This repo has had the review policy adopted since 2026-11-15 (714719d1). This deliverable's own review laps would therefore go through the triage machinery, for real for the first time, unless the policy is removed first.

## 1. Subcommands

Lines = code that exists only for that subcommand (handler, its helpers, its parser lines).

| subcommand | lines | called by (file → section) | Codex | verdict |
|---|---|---|---|---|
| context | ~10 (`--boundary` goes on into amc_context) | session.md:20 "Resolve context"; intake.md:16; host-claude.md:181,183, :279 (`--boundary`) | amc_manage.py:318 (`--boundary`); templates/project-agents.md:17 | needed while nested layout exists; `--deliverable` (1635, 984) has no caller (V) |
| deliverables | ~6 | none (V) | only listed in README.md:243 | duplicate of status's `deliverables` (1414) |
| deliverable-start | ~13 + Lifecycle.start | intake.md:24 step 4 | calls Lifecycle.start directly (amc_run.py:748) | needed; ran once today |
| deliverable-recover | ~11 + journal code | only the `resume` line that pending() prints (intake.md:28) | none (Codex has its own Controller.recover) | never run (V) |
| deliverable-resolve | ~10 | host-claude.md:286 says it "always refuses" | no script or procedure calls the subcommand (V) | dead in both editions |
| frontmatter | ~41 + parser | stage-common.md:130 pre-review gate | via common | needed |
| caps | ~14 | stage-common.md:130 | via common | needed |
| diff | ~16 | stage-common.md:135; build.md:66 | via common | needed; `--head` (1659) never passed anywhere |
| snapshot | ~6 (+`_dirty` 21, shared) | stage-common.md:64; host-claude.md:330 | imports `_dirty` | needed |
| stray | ~14 | stage-common.md:65,368; host-claude.md:332 | via common | needed |
| review | ~262 (about 150 Codex-only, 8 tests-only) | stage-common.md:298 "Review lap" step 3 | host wraps it (codex amc_host.py:83); probe at amc_review_session.py:621 | needed, minus the Codex-only and tests-only parts |
| review-admit | ~52 (shared with review) | stage-common.md:272 | review_admission called directly (amc_review.py:645, amc_review_session.py:241,601) | needed |
| readiness | ~16 + all of amc_readiness.py (269) | readiness.md:9,102,120; session.md:43,174 "Adoption check"; stage-common.md:336 | host-codex.md:163,168; review_readiness (amc_review_session.py:547) | needed only under the deferral policy (D1) |
| status | ~291 | stage-common.md:82,542; session.md:143,206,236; build.md:20; settings.md:75; host-claude.md:18,294; claude/templates/project-agents.md:14 | skills/status; project_status (amc_run.py:812); `_reviews` (amc_sites.py:113) | needed |
| settings | ~7 (+~95 shared) | session.md:38,69-70; settings.md:12,52,60-61 | host-codex.md:93; amc_manage.py:443 | needed; `--raw` only differs under Codex's effective_settings hook |
| approve | ~62 | stage-common.md:374,394,440,493; merge.md:70; host-claude.md:259 | host-codex.md:91 | needed; `--body` (1706-1708) tests-only |
| stage | ~19 | session.md:217; intake.md:4 | via common | needed: it exists only to mark the transcript for usage attribution (RULE-32) |
| mark | ~27 | build.md:18 | via common | needed |
| temp | ~25 | stage-common.md:63,85,293,373,432,542; host-claude.md:24,105,249,329 | host-codex.md:90 | needed |
| decision | ~35 | stage-common.md:435; readiness.md:82,126; session.md:191 (`--project`) | cmd_decision called (amc_policy_adoption.py:177) | needed; `--project` serves only the policy refusal and deliverable recovery |
| issues | ~67 | merge.md:48; stage-common.md:514 | via common | needed |
| lock | ~27 | session.md:132-136 (take, release) | via common | needed; `show` tests-only |

The hosts' own subcommands (usage, budget, codex-meta for Claude; dirty, review, verify-lap for Codex) are outside this scope.

## 2. The outside plan, checked at HEAD

| claim | mark | evidence and corrected size |
|---|---|---|
| "S2 and S3 are already gone" | **wrong** | S2: 1635, 984. S3: 1679-1681, 847-851 (8 lines), pinned by tests test_amc_check.py:385,396,407-408 (V) |
| 1 · S1 `deliverables` (1636), status carries it | correct | handler 991-993, parser 1636-1637, entry 1742: ~6 lines |
| 1 · S6 `review_policy` key (1424-1426), "only tests read it" | **partly** | lines are right (1423-1426). But the Codex controller reads it at amc_run.py:813 and :850, so Codex must change first (V) |
| 1 · S7 DECISIONS 412 | correct | no reader |
| 1 · S7 REVIEW_ROOT 1024, "tests only" | correct | but one of those tests is Codex's (test_iteration.py:601), which Claude cannot edit |
| 1 · S7 `("scope",)`, `ref`, `allowed_parent` | correct | 1443; 516-518; amc_readiness 187, 216-217 |
| 1 · S13 help text 1688, "reword only" | **partly** | the "work record" path is a live feature, not just wording: readiness.md:103 documents it and test_readiness.py:175-185 pins it |
| 1 · "about 35 lines" | — | ~17 of them in my files, and 5 of those are blocked by Codex (S6, REVIEW_ROOT) |
| 2 · S10 settlements (221-223 "and around") | correct | real range is 219-236 plus 239, and `_saved_review_json` 1072-1079: ~28 lines, plus 45 test lines (test_readiness.py:187-197, 415-449). No project has a settlements file (V) |
| 2 · S11 (620), "waits on Codex's adaptation" | **partly** | the keys sit at 620, 626-627 and also render_lap 782-783 (~5 lines). No wait is needed: nothing in codex/scripts writes these keys any more, and none of 135 sidecars on disk carry them (V) |
| 2 · S12 OLDER (16) | **partly** | it spans 15-17 and is used at 138. It also holds `reason`, which is a live field (153). 67 of AMC's own 70 triage records use the older fields, and the `Records.triage` fixture (test_readiness.py:38-58) writes 13-field rows for about 20 tests |
| 3 · S4 the bypass at 809 exists for a test | correct | both production callers write into the ledger (stage-common.md:298; codex amc_review_session.py:619). 8 of ReviewCommand's 10 tests write to a temp folder. Saves ~1 line |
| 4 · S22-S27, S29, S31 | correct, lines shifted 3-6 | e.g. 1074, 1113-1114, 489-493; Open findings found at 643, 1094, 1135; `_known_issues` splits into 5 parts at 1359, and the page shows the leftover in `when` (progress.html:586). **But** about 55 of the ~80 lines step 4 touches in my files are in code that steps 5 and 7 delete (`_saved`, `_review`, `_block`, `_bound_review_record`, `_review_hash`, `_line_in`). The S26 fix stands on its own |
| 5 · 52 / 17 / 19 / 11 / 12 lines | correct | 680-731, 617-633, 744-762, 603-614, 775-786 |
| 5 · list complete? | **partly** | it misses cmd_review 832-846 (15), revisions/`--reviewed` 852-853 (Claude's meta has no `revisions`: amc_host.py:618), and the sidecar read 587-593. In my files that is ~178 lines, not ~151 |
| 5 · only Codex calls select/receipt/policy_hash | correct | amc_preflight.py:23; amc_review.py:175,209,566,598,742,772,810; amc_review_session.py:597 |
| 5 · review_fallback | correct | defaults.json:4; validate_settings 177,196; offered by settings.md:22,38 |
| 7 · the deferred disposition, known_issue, issue_provenance | correct | amc_readiness 13, 158-159, 162-165, 173-184, 249-251; amc_check 495-500 |
| 7 · `release-readiness-v1` in "the checker and the builder" | **partly** | the checker (both editions) and the three templates have it. No builder does. Also in readiness.md, session.md, GLOSSARY.md and amc_readiness.py:8 |
| 7 · size "measured at planning" | — | ~396 code lines (~130 in amc_check + 269) and ~595 test lines |
| 8 · `core` in every function, 14 names | **partly** | 14 names is right. 10 of 11 functions take `core`; `_line_in` does not |
| 8 · `_Core` only stands in for the module | **partly** | merging does not remove `_Core`: it is also handed to amc_host (124) and Lifecycle (985, 998, 1008, 1017, 1386), and Codex calls `readiness_policy.policy(check._Core(),…)` (amc_policy_adoption.py:38,136). About 10 lines saved, not 20. Moot if step 7 lands |
| 9 · `_reviews` copies the whole result; the page reads 4 fields | **partly** | the page part is right (238-245, plus verdict and laps). But `_stage` reads policy and gate_complete (1288), `_phase` reads policy and effective_verdict (1253, 1268), compact reads unsettled (1451), Codex amc_sites.py:115 reads effective_verdict, and readiness.md:132 promises `not_re_reviewed` in status. Moot if step 7 lands |

## 3. What the audit missed

| where | lines | what it is for | incident named? | if removed |
|---|---|---|---|---|
| amc_readiness 203-211 | 9 | a review recorded before adoption keeps its raw verdict | none named, **but it is live**: all 123 project-a laps (to 11-12) predate project-a's adoption (11-19) (V) | goes with the policy (D1); raw verdicts are what remain anyway |
| amc_readiness 77-90 `_listed` | 14 | a `git log -S` search per deferred row, on every status | b7118bb8, a plan step; no live project has a triage record (V) | goes with D1 |
| amc_readiness 93-99 `_in_history` | 7 | a fix commit found on any branch | 7b055e16, an Opus pre-review finding, not an incident | goes with D1 |
| amc_readiness 118-148 (parts) + amc_check 1107-1115 | ~21 | triage of checker and worker notes (`amc-issue-triage`) | none outside AMC's own records (V) | goes with D1 |
| amc_readiness 122-126 | ~3 | validates `actor == orchestrator` and the one constant policy path | none | nothing breaks |
| amc_check 1183-1198, 1448-1453 | ~22 (+68 test lines) | "unsettled" reporting: an unreadable record closes every gate | cef1396e, Codex lap-4 finding L4-2, a reviewer finding | goes with D1 |
| amc_check 1283-1297 | 15 | holds the stage while the policy gate is open | — | goes with D1. Note: without the policy, `_stage` holds nothing for an open review (1288), and without adoption no lap can be recorded at all (1153) |
| amc_check 587-593, 1082-1088 | ~14 | reads the `.meta.json` sidecar on every lap read | Claude keeps no sidecar (host-claude.md:72, "no other lap records"); project-a has 0 (V) | goes with D3 |
| amc_check 766-768 | 3 | `render_lap(meta=None)` with a "codex" default; the docstring claims old laps, but only tests pass None | none | about 20 fixtures need meta (S5 said keep) |
| amc_check 1659 · 1706-1708 · 1614-1615/1731 | 1 · 3 · 2 | `diff --head` · `approve --body` · `lock show` | no procedure uses any of them (V) | one test each changes |
| amc_check 1125-1126 · 1042-1043 · 485-488 | 2 · 2 · 2 | lap name vs frontmatter; canonical review root; escape check on a committed link | fdefcf9d, ea4325b6; none named | nothing seen |
| amc_check 1325-1326, 1349-1350, 1428-1431 | 7 | `except Exception` so status never breaks on PROPOSALS, KNOWN-ISSUES or usage | ported at c156b18d / ed84171f; none named | status would fail loudly instead |
| amc_check 1386-1393, 972-980 | ~10 | every status scans start journals and checks every historical deliverable | ea4325b6; ran once today | goes with D2 |
| amc_check 134-139, 235-238 | 5 | `git` and `effective_settings` hooks | Codex-only hooks (V) | keep while Codex uses them |

Tests:
- test_amc_check.py:67-72 patches the `AMC_CLAUDE_*` environment variables, but no common script reads `AMC_*` (V), so it protects nothing.
- The docstring at lines 2-3 says the fixture host has no amc_host.py; it does (a stub added in ea4325b6).

## 4. Cost by premise (approximate; blank lines excluded)

| group | code | tests |
|---|---|---|
| (a) policy, readiness, triage, deferral | ~400 (amc_readiness 269 + ~130 in amc_check) | ~595 (test_readiness 519, LapNeedsThePolicy 46, review-hash test 15, OnePolicy 9, POLICY_RECORD/adopt 6) |
| (b) several deliverables | ~170 in amc_check (plus amc_context's 518, outside scope) | none here; test_deliverables.py has 308 |
| (c) reviewer continuity, provenance, fallback | ~190 (~150 + amc_review_policy 40) | ~130 (SessionMetadata 59, ReviewRecords ~36, S3 and Codex-meta tests ~25, fallback 4) |
| (d) usage accounting | ~32 (`stage`, usage settings, status usage hook) | ~16 |
| (e) document checks | ~180 | ~345 (frontmatter, caps, diff, stray, citations, common-layer reference checks) |
| (f) status and the page payload | ~205 | ~190 |
| (g) locks, decisions, approvals, known issues, handoff | ~205 | ~177 |
| (h) other: host interface, settings, temp, Source, git, core review lap, argparse | ~480 | ~480 |

## 5. Floor estimate

These three files would drop from about 2,068 to **about 1,200-1,250 lines of code**, and their tests from about 2,012 to **about 1,270 lines**. That is roughly 40% less code and 36% fewer test lines.

What it rests on:
- `amc_readiness.py` is deleted, and `amc_review_policy.py` moves to Codex or is deleted.
- From `amc_check.py`, groups (a), (b) and (c) go, plus about 13 dead or tests-only lines and their blank lines: about 500 lines. A count up from what stays gives about 1,190.
- `readiness`, `context` and the four `deliverable*` subcommands go. 16 subcommands stay.
- In the tests: test_readiness goes almost entirely. LapNeedsThePolicy, most of ReviewRecords, SessionMetadata, OnePolicy, the git-only test and the S3 cases go.

Two adjustments:
- Add about 40 lines if successive deliverables keep the nested layout. This run itself uses it.
- If Codex keeps continuity and its fallback reviewer, group (c) moves to codex/ instead of disappearing.

## 6. Tests

- **Exist only for code that would go** (about 735 lines): all of test_readiness.py (519); LapNeedsThePolicy (test_amc_check.py:809-854, 46); ReviewRecords (857-919, 63, keeping about 11 for the filename check); SessionMetadata (test_common_layer.py:93-151, 59); OnePolicy (65-73, 9); the review_fallback test (1210-1213, 4); the S3 cases (383-412, about 15).
- **Weak:**
  - test_amc_check.py:428-448 (21 lines) tests git's `--diff-filter=A`, not AMC.
  - :660-672 pins the five-part known-issues split, so S26's bug is protected by a test.
  - test_common_layer.py:117-118 pins a raw `ValueError` where everything else raises `CheckError`.
  - :614-617 only asserts `None`.
- **Same behaviour pinned several times:**
  - "Committed and unchanged" is pinned in 6 places: test_readiness 142-151, 199-204, 474-480, 500-512; test_amc_check 829-837, 1036-1040.
  - A missing known-issue line is pinned 3 times (149-151, 404-413, 482-484).
  - "Evidence changed" is pinned twice (132-140, 486-491).
- **Private helpers tested directly:** `_reviews`, `_review_hash`, `_stage`, `_immutable_review_data`, `validate_review_scope` and `validate_review_session`.
- **The default fixture is the old row shape:** the 13-field `Records.triage` rows are what most Readiness tests use.

## Questions only the owner can answer

1. Does "one deliverable at a time" mean only the `docs/` layout, or successive nested deliverables? This run (d0001) is nested, and has a start journal.
2. If minor findings are always fixed, should an owner's "accept" or "fixed with no further review" at the lap limit stay as machine-checked triage rows? The alternative is just the lap's `## User decision` plus a known-issues line, which `issues` already checks.
3. With no policy, should `status` hold the stage on a raw "not ready" verdict? Today nothing does, and without adoption no lap can be recorded at all.
4. Order: should the policy (D1) and the reviewer-provenance code (D3) go before the reader merges in step 4, and before this deliverable records its own review laps under the policy this repo adopted?
5. Does the Codex edition keep reviewer continuity and the fallback reviewer? That decides whether group (c) moves to Codex or is deleted. Codex also reads `status['review_policy']`, `_Core` and `readiness_policy`.
6. What happens to AMC's own 70 triage records and the 58 known-issues lines that link them? The older row fields matter only for those records.
7. Are `lock show`, `approve --body` and `render_lap(meta=None)` wanted for hand use or as test fixtures?
8. Should status survive unreadable PROPOSALS, KNOWN-ISSUES or usage data (the three `except Exception` blocks), or fail loudly?
