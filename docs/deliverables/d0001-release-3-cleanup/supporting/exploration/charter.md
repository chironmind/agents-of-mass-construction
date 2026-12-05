---
type: log
summary: Exploration for d0001's intake - the charter rule by rule, its contradictions, what retiring rules costs, and the shape of a lean charter.
---

> Written during intake on 2026-11-22, before the owner's answers. Where it differs from `../intake.md`, the intake record decides.

# Charter audit for release 3 (read-only, 2026-11-22)

Scope: `common/CHARTER.md` (386 lines), `claude/CHARTER.md` (51), `common/GLOSSARY.md` (73), `claude/GLOSSARY.md` (15). I compared each against draft 9 (`3a549350`) and the nine charter commits since then (558ba5a5, 301d8388, 0274a67b, ea4325b6, 299c8919, 5e713fa9, 5c4cf0b9, 9bbf65ad, 8fd4f786). I also read passes 1, 1b, 2-texts and 3 of the consistency audit, and `codex/CHARTER.md` with Read only.

Line references are `common/CHARTER.md` unless a file is named. **V** = verified (I read the text or ran the count). **I** = inferred. Verdicts are my judgement; the owner rules on each.

**Headline (V).** The rules took 231 lines at draft 9 and take 330 now (+99). Four rules account for 74 of those lines: RULE-22 (+40), RULE-12 (+15), RULE-3 (+11) and RULE-36 (+8). Almost all the growth came from three premises: minor findings deferred under an adopted policy, several deliverables per project, and reviewer fallback or continuation. The owner has already ruled on the first in this intake: "Always fixed (Recommended)" (`intake.md:436`, uncommitted).

## 1. Per-rule table

Lines are now / at draft 9. "Cites" counts files in `common/` + `claude/` that cite the rule, with tests and `common/CHARTER.md` excluded; the addendum and the glossaries count (V). No rule has zero citations.

| id | title | now/d9 | change since d9 | cites | verdict | reason |
|---|---|---|---|---|---|---|
| 1 | Orchestrator | 7/7 | none | 16 | keep | core role; its usage clause repeats RULE-32 |
| 2 | Subagents | 4/4 | none | 14 | keep | hand-in over read-in; a barrier |
| 3 | Reviewer | 16/5 | fallback (558b); continuation, replacement and switch (301d); packet checks (299c) | 14 | shorten to d9 size; continuation and packets go to the Codex addendum | 11 lines are Codex-only or unused |
| 4 | User | 2/2 | none | 4 | merge with 13 | same subject |
| 5 | Intake | 8/5 | per deliverable; "execution grants" | 11 | shorten; absorb 34 | grant sentence is Codex's and is repeated 4× |
| 6 | Spec | 5/4 | per deliverable | 8 | keep | |
| 7 | Plan | 6/6 | none | 9 | keep | test census is a barrier |
| 8 | Briefs | 9/9 | none | 11 | keep | barrier; collision-guard wording is stale (pass 1b) |
| 9 | Build | 6/6 | none | 9 | keep | barrier: tests, checks, allowed files |
| 10 | Closeout and merge | 11/7 | completion clause | 4 | shorten | the clause restates 16 and 33 |
| 11 | Checks | 16/14 | rewritten (0274): readiness test, minors deferred; lost the change-checker scope and "never goes to review" | 13 | shorten; one BLOCKING/MINOR definition shared with 12 | contradicts the owner |
| 12 | Reviews | 27/12 | rewritten (301d, 0274, 9bbf) | 23 | shorten to ~d9; taxonomy goes to `readiness.md` | longest rule; contradicts itself |
| 13 | User asked only | 10/9 | + release-blocking limitation, policy adoption, minors exempt | 20 | shorten; merge 4 | the closed list misses cases (§2) |
| 14 | Words | 4/4 | none | 9 | keep | barrier against guessing |
| 15 | Commits name source | 5/4 | + "indexed work" | 8 | keep; drop the added sentence | audit trail |
| 16 | Approved docs change | 7/5 | + deliverable scope | 14 | keep; drop the last sentence | restated in 5, 10, 33 |
| 17 | Secrets | 2/2 | none | 11 | keep | barrier |
| 18 | Records committed | 6/5 | resolved tree; attempt indexes | 5 | shorten | pending demo decision; attempt index is Codex-only |
| 19 | Docs short | 6/6 | none | 7 | keep | its caps omit `risks` 150 (`common/defaults.json:5`) |
| 20 | Starts small | 3/3 | none | 6 | keep | barrier against over-building; breached since d9 (§2F) |
| 21 | Markdown first | 5/5 | none | 4 | keep | |
| 22 | Layout | 66/26 | deliverable hierarchy, legacy d0001, index, second tree, byte preservation (ea43) | 11 | move to a procedure; keep 2 lines | mechanics; 40 of the 99 added lines |
| 23 | Supporting folder | 4/4 | none | 10 | keep; drop the hook promise | |
| 24 | Proposals | 7/7 | none | 11 | shorten | plugin lists point to BACKLOG since 11-20 |
| 25 | Built with own process | 7/4 | inverted (8fd4) | 1 | move to repo AGENTS.md | governs this repo, not a run; clause is transitional |
| 26 | Demo project | 4/4 | none | 2 | drop, or fold into "done when" | only defines a term |
| 27 | Fresh context | 5/4 | + deliverable pin | 15 | keep; drop the pin | barrier; the pin is said 3× |
| 28 | Progress visible | 6/5 | + history, hosted snapshots | 14 | shorten; snapshots go to Codex | Codex Sites are disabled |
| 29 | Risk check | 6/6 | none | 11 | keep; setting values go to `settings.md` | barrier |
| 30 | Release review point | 4/4 | none | 6 | move to the maintainer guide | maintainer duty, not run behaviour |
| 31 | Models per role | 4/4 | none | 8 | shorten into 2 / addenda | its lap-record sentence repeats RULE-3:41 |
| 32 | Usage | 8/6 | + fallback sentence | 14 | shorten; drop fallback | Claude has no fallback |
| 33 | One command | 7/5 | per deliverable; pending intent | 12 | shorten | pending intent is Codex-only and has not happened |
| 34 | Design optional | 5/4 | resolved dir | 14 | merge with 5 | host details already in addenda |
| 35 | Project guide | 6/6 | none | 7 | keep | |
| 36 | Known issues | 19/11 | rewritten 4× (0274, 5e71, 5c4c, 9bbf) | 17 | shorten back to d9's shape | heading contradicts body and owner |
| 37 | Vendor areas | 7/7 | none | 3 | keep; fix its last sentence | barrier |

