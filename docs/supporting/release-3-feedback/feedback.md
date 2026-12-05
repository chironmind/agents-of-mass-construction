---
type: supporting
summary: The owner's feedback after release 3 (2026-12-01), word for word, the questions asked about it with the answers, and where each item went in docs/BACKLOG.md. Holds no backlog entries; entries quote it.
---

# Feedback after release 3

Given 2026-12-01 in a Claude Code session on this repo, after release 3 (deliverable d0001,
the release 3 cleanup, built with AMC itself). The message below is copied as typed,
typos included.

## The message, word for word

Alright, we did an awesome really, and while I play around with it, we need to prep for the next one, so first let's process the feedback into the backlog I've got from the previous session, then let's organize the backlog and choose what we should do next. Here is the feedback, feel free to ask as many questions as needed: 
- 

- Add risk to files, if a file is deemed high risk more effort needs to be put into the review or the sub agent doing implementation. Or something along those lines. It will give us an additional parameter when assessing the risk of a change.

- codex needs to be updated to use the new astra

- The orchestrator is still eating up a lot of tokens, we need to figure out how to reduce the amount of write and reads of nee

- Instead of deliverable names bei!g d0001 we need to give them an actual name so that they make sense at a glance, if unclear it can be asked as a question at intake

- If we're going to clear with every wave should we be using AMC pbbm or should users using pbbm acknowledge that they don't care about context bloat and it just keeps running, and those that do run the commands individually so that they can clear between each wave. The hacked plan mode that includes clear, if you use pbbm you accept that you will have bloated context but it won't stop. Otherwise you use the singular commands and at the end of each increment of work the orchestrator will put a line out saying that you should clear and what command to run next 

- orchestrator needs to keep track of errors when someone is using the tool, when and outside repo uses it it gives users an opportunity to add it as a GitHub issue. When working on AMC it puts it in the backlog. I like what happened last deliverable where they were put into AMC notes, did we do anything with that document?

- We need an intake folder for the intake markdowns that get moved or removed after

- We need end to end tests, but the catch is, as the models get smarter they write better plans and briefs, so it's hard to determine what improved. So we need different integration tests for each part, the planning, the briefs, the builds, the specs, the intake, and one for end to end. We need it built in a way that different models by the same vendor or different vendors altogether can be compared. Our own benchmarking. The catch is that AMC (correctly) requires human participation at times, so we either need a dangerous human free mode for the proper end to end. Or we break it down by section. 
Intake test between model or vendors:
"Given the same intake prompt, how do the two output files differ"
Spec test:
"Given the same intake output, how do the two specs differ"
Plan test:
"Given the same spec, how does the plan differ"
Brief test:
"Given the same plan, how do the briefs differ"
Buod test:
"Given a specific brief how did the two builds differ."
This would allow us to compare the different stages independently and reduce the likelihood of questions. Being raised and the tool getting stuck.
But it would still be useful to have a full e2e test where something can be built, similar to what we did for project-t, but we need something a lot more simple, where the likelihood of questions being raised and needing human intervention is reduced, otherwise all that will ever happen is I will test this on different models and vendors and never get to do anything. It needs to be something simple and easily reproducinle between runs. We will need to track token consumption, costs, all the data to make fair comparisons. And then chart that. To see. Maybe that's the one shot projects, create a static webpage, or something super simple that shows the various data points and information relevant to what is currently being run. Similar to the pelican that is built to show how well the models do, but something more code related and technical. Probably a note taking app, that's simple and not much can be required from it, you just enter notes, and it should be a static html site, but it would be interesting if it was something tangible and useful, although I guess not taking is very useful. One thing should be added is that the orchestrator can insert I've unique feature that it thinks will make this note taking app stands out and it's also uniquely useful that no other app really has. This will allow to determine how it is the box each orchestrator can think

- It needs to forget projects? Or at least not be it in previous shitty code patterns 

- I needed to approve a plan for every brief for phase 2 it feels incorrect. I don't think the briefs should be human readable, humans approve a plan summary and outline,but the particular briefs are for the AI

- If a user provides usages we should keep track of the usage per phase , or wave, or whenever it is given (ideally after each clear) so we can do a different a see/show tokens usage per section and maybe graph it?

- the git branch should be the name of the deliverable 

- Context management agents see md

- The handoffs to other vendors should be in the form of a brief so that we can use AMC build with the other vendor

