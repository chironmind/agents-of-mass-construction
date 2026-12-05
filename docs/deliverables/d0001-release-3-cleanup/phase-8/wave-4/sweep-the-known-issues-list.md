---
type: brief
summary: Sweep docs/KNOWN-ISSUES.md - remove the 40 lines the plan settles and each of Codex's 20 lines its handback reports fixed or gone, with the line's carried copy; keep the owner's four and each unfixed line byte for byte; rewrite only the summary.
phase: 8
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/point-the-guides-at-the-cut-backlog-tool, wave-1/say-blocking-finding-where-a-review-laps-findings-are-meant, wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog, wave-3/write-codex-handoff-1]
files: [docs/KNOWN-ISSUES.md]
test: "P=$HOME/Projects/amc-probes/sweep-the-known-issues-list && mkdir -p \"$P\" && export TMPDIR=\"$P\" PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -I -c 'import re,sys,subprocess as sp; g=lambda *a:sp.run(a,capture_output=True,text=True); M=g(\"git\",\"show\",\"main:docs/KNOWN-ISSUES.md\").stdout.split(\"\\n\"); H=g(\"git\",\"show\",\"HEAD:docs/supporting/codex-d0001-phase-8/handback.md\"); H.returncode and sys.exit(\"handback.md is not committed: unsettled, a blocker for the owner\"); N=[8,42,44,46,48,50,54,56,58,60,62,64,66,68,72,86,88,90,92,94]; P=[l.split(\" | \",3) for l in H.stdout.split(\"\\n\") if l.startswith(\"- KI \")]; idof=lambda l:re.match(r\"- [0-9-]+ . ([^:]+):\",l).group(1); len(P)==20 and all(len(p)==4 and p[0]==\"- KI %d\"%n and p[1]==idof(M[n-1]) and p[2] in (\"fixed\",\"gone\",\"unfixed\") and p[3].strip() for p,n in zip(P,N)) or sys.exit(\"handback does not hold the 20 lines in the handoff form: unsettled, a blocker for the owner\"); W={n:p[2] for n,p in zip(N,P)}; all(W[a]==W[b] for a,b in [(42,54),(44,56),(46,58),(48,66),(50,68),(86,88)]) or sys.exit(\"a lap-1 line and its carried copy have different words: unsettled, a blocker for the owner\"); G=set(range(10,26))|{28,30,32,34,36,38,40,52,70,74,76,78,80,82,84,96,98,100,102,104,106,108,112,118}; len(G)==40 and all(M[n-1].startswith(\"- 20\") for n in G|{26,110,114,116}) and sum(l.startswith(\"- \") for l in M)==64 or sys.exit(\"main KI differs from the plan\"); R=G|{n for n in N if W[n]!=\"unfixed\"}; E=[l for i,l in enumerate(M,1) if l.startswith(\"- \") and i not in R]; C=[l for l in open(\"docs/KNOWN-ISSUES.md\",encoding=\"utf-8\").read().split(\"\\n\") if l.startswith(\"- \")]; len(E)==4+list(W.values()).count(\"unfixed\") or sys.exit(\"internal count\"); C==E or sys.exit(\"KI lines differ: want %d, found %d\"%(len(E),len(C)))' && python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude issues --base main && test \"$(git grep -n -E '\\bB(1|2|3|4|5|6|7|8|9|10|17|18|20|21|22|23|24|25|26|27|28|29|32|34|37|38)\\b' -- common claude codex AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md docs/KNOWN-ISSUES.md docs/PROPOSALS.md | wc -l)\" = 2"
status: merged
---

# Sweep the known issues list

## Task

Edit `docs/KNOWN-ISSUES.md` only. Remove the 40 lines of "Certain" and each line of "Codex's 20" whose word in Codex's
handback is `fixed` or `gone`. Keep every other `- ` line byte for byte (no reword, no new line). Collapse each run of
blank lines to one. Set line 3 to `summary: AMC's known issues: limitations the user decided to leave open, not fixed until the user moves one into work.`
Write nothing else in the repo; scripts and scratch go in the probe folder `~/Projects/amc-probes/sweep-the-known-issues-list/`
(outside the worktree, not removed). Do not open the records the lines' `decision:` words name.

## Context

KI = `docs/KNOWN-ISSUES.md`: 118 lines, 64 entries (`grep -c '^- 20'`), identical to `git show main:docs/KNOWN-ISSUES.md` at this
brief's base. Line numbers below are those of `main`'s KI (rechecked), and also of the phase branch until you edit.
"Base" for the comparison is `main`: the plan says "byte for byte in `git show main:docs/KNOWN-ISSUES.md`".
No earlier wave of this phase changes KI. Read, with the plan (`phase-8/plan.md` → "Approach" → "Known issues",
"The owner's answers at the plan stop" O4-O7, "Release 2's checks on a removed or changed line", "Codex in step"):

**Certain: 40 lines go** (28 stale, 1 fixed, 10 by O5, 1 by O7):
- stale 28: 12, 14, 15, 19, 21, 22, 23 (review-readiness L1-3, L1-5, L1-6, A1, Impl L1-3 to L1-5); 18, 20, 24 (L1-9, A3, Impl L1-7);
  28, 30, 32, 34, 36, 38, 40 (R3 L1-3 ×2, L1-5 ×2, L2-1 to L2-3); 52, 70 (R4 L1-4 ×2); 74, 76, 78, 80, 82, 84 (RI/Claude L1-1 to L1-4, RI/Codex L1-1, L1-2);
  106, 108, 118 (Readiness records L1-6, L4-1, Codex adaptation L1-5).
