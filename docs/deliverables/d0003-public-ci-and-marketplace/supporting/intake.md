---
type: intake
summary: Intake for d0003.
status: done
rough_idea_hash: 9735b9fe43221edbcf11c74c706bec4e8300f0648c4600c3c473747e36834f8c
---

# Intake record

## Rough idea

The first item of docs/ROADMAP.md, "Public CI and the marketplace": its eight backlog entries
  in docs/BACKLOG.md, all priority Now. Public CI: B119, a Codex test failing on GitHub's git 2.56.1 (Codex's
  area, so a handoff to Codex), and B122, pushes to the public repo start no CI run (a run started by hand
  works). The marketplace: B116, both plugins ready for the marketplace, with B86, a same-vendor reviewer in
  a separate reviewer subagent; B30, the release re-check for newer Claude Code and Codex versions; B80, AMC
  problems seen in a run sent as a GitHub issue from other projects; B16, run boundaries: nothing outside the
  project, no /tmp; and B85, agents don't copy a project's poor code or carry over other projects. Public CI
  and the marketplace can be different phases. The owner's decision:
  docs/supporting/project-decisions/20261205T172054Z-public-ci-and-marketplace-deliverable.md.

## Q1

**Asked:** Public CI has nothing for Claude's agents to build that we know of yet. The failing git test is in Codex's folder, and the reason pushes start no run is somewhere in GitHub, probably the repo's Settings → Actions → General page, which nobody has read in a browser. Should public CI be fixed by hand before the first phase, or be a phase of its own?
**Options:** By hand, before phase 1 (Recommended) — Codex fixes its test on main from a handoff note, under its own reviewed plan, and you read the Actions settings page for the push cause. The spec lists both as done before phase 1 branches, and every phase is marketplace work. CI goes green soonest. | As phase 1 — A public CI phase: Codex's fix lands on the phase branch from a handoff note before it merges, and briefs make any file change the push cause turns out to need. Its plan waits until you have read the settings page.
**Answer:** By hand, before phase 1 (Recommended)

## Q2

**Asked:** With public CI done by hand, six entries are left for the phases: run boundaries (nothing outside the project, no /tmp), no copying a project's poor code or carrying over other projects, AMC problems sent as a GitHub issue, the same-vendor reviewer, the self-contained plugin packages, and the release re-check for newer Claude Code and Codex versions. Each phase costs a plan, briefs, review laps and a merge stop. How should they be split?
**Options:** Three phases (Recommended) — 1) Agent rules: run boundaries, no carry-over, and the GitHub-issue route, since all three edit the same agent and procedure files. 2) The same-vendor reviewer. 3) The marketplace package, with the release re-check last so both cover the final content. | Four phases — Like three, but the GitHub-issue route is its own phase between the reviewer and the package. Smaller plans, one more plan stop and merge stop. | Two phases — 1) Everything except packaging: rules, no carry-over, the issue route and the reviewer. 2) The marketplace package and the re-check. Fewest stops, but the first plan is large and may hit the plan length cap.
**Answer:** Three phases (Recommended)

## Q3

**Asked:** This run can't edit Codex's folder, but four entries have a Codex half: Codex reviewing Codex, Codex's own marketplace package (and whatever Codex's directory requires), and the run boundaries and no-carry-over rules in Codex's agent files. Whatever a phase changes in the shared folder, Codex adapts to on the phase branch before the merge (the repo's rule). When should Codex get its half of the new features?
**Options:** A note after each phase (Recommended) — Each phase writes a handoff note for Codex's matching change. Codex plans and builds it on main, at your word, after that phase merges, so the editions drift by one phase at most. | One note at the end — After the last phase, one handoff note covers every Codex change. Fewer handovers, but the editions differ for the whole deliverable. | Backlog entries instead — This deliverable covers the Claude edition only. Codex's half becomes new backlog entries for Codex, done in a later deliverable.
**Answer:** You're not supposed to touch codex code, you're supposed to write a brief and optionally a handover document and codex will pick it up and implement it itself

## Q4