## 2. Contradictions

**A. Rule against rule, or against itself (V)**
1. Minors. RULE-11:105-107 "recorded and deferred under RULE-36" and RULE-12:126-128 "deferred … without a fix or another lap. The owner alone schedules that work" both oppose the RULE-36:282-283 heading, "fixed or recorded as a known issue, at the agent's discretion".
2. RULE-36 against itself. The heading gives the agent discretion; the body says "Agents record minor findings under that policy" (:289) and "Only the user moves deferred work into a spec, plan or RULE-16 change" (:299).
3. RULE-12 against itself, :125-127: "A defensive safeguard is not automatically minor … Other defects and defensive improvements are MINOR".
4. RULE-13:144 lists the only times the user is asked and misses four questions other rules require: the lap limit (RULE-12:135-137), the send-back limit (RULE-11:114-115), an existing AGENTS.md (RULE-35:268-270) and the owner accepting a blocker (RULE-12:128). The list covers them only if its catch-all, "a blocker the orchestrator cannot resolve", is read that way (I).
5. RULE-10:88-89 has the closeout name "any finding the user chose to leave unfixed", while RULE-12 and RULE-36 let an agent defer findings without the user.
6. "Review policy" means two things. In "Why" :16 and RULE-3:35 it is the fallback setting (`review_fallback`, `common/defaults.json:4`). In RULE-13:148 it is the readiness adoption in `docs/supporting/review-policy.md`.
7. Duplicates that can drift: the lap record (RULE-3:41, RULE-31:345-346); the usage check (RULE-1:24-25, RULE-32:349-350); "earlier approvals don't carry over", five times (RULE-5:60, RULE-10:95-97, RULE-16:168-169, RULE-33:360-361, addendum :28-29) plus `GLOSSARY.md:73`; the deliverable pin (RULE-27:325-326, RULE-33:357-358, addendum :21-22).

