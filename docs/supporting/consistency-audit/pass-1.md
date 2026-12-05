---
type: supporting
summary: Consistency audit pass 1 (2026-11-20) - the owner's decisions since 2026-11-14 checked against the plugin's texts (common/, claude/, root; codex/ not read). 34 plugin decisions; one contradicted (minor findings, M1, in 22 places, charter included), eight missing (all on the map, none planned), five planned, three superseded, seventeen said; seven ambiguous places. Read-only; one Opus agent, $4.29 at list.
---

# Consistency audit, pass 1: the owner's decisions against the texts

Asked by the owner on 2026-11-20 ("Let's run it now and do a pass 3 that then looks at what
is left to do in our groups and if we're doing anything redundant"), after the minor-findings
rule was found contradicted a second time. One Opus 5.5 agent, read-only, wrote no file;
its report follows as it returned it. Cost: 68 requests, 10,046,793 tokens, $4.29 at list
(re-reads $1.95, newly cached $1.14, output $1.20), peak context 228,334 tokens.

Scope: decisions from 2026-11-14 on; `codex/` not read; of `findings.md` only its closing
section. Older decisions (2026-11-01 to 13) are pass 1b.

## Sources read
- docs/supporting/claude-usage-feedback/interview.md: the whole file (134 lines).
- docs/supporting/claude-usage-feedback/changes.md: lines 1-48 ("Decisions the owner has already made") and 114-333 (the C and S items, for owner quotes). This file is modified and uncommitted in the working tree.
- docs/supporting/codex-usage-feedback/interview.md: the whole file. Every entry (I1 to I9) is dated 2026-11-13, before the window. I kept I3 because the map still schedules it.
- docs/supporting/codex-work-review/findings.md: only "Across the whole: what to keep, simplify and remove, and in what order" (lines 1114-1242).
- ~/.claude/plans/amc-open-work-map.md: the whole file.
- Plans. I read the owner sections, and also some neighbouring sections to tell built from unbuilt. That goes beyond the brief's limit.
  - orchestrator-context (folder untracked): Your words, Interview, Design, Charter, Choices, Not verified, Review state.
  - status-and-bookkeeping: Your words, Interview, Choices, Not verified.
  - small-claude-items: Your words, Choices, Not verified, Review state.
  - launches-and-usage: Your answers, design 7, Rules, Choices, Not verified, Review state.
  - away-from-desk: Your answers, designs 2, 4 and 5, Choices, Not verified, Review state.
  - one-policy: Your answers, designs 1 and 5, Charter wordings, Choices, Review state.
  - readiness-records: Choices, Review state (interviews 1 to 4).
  - lap-past-limit: Context, What is true today, Charter, The change, Review state.
  - reviewer-route-removal: Context to Decisions, Charter wording, Review state.
  - deliverables-claude: Decisions, Out of scope, Interview, Review state.
- review/*-triage.md: grepped for owner quotes. Read excerpts of away-from-desk lap 1, readiness-records lap 1, one-policy laps 1 and 2 and implementation lap 4, and lap-past-limit laps 1 and 2.
- Memory: all 13 feedback-*.md files. Also the first 600 bytes of claude-reviewer-continuity/sizing-amendment/owner-review-stop.json, only to date a quote.
- Plugin texts: grepped across the whole list per subject, then read the matching ranges.
  - Charters: common/CHARTER.md 18-48, 98-156, 160-172, 278-360; claude/CHARTER.md whole.
  - Reference: readiness.md whole; stage-common.md 100-112, 170-192, 260-345, 496-530; stages build.md 66-88, merge.md 46-58, intake.md 50-66, plan.md 66-78; host-claude.md 20-80, 117-138, 140-240, 360-377; settings.md 48-56.
  - Agents and templates: checker 50-60, builder 22-32; review-document.md 1-30; project-agents.md whole; known-issues template head.
  - Other: glossary rows; claude/AGENTS.md 70-85; docs/KNOWN-ISSUES.md 1-20 plus greps.
- Not read: codex/; the rest of findings.md, so piece 5 F2 was not read; docs/supporting/review-policy.md beyond one grep (it is not on the list).

## Contradicted
- M1 2026-11-19 "for minors and nits it is up to the AI discretion to decide whether to fix or put in known issues. If the ai can't decide it can escalate to the user" (away-from-desk/review/plan-lap-1-triage.md:14-16). Restated 2026-11-20: "the orchestrator decides whether or not to fix minor issues based on context, and if it cannot decide it refers back to the human" (map group 18, lines 204-206). It is on the map as group 18, with no plan yet.
  Procedures, ordered by how much they steer a run:
  - common/reference/stage-common.md:332-334 (Review lap step 7): "No automatic minor-fix dispatch, another lap or per-issue question. The owner alone schedules deferred work." — The fix is never the orchestrator's choice, and there is no way to escalate.
  - stage-common.md:315-318 (step 5): "Dispatch only unresolved blockers … Do not send minor findings or deferred checker notes along as extra fix work." — Forbids fixing a minor.
  - common/reference/readiness.md:39-40: "MINOR: … Record and defer under the adopted policy; no fixer, extra lap or per-issue approval question." — Forbids both the fix and the escalation.
  - readiness.md:146: "Dispatch only the selected blocker fixes" — Same.
  - readiness.md:13-16, the policy question every project is asked (project-a adopted under it on 2026-11-19): "other findings are recorded for later, and only the owner schedules that work" — Tells the owner the opposite of M1.
  - readiness.md:77: a `fixed` row is "fixed in place on the owner's answer". readiness.md:128-131 lists the cases: after a review stop, at the lap limit, "or a minor finding scheduled now". — Nothing records a minor fixed at the orchestrator's choice; the map lists this as open for group 18.
  - stage-common.md:180-181 (gate triage): "Record non-blockers in known issues under the adopted policy before proceeding." — Minor checker notes are always deferred.
  - stage-common.md:188-189: "Open minor notes never send work back or get opportunistically assigned to the next reviser. Give workers only selected blocker corrections" — Same.
  - stage-common.md:509-510: "a non-blocker goes into known issues … and no per-issue question" — No fix option and no escalation.
  - common/reference/stages/build.md:70-71: "Triage once, dispatch only selected blocker fixes to a fresh builder" — Same. Lines 72-73 ("Deferred minor findings … cause no fix") are fine if read as covering only minors the orchestrator chose to defer.
  - claude/agents/amc-checker.md:56-57: "[minor]: … they are recorded and deferred, not fixed now." — States as fixed an outcome that M1 leaves to the orchestrator.
  Charter and glossary (changed only by the maintainer):
  - common/CHARTER.md:126-128 (RULE-12): "…MINOR, recorded in the known issues list and deferred under RULE-36 without a fix or another lap. The owner alone schedules that work." — The direct opposite, and it conflicts with RULE-36's own heading at :282-283.
  - common/CHARTER.md:104-106 (RULE-11): "Other notes are minor and are recorded and deferred under RULE-36; they do not send work back" — Checker notes are always deferred.
  - common/CHARTER.md:145-151 (RULE-13): the user is asked "only" in the listed cases, the last being "a blocker the orchestrator cannot resolve", and "A minor issue covered by the adopted deferral policy is recorded and disclosed, not a new approval interruption." — The list is closed, so it has no case for a minor the orchestrator cannot decide.
  - common/GLOSSARY.md:24 (finding): "Other findings are MINOR, recorded and deferred."
  - GLOSSARY.md:16 (checker note): "Other notes are recorded and deferred, without opportunistic fixes."
  - GLOSSARY.md:12 (candidate issue): "non-blockers enter known issues as policy-deferred".
  - GLOSSARY.md:46 (triage): "fix a blocker, record a non-blocker, or ask the owner about a material shipping/scope decision" — Leaves out fixing a minor, and asking about one the orchestrator cannot decide.
  The building sessions' own reviews:
  - claude/AGENTS.md:75-80: "other findings go to docs/KNOWN-ISSUES.md, deferred, with no fix or extra lap … only the maintainer schedules deferred work" — The exact reading the owner rejected on 2026-11-19 for this repo's work.

## Missing
None of these has a plan. Each is on the map as the group named.
- D2 2026-11-14 "No don't touch anything outside of this repo, if there is something you think we should change in another repo, add it to their roadmap or a similar file" (claude-usage-feedback/interview.md:67). — No procedure says a run changes nothing outside its project, or where such a note goes. It belongs in the shared procedures (S10). Map group 14; whether the charter needs a line is open.
- 2026-11-19 "nothing under /tmp one could argue it's a good rule for everyone", then "Ok, group 14 makes sense" (small-claude-items/plan.md:313-317). — common/ has no /tmp line (stage-common "Subagents"); only claude/ texts say it. Map group 14.
- F14 2026-11-14 "when we add to the plan or spec the review count should reset" (interview.md:42). — No rule covers it (changes.md S7); it would touch RULE-12, RULE-16 and stage-common step 6. Map group 7.
- F16 2026-11-14 "It should have access to out be pointed to parts of the discussion that are relevant to the spec and plan" (interview.md:44). — The reviewer is told "Do not look anywhere else" (review-document.md:1-3), and the plan inputs (stages/plan.md:61) hold no decision records. Map group 6 (S5).
- F21 2026-11-14, and review D1 2026-11-17 "What I really wanted was to keep a reviewer session alive" (findings.md:1176). — host-claude.md:74-75 says "Continuing a reviewer session is not available in this edition", and claude/CHARTER.md:12-13 says "continues no reviewer session". The owner approved that wording on 2026-11-17 as the interim state. Map group 6.
- I3 2026-11-13, carried: "we should also allow the orchestrator to review from the same vendor". With F20 2026-11-14 "we need to consider self reviews when we're out of tokens". — host-claude.md:78 says "No fallback reviewer" and claude/CHARTER.md:12 says "This edition has no fallback reviewer" (the approved interim wording). Common RULE-3 (:33-35) already allows it. Map group 6.
- F23 2026-11-14 "find a way to interrogate the user on the plan … this needs to be optional" (interview.md:53). — No such step exists, and RULE-13's list (:145-151) lacks it. Map group 13.
- Review D5 2026-11-17 "Accept all three": the overruled blockers "stay in the known-issues list as minor" (findings.md:1192). — The acceptance is not recorded. The lines that look like the three, marked "raw BLOCKING retained" (KNOWN-ISSUES.md:48/66, :82, :96), still say "no individual owner acceptance". Which three it means is in piece 5 F2, which I did not read. Map group 16.

## Ambiguous
- The known-issues backlog sentences, read against M1:
  - readiness.md:134-135 "an orchestrator never schedules backlog work by itself"; readiness.md:167-168
  - stage-common.md:522 and GLOSSARY.md:34 "Only the owner schedules work"
  - common/CHARTER.md:299 "Only the user moves deferred work into a spec, plan or RULE-16 change"
  - templates/known-issues.md:3 and :9-10
  - claude/templates/project-agents.md:28-30 "not fixed until the user moves one into work"

  These fit M1 if they cover only issues already listed, with the fix-or-defer choice made at triage. They contradict M1 if a listed minor may still be fixed at the orchestrator's choice. Group 18 should say which.
- review-document.md:26, review-change.md:23, review-briefs.md:27: "MINOR and are recorded for later; they require no fix or extra lap". "Require no fix" does not forbid a fix, but "recorded for later" presents deferral as the outcome.
- stages/intake.md:57-58 "never ask per minor finding". It sits in the policy question's context, but read literally it rules out the escalation M1 allows.
- F14 against common/CHARTER.md:137-138 "There is no automatic extra lap or reset", stage-common.md:328 "never a reset" and GLOSSARY.md:25 "no automatic reset". These speak of the lap limit, but could be read as also forbidding a reset when the user adds to a plan or spec.
- D2 against host-claude.md:121-122: setup writes `statusLine` into `~/.claude/settings.json`, "outside the repo". D2 answered a question about another repository (project-a's CUDA crate), so it is probably not aimed at this.
- D2 against risk-questions.md:24-25, which lists "writing outside the repository" as a need to plan for and does not forbid it.
- F11 against amc-designer.md:47-49: the designer still writes in the scratchpad, which is under /tmp by default. The owner approved this exception with group 15's steps ("1. Approved"), so I did not count it.

## Planned, not built
- D1 2026-11-14 "the default orchestrator is going to be fable", plus Q3 2026-11-19 "Addendum line only" — orchestrator-context/plan.md (C10; a maintainer edit). claude/CHARTER.md:40 still says "Opus is recommended". The proposed edit keeps :40-41 "Fable is used only when the settings say so", which would then clash with "Fable is recommended" for the session.
- F13, plus Q2 2026-11-19 "Just ask the human user to clear at the end of a wave" — orchestrator-context/plan.md (S1). Until it is built, build.md:82-87 and host-claude.md:229-232 still say "without a wave stop, the next wave goes on in this context".
- F2, F5 and F8, plus Q4 2026-11-19 "Procedures only (Recommended)" (S4: lap verdict and blockers, wave lines, no narration) — orchestrator-context/plan.md. Meanwhile C7's bullet (project-agents.md:36-38) is the general rule.
- A5 2026-11-19 "Step 7 only" (`status` makes no Git call twice; a smaller compact form) — status-and-bookkeeping/plan.md.
- A3 2026-11-19 "Only what S3 touches": the rest of S13 is listed on the map as group 17, not planned, by the owner's choice.

## Superseded
- readiness-records, 2026-11-18. The option chosen for A2 said "RULE-12 stands as written, because you still schedule the fix", and interview 2's question said "Any left unticked gets a known-issues line and no fix" (the session's words) → replaced by M1, 2026-11-19 and 20. The `fixed` row itself stays.
- Two session readings, not owner words, are also overturned by M1: reviewer-route-removal/plan.md Decisions 3 ("no fix and no further lap") and deliverables-claude/plan.md Decisions 2.
- 2026-11-14 "Other than that codex plan is approved" (RC2, the reviewer-continuity adapter; interview.md:81-83) → review D1, 2026-11-17: the route was removed.
- Group 8, 2026-11-19: A1 "Not cheap: S3 + step 7" → A4 "Step 7 + page rule" → A5 "Step 7 only".
- C9, "closed until a Codex release" (the session's closure) → review D1, 2026-11-17, reopens the kept reviewer (map group 6).

## Said
- F1, say the model at each launch (C1) — host-claude.md:42-50.
- D3 / answer 3, the spec's model can be changed per project — settings.md:50-52, claude/defaults.json:2 and :8.
- F2, the brevity bullet (C7) — claude/templates/project-agents.md:36-38.
- F6 with A1 2026-11-19, phase summaries only (C5) — claude/templates/progress.html:383.
- F7 with A1 2026-11-19, the 10-launch default, the 5-hour limit and the largest batch that fits; the approved usage-gate wording — host-claude.md:128-136, stage-common.md:107-108, briefs.md:17, build.md:50, GLOSSARY.md:62.
- F11, Claude part (C6) — host-claude.md:20-27, amc-writer.md:28, amc-builder.md:16, amc-scout.md:14, amc-checker.md:67.
- D4 with A3 "Always": a chat line before plan mode's dialog, and the known-issues line — host-claude.md:161-165, KNOWN-ISSUES.md:26.
- A4 2026-11-19 "Close it, record the facts" (C4) — KNOWN-ISSUES.md:108.
- Review D1: the route is out, `main`'s lap is back, and the approved RULE-3 and addendum wordings are in — host-claude.md:61-80, claude/CHARTER.md:9-13, common/CHARTER.md:35-37.
- Lap past the limit, 2026-11-17: the recorded answer is enough, no receipt — stage-common.md:327-329, host-claude.md:76-77. The Codex side was not checked.
- Review D4 and readiness A1, 2026-11-18: lap number plus the answer past the limit — stage-common.md:269-277. No split-review or receipt text is left.
- Review D2 and one-policy A1 to A4, 2026-11-18 — session.md:160-195, readiness.md:11-21, common/CHARTER.md:135-138, :148 and :296-298, stage-common.md:271-273 and :320-329. No legacy-path text is left.
- Review D3 "Yes, it stands", and review D6 "Leave it" — nothing to change.
- Readiness A3 and interview 4, 2026-11-18: the smaller triage row, RULE-36 and the glossary wording — readiness.md:69-84, common/CHARTER.md:285-287, GLOSSARY.md:33.
- Readiness A2, 2026-11-18, the `fixed` row — readiness.md:77 and :127-133. Its "owner's answer only" part is listed under M1.
- RULE-36 heading reworded at the owner's word, 2026-11-19 — common/CHARTER.md:282-283.
- Route removal, 2026-11-17: the 14 route lines kept until group 4 — none is left in KNOWN-ISSUES.md.

## About the building sessions (not checked)
- 2026-11-14: "don't make any changes to the code"; "we'll let codex do it's thing then we'll implement my feedback"; Codex runs RC2's implementation.
- 2026-11-15 (D5 and the no-cross-vendor-launch memory): no vendor launches the other's agent as an author; hand over by file. Whether the plugin needs a rule is open (map group 14).
- 2026-11-15: "When did u set the one review lap? I'm happy to do another codex review"; "plan approved, please proceed".
- 2026-11-15, RC2 review stop: "It's also ok to have known issues open, we don't have to fix every single thing" (consistent with M1).
- 2026-11-17: no further work goes into project-a until the map's work is done ("this takees priority"); one map for all the work.
- 2026-11-17: "Run Codex anyway" (twice); "Launch from here"; the closing answers on group 1.
- 2026-11-18: "Second plan lap now", "Third plan lap now", "A fresh session" (the plan-fixes-reviewed-on-paper memory).
- 2026-11-18: "You should definitely be using sub agents" (the measure-one-agent-first memory).
- 2026-11-19: "We're spending way too much time and tokens on this"; "why are we waiting on codex to do things?"; "We can do all the codex planning we want…"; "Codex can review whenever you need it … state the cost and its weekly reading, then run it".
- 2026-11-19: "let's end our implementations like that going forward"; only the owner's own words count (the close-with-the-ask memory).
- 2026-11-17: report token cost by kind and at list price (the token-cost-by-price memory).
- 2026-11-19: "Two plans" for group 9. The opening-message limits in the plans may be prompts a previous session wrote, not the owner's words.
- Pre-window memories: concise-tradeoffs (11-01), ideas-list-naming (11-02), no-made-up-data (11-01), no-tmp (11-04), plain-meaning (11-03), stage-visibility (11-03).
- codex-usage-feedback I1, I2 and I4 to I9 (2026-11-13): Codex's own planning and quota answers.

## Counts
34 plugin decisions found:
- Contradicted: 1 (M1, across 22 text locations).
- Missing: 8 (all on the map, none planned).
- Planned: 5.
- Superseded: 3 owner decisions, plus 3 session readings replaced.
- Said: 17.

Also 7 ambiguous text locations (tied to M1, F14, D2 and F11), and 14 lines about the building sessions.