**Asked:** You said: "You're not supposed to touch codex code, you're supposed to write a brief and optionally a handover document and codex will pick it up and implement it itself." Understood: Claude writes Codex's half as a brief, plus a handover document when the brief isn't enough, and Codex builds it. One thing to know: today the build stage builds every brief in a phase's table with a Claude builder, so a Codex brief sits beside the phase's briefs, outside the table, until "a brief built by the other vendor" is built. When should each Codex brief be written and picked up?
**Options:** With each phase (Recommended) — Each phase writes a Codex brief for its matching change alongside its own briefs. Codex picks it up once that phase merges, so the editions differ by one phase at most. | Before each phase merges — Same brief, but Codex builds it on the phase branch and the merge waits for it, so the editions never differ on main. Each merge waits on Codex's usage, now 92% of its week until 10 December. | One brief set at the end — After the last phase, one set of Codex briefs covers all of Codex's half. Fewer handovers, but the editions differ for the whole deliverable.
**Answer:** With each phase (Recommended)

## Q5

**Asked:** The same-vendor reviewer: a separate, fresh Claude reviewer subagent, never the agent that wrote or built the work. The shared charter already allows it ("prefer the other provider"), and only the Claude edition's addendum changes, since it says the reviewer "is Codex" with no fallback. In release 3 a lap waited about 3 hours on Codex's weekly limit, and Codex is at 92% now. When should it review?
**Options:** Fallback, plus a setting (Recommended) — Codex reviews by default. When Codex can't run or the usage gate stops it, the Claude reviewer takes that lap instead of the run stopping, says so in chat and records it in the lap. A setting lets you pick the Claude reviewer always. | Fallback only — Codex reviews by default, and the Claude reviewer steps in automatically only when Codex can't run or is out of usage. No setting. | A setting, no fallback — You pick Codex or Claude in the project's settings. When the chosen reviewer can't run, the run saves its work and stops, as today. | Always the same vendor — Claude reviews Claude's work every lap, and Codex is no longer the Claude edition's reviewer.
**Answer:** Fallback, plus a setting (Recommended)

## Q6

**Asked:** Which model and effort should the Claude reviewer run on? Codex reviews at its highest effort (gpt-6-astra, xhigh). The project's settings already give each role a model and effort (writers, checkers and scouts on Sonnet at medium, the design writer on Opus at high), and the reviewer would become one more role there, so a project can change it.
**Options:** Opus at xhigh (Recommended) — Matches Codex's effort, so a fallback lap reviews about as hard as a normal one. The costliest launch per lap. | Opus at high — Cheaper per lap, one step below Codex's effort. | Sonnet at high — Cheapest. Reviews less deeply than the writers' and builders' strongest model.
**Answer:** Opus at xhigh (Recommended)

## Q7