- Codex needs a lot of stopping and starting which is odd, you should look at the project-v docs as it was constantly asking me if it could send this to Claude, if it could proceed with various things, even if it was in pbbm mode

- Can AMC change the session names, essentially run a /rename to show the phase of the AMC progression 

- Codex is constantly blocking review which is really annoying because of:
'The durable fix belongs in AMC. While the worker is still active, AMC should surface the actual Codex denial in this chat and bind your response to that denied action. Your installed Codex exposes thread/approveGuardianDeniedAction; the AMC relay currently handles ordinary approval prompts but doesn’t use that operation. That’s the integration change I recommend. It preserves automatic review and addresses why this keeps happening across sessions. AMC approval handler"

- Codex model needs to be updated, it's sub agents are running on 6.1 sol

- We really need self review

- Need a readme, slogan is "Builde rof worlds, devourer of tokens"

- Need to check no personal data is in the commits

- Need to check the branch protection rules 

- Add me as a codeowner

- Check branch protection rules

- Show questions in the artifact so that people can see what was asked, maybe some of these sections need to be collapsible.

- Phase names need to be better, while I appreciate that during spec we may not have a good name, we should probably update it once we've done the phase plan, as well as give a high level  summary 


---

A lot of this feedback is from building AMC here with AMC

## The questions, word for word

Asked with AskUserQuestion in the same session. The text of each option is given with its
description; a typed answer is copied as typed.

**Batch 1** (the lines whose meaning was unclear)

- Question: "Your line about the orchestrator's tokens was cut off: "reduce the amount of write and reads of nee…". How did it end?"
  - Options: "Needless documents" — "Documents agents write or read that nobody uses afterwards"; "Only what's needed" — "Each step reads and writes only the files it needs, never whole documents"
  - Answer (typed): "I think I touched this in AMC notes, but I think we should reconsider what we write and how, nowadays we write documents for both humans and AI, but I don't think we do either well, we should probably write two documents one for humans (a short summary) and a longer one for AI agents that will not have the fluff that humans need"
- Question: ""It needs to forget projects? Or at least not be it in previous shitty code patterns": which did you mean?"
  - Options: "Don't copy the project" — "When AMC builds in a project, writers and builders don't take its existing poor code as the pattern to follow"; "Forget other projects" — "Nothing from earlier projects (memory, project-a, project-p, the demo) carries into a new project's run"
  - Answer (typed): "both, unless the user makes it clear they want something similar to an existing repo"
- Question: ""Context management agents see md": which did you mean?"
  - Options: "Only their slice" — "Each subagent is handed only the markdown it needs, never whole documents (already a backlog idea)"; "Rules in AGENTS.md" — "How context is managed is written into the agents' guide so every agent follows it"
  - Answer (typed): "I thought I had put a markdown in here explaining how I sw context management happening? did I not download it?"
  - What was found: no such file in this repo (tracked, untracked or ignored), in `~/Downloads`, `~/Documents`, `~/Desktop`, or among the markdown files changed under `~/Projects` since 2026-11-24 (searched 2026-12-01).
- Question: ""We really need self review": which kind?"
  - Options: "Claude reviews Claude" — "A same-vendor reviewer when Codex is out of tokens or blocked (already in the backlog, with keeping one reviewer alive across laps)"; "Builder checks itself" — "Each builder or writer reviews its own output before the checker and Codex's review"
  - Answer (typed): "yes Claude review Claude and Codex reviews Codex, they still launch a different reviewer subagent"

**Batch 2**

- Question: "Your context-management markdown isn't on this machine: not in the repo, Downloads, Documents, Desktop, or any markdown changed under ~/Projects since 24 Nov. What now?"
  - Options: "I'll paste it here" — "You paste its text in your next message; I record it and quote it in the entry"; "Entry without it" — "I write the entry from your one line and mark your write-up as still missing"
  - Answer (typed): "Once you're done asking questions,  I'll download it here, and you I'll let you know, and you can read it and ingest it"
- Question: "Phase 2 (the charter phase) asked you for: the phase plan; the set of briefs; at the end of each of its 3 waves, an approval of what the wave built; then a plan-mode "Next: /amc:pbbm" plan to accept so the context clears. Which felt wrong?"
  - Options (several could be picked): "The clear-and-go plans" — "The plan-mode "Next: /amc:pbbm" approvals after each stop, there only to clear context"; "Approving each wave" — "Approving what each wave built; waves 2 and 3 held one brief each"; "Approving the briefs" — "Being shown the briefs themselves for approval at the briefs stop"
  - Answer (typed): "I don't understannd your question"
