---
type: log
summary: build-phase-2-wave-1-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Build, phase 2: wave 1 is merged into the phase branch (4 of 12 briefs). Continue to wave 2, the lean charter, or stop?

Readiness: Codex reviewed each of the four changes once (1 lap of 5 each): raw verdict ready, no finding; effective readiness ready. Nothing was fixed after a review, so nothing is unreviewed. Nothing is deferred or accepted, and the known issues list gained nothing.

The gates: every command passed for each change (the brief's test, the five checks, the diff check). Three changes passed one full checker round with no note. For the guides change, round 1 was incomplete (its checker said it read the three guides only through the diff and grep); round 2, a fresh checker that read them whole, passed with no note.

One correction: the guides brief's own test could not pass as written, before or after the change (its `-t .` flag makes unittest refuse the two test folders). By your standing word that minor findings are fixed now, a fresh writer removed both flags and nothing else, as a small correction; the brief's own gate rechecked it. The corrected test passes with the change and fails without it.

On the phase branch after the merges: all four briefs' tests pass; the five checks pass (156, 64 and 32 tests; plugin validation passed with warnings, one of them no author information; 61 backlog entries, 0 errors); the Codex suite passes (299 tests). The backlog brief's new test fails against the code before the wave.

The approval brief's three doubts, checked: the phase branch after the merges is the run above; the guides review read that change through a merge of the phase branch, and that merge's diff is exactly the builder's commit; the new sentence's placement is one the brief allows.

Two of the four builders first handed back only the word "placeholder" and gave their full reports when asked once; that is noted for the maintainer.

The approval brief, word for word:

Wave 1 approval brief for d0001 phase 2 (branch amc/d0001/phase-2 at 3eede089). I wrote nothing. Paths are under docs/deliverables/d0001-release-3-cleanup/ (D) unless absolute; "sup" means D/supporting.

**Goal**
- Wave 1 is briefs 1 to 4 of 12, run in parallel with no shared file; none changes what Codex's suite reads (D/phase-2/plan.md → `## Waves` → `### Wave 1`).
- It clears what blocks the lean charter in wave 2:
  - It removes the two `CharterCitations` tests, which a charter numbered from 1 would fail.
  - It removes the guides' rule ids, and the rule-citation promise.
  - It stops the backlog check reading Touches (the owner's plan-stop answer, plan.md → `### The Touches decision`).
  - It writes Codex handoff 1.
- It leaves out:
  - The charter text (brief 5, wave 2).
  - Ids in common/, claude/, glossaries and the backlog (wave 3).
  - Codex's own work (handoff 1, run later by Codex).
  - Removal of Touches fields, section tracking and the rest of backlog.py (phase `backlog-and-records`).

**Work as built** (diffstat from `git show --stat`)
1. Guides, `7710b0f4` (AGENTS.md, CLAUDE.md, claude/AGENTS.md; +39/-46).
   - Every RULE id and every `(RULE-…)` heading list is gone.
   - Inline ids became words, e.g. "the charter's reviewer rule", "the proposals rule", "AMC's own rule that the repo says how it is built".
   - The promise "Every rule in the plugin cites the charter rule it serves" is gone from both guides.
   - The claude/AGENTS.md bullet requiring a RULE id is deleted; "The addendum, `claude/CHARTER.md`, adds no rule." stays as its own bullet.
   - "Each release is tried on other projects." is added to AGENTS.md → "How changes are made" (AGENTS.md:52, per the gate).
   - The two AGENTS.md Touches bullets that name `(RULE-…)` and `RULE-<n>` are kept, as the brief says.
2. Tests, `c8c54403` (+0/-52).
   - `class CharterCitations` is deleted whole from common/tests/test_amc_check.py (2 tests) and claude/tests/test_host_layer.py (3 tests).
   - The unused `import re` is removed in the common file only.
3. Touches, `1698a87c` (tools/backlog.py, tools/test_backlog.py; +4/-60).
   - `_check_touches`, its call in `check` and `sections_of` are deleted.
   - The `expand(root, commits)` call and its error stay; the `revs` name goes.
   - Two Check tests and three Touches cases of `test_every_check_error_names_its_entry_and_problem` are deleted.
   - One new test, `test_a_touches_item_naming_a_missing_section_or_file_passes_check`, asserts `check` returns 0.
   - Touches parsing is kept for overlaps, drift, commits and touched.
4. Handoff, `77ed4305`: adds D/phase-2/codex-handoff-1.md (`type: log`, 42 lines).
   - Sections: Why, Order and scope, What Codex changes, Searches.
   - Searches, now → after:
     - RULE ids by file count: 51 → only addendum files keyed by lean ids.
     - RULE ids by count: 296 → only addendum ids.
     - RULE- in codex/CHARTER.md and codex/GLOSSARY.md: 14 → ids naming existing lean rules.
     - `demo` lines: 19 → 9 allowed hits.
     - `exclude_archives`: 19 → 0 if removed, else 15.
     - `permissions.toml`: 2 → 0.
   - Codex's start and wave-3 start conditions are stated as in the plan.

**Decisions**
- Brief 3 removes the Touches check at the owner's plan-stop answer; Touches stay unchecked and keep release 2's id meaning. Records: sup/decisions/20261123T202646Z-plan-phase-2-touches-check.md (named in plan.md → `### The Touches decision`).
- B17 closes at the phase merge (plan.md → `### B17`). No wave 1 brief changes its status.
- RULE-16 small correction `4666ba71`: the guides brief's `test` field loses both ` -t .` (see Mitigations).
- No decision record is written for the reviews: all four had no findings, so no triage and no KNOWN-ISSUES line (each lap's `## Outcome`).

**Exact checks** (as the records show; I ran nothing)
- Each gate's orchestrator commands pass, per the gate files, at the builder commits (the guides at merge `ed34f09a`):
  - The brief's `test`, the three suites, `claude plugin validate claude` (passed with warnings, exit 0; warnings not recorded), `python3 tools/backlog.py check` (61 entries, 0 errors), and `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
  - Counts, common / claude / tools:
    - Tests brief at `c8c54403`: 156 / 64 / 33.
    - Touches brief at `1698a87c`: 158 / 67 / 32.
    - Handoff brief at `77ed4305`: 158 / 67 / 33.
    - Guides at `ed34f09a`, which holds all four merged changes: 156 / 64 / 32.
  - Each leftover `git grep` found nothing.
  - The handoff's `test` re-ran each fixed line and each search count.
- The five checks and the Codex suite on the phase branch after the merge are not confirmed by me; they are the session's to report.

**Mitigations**
- Guides gate (sup/gates/phase-2/wave-1/remove-rule-citations-from-the-guides.md):
  - Round 1 was incomplete. Its checker raised no note but said it read the guides "only through the diff and `grep`", not in full. The round was not counted as passing.
  - Round 2, a fresh checker that read the three guides whole: pass, no note.
  - Send-backs 0 of 2.
- Other three gates: one full round each, pass, no note, with every `Must read:` path on the `read:` line.
- C17 (sup/issue-candidates.md lines 208-217):
  - The guides brief's `test` as approved exited 1 even without the change. Cause: `discover -t .` refuses claude/tests and common/tests, which have no `__init__.py`.
  - Fix: `4666ba71` removed both ` -t .` and nothing else.
  - Session check before the fix: the corrected command exits 0 at `7710b0f4` (67 / 158 tests) and 1 on the phase branch before the change (the grep finds 37 rule-id lines), so it fails without the change.
  - The brief's own gate round 4 (lines 60-76) rechecked the diff: C17 resolved, no new note, pass.
  - The orchestrator writes no known-issues line.

**Policy-deferred limitations and accepted risks**
- No deferrals under `release-readiness-v1`, no KNOWN-ISSUES changes, and no open findings. C17 is resolved.
- Standing consequences of the owner's Touches decision (plan.md → `### The Touches decision`):
  - Touches now go unchecked until phase `backlog-and-records`.
  - `overlaps`, `drift`, `commits` and `touched` may read stale items.
  - The ids in Touches keep release 2's meaning.
- Guides: the two Touches bullets in AGENTS.md still contain `RULE`. That is intended: `git grep -n RULE` over the guides returns only those two (brief text).
- Until Codex's commit, `References.test_shared_named_actions_and_host_rules_are_defined` fails from brief 5's merge. The plan and the handoff expect this.

**Review**
- Laps used: 1 of 5 for each of the four briefs. Verdict: ready, no findings, reviewer Codex (gpt-6-astra, xhigh).
- Each lap read the brief, the diff `amc/d0001/phase-2...HEAD`, the files the diff touches and docs/GLOSSARY.md. Each outcome says the lap "read the whole change".
- Reviewed revisions: `ed34f09a` (guides, the builder's commit with the phase branch merged over it), `c8c54403`, `1698a87c`, `77ed4305`.
- Nothing was fixed after review, so no correction is waiting for a lap.

**What "continue" permits**
- Wave 2 is brief 5 alone: "Write the lean charter and its Claude addendum".
  - Files: common/CHARTER.md, claude/CHARTER.md, common/reference/session.md (the RULE-22 tree added to `## Setup`), claude/tests/test_host_layer.py (the `ADDENDUM` re-pin).
  - It runs after briefs 1 and 2, which are now merged.
  - It is gated and reviewed like any change, merges into amc/d0001/phase-2 only, and goes to main only at the phase merge.
- The owner stops after wave 2. `amc.json` has `stops: [plan, wave, merge]` (per the plan). The owner approves both files word for word, with the full text in the question, brief 5's report and the Codex failure. A change the owner asks for is a RULE-16 brief rewording the files, and the stop is asked again. Nothing later starts before approval.
- After approval:
  - Codex handoff 1: Codex starts only once briefs 1 to 5 are merged, the owner has approved, no brief is building and git status is clean.
  - Wave 3: briefs 6 to 12 start only once Codex's change is committed on the phase branch, git status is clean, and the Codex suite and `backlog.py check` pass there.
  - Briefs 6 to 12 are common/ and claude/ id removal, both glossaries and docs/ ids. All of it is gated and reviewed.
  - Then closeout and the merge stop, with the Codex suite result in the question.

doubt: I could not confirm the post-merge state of the phase branch: counts at `3eede089` and the `claude plugin validate` warnings are unrecorded.
doubt: Per the guides gate record, the guides review lap reviewed merge `ed34f09a` (the builder's commit plus the phase branch), not the builder's commit alone, so the guides diff is read through the merge. The lap file says the lap read the whole change.
doubt: The guides builder appended "Each release is tried on other projects." to the end of an existing paragraph in AGENTS.md → "How changes are made", and the replacement wording for RULE-3 lengthened an intro line. The brief allowed either placement of the sentence; the checker accepted both.

candidate issue: none

**Options:** Continue (Recommended) — Wave 1 is approved. The run ends here; after you clear, /amc:pbbm starts wave 2, the lean charter brief (Opus, high effort), gated and reviewed, and then asks you to approve the charter's wording. | Stop — Nothing more starts. A handoff note is written and committed, and /amc:pbbm resumes from here later.

**Answer:** Continue (Recommended)