**Asked:** AMC problems seen in a run: today agents write them to the project's AMC notes file, and here they're read into the backlog by hand (release 3 left 105 notes; 5 were agents' own slips). The new route offers someone else's project a GitHub issue on AMC's public repo. On AMC's own repo, the same step adds backlog entries instead. Every issue is drafted without the project's names or paths, and you see its text before it's filed. When should you be offered it?
**Options:** At each phase's merge (Recommended) — The merge stop, already a question, lists the phase's new notes. You pick which to file, and the rest stay in the notes file. No new stop, and a note is at most one phase old. | At the deliverable's end — Only at the last phase's merge, for every note of the deliverable. Fewest interruptions, but notes pile up and are older by the time they're filed. | As each note is written — The run stops to offer each note when it's written. The freshest reports, but every note interrupts the run.
**Answer:** At each phase's merge (Recommended)

## Q8

**Asked:** Run boundaries: agents' own scratch already goes in the project's ignored temp folder, but test runs differ. Some agents point TMPDIR inside the project, others leave it at /tmp, and one used Claude Code's scratchpad under /tmp. A test that needs a folder outside any repository fails when TMPDIR is inside one: AMC's shared suite has one such test, which passes with TMPDIR in this repo's probes folder outside the repo. Where should a run's test temp files go?
**Options:** Inside the project (Recommended) — Every test run sets TMPDIR to the project's ignored temp folder, so nothing goes outside the project. The phase fixes AMC's own test. In other projects, a test that needs an outside folder fails only in a run and is reported as an AMC note. | A folder beside the project — TMPDIR is a folder next to the project, removed after the run, like this repo's probes folder. Such tests pass, but the run writes outside the project. | Leave test runs alone — Agents never put their own files in /tmp, but the project's checks run with the normal temp folder, so the tests' own temp files still go to /tmp.
**Answer:** Inside the project (Recommended)

## Q9

**Asked:** Run boundaries: one write outside the project is already there. At setup, AMC adds a statusLine key to your Claude Code user settings so the usage gate can read Claude's 5-hour and weekly windows. It says so once, and deleting the key undoes it. Should it stay?
**Options:** Keep it as the one exception (Recommended) — The boundary rule names it as the only write outside the project, said once as today. The usage gate keeps reading Claude's windows. | Ask before writing it — Setup asks once whether to add it. On no, nothing is written and the usage gate reports Claude's windows as unknown. | Drop it — Nothing is ever written outside the project. The usage gate always reports Claude's windows as unknown and checks only Codex's.
**Answer:** I'm thinking 3 as users may not want an open source plugin to do this to their session

## Q10

**Asked:** No copying a project's poor code. Your words were "both, unless the user makes it clear they want something similar to an existing repo". Today no AMC text says whether writers and builders follow or avoid the patterns already in a project's code. What should they follow?
**Options:** Written conventions, not code (Recommended) — They follow the spec, the project's guide files, its linters and formatters, and its checks. Existing code is something to fit with, not a model to copy. A poor pattern they meet is noted as a proposal for the project, not repeated. | Code, unless it fails a check — They follow the code's existing patterns unless a check or the spec says otherwise. Closest to the project's style, but poor patterns spread wherever no check catches them. | A scout rates the code first — At the spec, a scout lists the project's patterns as keep or avoid, and writers and builders follow that list. The most precise, but every deliverable pays for one more scout.
**Answer:** Written conventions, not code (Recommended)

## Q11

**Asked:** Not carrying over other projects: agents in a run read nothing from other repos on the machine, and the scout checks the machine's tools, not other projects' files. Your own instruction files stay in force, since they hold your preferences rather than another project. Your exception was "unless the user makes it clear they want something similar to an existing repo". How does that exception come up?
**Options:** Intake asks (Recommended) — Intake asks once whether the project should resemble an existing repo. Only a repo named there is read, and the spec records it. One more intake question per deliverable. | Only when you say so — No question. A repo is read only when you name one yourself, in the idea or an answer. Saves a question, but relies on you remembering to say it.
**Answer:** Intake asks (Recommended)

## Q12

**Asked:** The marketplace: a plugin installed from a marketplace is copied on its own, so the Claude edition's reads of the shared folder beside it find nothing. It only works loaded in place today. The directory also refuses links or paths that leave the plugin folder, and reads the plugin from the repo. So the plugin and the shared files must sit together as regular files somewhere in the repo. The Codex edition already builds such a package at each release. Where should the Claude one live?
**Options:** Built at release, own branch (Recommended) — At each release a script puts the Claude edition and the shared files in one folder and commits it to a package branch, which the marketplace points at. Main keeps one copy of the shared files. The plan's scout confirms the marketplace can point at a branch, and it comes back to you if not. | A copy on main, kept in sync — The shared files are copied into the Claude plugin folder on main, and a check fails when the copy differs. It runs the same in place and installed, but every shared change is committed twice and every search finds both copies.
**Answer:** Built at release, own branch (Recommended)

## Q13

**Asked:** Where should the marketplace work stop? Submitting to Anthropic's directory is done at claude.ai/directory/manage on a paid plan, so it is yours to do by hand after the release either way. Separately, the repo could also be a marketplace of its own, so people can add it in Claude Code and install AMC without waiting for a directory listing.
**Options:** Own marketplace, directory-ready (Recommended) — The repo gets a marketplace file pointing at the package branch, so AMC installs from it once released. The package passes the directory's validation, and you submit it by hand after the release. | Directory-ready only — The package passes the directory's validation, and you submit it by hand. No marketplace of our own, so people install only once the directory lists it.
**Answer:** I'm thinking 2, what is the official easy to do it, in assuming 2

## Q14

**Asked:** You asked: "what is the official easy to do it, in assuming 2". I've just read Claude Code's docs. They give two official routes and call neither the primary. 1) Anthropic's directory: you submit at claude.ai/directory/manage (paid plan) and it is reviewed. Once listed, people turn it on in claude.ai and it syncs into Claude Code, Cowork and claude.ai with no marketplace to add. 2) Our own marketplace: one marketplace file in the repo, and "the plugin is published, with no submission form". People type /plugin marketplace add with the repo name, then install. It can point at the package branch. The own marketplace is the easier one, and the directory reaches more people. Which should this deliverable do?
**Options:** Both (Recommended) — Add the one marketplace file so AMC installs from the day it's released, and make the package pass the directory's checks for you to submit by hand. People aren't kept waiting on the review. | Directory only — The package passes the directory's checks and you submit it by hand. Until it's listed, people can only clone the repo and load it in place. | Own marketplace only — Just the marketplace file, with no submission and no review. Reaches only people who add the repo by name in Claude Code.
**Answer:** Both (Recommended)

