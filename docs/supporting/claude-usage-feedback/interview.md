---
type: supporting
summary: Verbatim owner feedback from the first two live AMC runs (Claude edition on project-a, Codex edition on project-p), the owner's answers to three follow-up questions, and the decision to implement it after Codex's work settles.
---

# Claude-edition usage feedback: the owner's words, 2026-11-14

The user's messages are quoted word for word from the session transcript, typos included.
Text outside the quotes is context, not a quotation or an owner decision. The findings and
the changes tracked from this feedback are in `changes.md`.

## The request

User, 11:07 UTC:

> I decided to run AMC on two projects ../project-a with Claude code, and ../project-p with codex. From that I have gotten a lot of feedback, and we're not even half way through either, however I think it would be useful to iterate on the feedback now. The feedback is long, unorganized and possibly repetitive. Codex also has a head start on it's changes as it had tokens left and is currently working on its part of the code. So for now, only ingest what I send you, look at the code, but don't make any changes to the code. Then we will discuss what we should do, and I'll let you know when codex is done

The run the user calls "project-a" is `~/Projects/project-a`.

## The feedback

User, 11:14 UTC:

> Feedback:
> - the default orchestrator is going to be fable the reason we were using opus was because we ran out of tokens. I see these sessions running for a very long time hence the need for fable. So we need to be explicit about what the models are doing, it's unclear with what I did in project-a that it was launching sub agents on Fable or opus, we need to be explicit about what the models are when we launch them
> - when we create the agents.md we need to add a point about conciness and limiting word padding, because the agents write a lot, so we need to make sure we're not burning tokens on filler words. But it does still need to explain what's going on, for example when it does a codex review and codex comes back, a couple of words of what it came back with would be useful, whereas things like saying "lap 2 prompt ready" is arguably fluff
> - AMC can only run on projects inside the repo? Is that ok? Some times, like for project-a it would make sense to have let it go outside the repo
> - the question asking on the phone still doesn't include clear. Maybe when remote is on, then we do the manual clear and command run
> - would be helpful to know what the reviewer found, for example: 
> - "Lap 1 verdict: not ready, with four blocking findings. Writing the lap file, committing it, updating the status file, and preparing the fixer (usage gate and snapshot) in one go.
> The fixer is working on the four findings. The lap 2 prompt depends only on the lap 1 findings list, which is committed, so I'll prepare it now.
> Lap 2 prompt is ready. Everything else now waits on the fixer: the stray check, the gate recheck of its diff against the four findings (and the proposal's recheck if it changed), the outcome record, and then lap 2."
> While attempting to be informative, it doesn't contain much useful information. What I am interested in is what the blockers were and how they made it through 
> - it would be helpful for the artifact to have summaries or additional information for each phase rather than just a tittle, to give an idea of what is happening when. It's really just for curiosity more than anything else 
> - the estimates really do block "Resuming at 19:30 will stop again. The briefs stage spawns all 26 writers at once, and the gate's learnt estimate is 4% of the five-hour window per writer (104% over 26). That is above the 90% maximum even at 0% usage." I think something may be wrong there? Worth having a look once everything has run, that or it just didn't have information to provide a decent estimate 
> - post 1 wrote so many documents it f older up context, can you look at the docs and see what can be done to avoid such situations. Similar when there's different wave per phase, and build per wave, would be nice to see a one liner summary
> - do we ever use extra high effort?
> - at one point it asked me to approve an amendment to the artifact, I found that odd. It also didn't appear on the phone so I thought it was working but instead it was hanging
> - /tmp is out of bounds for the AI agents, they always dump too much in there crashing my laptop
> -  https://www.anthropic.com/research/components-of-agent-memory would that be of any use?
> - in cases where we have a lot of waves, like for project-a, the context will get bloated, does it make sense to clear between waves, and as Claude can't clear, can it autocompact after each wave? Although doing that eats nearly as many tokens as leaving them in context. It's a difficult choice
> - when we add to the plan or spec the review count should reset 
> - we got stuck in an infinite review loop again
> - does the adversarial review look at what was discussed? I don't think it does, so it just reviews the plan for soundness as opposed to correctness with what was discussed between user and agent. It should have access to out be pointed to parts of the discussion that are relevant to the spec and plan so it can determine whether the orchestrator file instructions or drifted
> - interestingly during the project-a build it said that waves are supposed to be kept small and that there should only be 2-3 briefs per wave, why is that
> - isn't this a waste of tokens: "The brief is not written. The Write call to ~/Projects/project-a/docs/phase-3/wave-2/report-config-bars-per-second.md was refused: "Subagents should return findings as text, not write report files." I did not work around it with Bash. The file does not exist.
>
> Please write the brief yourself, or tell me to use another route. I drafted it in full (about 105 lines, under the 150 cap). It is below in condensed form."
> - some questions don't show up in the phone app
> - we need to consider self reviews when we're put of tokens
> - codex is revising how to do code reviews and that the reviewer should be able to stay alive so that we don't keep sending huge amounts of data to a new reviewer each time. Essentially, one review agent per subject until ready is returned.
> - an interesting thread on reddit said that anthropic doesn't suggest using fable as ab orchestrator because it's too smart to just be moving things around. However I feel like you do more than that, am I mistaken?
> - most of the time users won't read the plan nor the spec, so we need to find a way to interrogate the user on the plan to make sure that what the user wants and what is in the plan lines up, this needs to be optional. Either the user decides they want to be interrogated on it or the trust the agent.

## Three follow-up questions

The assistant reported its findings (summarised in `changes.md`) and asked:

1. **Outside the repo:** I read this as AMC working in one repository while project-a's kernels
   live in the sibling CUDA crate. Did you want it to change that repo directly?
2. **Phone:** which kind of question failed to show: option questions, the plan approval,
   or permission prompts?
3. **Fable on subagents:** orchestrator only, or also the spec and plan writer?

User, 13:43 UTC:

> 1. No don't touch anything outside of this repo, if there is something you think we should change in another repo, add it to their roadmap or a similar file
> 2. I forget, I'll just better track next time it happens
> 3. Not sure yet, I think the spec would be the the best place to start, it's the overseeing document for the deliverable so it needs to be correct. The sub agents per task are configurable, right? So the next project I kick off, I should be able to change the model to fable instead of opus for the spec.
>
> As for the tokens spent on re-read, in not sure I follow your solution dumb it down for me.

## Order of work

At 17:19 UTC the user passed on Codex's handoff for RC2, the Claude edition's
reviewer-continuity adapter (`docs/supporting/claude-reviewer-continuity/`). The assistant
recommended approving that plan and running this feedback as its own plan afterwards.

User, 19:06 UTC:

> Ok, so here's what we'll do, we'll let codex do it's thing then we'll implement my feedback and our other changes once it is done. Is there anywhere you can keep track of those changes? Other than that codex plan is approved, the codex session being open, if you have any questions for it, please feel free to ask me to ask codex

The sentence "Other than that codex plan is approved" answers the RC2 approval question,
which the assistant had quoted in full. This session did not record it in that work's
`approval.json`.

The assistant then asked who implements RC2: this session, or a Claude session that
Codex's session dispatches, as it had for the plan.

User, 19:30 UTC:

> I'll just get codex to run the implementation Claude session, we'll pause until it is done and just make our own changes after

So Codex's session runs RC2's implementation and records its approval. This session
makes no plugin change until that work is done.

## 2026-11-15: Codex stops launching Claude

Codex finished its side at `ea4325b6` and left the Claude work in
`docs/supporting/codex-usage-feedback/resumption-2026-11-15/claude-handover.md`.

User:

> Letting it run Claude code itself was catastrophic and burnt an incredible amount of tokens for no reason. It has left you a handover file in the supporting docs section for the codex feedback, let me know if you can't find it

The work that handover leaves is planned in `docs/supporting/deliverables-claude/plan.md`.
This feedback still follows as its own plan.

## 2026-11-15: a question that did not show on the phone

The assistant showed that plan in plan mode's approval dialog at 18:06 UTC. The approval
came back at 20:13 UTC. A message the user sent while it waited ("Everything ok?") reached
the session only with the approval.

User, 20:16 UTC:

> Ah there is an example of something of a question not coming up, I was unable to see your suggested plan and had to go to my laptop to approve it

This is the first example for follow-up question 2 above.

The assistant said plan mode's dialog was not usable on the phone and proposed never
using a dialog while Remote Control is connected. User, in reply:

> I find it odd that that functionality can't be used, especially as I'm pretty sure I used it in the past. Also we didn't need to make everything supported in the phone, as long as there is a message taking me to go do something on the computer, that's ok. We would just add to the known issues that that given functionally isn't available on the phone and that you need to be at a desk to use it

The assistant reported what the transcripts and Claude Code's documentation show
(`changes.md`, D4 and C3), said the known-issues line was tracked but not yet added, and
mentioned the `/config` setting "Push when actions required". User:

> You can add the kind to kitten issues, and I believe I've got push notifications turned on. Finally cuddled had some feedback for you in supporting docs / Claude deliverable/ and in there where there a place 1 rescue feedback

Read as dictation: "add the line to known issues", and Codex's feedback being
`docs/supporting/deliverables-claude/review/plan-lap-1.md`. The line was added to
`docs/KNOWN-ISSUES.md` the same day.
