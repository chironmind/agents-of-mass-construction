---
type: supporting
summary: Consistency audit pass 2, texts (2026-11-20) - contradictions between the plugin's own texts, leftovers, Codex-only machinery the Claude session reads, duplication, and what a build wave reads but never uses. 31 findings (T1-T31); top items - review_fallback offered to Claude users who have none (T1), Codex continuation machinery in shared texts (T16-T19), the BLOCKING/MINOR definition written ten times (T22), and about 26% of a build wave's 115k characters of reading never used by it. Read-only; one Opus agent, $3.71 at list.
---

# Consistency audit, pass 2: the texts

One Opus 5.5 agent, read-only, wrote no file; its report follows as it returned it. Cost:
50 requests, 7,762,795 tokens, $3.71 at list (re-reads $1.50, newly cached $1.00, output
$1.21). Scope: `common/` and `claude/` texts and the root guides; `codex/` read only to see
whether it uses a shared text. Pass 1's findings (M1 above all) are not repeated.

## Contradictions
T1 The review fallback is offered to Claude users, but the Claude edition has none.
- Where: settings.md:22 and :38-41 ("Review fallback … `usage-only` (default) permits a fresh independent same-provider reviewer"); common/defaults.json:4 (`"review_fallback": "usage-only"`); stage-common.md:278-282 ("have the host evaluate the recorded RULE-3 fallback policy"); common/CHARTER.md:349-350 (RULE-32 "evaluate the configured RULE-3 fallback"); AGENTS.md:10-12 ("Both editions … permit an independent same-vendor reviewer").
- Against: host-claude.md:78 ("No fallback reviewer") and claude/CHARTER.md:12-14. host-claude.md:360 says this host has no overlay, so a Claude project shows `usage-only` and /amc:settings asks about it.
- Dates: added 2026-11-13 (5fa80767, 558ba5a5). The Claude route was removed 2026-11-17 without touching common/. Related to pass 1's I3/F20 (map group 6), but this is a text-against-text conflict.
- Fix: make it a Codex host setting. settings.md:25-26 already offers host settings through `<host>` → "Settings". Move the fallback lines to host-codex and correct AGENTS.md:10-12.
- Risk: amc_check.py:177/196/759 and codex scripts read the key, so Codex must adapt on the same branch (RULE-37). The RULE-32 sentence is the maintainer's to change.

T2 How often the progress page updates.
- Where: claude/CHARTER.md:32-33 and claude/GLOSSARY.md:14 say "updated after every step".
- Against: stage-common.md:537-538 "Update only at: the stage starting and ending, each question, … each wave …, and each lap verdict". Both texts date from 2026-11-06.
- Fix: the addendum and glossary say "at the points the procedures name" (maintainer edit). Risk: none.