## Q15

**Asked:** Which commands check the code on every brief and at each merge? Release 4 used six: the shared, Claude and tools test suites, the backlog check, Claude Code's plugin validation, and the leak check, with no document checks. As the repo requires, the Codex suite also runs on the phase branch before each merge question, and its result goes in that question.
**Options:** Release 4's six (Recommended) — The same six commands and no document checks. The package's build and its directory-profile validation are proved by the marketplace phase's own tests, since the package is only built at release. | Six, plus the package later — The same six. When the marketplace phase lands its package script, a spec change adds "build the package into the temp folder and validate it for the directory" to the checks for the rest of that phase.
**Answer:** What do you mean by document checks?

## Q16

**Asked:** Document checks are optional commands run on each document AMC writes (the spec, each plan, brief and closeout) at its pre-review gate, before the checker and reviewer read it. They run beside AMC's own frontmatter and length checks, and a Markdown or link checker would be an example. The code checks run only on each brief's change and at the merge. Release 4 had no document checks. So, which commands check the code? Release 4 used six: the shared, Claude and tools test suites, the backlog check, Claude Code's plugin validation, and the leak check. The Codex suite also runs before each merge question.
**Options:** Release 4's six (Recommended) — The same six commands and no document checks. The package's build and its directory-profile validation are proved by the marketplace phase's own tests, since the package is only built at release. | Six, plus the package later — The same six and no document checks. When the marketplace phase lands its package script, a spec change adds "build the package into the temp folder and validate it for the directory" to the checks for the rest of that phase.
**Answer:** I'm confused, isnt the point of this repo for docs and code to be checked to make sure that we've delivered the ask otherwise we loop back and keep doing so until we meet the brief/plan/spec

## Q17

**Asked:** Yes, and that loop always runs, whatever you pick here. Every document (the spec, each plan, brief and closeout) and every brief's code goes to a checker that reads it against its inputs (the spec, plan or brief), then to review laps. Each gap is sent back and fixed until a lap finds nothing. This question only sets which shell commands also run automatically before that loop, as a quick pass or fail: test suites on the code, and optional extras like a Markdown linter on documents. Which commands?
**Options:** Release 4's six (Recommended) — The shared, Claude and tools test suites, the backlog check, Claude Code's plugin validation and the leak check, on every brief's code and at each merge. No extra commands on documents, which the checker and review loop still read. | Six, plus the package later — The same six. When the marketplace phase lands its package script, a spec change adds "build the package and validate it for the directory" to them for the rest of that phase.
**Answer:** Release 4's six (Recommended)

## Q18

**Asked:** How should each phase merge into main? Release 4 merged locally. The public repo's rule asks a PR for the CI checks and your review as code owner. Whether a PR starts a CI run isn't known yet, since pushes start none.
**Options:** Local git merge (Recommended) — Each phase merges into main on this machine with git merge. Nothing is pushed and no PR is opened; you push when you choose, as in release 4. | GitHub PR — Each phase pushes its branch and opens a PR into main on the public repo. CI runs on it if PRs start runs. If not, the PR can't meet the required checks without your bypass.
**Answer:** Local git merge (Recommended)