**B. Charter against addendum (V)**
8. The preamble, :4-5, says an addendum "never contradicts this page". `claude/CHARTER.md:4-5` says "where it seems to contradict the common charter, the common charter wins".
9. The fallback. "Why" :15-17, RULE-3:34-46 and RULE-32:351-352 ("evaluate the configured RULE-3 fallback before stopping") assume one. `claude/CHARTER.md:13-14` says "no fallback reviewer and continues no reviewer session", and `host-claude.md:74-78` agrees. Yet `common/defaults.json:4` gives every Claude project `"review_fallback": "usage-only"`.
10. `claude/CHARTER.md:3` reads "Addendum to Charter Draft 9 … 2026-11-06", but the file changed twice on 11-15 and on 11-17. `codex/CHARTER.md:3` carries the same label.
11. Addendum :40 says "Opus is recommended". The owner said on 2026-11-14 "the default orchestrator is going to be fable" (`pass-1.md:96`).
12. Addendum :33 has the progress page "updated after every step"; `stage-common.md:537` says "Update only at" listed points.
13. `codex/CHARTER.md:21-26` (one-shot grants) and :43-44 (a hosted Sites trial) add behaviour the common charter lacks, although the addendum says "adds no rules" (I: whether these count as rules).

**C. Charter against glossary:** see §6.

**D. Charter against the owner (V)**
14. The owner said on 2026-11-21: "Minor issues are supposed to be fixed, anything saying otherwise it's a bug". Against it: RULE-11:105-107, RULE-12:126-128, RULE-12:141 ("Zero open defects is not required"), RULE-13:150-151, RULE-36:289-290, and seven glossary rows (§6). Draft 9's RULE-12 agreed with the owner: "Every open minor finding is fixed before approval or merge … left unfixed only by the user's recorded decision".
15. "Why" :12-17 lacks the purpose the owner added: "fills in the gaps and provides barriers to AI agents" (`intake.md:430`).
16. The header. :3 still says "Draft 9, 2026-11-06" after nine later commits, and :6 says "Only the maintainer changes this page". Commits 301d8388 and ea4325b6 changed the charter inside feature commits of 19 and 40+ files, applying wording "approved in approval.json". Whether the maintainer saw that exact wording is unknown (I).
17. RULE-24:275-279 says the plugin's proposals lists hold "one line per idea". The repo's CLAUDE.md and `common/PROPOSALS.md` say they only point to `docs/BACKLOG.md`.
18. RULE-37:313-314 says "records in its own `docs/supporting/<work>/` folders". This deliverable's records are under `docs/deliverables/d0001-…/supporting/`.

**E. Charter against "Not in v1" and "v1 is done when"**
19. :370 excludes "layered boundary guards beyond the diff check". Several exist (V): the stray check (`amc_check.py:8`), the `.claude/settings.json` deny rules (addendum :24-25), the two deliverable boundary hooks (`host-claude.md:277`, :375) and the hook RULE-23:265 promises. Whether these count as "boundary guards" is a reading (I).
20. Commit 558ba5a5 deleted d9's "Reviewers other than the opposite provider, until there is demand" when it added the fallback. The glossary's `reviewer` row (:47) still says "The other provider … Required in v1" (V).
21. :378 says "Each edition meets these on its own demo run", and no record says either edition has. RULE-25 now keys off "release 1 (2026-11-21)", while RULE-3:46-47 ("required in v1"), RULE-18:176-177 ("After the demo project, the maintainer decides") and RULE-26 still key off v1 and the demo. "v1" is an open state the charter never closes (V text; I status).

**F. RULE-20 against machinery for cases that have not happened.** RULE-20:184-185 says "An edge case … is handled only after it has actually happened, and the fix names where it happened."
- RULE-22 (:225-227, :237, :240, :257-260) covers legacy registration with nested d0002, a byte-exact snapshot of the legacy handoff, `start-recovery/` and preserving "all earlier tracked bytes". No project has had a second deliverable: project-a and project-p have no `docs/deliverables.md`, and this repo's index was created today with d0001 only. ea4325b6 cites a plan, not an incident (V).
- RULE-3:42-46 covers replacement sessions, provider switches and "unknown or altered history". The Claude edition has neither (`host-claude.md:74-78`, V).
- RULE-33:360-361 and addendum :29-31 cover "pending intent" and a host transfer that "settles pending intent on both hosts". Neither has happened (I, per intake D2).
- RULE-28:332's hosted snapshots wait on Codex Sites, which "stay disabled until … trial" (`codex/CHARTER.md:43-44`, V).
- Within RULE-20: the regression clauses (RULE-11:108-113, RULE-12:129-131) answer a real incident. The owner wrote on 2026-11-15: "when we fix an issue we shouldn't be introducing more issues" (`review-readiness/owner-direction.md`, V).
- RULE-21's letter holds: the machinery is in deterministic stdlib scripts (`amc_context.py`, `amc_review_policy.py`) (I).