T3 RULE-11 says the checker of a change reads the charter.
- Where: common/CHARTER.md:101-103 "a checker reads the scoped work against its inputs, this charter and the glossaries". Rewritten 2026-11-15 (0274a67b), which dropped Draft 9's clause "a change, against its brief, the brief's inputs and the project's glossary".
- Against: stage-common.md:144-147 (a change's `Must read:` has no charter), amc-checker.md:19-22 and GLOSSARY.md:15, which keep the distinction.
- Fix: restore the clause (maintainer). Risk: none; the procedures already work this way.

T4 What happens after a wave stop's "continue".
- Where: stage-common.md:419-421 "At a wave stop: once the answer is acted on and the stage has finished, the run ends".
- Against: host-claude.md:228-231 "A wave stop's continue: go to … 'Finishing', and the run ends, so the next wave starts in a fresh context", and build.md:86.
- Also: stage-common.md:356-357 has an "At a wave stop" bullet inside "Approval" (approval brief, "approve option first"). build.md:83-87 never routes there, so that bullet is never reached.
- Fix: one wording in stage-common that defers to `<host>` → "Clear", and delete the dead bullet. This is in S1's area (orchestrator-context plan), so do it there.

T5 The glossary's "reviewer" conflicts with RULE-3.
- Where: GLOSSARY.md:47 "The other provider … Codex in the Claude edition, Claude in the Codex edition. Required in v1."
- Against: CHARTER.md:34-35 (RULE-3: the policy may pick a same-provider reviewer); host-codex.md:208-211 does this.
- Fix: "Prefers the other provider (RULE-3)". Risk: none.

T6 The reviewer's reply format.
- Where: review.schema.json:32 says `problem` is "One or two sentences."
- Against: review-document.md:30-35 (and review-change.md:27-32, review-briefs.md:31-36): "In `problem`, state workflow/requirement, trigger, impact, evidence and reason for severity; distinguish … origin. Label untested recovery and uncertainty."
- Both reach Codex (`--output-schema`, host-claude.md:68). Templates since 2026-11-15 (f7e6c6cb); schema unchanged since 11-06.
- Fix: drop or widen the schema description. Risk: none (descriptions are not validated).

T7 (uncertain) Writers may add glossary terms, but the stray check fails them.
- Where: amc-writer.md:24 and :36-37 ("If you introduce a term, add it to docs/GLOSSARY.md") and RULE-14 (CHARTER.md:157).
- Against: stage-common.md:67 allows docs/GLOSSARY.md only "when a task allows new terms". briefs.md:20-35 and merge.md:20-44 never allow it, so a brief or closeout writer that follows RULE-14 fails the stray check and the user gets a blocker question.
- No incident is known. Fix: briefs.md and merge.md allow it, or writer.md says "only when your task allows".

T8 The record states known issues are said to have.
- Where: templates/known-issues.md:12-13 ("The linked record distinguishes deferred …, explicitly accepted by owner, scheduled by owner, and resolved") and amc-writer.md:51-52 (same four states).
- Against: readiness.md:72-77 (dispositions are only blocking, deferred, accepted and fixed; no "scheduled") and readiness.md:134-139 (resolution writes nothing else; Git history is the record).
- Fix: name only what records hold. Risk: low. Group 18 (M1) may want a "scheduled" state, so settle it there.

## Leftovers of removed features
None of the named removed features is left in the texts: split reviews, receipts, the legacy review path, amc_codex_review / app-server / RPC, `amc-stage`. `amc-stage` appears only in dated tool facts (claude/AGENTS.md:113, :150-153), which is fine. All `<check>` subcommands and all `file → "Heading"` references resolve. What is left:

T9 Glossary written before deliverables existed.
- Where: GLOSSARY.md:57 (stage: "Intake and spec come first, once per project") and :31 (intake "opens a project").
- Against: RULE-5/RULE-6 (CHARTER.md:53-65: per deliverable).
- Also legacy-only paths: :18 closeout `docs/phase-<N>/…`, :20 decision record, :22 design, :27 gate record, :28 handoff note (now a pointer, session.md:33), :12 candidate file, :32 intake record. The procedures use `<deliverable-root>` (session.md:20-24).
- Fix: rewrite these rows with `<deliverable-root>` (maintainer). Risk: none.

T10 settings.md:72 checks the legacy spec path.
- Quote: "If `docs/spec.md` says `merge: pr` …".
- In an indexed deliverable that file does not exist, so the warning about unasked PR merges never shows.
- Fix: `<deliverable-root>/spec.md`. Risk: none.

T11 The "do not read" rule misses deliverable supporting folders.
- Where: stage-common.md:95-96 (Hand-in default "docs/supporting/"), amc-builder.md:21, amc-writer.md:21-22, amc-checker.md:72, amc-scout.md:25, and Secrets stage-common.md:529.
- Against: CHARTER.md:241-245 puts `docs/deliverables/<id>/supporting/` outside `docs/supporting/`. project-agents.md:32 names both.
- Effect: from d0002 on, subagents are not kept out of the deliverable's own supporting records.
- Fix: name both folders. Risk: low.

T12 Compatibility with an agent line no agent emits.
- Where: stage-common.md:505 and build.md:61-62 ("older `known issue:` line too").
- Current agents emit only `candidate issue:` (amc-builder.md:57, amc-writer.md:44). Fix: delete.

T13 host-claude.md:92 describes a missing feature that exists.
- Quote: "(with its source revision, once `status` carries one)".
- `status` has carried `revision` since 2026-11-16 (amc_check.py:1401), and progress.html:627-628 shows it. Fix: delete the clause.

T14 Stale version labels.
- CHARTER.md:3 "Draft 9, 2026-11-06" and claude/CHARTER.md:3, after seven charter commits (2026-11-13 to 11-19). Fix: the maintainer updates the label.
- risk-questions.md:4-6 is for 2.1.317 / 0.166.0 (reviewed 11-03), while the facts were checked up to 2.1.328 / 0.167.2. Q9 therefore adds a risk line to every report. The RULE-30 checklist is due.

T15 claude/AGENTS.md:70-73 lists record folders only up to `reviewer-route-removal/`; later work folders are missing. Fix: delete the list. Git and folder names already give it.

## Machinery the Claude edition does not use
T16 stage-common.md:256-267, the "Review lap" opening paragraph (1,112 chars).
- Quote: "may retain that reviewer … after qualifying its native continuation adapter … Continued-lap metadata binds its native result identities … legacy standalone records stay readable."
- Users: Codex only. host-codex.md:166-200 already describes it. host-claude.md:74-75 says it is not available here.
- Fix: keep one line ("A subject starts with a fresh independent reviewer and complete scoped evidence; `<host>` → 'Review lap' says whether a lap may continue it") and move the rest to host-codex.
- Risk: the Codex session loses nothing that host-codex lacks; Codex must agree (RULE-37). No test pins the wording; test_common_layer.py tests the script only.

T17 Review templates, continuation paragraph.
- Where: review-document.md:5-8, review-change.md:7-10, review-briefs.md:6-9 (about 330 chars each): "When the host identifies this as a continued reviewer session …".
- stage-common.md:283-285 keeps all text except the lap paragraphs, so every Claude-edition Codex lap receives it.
- Fix: the host adds it to continued laps only (host-codex). Risk: Codex's continued laps need host-codex to insert it.

T18 Fallback steps in the common lap.
- Where: stage-common.md:278-282 (448 chars: "Announce and record the actual reviewer and reason … Both routes share the same subject …").
- Users: host-codex.md:208-212 and common/scripts/amc_review_policy.py.
- Fix: move to host-codex with T1.

T19 Codex continuation and packet wording in the charter and glossary.
- Where: CHARTER.md:36-46 (RULE-3 packet, continued turns, native identities), :119-121 (RULE-12 "verified retained evidence … Continuation preserves …"), GLOSSARY.md:54 ("reviewer session … A qualified adapter may retain it").
- Fix: move to codex/CHARTER.md and codex/GLOSSARY.md (maintainer). Risk: the charter must still allow continuation in general terms.

T20 Codex-only terms the Claude session reads, defined in neither common nor Claude glossary (RULE-14).
- "execution grant" / "workflow grant" / "host sidecar": settings.md:79-82, CHARTER.md:60, :96, :251.
- "private execution store", "usage ledger": session.md:31.
- "attempt index", `executions/`: CHARTER.md:238, :252; only codex/scripts use executions/.
- "canonical review": readiness.md:58, :101; stage-common.md:266.
- intake.md:33-34 "A pending journal or intent names the recovery/withdrawal decision", while host-claude.md:286-287 says nothing this host saves can be withdrawn.
- Fix: move settings.md "Deliverable settings scope" (77-82) to host-codex, say "review" for "canonical review", and define or move the rest. Risk: the Codex edition reads the same files.

T21 Small Codex-only pieces.
- stage-common.md:391-392, the walkthrough (host-codex.md:38-40; host-claude.md:150-151 offers none).
- session.md:53-54 "whether a saved result may be reused" (host-claude.md:63-64: never reused).
- Fix: leave both to the host files. Low value.

## Over-specification and duplication
T22 The BLOCKING/MINOR definition is written ten times in different words.
- Where: CHARTER.md:103-106 (RULE-11) and :122-127 (RULE-12); readiness.md:37-40; GLOSSARY.md:16 and :24; amc-checker.md:53-58 (adds "the next agent unable to act included"); three templates at :22-27.
- Drift risk: M1 needed 22 edits for the same reason.
- Fix: keep readiness.md "Classify and record", RULE-12, the checker and the templates (agents cannot read readiness.md). Glossary rows and RULE-11 cite instead of restating.
- Risk: low.

T23 "Policy deferral is not individual acceptance" appears about 16 times.
- Where: CHARTER.md:255-256, :287-288; stage-common.md:363, :381-384, :502, :515-516; readiness.md:94-96, :167; GLOSSARY.md:33-34; merge.md:36-37, :80; known-issues.md:12-13; closeout.md:25; amc-writer.md:53-54; project-agents.md:28-29.
- Fix: keep RULE-36, readiness.md, amc-writer and the closeout template; delete the rest. ~1.5k chars.

T24 Three "ask only" lists disagree.
- RULE-13 (CHARTER.md:144-151) against session.md:118-121, which omits the usage stop, the release-blocking decision, the fresh-stage handoff and the lap-limit question (stage-common.md:320).
- Fix: session.md cites RULE-13 instead of restating it. Risk: none.

T25 stage-common "Known issues" (:498-525, 2,234 chars) restates readiness.md.
- :513-516 against readiness.md:91-96; :522-524 against readiness.md:134-139 and :167-169.
- merge.md:47-55 restates the checker duty of stage-common.md:517-519.
- Fix: keep the line format and the candidates file in stage-common; point to readiness.md for the rest (~1.3k off). This also shrinks group 18's edit surface.

T26 Carried-list and acceptance rules are stated four times.
- Rule: "a later NOT RESOLVED never revokes an acceptance; keep the full carried list".
- Where: stage-common.md:30-33 and :312-314; readiness.md:159-163; the three templates' lap-3 paragraph.
- Fix: keep readiness.md and the templates.

T27 readiness.md tells the session what the script tolerates.
- Where: :62-64 (policy hash "not compared … a `sha256` … is allowed"), :86-89 (earlier fields "allowed and not checked"), :101-102 (`--triage` "for a pre-v1 work record", which means this repo's own records).
- About 650 chars the session never acts on. Fix: move to amc_readiness.py docstrings. Risk: none; the script enforces it.

T28 (uncertain) Edge-case rules with no incident named (RULE-20).
- merge.md:98-101: different review-policy.md bytes on main and the phase branch stop the merge.
- session.md:177-184: copy the adoption from "the highest-numbered `<branch-root>/phase-*` branch".
- Both added 2026-11-19 (306ae7fa, one-policy). Check that plan's choices before deleting; they may come from a review finding.

T29 The reviewer is told not to do something it cannot do.
- Where: review-*.md:35-36 "do not rewrite raw history or claim a deferred issue is fixed". The reviewer runs read-only (`-s read-only`). Fix: delete.

T30 The scout and its checker get the whole maintainer guide.
- Where: stage-common.md:234 and :238 hand them `<plugin-root>/AGENTS.md` (21k chars). That includes this repo's own triage rule (:75-81, pass 1's M1 text) and the change process.
- Only "Verified tool facts" (:100-287) is needed (risk-questions.md:36-38).
- Fix: hand in that section by line range (RULE-2). Risk: the scout then needs the section's path and lines.

T31 host-claude.md:368-377 "Host-specific files" (683 chars) is maintainer layout information no session step uses. Fix: move to claude/AGENTS.md.

## Reading weight of a build wave
A fresh build session reads about 115k chars: session.md 16.3k, stage-common.md 41.4k, host-claude.md 24.9k (21k in the brief; it has grown), build.md 6.1k, glossaries 13.4k + 1.6k, readiness.md 11.1k. The build stage never uses:
- stage-common.md, about 13.0k of 41.4k (31%):
  - Risk check, 2,409
  - Approval, 4,198 (its wave-stop bullet is not reached from build.md)
  - Changes to approved documents, 3,409 (the spec-change proposal alone is 1,952)
  - Caps, 278
  - writer bullets (Documents, Writers' stray check, Design), 1,150
  - continuation paragraph, 1,112
  - fallback lines, 448
- host-claude.md, about 10.0k always and 2.7k sometimes, of 24.9k (40-51%):
  - Design 3,248; Deliverable boundary 1,282; Approval 912
  - Clear's approve form and change-request bullets, about 2,560
  - Progress page Create/Publish 959; Host-specific files 683; Settings 215; Versions 141
  - "An approval with the clear" 2,736 is used only when a briefs stop's approval opens the build
- session.md: Project setup 2,839 always unused. Adoption check parts 1 and 3, about 1.9k, apply only when the record is missing or uncommitted.
- readiness.md: about 1.0k of "The project's policy" (the question's wording) once adopted, plus 0.65k of script-compatibility notes (T27).
- Common glossary: about 3.0k of rows a build never meets: approval brief, the three risk rows, demo project, design, intake, intake record, maintainer, vendor, edition, common root, reviewer session, proposals list, closeout.
- build.md: all used.
- Total: about 30k of 115k (26%) is never used by a build wave, plus about 6.6k used only conditionally.
- Cheapest structural fix: move Risk check, the spec-change proposal and document Approval out of stage-common into a file only spec, plan, briefs and merge read. Likewise host-claude's Design, Deliverable boundary and the approve form into sections read only at intake or a stop. Each stage file's "Follow stage-common.md throughout" would then name what to read.

## Counts and the five changes that would remove the most risk or weight
- Findings: 31.
  - Contradictions: 8 (T1-T8; T7 uncertain).
  - Leftovers: 7 (T9-T15).
  - Machinery the Claude edition does not use: 6 (T16-T21).
  - Over-specification and duplication: 10 (T22-T31; T28 uncertain).
- Maintainer-only (charter, addenda): T2, T3, T9 in part, T14, T19, plus the RULE-32 sentence in T1.
- Codex must adapt on the same branch: T1, T16-T18, T20.

Five changes:
1. T1: make `review_fallback` a Codex host setting, remove it from common settings, defaults and lap step 1, and correct AGENTS.md:10-12. This removes the one contradiction a Claude user sees: /amc:settings offers a fallback that cannot run.
2. T16, T17, T19: move the continuation and packet machinery to Codex's host file and addendum. That takes about 2.6k chars off every Claude session, plus a paragraph from every Codex lap prompt.
3. Split stage-common and host-claude by when they are used (reading-weight section): about 20k chars off each build wave, and less for the briefs and build sessions in general.
4. Consolidate before group 18 edits (T22, T23, T25, T26): one home for the BLOCKING definition, deferral against acceptance, and known-issues bookkeeping, in readiness.md and RULE-12/36. M1 needed 22 edits because of exactly this spread.
5. Quick fixes (no design work, low risk): T2, T3, T5, T9 (glossary and addendum, maintainer), T10, T11 (deliverable paths), T6 (schema), T12, T13, T29.