- fixed 1: 25 (Impl L1-8, "blocker" wording): fixed by wave 1's rows 3 and 9 (`AGENTS.md` and `claude/templates/project-agents.md`, "each blocking finding"); see `depends_on`.
- O5, 10: 10, 11, 13, 16, 17 (review-readiness records) and 96, 98, 100, 102, 104 (R7 L1-1 to L1-5).
- O7, 1: 112 (progress-page station name; row 5 adds its entry).

**Kept for certain, O6: 26, 110, 114, 116** (phone; progress-page prompt; B37; B38). Never removed.

**Codex's 20** (O4; Codex fixes them in step; its handback reports each). Line, id (the text after the date and ` — `, up to the first `:`);
a carried copy is the same issue at lap 2, `(carried at lap2)` in its text. Pairs, original / copy: 42/54 R6 L1-3, 44/56 R6 L1-4, 46/58 R6 L1-5,
48/66 R4 L1-1, 50/68 R4 L1-3, 86/88 RC integration Codex L1-4. Singles: 8 RC3-LOCAL-2; 60 R6 L2-1; 62 R6 L2-2; 64 R6 L2-3; 72 R4 L2-1;
90, 92, 94 RC integration Codex L2-1, L2-2, L2-3. Total 8 + 12 (six pairs) + 60, 62, 64, 72 + 90, 92, 94 = 20 lines (lines 8, 42-46, 48, 50, 54-58, 60-64, 66, 68, 72, 86-94).
A line goes when its own word is `fixed` or `gone`; a copy goes with its original, so the two words of a pair must be the same word. If a
pair's two words differ (`fixed` against `gone` too), do not choose: remove neither, and report it in `unsettled:`. An `unfixed` line stays (it goes to the merge question).

**The handback**: `docs/supporting/codex-d0001-phase-8/handback.md`, committed by Codex before this wave starts
(handoff: `docs/deliverables/d0001-release-3-cleanup/phase-8/codex-handoff-1.md` → "7. The handback ..."). Read it from `git show HEAD:docs/supporting/codex-d0001-phase-8/handback.md`.
Its form: exactly 20 lines `- KI <line> | <id> | <word> | <evidence>`, in the order above; `<line>` is KI's line number at the handoff base
(= `main`'s, above); `<word>` is `fixed`, `gone` or `unfixed`; fields split on ` | ` (`evidence` may hold more); no other line starts `- KI `.
The `test` checks that form, and that each `<id>` equals the id at that line of `main`'s KI.
**If the handback is missing, or does not hold the 20 lines in this form (count, line numbers, ids, words, a pair that disagrees), or the form
cannot be read as above, stop before any edit and report it in `unsettled:`: a blocker for the owner. Do not infer words, read Codex's commits
for them or work round it.**

**Expected result**: the `- ` lines left are `main`'s 64 less the 40 less each `fixed` or `gone` line of the 20: 4 plus the `unfixed` count (4 to 24),
in `main`'s order. The `test` computes this from the handback and requires the file's `- ` lines to equal it.

**Release 2's check** (read-only; `~/Projects/amc-release`): `issues --base main` skips a line also in `main`'s KI, so a removed line is never
read and a kept line passes only byte for byte; a reworded line is new content and fails. The summary is exempt. If your permissions refuse this command
or another in the `test`, try no other form: report the refusal in `unsettled:`, a blocker for the owner.

`tools/backlog.py` reads KI only to find a `B<n>:` line for a Known gap entry (the `KNOWN_ISSUES` constant and the code that uses it in `tools/backlog.py`; at the phase's base, `git merge-base main HEAD`, lines 27 and 372, which move once earlier briefs of this phase have merged); B37 and B38 (KI 114, 116) stay.

## Tests that pin this behaviour

none: the tests that name KI write fixture files (in `common/tests/test_amc_check.py`: `StatusCommand.test_known_issues`, `MachineryGone.test_a_triage_shaped_record_is_not_a_decision_record` and `DecisionsAndKnownIssues.test_new_known_issue_requires_committed_matching_decision` to `test_known_issue_prose_and_alternate_lists_cannot_bypass_the_check`, at lines 778, 933, 1062-1081 of the phase's base, `git merge-base main HEAD`, which move once earlier briefs of this phase have merged;
`claude/tests/test_host_layer.py:146` reads page text); none reads the real `docs/KNOWN-ISSUES.md`.

## New names

none. The handback's line form is Codex's (handoff section 7); this brief only reads it.

## The leftover check (the `test` ends with it)

S2 (plan → "Leftover check"), `\bB(1|2|3|4|5|6|7|8|9|10|17|18|20|21|22|23|24|25|26|27|28|29|32|34|37|38)\b` over
`common claude codex AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md docs/KNOWN-ISSUES.md docs/PROPOSALS.md`: after this row only KI 114 and 116
(2 lines). Any hit in another file goes in `unsettled:`. The `test` first runs the spec's five `checks` with `TMPDIR` in the probe folder and
`PYTHONDONTWRITEBYTECODE=1`, then the plan's "Test:" items (the line comparison, release 2's `issues --base main`), then S2.