## 3. Rules that don't make sense (worst ten, V)
1. RULE-3:42 "Continued laps additionally bind native turn/result identities and the evidence chain."
2. RULE-3:45-46 "Every continued turn checks its new packet and retained context; unknown or altered history cannot authorize an incremental review."
3. RULE-3:36-37 "an edition that sends its reviewer a packet also checks capability and packet/context." In `common/` and `claude/`, "packet" appears only here and in `amc_check.py`.
4. RULE-11:108-109 "An incomplete fix keeps its earlier id; a newly reported concern is not automatically a new regression."
5. RULE-11:110 and RULE-12:119 "necessary affected-boundary evidence": defined nowhere, and nobody is named to judge what is "necessary".
6. RULE-12:125-127 "A defensive safeguard is not automatically minor: credible serious harm may block. Other defects and defensive improvements are MINOR".
7. RULE-12:139-141 "Review completes when … and no authorized blocking-fix review remains due."
8. RULE-12:143 "Full replies, stable ids and actual review coverage remain queryable." Addressed to no one; cannot be checked.
9. RULE-36:293-294 "a missing assessment of an essential release constraint is identified explicitly". The term is in no glossary.
10. RULE-22:251-252 "…host sidecars, … attempt index and private evidence stay project-wide." None of these terms is defined, and in `common/` and `claude/`, `executions/` is named only here.

Runners-up: RULE-10:95-97 "grants no authority for another deliverable or owner acceptance beyond recorded decisions"; RULE-15:161 "New indexed work also names its deliverable identity."; RULE-32:352 "This never extends a quota or waives usage reserves."; `claude/CHARTER.md:36` "Claude's artifact and recorded approval behavior are retained."

## 4. Shape of a lean charter (I; estimates)

Principles, sorted by the owner's test:
- **Audit trail:** 1 (answers word for word), 5, 14, 15, 18, 23, 28.
- **Staged process:** 5-10, 16, 27, 33.
- **Independent review:** 3, 11, 12.
- **Barriers:** 2, 7-9, 17, 19, 20, 21, 24, 29, 32, 36, 37.

