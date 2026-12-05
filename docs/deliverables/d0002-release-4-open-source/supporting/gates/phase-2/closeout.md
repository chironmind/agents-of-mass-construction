---
type: log
summary: "Pre-review gate of phase-2/closeout: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok, `issues --base main` ok; the spec has no `doc_checks`. The spec's `checks` on the phase branch, all exit 0: common/tests 48 tests OK; claude/tests 57 OK; tools 137 OK; `python3 tools/backlog.py check` 89 entries, 0 errors; `claude plugin validate claude` passed with 1 warning (no author information); `python3 tools/leak_check.py` 3449 files, 0 hits.

read: ./docs/deliverables/d0002-release-4-open-source/phase-2/closeout.md, ./docs/deliverables/d0002-release-4-open-source/phase-2/plan.md, the four briefs under ./docs/deliverables/d0002-release-4-open-source/phase-2/ (frontmatter, line counts and a grep for plan line-citations only), every lap file under ./docs/deliverables/d0002-release-4-open-source/supporting/reviews/phase-2/ (headings, findings, outcomes), every gate record under ./docs/deliverables/d0002-release-4-open-source/supporting/gates/phase-2/ (plan, risks, brief/*, wave-1/*, wave-2/*; key lines), ./docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md (dispositions of C1 to C20, full text C14 to C20), ./docs/KNOWN-ISSUES.md, the C19 and C20 decision records, the three plan and wave approval records under ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/, ./docs/deliverables/d0002-release-4-open-source/supporting/gates/spec.md (Round 8), git log (both outputs, plus git show of the named commits and the spec diff), ~/Projects/amc-release/common/CHARTER.md (RULE-10, 13, 16), ~/Projects/amc-release/claude/CHARTER.md, ./docs/GLOSSARY.md

Extra checks:
1. C20 line (added 4ff9ff1e, reworded cd14d324): the line's issue, where, why-not-now, revisit and decision link all match the record. The record and the 4ff9ff1e commit body hold the user's answer "Leave open until by-hand step (Recommended)" word for word. OK.
2. Every candidate C1 to C20 has a disposition update or a decision; none is left undecided. OK.
3. The required checks pass as reported. No required regression is open. The plugin validation warning (no author information) is not a failure. OK.
4. The closeout's hashes, verdicts and finding ids match the inputs, except as noted below. No home path, user name, non-noreply email or other project's name found.

Notes:
N1-1 [minor] closeout.md:22 — says the issue-forms brief's "tests changed twice" at the brief stage. The brief's test changed in three commits: 784a6eb5 (L1-2 first fix), d27f8fa0 (L1-2 again), d572e426 (G3-1, the apostrophe check). Line 88 does list all three. Evidence: the gate record `gates/phase-2/brief/add-the-issue-forms-and-pr-checklist.md`, rounds 2 to 4, and the commit stats. Change "twice" to "three times".
N1-2 [minor] closeout.md:55 — cites commit `4f4d009a` as the commit of the spec change. `git show 4f4d009a --stat` touches only issue-candidates.md and amc-notes.md; the spec.md edit is in `3208a2d1` (the gate 8 commit). 4f4d009a is the commit that holds the user's answer. Name `3208a2d1` for the spec edit, keep 4f4d009a for the approval, and give the same split at line 49 and line 56.
N1-3 [minor] closeout.md:93 — says AMC notes were added in `7bdd4b14` and `ae5ad59f` only. 4f4d009a also adds a line to docs/supporting/amc-notes.md, so the list is incomplete. Add 4f4d009a, or say "among others".

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of round 1's minor notes (N1-1, N1-2, N1-3)
- Commands before the checker: `frontmatter` ok, `caps` ok, `issues --base main` ok. The diff given is `git diff 3cea16c7 -- docs/deliverables/d0002-release-4-open-source/phase-2/closeout.md`.

read: diff

- N1-1 resolved. Line 22 now says "changed three times".
- N1-2 resolved. The spec edit is now named `3208a2d1` and the approval `4f4d009a`, at the C19 bullet (line 49) and the "Changes to the approved documents" spec bullet (line 55). The fixer is right about line 56. In the diff's context it is the "Plan and briefs" line and holds no `4f4d009a`, so leaving it unchanged is correct.
- N1-3 resolved. Line 93 now lists `7bdd4b14`, `ae5ad59f` and `4f4d009a`.
- New problems: none. The diff adds no wrong hash. The `3208a2d1` hash matches the gate 8 commit you named. No meaning changed, and the diff adds no home path, user name, non-noreply email or other project's name.

One thing I did not check: the parenthetical on line 93, "(the builder's placeholder report; the builder removed the test's probe folder)", still describes only the first two commits. That is not a note, because it is unchanged and the sentence stays true.

pass