- Question: "Your pbbm idea changes an approved plan: it makes every build wave end with a stop to clear context (Codex hasn't reviewed it yet). Your new design: pbbm never stops to clear and accepts bloat; the single commands end each step with "clear, then run X". How should the backlog hold it?"
  - Options: "Redo that plan (Recommended)" — "Reopen the approved plan with your new design; one entry, its approval withdrawn"; "Separate entry" — "Keep the approved plan as is and add pbbm's no-clear mode as its own entry"
  - Answer (typed): "what do you mean? are we not on a clean branch? you should NEVER update a plan for a release that has shipped, we can change our minds, but once a plan has been written and shipped you shooulnd't be allowed to edit it, this should be a hard and fast rule"
- Question: "The newest models on this machine are gpt-6.2-astra and gpt-6.2-sol (your own Codex config already uses 6.2-astra). The Claude edition's Codex reviewer is fixed at gpt-6-astra; the Codex edition's writer, checker, scout and design roles run gpt-6.1-sol. Which move to gpt-6.2-astra?"
  - Options: "Both (Recommended)" — "The Claude edition's reviewer and the Codex edition's roles; the Codex part is Codex's to build"; "Reviewer only" — "Only the Claude edition's call to Codex for reviews"; "Codex roles only" — "Only the Codex edition's own subagents"
  - Answer: "Both (Recommended)" (option you chose)

**Batch 3** (the two batch 2 questions the owner could not follow, asked again)

Before it, in chat: "Sorry, those two were badly put. Plainer versions below. To your other question: yes, we're on a clean `main`. The only thing written so far is the new record of your feedback, and no plan has been touched."

- Question: "In phase 2, each time a wave finished you had to accept a plan in plan mode titled "Next: /amc:pbbm". It existed only to clear context and carry on. Is that the "plan for every brief" you meant?"
  - Options: "Yes, those" — "The plan-mode approvals that only clear context and carry on"; "No, something else" — "Type what you were asked to approve"
  - Answer (typed): "can you give me back my line when you ask me questions about it, I've given you a lot of feedback"
- Question: "The idea of clearing context after every wave has a plan written by hand on 19 Nov. It was approved but never built or shipped; it has sat in the backlog since. Your new pbbm design replaces it. What happens to it?"
  - Options: "Close it, new entry (Recommended)" — "The old plan file stays untouched as a record; a new entry carries your design"; "Keep both open" — "The old plan stays in the backlog beside a new entry"
  - Answer: "Close it, new entry (Recommended)" (option you chose)

**Batch 4**

- Question: "Your line: "I needed to approve a plan for every brief for phase 2 it feels incorrect. I don't think the briefs should be human readable, humans approve a plan summary and outline,but the particular briefs are for the AI". In phase 2 you were asked, in plan mode, to accept a plan titled "Next: /amc:pbbm" after each wave, there only to clear context and carry on. Were those the plans you meant?"
  - Options: "Yes, those" — "The plan-mode approvals that only clear context and carry on"; "No, something else" — "Type what you were asked to approve"
  - Answer: "Yes, those" (option you chose)
  - What was found before asking: phase 2's session transcripts hold plan-mode approvals whose plan file starts "# Next: /amc:pbbm", one after each wave stop (2026-11-23 22:52 and 2026-11-24 00:45 and 03:19 UTC).

## A further message, word for word

Typed while the questions were being recorded, 2026-12-01:

some more feedback, when asked to approve a plan, we should be able to ask Claude to run us throuhg it, and arguably grill us on it, so that if the user gets something different, then it means there's a gap between what is wanted and what was planned

## A third message, word for word

oh and this is now open source, we need to prep the codebase for it, and remove any PII

**Batch 5** (priorities)

Before it, in chat: the run's AMC notes were never read into the backlog, and were triaged
now (105 notes and 3 ideas: 5 fixed by release 3, 5 one-off slips, about 33 already held by
entries, the rest about 20 new entries, three of them requests of 2026-11-22 that never
became entries); the email address is public on GitHub in 11 raw session transcripts
inside the archive tag of the earlier plugin attempt; no keys or tokens in any commit; the
home folder path in about 2,000 lines across 413 record files and none in the plugin code;
no branch protection, and this morning's ruleset is off, covers every branch, asks 2
approvals and a code owner's, and is bypassed always by the owner, whom AMC's agents push
as; no README, licence, code-owners file or CI on `main`; the entry for clearing context
after every wave and its plan closed per the batch 3 answer, its Fable part kept as an
entry of its own.

