---
type: intake
summary: Maintainer's purpose, scope correction and exact answers for the independent Codex edition of AMC.
status: recorded
---

# Codex edition planning interview

Recorded 2026-11-04. Questions, offered options and answers below are verbatim.
The current interpretation is in [plan.md](plan.md); these answers settle scope, not
approval of an implementation plan. No secrets were present in these exchanges.

## Initial assessment request

> this repo is a plugin for claude code, for better docementation, auditability, and generally to let it run fairly hands off. without making any changes, can you have a look, tell me  what you think, and how we'd add a section to also make it a codex plugin

## Planning request and reciprocal review

> ok, claude moved some things around and did some ground work for you, so do you want to double check and come up with a plan for this work. And you're right when Claude builds Codex reviews, and when Codex builds claude reviews.

## Initial scope questions

### Q1: host features

> For the first Codex version, should it target the local Linux CLI with progress and approvals in chat, leaving the optional design step and a separate progress page for later?

Options:

- CLI workflow first (Recommended)
- Include a progress page and design workflow

### Q2: fresh context

> Codex documents /clear and /new, but I haven’t verified an automatic fresh-context handoff between stages. If there is no native option, which should the plan target?

Options:

- Manual stage handoff initially (Recommended)
- Include an automatic stage runner

The maintainer requested more detail:

> can you give me more details about the two scope questions

The joint answer and scope correction:

> 1. you were right to bundle these together, these are offering and niceties that anthropic offer (artefacts and design) that may not exist on the openai side. On the flip side openai offers things (like image generation) that don't exist on the anthropic side. We do not need to invent something if it doesn't exist. Ultimatily we may one day make a cross vendor call if we want something the vendor doesn't offer. So I agree, we skip and instead focus on the niceties openai has that amc doesn't offer yet due to the claude code focus. 2. This is a good question, and the answer is two fold, the user may want to stop at each stage at which point we could let them clear or they one shot it and at that point we would need to automatically clear. The real catch is that claude doesn't let users call `/clear` directly so the workaround was to have the interaction. If codex can call its clear and new functions directly thereis no need for interaction. One thing worth noting is a couple of demo runs have happened in `../project-t` docs and supporting docs in there may give you some useful insight. You've brought up a couple of good points that make we want to cliarify, we're not trhying to make a like for like plugin. The goal of AMC is to create a clear and auditable documentation trail as well as a context management system to allow normal wekkend devs and vibe coders to deliver entreprise level code without needing to change their habits. For example, I don't havve the time or the energy to put into documentation that I normally do in my 9-5 however I do know how necessary it  is, so this is how this project was born. Each AI vendor has a different approach and does different things, but there are a few things that they do in common (such as coding) I want to make sure that what it does in common is similar  and documented in a similar way, so that if one needs to take over (due to lack of tokens, new model...), or if a question is asked about the repo, then anyone can answer without needing to ingest the codebase burning tokens. In this iteration we are essentially going to create two different plugins, we don't touch the claude one, and create a duplicate for codex, then I'm going to run the demo on both plugins to confirm they both work. Once confirmed we will refactor, the common offerings or both vendors will find themselves in a common folder, and for the unqiue offerings by each vendor, we will have a vendor specific folder for each skill and when the user starts a new project they can decide which vendor to use as the orchestrator based on offering. Another thing worth noting is that right now the plugin is  going to be local for my projects, but I do intend on putting the skill on the marketplace and open sourcing the repo. The information and context I've just given you is the perfect example of why we need AMC as if it existed, you would have gotten all of this, and how AMC was built with the answer to the questions in `docs/` however we'll eventually need to use AMC  on AMC so that the project is clearly documented. Any questions?

## Follow-up decisions

### Q3: takeover boundary

> For the first Codex version, should a vendor takeover resume at a clean stage boundary or saved usage stop, or also take over a brief that is still being built in a worktree?

Options:

- Saved boundaries first (Recommended)
- Include in-flight brief takeover

Answer:

> Saved boundaries first (Recommended)

### Q4: OpenAI-specific additions

> Should this iteration include optional image generation when the Codex host provides it, or first document available OpenAI features and choose additions after the core demo?

Options:

- Choose additions after the core demo (Recommended)
- Include optional image generation now

Answer:

> Choose additions after the core demo (Recommended)

### Q5: one-shot approval

> In one-shot mode, should AMC get your approval of the spec and then run through implementation without stage stops, or should it also proceed past the spec without approval?

Options:

- Approve spec, then run (Recommended)
- Run from completed intake

Answer:

> Approve spec, then run (Recommended)

## Request for independent review and a real transport test

> perfect, and this is a good way to test you calling claude and how it returns, please ask Claude to review your plan

This authorizes the review; it does not authorize plugin implementation. The resulting
prompt and reply are recorded in [reviews/lap-1.md](reviews/lap-1.md).

## Request to investigate, revise and continue reviews

> please investigate its suggestions and mark changes to your plan accordingly, and keep going back and forth until you get a ready status. Also make sure you are calling claude on the opus 5.5 model with  extra high effort

This authorizes plan revisions and further Claude review laps. It does not authorize
implementing the plugin. Subsequent calls pin `claude-opus-5-5` with effort `xhigh`.
