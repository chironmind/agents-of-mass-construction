---
type: intake
summary: Intake for d0001.
status: done
rough_idea_hash: fbcba08cdf70590376ffd5598d6cd5ec850229b3a1f2ca1a605bc6a8aa03221e
---

# Intake record

## Rough idea

catastrophy! the AMC repo has become a stale mess, instead of leading by example and using amc to continue building AMC, I just asked for changes which caused some horrendous slop in the codebase and the documentation, but most concerningly in your memory. So we need to do a couple of things, first we need to look at the codebase and look at anything that violates the AMC methodology and plan how to remove it. Second we need to look at your memory and do the same, and if there is something in memory or and agents/Claude md that we do well and should be in AMC we can add it to the backlog. Finally we need to look at the backlog and assess what we should do in this deliverable (release 3) so that we're back on track and have a clean and lean tool. Interestingly I asked Claude web (with memory off) to run a similar analysis as well as asking it about AI shortcomings generally and it gave me the attached intake brief, as well as the more detailed cleanup plan markdowns. The charter and it's rules have also gotten out of hand, some rules contradict themselves, some just don't make sense. If you need a reminder of what AMC is and where I'd like to take this let me know.
Please ask as many questions as you need to get this right, the goal of this deliverable is clean up (and possibly refactor) AMC so that it doesn't have all the extra nonsense we don't need, it's also important that you question the necessity of the code you find in the repo, just because it is there doesn't mean it is needed, my concern is that we have a lot of unneeded code. I'd advise that you launch sub agents to explore the code during intake so you can ask me questions for the plan. To be clear, I don't want to address all backlog issues, just the ones that make sense during the refactor (code that would save us time or lines)

The message came with two attached files, given before the command as @-paths. Each is copied below unchanged, inside a fence.

Attachment 1: `~/.claude/uploads/930ddfa0-ad7c-430b-ae1a-0131a407fa75/f6357496-amc-intake-brief.md`

````markdown
## AMC: workaround code to remove, and gaps in its texts

Reviewed: AMC at release 2 (main 28194b48), its scripts, procedures, backlog and records. The
details are in the attached `amc-cleanup-plan.md`. Two findings:

1. **AMC carries code built for cases that have never happened,** against RULE-20 ("handled only
   after it has actually happened"). The scripts audit of 2026-11-20
   (`docs/supporting/consistency-audit/pass-2-scripts.md`, S1-S36) found most of it, and only S2
   and S3 have been removed since. Since 2026-11-06, `amc_check.py` has grown by 581 lines and
   `amc_host.py` by 140, and three new modules add 827.
2. **AMC's texts don't stop a builder adding code where changing or removing code would do,**
   and they don't stop it leaving behind code its change made unused. No review step asks for
   either.

### Decisions needed first (each settles a cleanup step)

- **D1. Are minor findings always fixed?** The texts let every MINOR finding be deferred. B9
  records the 2026-11-19/20 direction that the AI decides; on 2026-11-21 the owner said minor
  issues are fixed.
- **D2. Does a project need several deliverables, and runs that switch host mid-deliverable?**
  This repo has no deliverables index, and the start recovery has never run outside tests.
- **D3. Do reviewer continuity and the fallback reviewer live in common or with the Codex
  edition?** The Claude edition has no fallback reviewer, and B37 says Codex's continuation is
  not re-qualified on current code.
- **D4. Do the records keep code copies and probe scripts?** `docs/supporting/` holds 55
  archived source files (26,052 lines) and 172 probe and driver scripts (29,747 lines).

### Cleanup, in order

1. **Delete unused code** (B20: S1, S6-S9, S13, S15; about 35 lines).
2. **Delete leftovers of removed features** (B21: S10-S12; about 34 lines).
3. **Close the bypass in `review`** (B23, S4).
4. **One reader per record** (B22, S22-S31; about 110 lines). This also fixes the progress page
   showing a known issue's decision path in its `when` field.
5. **After D3: move the Codex-only review code out of common.** That is the review provenance,
   `amc_review_policy.py` and the `review_fallback` setting (S16-S21; about 208 lines). Codex
   does the move, from a handoff note.
6. **After D2: one deliverable at a time.** A start is one commit, with no start journal, index
   guards, usage by deliverable or takeover hooks (B24-B26; about 315 lines, plus about 300 test
   lines).
7. **After D1: no review policy to adopt.** Remove the adoption check, the review-policy record,
   the `release-readiness-v1` name and the `deferred` disposition. Keep the blocking test,
   "never weaken, skip or delete a test" and `fix evidence:`. Then fix, or have the owner accept,
   each of the 60 policy-deferred lines in `docs/KNOWN-ISSUES.md`.
8. **Merge `amc_readiness.py` into `amc_check.py`** (S35).
9. **Trim the status payload** to what the page reads (S36).
10. **After D4: delete the two `source-archive/` folders** (git history already holds them),
    and review the probe and driver scripts in `docs/supporting/`.

### Gaps in AMC's texts not yet in the backlog (new entries start at B62)

- **G1. Minor findings are deferred, not fixed.** RULE-11, 12, 13 and 36, the three review
  templates, `amc-checker.md`, `build.md`, `briefs.md`, the glossary and `amc_readiness.triage`
  all allow it. Charter draft 9 had minor findings fixed before merge.
- **G2. Less code.**
  - The builder deletes what its change leaves without a caller, and prefers changing or
    removing code to adding it.
  - The checker notes orphaned code, the plan writer prefers removal, and `review-change.md`
    gains an item for it.
  - Steps 1-6 are this gap in AMC itself.
- **G3. A deletion or rename carries its references.** The plan puts every file that names a
  deleted or renamed path in that brief's `files`, and `cmd_diff` reports a deleted path still
  named elsewhere.
- **G4. A brief's `test` runs the brief's own named tests and checks their count,** and expected
  values come from a source independent of the code under test.
- **G5. The gate lists every lint suppression a change adds,** and each needs its own reason.
- **G6. The spec's checks match CI.** They include the formatter's check mode, and a risk
  question asks whether local tool versions match CI's.
- **G7. A deterministic check that every `## User decision` links a decision record.**

Already in the backlog: B14, B39, B42, B43, B45, B51 and B54.

### So it doesn't come back

- A plan names the incident that any new guard, recovery path or fallback answers (RULE-20),
  and the checker and reviewer ask for it.
- Each release record lists what it removed as well as what it added.
````

Attachment 2: `~/.claude/uploads/930ddfa0-ad7c-430b-ae1a-0131a407fa75/1ca6a8e2-amc-cleanup-plan.md`

````markdown
---
type: cleanup-plan
summary: AMC at release 2 (main 28194b48) - code that works around things that need not exist, in ten ordered steps with what each removes and what it waits on, plus the seven weak-spot gaps re-checked. AMC's own code and records only.
---

# AMC cleanup: code that works around things that need not exist

## What this is

- **Scope:** AMC only, at main 28194b48 (release 2, 2026-11-22). The code in scope is
  `common/scripts/`, `claude/scripts/`, `claude/demo/` and `tools/`; `codex/` is read only to
  find callers (RULE-37).
- **Starting point:** the scripts audit `docs/supporting/consistency-audit/pass-2-scripts.md`
  (2026-11-20, findings S1-S36), checked against release 2. S2 and S3 are already gone. Every
  other finding checked is still in the code: S1, S6-S13, S15-S19, S28 and S32-S35.
- **Added here:** the features whose premise has not happened, which the audit lists as
  separate findings, and the records folder.
- **The rule this applies:** RULE-20, "An edge case in the plugin's own rules or scripts is
  handled only after it has actually happened, and the fix names where it happened." Most of
  what can go below was built before any incident.

## Where the code is

| Area | Lines | Run outside tests? |
|---|---|---|
| `common/scripts/amc_check.py` | 1,759 | yes, but see below |
| `common/scripts/amc_context.py` (deliverables) | 518 | `context` yes; start, recover and resolve never on a real project |
| `common/scripts/amc_readiness.py` (review readiness) | 269 | yes, since release 1 |
| `common/scripts/amc_review_policy.py` | 40 | Codex edition only |
| `claude/scripts/amc_host.py` (usage, budget, boundary) | 717 | yes, apart from the deliverable and boundary parts |
| `claude/scripts/amc_statusline.py` | 136 | yes |
| `claude/demo/restart.py`, `audit.py` | 1,026 | maintainer tools, last changed 2026-11-15 |
| `tools/backlog.py` | 708 | yes (the owner asked for it, B1) |
| Tests: `common/tests`, `claude/tests`, `tools` | 4,832 | — |
| `docs/supporting/` | 2,727 files, 104 MB | records; 225 `.py` files, 55,797 lines |

At f035770 (2026-11-06), `amc_check.py` was 1,178 lines and `amc_host.py` 577. Since then,
`amc_check.py` has grown by 581 lines and `amc_host.py` by 140, and three new modules add 827.

## The four premises to decide first

Most of the removable code exists for one of four premises. Each is the owner's call, and
each decides a whole step below.

| # | Premise | Evidence it has not happened | Code that rests on it |
|---|---|---|---|
| D1 | Minor findings may be deferred by a project-adopted policy | The owner, 2026-11-21: "Minor issues are supposed to be fixed, anything saying otherwise it's a bug". B9 records the opposite direction from 11-19/20 | The policy adoption check, the review-policy record, deferral dispositions, policy-deferred known-issue lines (step 7) |
| D2 | A project holds several deliverables, and a run can switch between Claude and Codex mid-deliverable | No `docs/deliverables.md` and no `.git/amc-deliverable-starts` here; S32: `deliverable-start` "has never run outside tests"; S33: "None has fired" | The start journal, recover and abandon; index guards; usage by deliverable; the boundary and takeover hooks (step 6) |
| D3 | The reviewer is kept across laps, with a fallback reviewer when usage runs out | `claude/reference/host-claude.md` → "No fallback reviewer"; B37: Codex's continuation "is not re-qualified on current code"; B13 open | The Codex-only review provenance in common, `amc_review_policy.py`, the `review_fallback` setting (step 5) |
| D4 | Raw records keep copies of code and one-off probe scripts | RULE-18: "the maintainer decides whether the plugin keeps the raw exchanges" | 55 archived source files (26,052 lines), 172 probe and driver scripts (29,747 lines) (step 10) |

---

## The steps

Steps 1-4 need no decision and change no behaviour. Steps 5-7 follow D3, D2 and D1. Each
step's tests go in the same change as its code, and every suite passes before it lands
(RULE-37).

### Step 1 · Delete what nothing uses (B20)

About 35 lines; no behaviour changes.
- **S1:** the `deliverables` subcommand (`amc_check.py:1636`, `cmd_deliverables`). No
  procedure calls it, and `status` already carries the same data.
- **S6:** status's `review_policy` key (`amc_check.py:1424-1426`). Only tests read it; the page
  and procedures use `readiness`.
- **S7, dead names:**
  - `DECISIONS` (`amc_check.py:412`)
  - `REVIEW_ROOT` (`:1024`, tests only)
  - `compact_status`'s `("scope",)`, a key never set
  - `review_readiness`'s `ref` parameter
  - `effective`'s `allowed_parent` (`amc_readiness.py:187`)
  - `index`'s `hasattr` fallback (`amc_context.py:138`)
- **S8:** `codex-meta`'s `cli_version` (`amc_host.py:621-627`). It is never validated, rendered
  or committed.
- **S9:** the host's hidden path options (`--claude-projects`, `--codex-sessions`,
  `--claude-usage`; `amc_host.py` register). Tests only, and the `AMC_*` environment variables
  do the same job.
- **S13:** the stale "pre-v1 work-record" help text (`amc_check.py:1688`). Reword only.
- **S15:** `resolve_deliverable_boundary` (`amc_host.py:687`). It only refuses, and
  `Lifecycle.resolve_boundary` would refuse anyway.

### Step 2 · Delete leftovers of removed features (B21)

About 34 lines.
- **S10:** the `settlements.json` branch (`amc_readiness.py:221-223` and around them, and
  `_saved_review_json`). No lap ledger has one.
- **S11:** `validate_review_scope`'s `authorizations`, `split` and `source_revision`
  (`amc_check.py:620`). No saved sidecar carries them. Waits on Codex's adaptation.
- **S12:** triage's `OLDER` fields (`amc_readiness.py:16`).

### Step 3 · Close the bypass in `review` (B23, S4)

- `cmd_review` admits a lap only when `--out` is under the reviews folder. The other branch
  exists so that a test can write into a temporary folder.
- Always require the ledger path, and move the test to a fixture with a git repo.
- Saves no lines and closes a path that skips admission.

### Step 4 · One reader per record (B22, S22-S31)

About 110 lines, and it fixes the page bug in S26.
- **S22:** one `committed(src, path) -> bytes`, in place of six "committed and unchanged" checks.
- **S23-S24:** one lap reader and one `reviewer_part(text)`. "## Open findings" is found three
  ways today.
- **S25:** one decision-record reader for fenced JSON blocks and `**Asked:**` / `**Answer:**`.
- **S26:** one known-issues reader that splits into six parts. Today `_known_issues` splits into
  five, so a line's `when` carries " — decision: <path>" onto the progress page.
- **S27:** one run-lock writer and one atomic write, in place of two and three.
- **S28:** one `_epoch`, shared by `amc_host.py:82` and `amc_statusline.py:30`.
- **S29-S31:** one git wrapper, and the repeated regexes and literals.