- Question: "Your words: "this is now open source, we need to prep the codebase for it, and remove any PII". Proposed as one Now entry, done by hand with a plan: remove your email and home path from the repo and its public history, plus README with "Builde rof worlds, devourer of tokens", licence, you as code owner, and branch rules. Priority?"
  - Options: "Now (Recommended)" — "First thing after this backlog work; the email is public today"; "Next" — "With the other Next entries"
  - Answer: "Now (Recommended)" (option you chose)
- Question: "Your feedback as Next entries: risk per file sets effort; reviewer and Codex roles on gpt-6.2-astra; deliverables and branches named in words; better phase names with a summary; pbbm runs on, single commands say "clear, then run X"; errors become GitHub issues or backlog; an intake folder; don't copy poor code or other projects; two forms of every document; a same-vendor reviewer; Codex asking less; Codex's blocked reviews; questions on the progress page; walk-through and grilling at plan approval; a shipped plan is never edited. All Next?"
  - Options: "All Next (Recommended)" — "Each changes how a run feels or costs; ordering inside Next comes when we choose what's next"; "Some Later" — "Type which ones go Later"
  - Answer: "All Next (Recommended)" (option you chose)
- Question: "Your benchmarking idea ("We need end to end tests": per-stage comparisons across models and vendors, plus a one-shot static note-taking app with one unique feature, with usage per phase and wave recorded and charted) and "Can AMC change the session names". Priorities?"
  - Options: "Benchmarks Next, rename Later (Recommended)" — "Renaming depends on whether Claude Code and Codex let an agent rename a session, which is unchecked"; "All Next" — "Both with the other Next entries"; "All Later" — "Both wait until the Next list is through"
  - Answer: "Benchmarks Next, rename Later (Recommended)" (option you chose)
- Question: "Agents' notes from the run. Proposed Next: builder reports that come back as placeholders (17 builder runs); checking a brief's test can run before the build; what a brief's checker compares with the plan; fixing a brief that already merged; writers' inputs beyond the stage's list; the "never name these folders" rule that auto mode blocked; closeout sections; checking a claim before recommending. The other ~12 Later. As proposed?"
  - Options: "As proposed (Recommended)" — "The Next ones each cost the run a retry, a send-back or a question; the Later ones happened once"; "All Later" — "Your feedback goes first; the notes wait"
  - Answer: "As proposed (Recommended)" (option you chose)

**Batch 6** (what next, and the commit)

- Question: "After the open-source work (Now, by hand), which group should be the next deliverable? Run flow: pbbm without clear-context plans, things named in words, walk-through at plan approval, shipped plans never edited. Review: same-vendor reviewer, one reviewer kept alive, risk per file, astra. Build reliability: the run's own failures (placeholder reports, untested brief tests, etc.). Measurement: benchmarks and usage charts."
  - Options: "Run flow (Recommended)" — "What you hit in every phase of this run; mostly session and stop texts"; "Review" — "Removes the waits on Codex (one lap waited 3 hours on its limit) and adds same-vendor review"; "Build reliability" — "The run's own repeated failures: each cost a retry, send-back or question"; "Measurement" — "Benchmarks first, so later changes can be measured"
  - Answer (typed): "Let's assess everything together once you're done ingesting this"
- Question: "The backlog update is ready (1 Now, about 30 new entries, 13 existing ones updated, the old clear-after-each-wave entry closed with its plan untouched, the run's notes marked as read). Commit it to main?"
  - Options: "Commit and push" — "One signed commit on main naming its source, then push"; "Commit only" — "Signed commit on main, no push yet"; "Not yet" — "Leave it uncommitted for you to read first"
  - Answer: "Commit and push" (option you chose)

## Where each item went