Mechanics to move out: RULE-22's trees, legacy and byte rules (to a deliverables reference); RULE-3's continuation, packets and switches (Codex addendum); RULE-12's regression and defensive taxonomy (`readiness.md`); RULE-13's list (`session.md`, or fixed in place); RULE-29's setting values (`settings.md`); RULE-31 (the addenda, one clause left in RULE-2); RULE-34's host details (already in the addenda); RULE-30 (maintainer guide); RULE-25 (the repo's AGENTS.md).

To drop: RULE-26; the fallback sentences in "Why" and RULE-32; RULE-18's pending clause once the owner decides it; RULE-23's hook promise; and the post-d9 sentences for the deliverable and continuation premises, if the owner rules those out.

| Section | Rules | ≈ lines |
|---|---|---|
| Header + purpose (with the barrier sentence) | — | 10 |
| Who does what | 1, 2, 3, 13 (+4) | 20 |
| Stages | 5 (+34), 6, 7, 8, 9, 10 | 37 |
| Rules | 11, 12, 14, 15, 16, 17, 18, 19, 20, 21 | 55 |
| Records | 22 (2 lines + pointer), 23, 35 | 12 |
| Keeping it small | 24, 36, 37 | 17 |
| Context and progress | 27, 28, 29, 31 (1 line), 32, 33 | 28 |
| "Not in v1" / "done when", if kept | — | 15 |

That leaves **32 rules and about 190 lines**, against 37 rules and 386 lines now and 286 lines at d9. Dropping the v1 sections and folding RULE-29 and RULE-31 into procedures gives about 30 rules and 165 lines.

## 5. What renumbering or retiring costs (V)

`RULE-<n>` citations (occurrences / files):

| Area | Non-test | Tests |
|---|---|---|
| `common/` (charter excluded) | 512 / 30 | 25 / 2 |
| `claude/` | 226 / 24 | 40 / 5 |
| `tools/` | 0 | 8 in `test_backlog.py` |
| root AGENTS.md + CLAUDE.md | 26 | — |
| `docs/BACKLOG.md` | 65, including 14 "Touches" lines keyed on charter headings | — |
| `common/CHARTER.md` itself | 77 | — |
| **`codex/`** | 295 in 50 files (3 in 1 test); cites no RULE-6, 10 or 26 | |
| Historical records (`docs/`, temp excluded) | 46,842 in 880 files | |

Tests that enforce citation:
- `common/tests/test_amc_check.py:1317-1334`: every `.md` under `common/{skills,agents,reference,templates}` cites at least one rule, and only ids written as `**RULE-n ` in the charter. RULE-31 to RULE-34 must each be cited (hard-coded).
- `claude/tests/test_host_layer.py:272-302`: the same for `claude/`. The addendum and the Claude glossary may name only defined ids. The RULE-31 to 34 list is hard-coded here too.
- `claude/tests/test_host_layer.py:186` and `:223` pin the addendum's RULE-3/12 paragraph word for word.
- `claude/tests/test_host_layer.py:182` pins `amc-checker.md:52`, "Tag each note (RULE-11, RULE-12), under `release-readiness-v1`:".
- `codex/tests/test_host_layer.py:54-58`: Codex files must cite ids that appear anywhere in the charter's text (a looser regex).
- `tools/backlog.py:412-441` (`check`): every "Touches" line naming `common/CHARTER.md → RULE-n` must match a `- **RULE-n` heading (`backlog.py:102-105`).
- Not enforced: citations in script docstrings, and "an id is never reused".

**Retiring in place** means: (1) remove the heading; (2) re-point that id's citations (the "cites" column) plus Codex's own, e.g. RULE-34 has 14 + 11 Codex files, RULE-30 6 + 7, RULE-25 1 + 1, RULE-26 2 + 0; (3) have Codex re-point its files on the same branch (RULE-37); (4) edit both hard-coded RULE-31 to 34 tests if RULE-34 merges into RULE-5; (5) fix the open BACKLOG "Touches" lines; (6) re-pin the addendum and checker strings. If a "retired ids" line is ever written as `**RULE-n `, both tests would treat the id as live; Codex's looser regex accepts any mention.

**Renumbering** breaks the never-reused promise. It also rewrites about 900 live citations outside `codex/` plus 295 inside it, and changes the meaning of 46,842 historical citations.

## 6. Glossary (V unless marked)

**Unused terms.** None has zero uses outside the glossaries. Four are nearly unused: "follow-up lap" (1 file, `stage-common.md:35`), "maintainer notes" (1 script), "settings file" (2 scripts), and "readiness policy", which no procedure or rule uses; only `claude/AGENTS.md:83` and a `progress.html` comment do.

**Rows that disagree with the charter or with another row:**
- `reviewer` :47 ("The other provider … Required in v1") against RULE-3's fallback, and against `reviewer session` :54 ("A qualified adapter may retain it").
- `stage` :57 ("Intake and spec come first, once per project"), `intake` :31 ("opens a project") and `spec` :56 against RULE-5/6 and the glossary's own Deliverable context (:69-73).
- `checker` :15: a change reads its brief, its inputs and the project glossary, and later checks read "only the open notes and the fix's diff". RULE-11:101-103 and :109-110 say otherwise.
- `lap` :35 ("After the last, the user decides whether to run another") against RULE-12's three options (:135-137) and its "affected-boundary evidence".
- `blocker` :10 ("A problem the orchestrator cannot resolve") against RULE-12's "blockers", which are BLOCKING findings (:128, :136, :139).
- `finding` :24, `checker note` :16, `candidate issue` :12, `known issues list` :34 ("owner-controlled backlog … Only the owner schedules work") and `follow-up lap` :25 oppose the RULE-36 heading and the owner.
- `handoff note` :28 against RULE-22:236, where the handoff is now a pointer.
- `closeout` :18, `decision record` :20, `design` :22, `gate record` :27 and `intake record` :32 give only legacy paths.
- `usage gate` :62 ("the part that fits may start") against RULE-32:350 ("not started"); the two can be reconciled (I).

**Rows that exist only for premises the cleanup may drop:**
- Minor deferral (the owner has ruled minors are always fixed): `readiness policy` :45, `triage` :46, `candidate issue` :12, `outcome` :39 (`## Outcome` appears only in `stage-common.md` and 1 Codex file), `follow-up lap` :25.
- Reviewer continuation (D3): `reviewer session` :54.
- Several deliverables (D2): the "Deliverable context" section :67-73. The phrase appears elsewhere only at addendum :25 and in one error string.

## 7. Barriers to keep for certain (V)

| Failure mode | Rules |
|---|---|
| Reviewing one's own work | RULE-3 "The orchestrator and authors never review their own work"; RULE-1 checks before review |
| Straying outside allowed files | RULE-9 "stay within the files its brief allows"; RULE-24 (no writes to the plugin); RULE-37 |
| Weakening a test to pass | No rule names it. Held jointly by RULE-7 (a brief's files include every pinning test), RULE-8 (proving test; fakes copy the real signature), RULE-9, RULE-11:115-116 ("does not turn a failed check into a pass"), RULE-29 ("never works around a safeguard") and done-when 3 ("no limit's setting was raised") |
| A fix that breaks working code | RULE-11:110-113, RULE-12:129-131, RULE-36:291-292 (owner incident, 11-15) |
| Unverified or misreported claims | RULE-11 "Record the evidence and limits of verification"; RULE-12 "do not silently downgrade … or mark … fixed", "not re-reviewed"; RULE-31 model "as the host reports"; RULE-36 "do not invent an answer" |
| Guessing instead of asking | RULE-5 (interview), RULE-14 ("not guessed"), RULE-13's catch-all |
| Context rot, lost work | RULE-2, 18, 23, 27; RULE-32 "A stop saves the work"; RULE-33 "never discarded" |
| Over-building, scope creep, bloat | RULE-16, RULE-20, RULE-24, RULE-19 ("content is never dropped to fit") |
| Secrets; runaway loops and cost | RULE-17; RULE-11 send-back limit, RULE-12 lap limit, RULE-32 usage gate |

The deferral wording hollows out several of these (compared with d9):
- **RULE-11:** d9 blocked a note that "contradicts an input, the charter or a glossary, or would leave the next agent unable to act". Such a note is now minor and deferred, which also hollows RULE-14. d9's "the work never goes to review" after the send-back limit is gone.
- **RULE-12:** d9 fixed every minor before approval or merge. Now there is no fix, and "Zero open defects is not required".
- **RULE-9:** a change merges with open minors ("no open blocking finding"). **RULE-20:** breached in practice by the §2F machinery.
- **RULE-36:** d9 added a known-issue line "only by the user's explicit decision". Agents now add them unasked, so the list no longer records the user's decisions.
- **RULE-13:** d9 named open minors at approval. Now they are "not a new approval interruption", and `pass-1.md:60` finds no route to escalate a minor the orchestrator cannot decide.

## Rulings only the owner can give
1. Minor findings: the answer was "Always fixed". Should the charter go back to d9's wording (fixed before approval or merge, left unfixed only by the user's recorded decision), or get a new wording?
2. Checker blocking test: d9's (contradicts an input, the charter or a glossary) or the readiness test (cannot proceed, release constraint, regression)?
3. Reviewer fallback and session continuation: keep them in the common charter, move them to the Codex addendum, or drop them?
4. Multi-deliverable and legacy machinery: keep it in the charter, move it to a procedure, or drop the legacy and host-transfer parts?
5. Raw review exchanges (RULE-18): keep them, or stop keeping them?
6. The v1 frame: keep "Not in v1", "v1 is done when" and RULE-26, reword them around releases, or drop them?
7. Repo-governance rules (RULE-25, 30, 37, and RULE-24's plugin lists): keep them in the charter, or move them to the repo's AGENTS.md?
8. RULE-13: keep a closed list and complete it, or state the principle and keep the list in `session.md`?
9. Ids: retire in place and leave gaps, or renumber? If retiring, should the charter list the retired ids?
10. The purpose: add "fills in the gaps and provides barriers to AI agents" to "Why this exists", or keep it to the audit trail?
11. Header and authority: should an approved wording reach the charter by a charter-only commit, word for word, or as it does now?