### Step 5 · The reviewer's provenance lives with the Codex edition (after D3; B13)

About 208 lines leave common.
- **S16-S21 move behind the Codex host:**
  - `validate_review_session` (52 lines), `validate_review_scope` (17)
  - `validate_meta`'s selection, binding, policy and revision branches (19)
  - `_immutable_review_data`'s `record_bytes` check (11)
  - `render_lap`'s Codex-only lines (12)
  - `Context.branch(brief=)`, and `Lifecycle`'s controller parameter
- **`amc_review_policy.py` (40 lines) moves too:** only Codex calls `select`, `receipt` and
  `policy_hash`.
- **`review_fallback` leaves `common/defaults.json` and `validate_settings`.** `/amc:settings`
  stops offering Claude users a fallback this edition lacks (T1).
- **Keep in common, unconditionally:** the check that `--previous` is lap k-1 of the same
  subject (S17's note). Common still reads Codex laps through step 4's single reader.
- **Who does what:** moving the code is Codex's task, from a handoff note. Claude removes the
  common branches once Codex has adapted.

### Step 6 · One deliverable at a time (after D2; B24, B25, B26)

About 315 lines, plus about 300 test lines.
- **S32, a start is one commit (about 170 lines):** drop the start journal, `recover` and
  `abandon` (`amc_context.py` `Lifecycle`, from line 180), `deliverable-recover`, and the
  reserved-ID scan. A start commits index, intake and pointers together; if it is interrupted,
  git shows what is uncommitted, as a resume does today (RULE-33).
- **S33, index guards (about 45 lines):**
  - `validate_deliverable_history` walks every commit of the index on each decision, approve,
    mark, lock and start.
  - `require_current_context` runs on each call.
  - `parse_index`'s duplicate, order and slug guards, though `render_index` is the only writer.
  - `Source._path`'s symlink check on every read.
- **S34, usage by deliverable (about 55 lines):** `_session_deliverable` and the deliverable keys
  in `usage_report`, `format_usage`, `usage_status` and `cmd_budget`. The deliverable is always
  None in this edition.
- **Host takeover (about 45 lines):**
  - `_boundary` and `deliverable_boundary` in `amc_host.py`, and `context --boundary`
  - `claude/tests/test_takeover.py` (280 lines)
  - These cover a project switching hosts mid-deliverable, with pending intent and withdrawal.
    They run only in tests here, and whether any project has switched is for the owner to say.
- **Kept:** `context` and the deliverable root, if a project keeps more than one deliverable
  over time. Only the transaction machinery goes.
- **Touches:** `common/tests/test_deliverables.py` (recover and abandon tests),
  `claude/tests/test_restart.py:268-278`, `stages/intake.md` step 4, `CHARTER.md` RULE-22, and
  Codex's `Controller.recover` (from a handoff note).

### Step 7 · One review rule, no policy to adopt (after D1; B9, G1)

The size is measured at planning. If minor findings are fixed, the machinery that makes
deferral consensual has nothing left to do.
- **Goes:**
  - `session.md` → Adoption check (35 lines), and intake's policy question
  - `docs/supporting/review-policy.md` as a required record, and `readiness.policy`
  - The `release-readiness-v1` name in the three review templates, the checker and the builder
  - The `deferred` disposition in `amc_readiness.triage`, and the policy-deferred provenance in
    `known_issue` and `issue_provenance`
  - The deferral wording listed under G1 below
- **Stays:**
  - The blocking test: it blocks the deliverable, breaks a release constraint, or regresses
    working behaviour
  - "Never weaken, skip or delete a test to make it pass"
  - `fix evidence:` lines, and evidence labels on notes
  - Known issues for what the owner accepts, one decision each
- **Then:** the 60 policy-deferred lines in `docs/KNOWN-ISSUES.md` are either fixed or accepted
  by the owner one by one.

### Step 8 · Merge `amc_readiness.py` into `amc_check.py` (S35)

About 20 lines, no behaviour change.
- `amc_readiness` takes `core` in every function and calls back 14 `amc_check` names. `_Core`
  (`amc_check.py:100`) only stands in for the module.
- After step 7 it is small enough to fold in.

### Step 9 · Trim the status payload (S36)

- `_reviews` copies the whole `effective()` result into each subject.
- The page reads only `effective_verdict`, `unsettled` and the deferred and accepted counts
  (`claude/templates/progress.html`).
- Trim the full form, as group 8 (B10) trims the compact one.

### Step 10 · Records that are code (after D4)

- **Delete the `source-archive/` folders:** two under
  `docs/supporting/codex-usage-feedback/resumption-2026-11-16/`, 55 files and 26,052 lines,
  copies of `codex/scripts` that git history already holds.
- **Probe, qualification and driver scripts:** 172 files and 29,747 lines (the largest is
  `docs/supporting/claude-reviewer-continuity/probes/observe_app_server.py`, 1,312 lines). Keep
  the records that answer a "why" question (RULE-23), and drop runnable copies the committed
  history already explains.
- **Size:** `codex-usage-feedback/` (62 MB) and `claude-reviewer-continuity/` (29 MB) are 86%
  of the folder by size. Both are D3's work.

## Keeping it from coming back

- **A plan names the incident a new guard, recovery path or fallback answers,** by place and
  date (RULE-20). The plan's reviewer and checker ask for it. S32 and S33 would not have been
  built under this.
- **A builder deletes what its change leaves without a caller, and prefers changing or removing
  code to adding it** (gap G2). The checker notes code left without a caller.
- **A cleanup line in each release record:** what the release removed, next to what it added.

## Not in scope

- **The usage gate (RULE-32)** stays. Its estimate's accuracy is B5's.
- **`tools/backlog.py`** stays (B1).
- **`claude/demo/restart.py` and `audit.py`:** the owner decides whether the demo is still run.
  If it is not, they are 1,026 lines and 713 test lines.

---

## Gaps in AMC's texts and checks, at release 2

Each gap is what AMC's texts or scripts say, or fail to say, at 28194b48. Release 2 changed
none of them. B58-B61 are the owner's entries, so new entries take B62 onward.

### G1 · Minor findings are deferred instead of fixed (D1, step 7)

- **What the texts say:** every MINOR finding may be recorded and left unfixed, real defects
  included:
  - `common/CHARTER.md`:
    - RULE-11: minor notes "are recorded and deferred under RULE-36; they do not send work
      back or require an opportunistic fix".
    - RULE-12 is headed "Reviews decide readiness, not defect-free completion", and says
      "Other defects and defensive improvements are MINOR, recorded in the known issues list
      and deferred under RULE-36 without a fix or another lap" and "Zero open defects is not
      required".
    - RULE-13 records and discloses a minor issue "covered by the adopted deferral policy".
    - RULE-36 is headed "A minor finding is fixed or recorded as a known issue, at the
      agent's discretion".
  - `common/templates/review-change.md`, `review-document.md`, `review-briefs.md`: "Other
    defects and defensive improvements are MINOR and are recorded for later; they require no
    fix or extra lap."
  - `claude/agents/amc-checker.md` → Both: `[minor]` notes "are recorded and deferred, not
    fixed now".
  - `common/reference/stages/build.md` → Waves: "minor findings stay recorded; they cause no
    fix or further lap". `stages/briefs.md` → Review and approval: "Policy-deferred notes
    require records, not extra edits or laps."
  - `common/GLOSSARY.md`: readiness policy, follow-up lap, known issues list.
  - `common/scripts/amc_readiness.py` `triage` accepts `deferred` for any MINOR finding that is
    not a confirmed regression.
  - `codex/`: `agents/amc-builder.md`, `amc-checker.md`, `amc-writer.md`,
    `scripts/amc_policy_adoption.py`, `amc_review_session.py`.
- **History:** draft 9 (f035770) had "Every open minor finding is fixed before approval or
  merge" and "A minor finding is left unfixed only by the user's recorded decision". Since then
  `docs/KNOWN-ISSUES.md` has gained 60 policy-deferred lines.
- **To settle:** B9 (paused) records the 2026-11-19/20 direction that the AI decides per finding.
  The owner said on 2026-11-21 that minor issues are fixed. The charter header still reads
  "Draft 9, 2026-11-06".

### G2 · Less code: remove before adding, and delete what a change orphans

- **What the texts lack:**
  - `claude/agents/amc-builder.md` doesn't ask a builder to delete code its change leaves
    without a caller, or to prefer changing or removing code.
  - `amc-checker.md` doesn't note orphaned code.
  - `stages/plan.md` → Draft says nothing on either.
  - `review-change.md` asks only about behaviour, correctness, weak tests and secrets.
- **AMC's own evidence:** steps 1-6 above are this gap in AMC itself, code left or built with
  nothing calling it.
- **Note:** under G1's current texts, a review finding of this kind is MINOR and deferred, so
  it has to be prevented in the builder's and plan writer's texts.

### G3 · A deletion or rename carries its references

- **What the texts lack:** `stages/plan.md` → Draft searches for tests that pin a row's
  behaviour (RULE-7), not for files that name what a row deletes or renames. `amc_check.py`
  `cmd_diff` checks paths against `files` only.
- **Proposed:** the plan puts those files in the brief's `files`, and `cmd_diff` reports a
  deleted path still named elsewhere. It applies to every removal above.

### G4 · A brief's tests prove the brief

- **What the texts lack:** `common/templates/brief.md` lets `test` be any command, the
  project's general check included. Nothing says it runs the tests the brief's `## New names`
  lists, or that a test's expected values come from a source independent of the code under
  test.
- **Already in release 1:** fixes need `fix evidence:` (a test that fails before and passes
  after), and the checker notes a weakened, skipped or removed test. B42 covers pinning tests,
  not the `test` field.

### G5 · Lint suppressions need a reason

- **What the texts lack:** the checker notes weakened or skipped tests, not lint suppressions
  (`allow(`, `type: ignore`, `noqa`, `@ts-ignore`, `eslint-disable`). `cmd_diff` checks paths
  only.
- **Proposed:** the gate lists every added suppression for the checker, and each needs its own
  reason in the brief or the builder's report. The check lists, never fails, because some
  suppressions are legitimate.

### G6 · The spec's checks match CI

- **What the texts lack:** `stages/spec.md` → Draft takes `checks` from intake and doesn't ask
  for a formatter's check mode or for what CI runs. `common/reference/risk-questions.md`
  question 5 checks for missing tools, not their versions against CI's.
- **Related:** B45 adds a wait for CI at merge.

### G7 · Every user decision has a decision record

- **What the texts lack:** RULE-1 and RULE-18 ask for a decision record for every answer.
  `amc_check.py` parses `## User decision` sections, but no check confirms each links a record
  in `docs/supporting/decisions/`.
- **Proposed:** a deterministic check, through step 4's single decision reader.

### Already in the backlog

- B39: a `full` check whose checker says it skipped files.
- B14: laps that don't converge.
- B42: pinning tests.
- B43: caps that count lines only.
- B45: the merge doesn't wait for CI.
- B51: a stale handoff note.
- B54: builders' `unsettled:` lines.
````

## Q1

**Asked:** What is the test for "needed" in this cleanup? The charter opens: "This plugin exists to keep an audit trail and drive spec-driven development when building complex projects with AI, so that every decision stays queryable." You offered a reminder of what AMC is and where you want to take it. If that sentence no longer says it, type the reminder (choose Other, or add a note) and I will use your words as the test for what stays.
**Options:** The charter's sentence holds — A rule, step or piece of code stays only if a real run needs it to keep the audit trail or to drive spec, plan, briefs, build and review. Anything else has to name the incident that justifies it, or it goes. | It holds, with more to add — Pick this and add a note, or use Other: what AMC is for today, who it is for, and where you want it to be after release 3 and beyond. | It is out of date — The purpose has moved. Type the new one under Other; this deliverable then proposes the charter's opening again from your words.
**Answer:** It holds, but we also need to add that it fills in the gaps and provides barriers to AI agents in cases where they normally fall short.

## Q2

**Asked:** Are minor review findings always fixed? Now: the charter and procedures let the AI record any minor finding as a known issue and leave it unfixed, once a project has adopted a "readiness policy"; this repo's known issues list has about 60 such lines. You said on 2026-11-21: "Minor issues are supposed to be fixed, anything saying otherwise it's a bug." Two days earlier the direction was that the AI decides per finding. The machinery that makes deferral allowed (the policy adoption question, the triage records, the readiness check) is about 400 lines of script and 600 lines of tests, plus a 170-line procedure.
**Options:** Always fixed (Recommended) — Every finding, blocking or minor, is fixed before its subject is approved or merged. One stays open only by your own recorded decision on that finding, which puts it on the known issues list. The policy, its adoption question, the triage records and the readiness check are removed. | The AI decides per finding — No policy to adopt, but the orchestrator may still fix a minor finding or record it as a known issue and report it to you. The adoption question goes; the deferral records and their checks stay in a smaller form. | Keep the policy as it is — Minor findings stay deferred under the adopted policy. None of this machinery is removed, and the cleanup works around it.
**Answer:** Always fixed (Recommended)

## Q3

**Asked:** How does the Codex edition follow this cleanup? A deliverable run with the Claude edition may not edit codex/ (about 6,500 lines of scripts and 4,600 of tests). But the cleanup removes shared code that Codex calls: it reads the review policy you just retired, and it alone uses the reviewer-continuity and fallback-reviewer code in the shared scripts (about 190 lines). Today's rule: a change to the shared files lands only when every suite passes, Codex's included. On 2026-11-22 you said changes should be made hand in hand, with no drift between the tools.
**Options:** Same cleanup, in step (Recommended) — Codex makes the matching removals in its own area from handoff notes, in a plan of its own, and each phase merges only when every suite passes. Both editions end release 3 clean. Slower: every phase that touches shared code waits on a Codex session at your word. | Claude first, Codex after — This deliverable cleans claude/ and only the shared code Codex does not call. Shared code Codex still needs stays, marked as Codex's, until a later Codex deliverable removes or takes it. Faster now, but release 3 leaves the shared layer only partly clean. | Pause the Codex edition — Release 3 ships the Claude edition only. codex/ is frozen at release 2 and its suite stops gating shared changes, so the shared layer is cleaned without regard to it. Whether and how it comes back is decided after release 3.
**Answer:** Same cleanup, in step (Recommended)

## Q4

**Asked:** A reviewer kept across laps, and a same-vendor reviewer when usage runs out: where do they sit in release 3? You asked for both on 2026-11-13 and 14: "one review agent per subject until ready is returned" and "we need to consider self reviews when we're out of tokens". Today only the Codex edition has them, and its continuation was never re-qualified on current code (you declined that test as a waste of tokens). The Claude edition starts a fresh Codex reviewer every lap and has no fallback, yet the shared scripts carry about 190 lines that only Codex uses, and the settings command offers Claude users a fallback that does not exist. With minor findings always fixed, laps matter more: a fresh lap on AMC's own work measured about 1.2M tokens, about 1% of Codex's week.
**Options:** Not in release 3, still wanted (Recommended) — The shared scripts drop what only Codex uses; Codex takes that code into its own area, in step. The Claude edition stays as it is: a fresh reviewer each lap, no fallback, and the settings stop offering one. The backlog entry stays, to be built after release 3 through AMC. | Build it for Claude in release 3 — This deliverable adds a kept reviewer session and a same-vendor fallback to the Claude edition, and the shared code stays shared. More code and a bigger deliverable, but fewer tokens per lap from then on. | Drop it everywhere — Every lap is a fresh reviewer in both editions, with no fallback. Codex removes its continuation code too, its largest review modules. The leanest result, but it gives up what you asked for.
**Answer:** Not in release 3, still wanted (Recommended)

## Q5

**Asked:** How does each phase of this deliverable merge into main: a local git merge, or a GitHub pull request? The repo has a GitHub remote and no CI workflows. Codex's matching changes are made on the phase branch in this checkout before the phase merges. The release itself stays a pull request from main to release, as the guide says.
**Options:** Local git merge (Recommended) — Each phase branch merges into main in this checkout once its checks and every suite pass and you approve. Nothing is pushed until the release, and Codex adapts on the same local branch. | GitHub pull request — Each phase branch is pushed and merged into main by a pull request with a merge commit. Each phase is visible on GitHub, at the cost of a push and a pull request per phase, with no CI there to run against it.
**Answer:** Local git merge (Recommended)

## Q6

**Asked:** What happens to the records of how AMC itself was built (docs/supporting)? They are 2,730 tracked files and 59 MB, more than half of the repository's history by size. Inside them sit 225 Python files with about 56,000 lines: copies of the plugin's scripts and one-off probe scripts, more code than the plugin itself. Three folders hold 97% of the size: Codex's usage feedback (62 MB), Claude's reviewer continuity (28 MB) and the Codex plugin's build (7 MB). The charter leaves it to you whether the plugin keeps raw exchanges.
**Options:** Remove the code from the records (Recommended) — Delete the copied script folders and the probe and driver scripts from the tree (225 files, about 56,000 lines). Git history still holds them. The written records stay: plans, interviews, decisions and review laps. Codex does the same in its own record folders, in step. | Also thin the raw exchanges — As above, and for finished work also drop the raw review exchanges, logs and JSON dumps, keeping each piece of work's plan, decisions and closing record. This removes most of the 59 MB, and "why" questions about old work are answered from the summaries or from git history. | Leave the records alone — Release 3 touches only the plugin, its guides and the backlog. The records stay as they are and can be thinned later as their own piece of work.
**Answer:** Remove the code from the records (Recommended)

## Q7

**Asked:** This deliverable is built with release 2, whose process still defers minor findings, and this repo adopted that policy on 2026-11-15. Until the cleanup is released, how are minor findings on this deliverable's own documents and changes handled?
**Options:** Fixed, by your standing word (Recommended) — Your answer here is recorded once as the decision that every minor finding in this deliverable is fixed now, which release 2 allows ("a minor finding scheduled now"). Each one is fixed and recorded as fixed. Release 2 reports such a fix as "not re-reviewed" unless a later lap covers it. | Deferred, then swept — Follow release 2 as it is: minor findings go to the known issues list during the build, and a last phase fixes every one of them before the release. | Release in two steps — A first small release removes the policy and the dead code. The rest of the cleanup is then a second deliverable built with that cleaner release. AMC leads by example soonest, at the cost of two release gates and two rounds of Codex's in-step work.
**Answer:** Fixed, by your standing word (Recommended)

## Q8

**Asked:** Four backlog ideas have no incident behind them, and each would add settings, a format or tooling. Which of them do you drop? A dropped entry is closed in the backlog with that reason, and git keeps its text. I recommend dropping all four; tick the ones to drop, or use Other to keep them all.
**Options:** (several may be ticked) Every value configurable — "Make every hard-coded value configurable." More settings for values nobody has yet needed to change; it works against a lean tool. | Dense agent-only format — "A dense agent-only format for documents only agents read." Unmeasured; no run has shown the saving. | Plugin eval suites — "`claude plugin eval` suites for the stage skills." The entry itself says no rule needs them. | Session-start hook — "A SessionStart hook on /clear that says where the project stands." The entry itself says each stage's closing line already names the next command.
**Answer:** Every value configurable,Plugin eval suites,Session-start hook,I'd like the session start hook to g

## Q9

**Asked:** Your last answer was cut off. You ticked the session-start hook to drop, and also typed: "I'd like the session start hook to g". Which is it? (You left the dense agent-only format unticked, so that idea stays in the backlog as Later.)
**Options:** Drop it — The session-start hook idea is closed in the backlog with the other two, with the reason that each stage's closing line already names the next command. | Keep it as it is — The entry stays in the backlog as Later, unchanged. It is not part of release 3. | Keep it, changed — The entry stays, reworded. Type under Other what you would like the hook to do, and I will put your words into the entry.
**Answer:** Keep it as it is

## Q10

**Asked:** Successive deliverables keep their folders, and on 2026-11-20 you chose to drop the start journal with its recovery and abandonment, so a start becomes one commit. Which of these other parts of the deliverables code also go? None has an incident behind it. Tick what to remove; I recommend the index guards, the host takeover and the AGENTS.md block, and keeping the legacy hand-over.
**Options:** (several may be ticked) Index guards — About 90 lines that re-check the deliverables index and its whole history on every decision, approval, mark and lock, although one function is its only writer. Removing them also makes status faster. | Host takeover — About 95 lines and 355 lines of tests that let a project switch between Claude and Codex in the middle of a deliverable. No project has switched, and a switch between deliverables needs none of it. Codex drops its side in step. | Legacy hand-over — About 30 lines that let a project begun before deliverables were numbered (project-a, project-p) start its second deliverable in place. It has not happened yet, but it will when one of them finishes. Removing it means such a project is moved by hand first. | AGENTS.md block — The 20 lines that write the active deliverable into a project's AGENTS.md at each start. The active deliverable is also named in the index, the handoff pointer and status.
**Answer:** Host takeover,Index guards,AGENTS.md block,Legacy hand-over,We don't need an incident for an item to be in the backlog, that ridiculous

## Q11

**Asked:** What happens to the token report? The usage gate, which stops a batch that would not fit your 5-hour or weekly window, stays: it reads only the status-line snapshot, its own ledger and Codex's latest limit. Separate from it is a report of tokens by stage, role, model and deliverable, and Codex tokens per lap: about 300 lines of transcript parsing and 280 of tests. It runs on every status call (2.45 of the 3.4 seconds a status took on project-a) and fills the token tables on the progress page. Its numbers are where several token-saving backlog entries came from.
**Options:** Keep it, on demand only (Recommended) — The `usage` command stays for when you want to see where a run's tokens went. Status and the progress page stop computing it on every call; the page keeps the three window meters. The split by deliverable goes. Little code is removed, but every status gets faster. | Drop the report — Only the gate and the window meters remain. The `usage` command, the page's token tables, the stage markers and the per-deliverable split all go: about 300 lines of script and 280 of tests. Finding where tokens went then means reading transcripts by hand. | Keep it as it is — Status and the progress page keep the token tables on every call. Only the split by deliverable is reconsidered, since one deliverable runs at a time.
**Answer:** Keep it, on demand only (Recommended)

## Q12

**Asked:** What happens to the two demo tools? The restart tool (557 lines) archives a finished demo run and starts the demo repo fresh; you last used it on 2026-11-21 to archive run 6. The audit tool (469 lines) splits a run's context tokens by where they came from; that split last fed a decision on 2026-11-05, and since then only its transcript-keeping part has been used, by the restart tool. Together they have 713 lines of tests, and both ship inside the plugin folder that projects load. A demo run from the release is waiting at your word.
**Options:** Keep restart, cut audit down (Recommended) — The demo goes on as now. The audit tool keeps only the part that saves a run's transcripts, which the restart tool needs: about 400 lines and 280 lines of tests go. The restart tool loses the few parts no archive has ever used, such as symlink handling. | Keep both as they are — Neither tool changes in release 3, apart from what the other removals force, such as the start journal the restart tool archives. | Remove both — The next demo run starts in a new folder and nothing archives the old one. About 1,030 lines of tools and 710 of tests go. Past runs stay archived in the demo repo as they are.
**Answer:** Remove both

## Q13

**Asked:** What happens to the backlog tool's section tracking? Each backlog entry lists the file sections it touches, and the tool reports which entries share sections (overlaps), which sections changed after a plan was approved (drift) and what a built entry really touched (commits). That is 452 of the tool's 708 lines, 225 of its 434 test lines, about 557 lines (28%) of the backlog file and 43 lines of the guide. On record, every such report ended in an edit to the entries themselves; none changed a plan or a decision. AMC now builds one deliverable at a time. On 2026-11-22 you picked overlap tracking as something the process itself should have; that is an open backlog entry.
**Options:** Drop the section tracking (Recommended) — Overlaps, drift, commits and `show` go, and entries lose their Touches, Approved at and Commits fields. The tool keeps `check` (your quoted words stay word for word, ids and statuses are valid) and `list`. Tool 708 to about 256 lines, backlog file 1,967 to about 1,410. Overlap tracking for the process stays an open entry. | Keep it until the process has its own — Nothing changes in the tool or the entries. The tracking stays this repo's own tooling until the backlog entry for overlap tracking in the process is built. | No backlog script at all — The backlog becomes plain markdown that agents read, with one paragraph in the guide. This also loses the check that your quoted words were not paraphrased, and the check line in every deliverable's spec.
**Answer:** Drop the section tracking (Recommended)

## Q14

**Asked:** Beyond the cleanup entries themselves (unused code, leftovers, merged readers, the review bypass, the one-commit start, the small text fixes), which of these backlog entries join release 3? Each saves what agents read or what a run spends, more than it saves lines. Tick the ones to include. I recommend the first three, which are trims or moves, and leaving the fourth for after the cleanup because it adds text to the sections the cleanup rewrites.
**Options:** (several may be ticked) A smaller status — The compact status the session reads becomes about 40% smaller, and its small code tidy-ups ride along. Its cache of Git reads is left out unless a re-measure after the index guards go still shows the need. | Split the big procedure files — The 566-line shared stage procedure and the 377-line host file are split by when they are read, so a build wave skips about a quarter of what it reads today. Text moves; behaviour does not change. | Trim the risk questions — Three risk questions are dropped and two merged, from the data of the runs so far. The entry's new version check is left out. | A clear after each wave — The entry with a plan approved by hand: a context clear after each wave, what the session tells you, and Fable as the recommended orchestrator. It needs planning again, since the cleanup changes the same sections.
**Answer:** A smaller status,Split the big procedure files,Trim the risk questions

## Q15

**Asked:** How far does the charter change? Today it has 37 rules in 386 lines. Since draft 9 (2026-11-06) the rules grew from 231 to 330 lines, almost all for three things: deferring minor findings, several deliverables, and reviewer fallback and continuation. The audit found 21 contradictions (rule against rule, a rule against itself, charter against the Claude addendum and the glossary) and sentences nobody could check, such as "Continued laps additionally bind native turn/result identities and the evidence chain." Much of it is mechanics, not principle: the 66-line layout rule, the settings values, how the plugin's own repo is run.
**Options:** A lean charter of principles (Recommended) — The deliverable proposes a charter of about 30 rules in 165 to 190 lines: the audit trail, the staged process, independent review, and the barriers against AI shortcomings. Mechanics move to the procedures, rules about this repo move to its guide, and the "v1" sections go. You approve the wording before it lands. | Back to draft 9, plus today's decisions — Restore the 2026-11-06 text (286 lines) and change only what this intake decided. Less rewriting and a known-good base, but the mechanics and the "v1" frame stay in the charter. | Repair only — Keep today's structure and rule list. Remove the sentences for the retired premises and fix each contradiction where it stands. The least change; the charter stays near 300 lines.
**Answer:** A lean charter of principles (Recommended)

## Q16

**Asked:** What happens to the rule numbers when the lean charter merges or removes rules? The charter says an id is never reused. The plugin's texts cite rules about 740 times (two tests require every procedure, agent and template file to cite at least one), Codex's area 295 times, and the records of past work about 46,800 times. A lean charter merges or removes about six rules.
**Options:** Retire in place (Recommended) — A merged or removed rule leaves a gap in the numbering, and every other id keeps its meaning. Only the citations of the retired rules are re-pointed, Codex's by Codex in step. The records of past work stay true. | Renumber from 1 — The lean charter gets a clean sequence. About 1,000 live citations are rewritten, plus Codex's 295, and every rule id in the records of past work then points at a different rule. | Stop citing ids in the texts — The charter keeps its ids, but procedures, agents and templates no longer carry a rule list on every heading and step. About 740 citations and the two tests that demand them go. Less to read, but the trace from a step back to its rule is lost.
**Answer:** Why does it need to stay true to last work? This is a tool that only I use, and only on two projects so far. I'd agree for backwards compatibility if it was open sourced or used by more, but what are your concerns here? Also do you know why all of these documents must have the rule Id? Is there a reason, it feels a little excessive

## Q17

**Asked:** Rule ids, asked again with your two questions answered above. Staying true to past records is not a real reason; the real cost of renumbering is rewriting about 1,000 citations here and 295 in Codex's area. And I found no recorded reason why every file must cite a rule: the sentence has been in the charter since draft 1, and its two tests only check that each file cites at least one existing id, so it produced labels, not justification. Given that, what do you want?
**Options:** No citations, clean numbers (Recommended) — Procedures, agents and templates stop carrying rule lists, and the two tests that demand them go: about 740 citations here, and Codex's 295 in step. Where a text really means a rule, it says so in words. The lean charter is numbered from 1, which then costs little. | Citations optional, old numbers — The requirement and the rule lists on every heading go, but a step may still name a rule where that explains why it exists. Ids therefore keep their old numbers, with gaps where rules were merged or removed. | Keep citing, retire in place — Every file still cites the rule it serves. Merged or removed rules leave gaps, and only their citations are re-pointed. The least editing now; the charter stays costly to change.
**Answer:** No citations, clean numbers (Recommended)

## Q18

**Asked:** With minor findings always fixed, does the fix of a minor finding get another review lap? Draft 9 said yes while laps remain: "a fix also gets another lap, a fix of minor findings or minor checker notes included, because fixing a minor finding can introduce a major one"; after the limit of five, minor fixes got the checks only and were reported as not re-reviewed. Either way a fix passes the gate first: the brief's test, the project's checks, and a checker that reads the fix's diff. On cost: a fresh lap on AMC's own work measured about 1% of Codex's week, and on project-a one subject took seven laps.
**Options:** Only blocking fixes get a lap (Recommended) — A lap that finds only minor issues ends the review: they are fixed, pass the gate, and are reported as fixed but not re-reviewed. A blocking finding's fix still gets a follow-up lap, which sees the minor fixes too. Fewer laps, and no return to the lap churn that led to deferral. | Draft 9: every fix while laps remain — Any fix, minor included, gets another lap until a lap finds nothing or the limit of five is reached; from the third lap a lap reads only the earlier findings and the fix's diff. The most thorough, at up to five laps a subject.
**Answer:** Draft 9: every fix while laps remain

## Q19

**Asked:** After the removals decided so far, three working features hold most of the remaining procedure text. Do you want any of them cut back or reconsidered in release 3, or do they stay as they are? Tick any to reconsider, or the last option to keep all three. I recommend keeping all three: each has been used in real runs, and changing one is a redesign, not a cleanup.
**Options:** (several may be ticked) Stage-end dialog — Each stage ends with plan mode's approve-and-clear dialog: 174 lines. It works from the terminal. Through Remote Control the clear option is not offered, so you approve, then type /clear and the next command. | Risk check — A scout answers the risk questions after the spec and after each plan, and a writer applies the mitigations: 144 lines and one agent. | Design step — When intake describes a user interface, a designer makes a Claude Design artifact for the spec, plans and builders: 142 lines and one agent. | Keep all three as they are — None of them changes in release 3 beyond the text clean-up every procedure gets. Any redesign goes to the backlog as its own entry.
**Answer:** Keep all three as they are

## Q20

**Asked:** You added to AMC's purpose that it "fills in the gaps and provides barriers to AI agents in cases where they normally fall short". The outside review named six such gaps and the explorers confirmed them in today's texts (listed above in chat: unused code left behind and adding instead of removing; deletions that leave dangling references; a brief's test not running its own named tests; unnoticed lint suppressions; spec checks not matched to CI; no check that each decision has its record), plus two habits that keep the slop from returning (a plan names the incident a new guard answers; a release record lists what it removed). Which of this goes into release 3, which is otherwise a removal?
**Options:** Sentences now, scripts later (Recommended) — Every gap that a sentence or two to the right agent closes goes into release 3: the builder, the checker, the plan and brief writers and the change review each gain their line, and the two habits are written in. The parts that need new script, such as reporting a deleted path that is still named, become backlog entries. | All of it in release 3 — The sentences and the new checks are both built in this deliverable. The barriers are complete at release 3, at the cost of adding script in a deliverable meant to remove it. | All of it to the backlog — Release 3 only removes. Each barrier becomes a backlog entry and is built afterwards with the cleaner tool, one deliverable at a time.
**Answer:** Sentences now, scripts later (Recommended)

## Q21

**Asked:** Shall I clean my memory for this project now, by hand? It sits outside the repo, so no brief of this deliverable can touch it. It is 27 files and 112 KB. The audit's verdict (table above in chat): delete 12 (status logs of past work and rules the repo's guides now hold, 71% of the bytes), shorten 11 to a few lines each around your own words, keep 4, and rebuild the index as one line per memory. Today's rulings would replace what they contradict: minor findings are always fixed, and a backlog idea needs no incident. Deleted memory files cannot be recovered; nothing backs them up.
**Options:** Yes, as the table says (Recommended) — I delete the 12, shorten the 11, keep the 4, rebuild the index, add today's two rulings and remove the old work map, before this intake finishes. What the deleted files hold is in the repo records the audit names; the four release traps are kept as one short memory. | Yes, but archive instead of delete — The same, except the 12 files and the work map are moved to a folder outside memory (~/Projects/amc-probes/memory-archive-2026-11-22/) instead of being deleted, so nothing is lost and you can remove the folder later. | Go through it with me first — I ask about the memories in small groups before changing any. Slower, but you see each rewrite before it is saved. | Leave memory for now — Nothing in memory changes during this intake. It is cleaned later as its own piece of work.
**Answer:** Go through it with me first

## Q22

**Asked:** You asked what we do well in memory or the guides that should be in AMC itself. The audit found four working practices that AMC's texts lack or only half have, each generic to any project. Which become backlog entries? Tick the ones to add; I recommend all four.
**Options:** (several may be ticked) Now, suggested, recommended — A choice put to the user says what happens now, what is suggested and what is recommended. AMC's texts only ask for the recommended option first; the rest lives in this repo's CLAUDE.md and in memory. | Words, not ids — Things are said to the user in words, never as finding, rule or backlog ids. AMC's texts have no such line; the closest asks for "a few words on each blocker". | Close against the ask — A piece of work ends with what was done, set against the user's own words from intake, and what comes next. The closeout and the merge question compare neither with the rough idea. | Only the user's words are theirs — An agent never passes off its own reading or default as the user's rule in a summary or a hand-in. AMC records answers word for word but says nothing about paraphrase elsewhere.
**Answer:** Now, suggested, recommended,Words, not ids,Only the user's words are theirs,Close against the ask was a good idea but executed poorly it will need to be revisited and improved on

## Q23

**Asked:** The seven explorers' reports (1,270 lines in all) hold the line-by-line findings these questions rest on: what each piece of code is for, who calls it, what the outside review got wrong, the charter's contradictions, the backlog classified entry by entry. AMC's intake commits only the interview record, so as the process stands the reports would be lost and the spec and plan writers would explore again. Keep them with this deliverable?
**Options:** Keep them with the deliverable (Recommended) — The seven reports are committed with the intake record, in the deliverable's supporting folder, and the spec and each plan are written from them. The memory report is left out of the commit, since it describes private memory; its findings are used in our walk-through instead. | Do not keep them — Only the interview record is committed, as intake's procedure says. The spec and plan writers read the code again where they need the detail.
**Answer:** Keep them with the deliverable (Recommended)

## Q24

**Asked:** In what order do the phases run? From your answers the work falls into seven parts (the table above in chat): (a) unused code and the demo tools; (b) the lean charter, citations removed, glossary fixed; (c) minor findings always fixed; (d) Codex-only reviewer code out of the shared scripts, and the deliverables code cut down; (e) what is left of the scripts; (f) procedures and guides; (g) the backlog, the records and the known issues. Each phase ends with your approval of its plan and of its merge, and Codex makes its matching changes before each merge.
**Options:** Small first, then the charter (Recommended) — a, b, c, d, e, f, g. The first phase is small and proves AMC on its own repo: worktrees, the suites, Codex's in-step handoff. The charter comes second, so you approve the authority early and every later phase is measured against it. | Charter first — b, a, c, d, e, f, g. The authority leads from the first phase. That makes the first phase the largest change of text, on a process not yet tried on this repo. | Charter last — a, c, d, e, f, b, g. Each removal patches only the rules it touches, and the lean rewrite with the citation removal comes when the texts are at their smallest. The charter's text is handled twice, and stays contradictory until late.
**Answer:** Small first, then the charter (Recommended)

The seven parts, as listed to the user in chat before this question:
- (a) Unused code, leftovers of removed features, the review bypass closed, both demo tools removed.
- (b) The lean charter, numbered from 1; rule citations removed from every text; the glossary fixed.
- (c) Minor findings always fixed: the policy, adoption check, readiness and triage out of scripts and texts; draft 9's review rule back.
- (d) The reviewer code only Codex uses out of the shared scripts; the deliverables code cut to a one-commit start.
- (e) What is left of the scripts: one reader per record, a smaller status, the token report on demand.
- (f) Procedures and guides: the two big files split by when they are read, risk questions trimmed, small text fixes, the barrier sentences, guides cut to instruction.
- (g) The backlog tool and file, code out of the records, every remaining known-issues line fixed or put to the user.
Every phase runs the common, Claude and tools suites, plugin validation and the backlog check, and Codex makes its matching changes and its suite passes before each merge.

## Q25

**Asked:** The last question for the spec. The backlog file holds 11 finished entries, done or closed: 429 lines, 22% of the file. Git history keeps them. Do they come out of the file?
**Options:** Remove finished entries (Recommended) — The backlog lists only open work. A finished entry is removed when it is done or closed, and git history is its record. With the tracking fields gone as well, the file drops from 1,967 lines to about 1,000. | Keep them in the file — Finished entries stay where they are, so the whole history of the backlog can be read in one file.
**Answer:** Remove finished entries (Recommended)

## Q26

**Asked:** (none: unsolicited, after the interview's last question)
**Options:** none
**Answer:** To go to the backlog, also not every backlog item needs an incident, I don't know what rule says that but that seems excessive and should be removed or reworded

What the session found and told the user: no rule says a backlog entry needs an incident. The only such text is the charter's rule "The plugin starts small" ("An edge case in the plugin's own rules or scripts is handled only after it has actually happened, and the fix names where it happened") and one line of `claude/AGENTS.md` repeating it; neither mentions the backlog. The session had stretched that rule into a test for backlog entries (question 8, and its brief to the backlog explorer). The lean charter words that rule as being about what gets built, and says outright that an idea needs no incident to be a backlog entry.

## Q27

**Asked:** (none: unsolicited, after the interview's last question)
**Options:** none
**Answer:** We need to stop focusing on project-a and project-p, they were pulled into context to provide live examples of what happened, we don't need to work around those repos, we can make breaking changes, they will adapt

What the session told the user it takes from this: release 3 keeps no compatibility with projects built on earlier releases. The old single-folder layout is no longer supported, so there is one layout; old record shapes, and setup steps kept only for projects set up before a feature existed, go. Backlog entries whose evidence came from project-a stay as ordinary entries, not as reasons to shape release 3. Both projects are on the old layout, so each is moved to the folder-per-deliverable layout before it runs release 3. This overrides the exploration reports where they keep something for those two projects.

## Q28

**Asked:** When I asked which backlog ideas to drop, I framed it as "no incident behind them", which was the wrong test. Under that framing you ticked two to drop: "Make every hard-coded value configurable" and "`claude plugin eval` suites for the stage skills". Without that test, what happens to those two?
**Options:** Both stay dropped — You dropped them on their merits. Both are closed in the backlog when the last phase rewrites it. | Both go back as Later — Neither is dropped. They stay in the backlog as Later, like the session-start hook and the dense agent-only format. | Keep the eval suites only — "Plugin eval suites" stays as Later; "every value configurable" is dropped. | Keep configurable values only — "Every value configurable" stays as Later; "plugin eval suites" is dropped.
**Answer:** Keep configurable values only