The owner's feedback:
- Risk per file: B73.
- The new astra, and Codex's subagents on 6.1 sol: B74 (the Claude edition's reviewer) and B75 (the Codex edition's roles).
- The orchestrator's tokens (the cut-off line, answered in batch 1): B33, widened to two forms of every document. B102 and B113 cite the line too.
- Deliverable names, and the git branch named after the deliverable: B76.
- pbbm and clearing, and approving a plan for every brief in phase 2: B78. B11 (a clear after each wave) is closed and removed; its plan, `docs/supporting/orchestrator-context/plan.md`, is left untouched. Its Fable part is B79. Its part on what the session says is already in `AGENTS.md` → "Built with AMC" ("Be brief, never empty").
- Briefs written for the AI, a summary for people: B33.
- Errors becoming GitHub issues or backlog entries: B80. The AMC notes were read in this session; see below.
- An intake folder: B81.
- End-to-end tests and benchmarking: B82 (each stage) and B83 (the one-shot note-taking app).
- Usage per phase or wave: B84.
- Forgetting projects and poor code patterns: B85.
- Context management, agents see md: no entry yet. It waits for the owner's markdown (batch 2).
- Handoffs to other vendors as a brief: B61.
- Codex stopping and starting: B87.
- Renaming the session: B91.
- Codex blocking review: B71.
- Self review: B86, split from B13.
- README, personal data, branch protection, code owner, and open source: B72.
- Questions in the artifact: B88.
- Phase names: B77.
- Walk-through and grilling at plan approval (the further message): B89, split from B15.
- A shipped plan is never edited (batch 2): B90.

The run's AMC notes (`docs/supporting/amc-notes.md`, every line to 119) and the three ideas then in `docs/PROPOSALS.md`:
- Each was checked against `main` at `a717b1c5` by two read-only subagents, one for 2026-11-22 to 11-24 and one for 11-25 to 11-30, then the ideas.
- 5 are fixed by release 3, and 5 are agents' own slips.
- About 33 are already held by an open entry. They add evidence to B13, B16, B39, B43 (widened to any approved document), B47, B48, B50, B51, B52, B57, B59 and B61.
- The rest are B92 to B113. Three of those carry requests the owner made on 2026-11-22 that had not become entries: B96, B100 and B103.
- The third idea, the plugin directory's README and licence, is part of B72.
- The ideas' lines are removed from `docs/PROPOSALS.md`, and a line in `amc-notes.md` marks where the reading stopped.

## The context-management documents

After batch 6, the owner attached two files with the message, word for word:

Ok, here you go

They are copied here unchanged, from the session's uploads:
- `context-management/ai-context-management.md`: "AI-managed context in Codex and AMC" (research checked 2026-11-27, prepared 2026-12-01; it inspected AMC at `28194b48`, release 2's close).
- `context-management/context-management-intake.md`: "Context management for AMC: intake proposal" (2026-11-27).

Both are written in an assistant's voice ("My interpretation", "My inference"). They are the owner's material for intake, not the owner's words, and their figures and product facts are theirs, not checked here.

They settle the feedback line "Context management agents see md": a context-management agent, as these documents describe it. They went to:
- B12, which gains the context curator (both documents; the first recommends folding its first experiment into B12).
- B114, compaction-proofing (the second document's Proposal 1).

## A fourth message, word for word

Typed after the roadmap draft, 2026-12-01:

Can you clear two things  Codex tracks alongside, what does that mean? What does the order lives in the roadmap mean? I think in the agents.md or somewhere we need to insist that AI writes clear and concise, to the point sentences, there are a lot of extra words that aren't needed. We should also save things into a roadmap.md that shows how we plan on addressing the now items.

It went to B115 (clear, concise sentences) and to `docs/ROADMAP.md` (how the Now entry is addressed).

## A fifth message, word for word

All deliverables should live in the name roadmap that is tracking in docs root, there is a lot of overlap so everything is tracked in one place, otherwise I would have created two different plugins.
If be brief and never empty includes this chat, then we're not doing enough as you're being too verbose, what do you suggest we do to reduce the fluff and stick to short concise sentences that are straight to the point. Everything you're asking me are intake questions, we use AMC to improve AMC so they better not be in the document, the roadmap is just a list ordered by priority of the work we should do. Ideally I would just tell AMC intake to take the next item in the roadmap.

It went to `docs/ROADMAP.md` (one ordered list, Codex's items in it, no intake questions) and to B58 (intake takes the roadmap's next item).

## A sixth message, word for word

After the session suggested replacing "Be brief, never empty" with: answer first, no preamble; one fact per sentence, plain words; no restating the question or recapping what the owner knows; no invented labels left undefined; a chat reply fits one phone screen unless more is asked for. The owner:

Ok, let's do that update for the wording, then show me the first few entries of the roadmap

It went to B115: the agreed wording, for the deliverable that changes the guide text.
