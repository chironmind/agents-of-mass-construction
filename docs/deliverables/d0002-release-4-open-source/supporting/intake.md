---
type: intake
summary: Intake for d0002.
status: done
rough_idea_hash: bf13e5ce6c8b25a57feb090fa0f2eb3d9580561e7fd472a5f14b9ed107f3eef4
---

# Intake record

## Rough idea

for the next release I want to prepare this repo to be open source, I've already openend but we need to remove personal data, and add a README, licence, code owner,  branch rules...

## Q1

**Asked:** Which of these count as personal data to remove from the public repo? Checked today: no keys or tokens in any commit, and every commit's email is already your GitHub noreply address.
**Options:** Email address (Recommended) — In 11 raw session transcripts in one old commit. Only one archive tag on GitHub reaches it; no branch does. | Home path, user name (Recommended) — Your home folder path, which holds your user name, is in 1,996 lines across 413 record files under docs/, and in older commits. Would become ~/… or relative. | Other projects' names — project-a, project-p, project-v and project-t are named in 70 files. All four repos are private. (multiple choice)
**Answer:** Home path, user name (Recommended),Email address (Recommended),Other projects' names

## Q2

**Asked:** Your home path and the other projects' names are in thousands of old commits on every branch, not only the archive tag, so the old history has to leave public view. How? Checked: AMC's scripts read only the current files, never history; the repo has no forks, stars or issues, and 236 PRs.
**Options:** Fresh public repo (Recommended) — Rename the current repo and make it private: you keep all history, tags and PRs. A new public repo with the same name starts from one commit of the cleaned files. Records naming old commits point into the private one. | Rewrite, same repo — Rewrite all 4,698 commits on every branch and tag, then force-push. History stays public; every hash changes, signatures are lost unless re-signed, and GitHub keeps the 236 PRs' old diffs until its support purges them. | Rewrite, new repo — Push the rewritten history to a new public repo; make the current one private. History stays public without the PR copies; hashes change and signatures are lost unless re-signed.
**Answer:** Fresh public repo (Recommended)

## Q3

**Asked:** What do the old records become in the public snapshot? Found: 413 files hold the home path; 189 name the other projects, 4 of them in the Claude edition's code and tests. docs/supporting/ has 2,602 files and release 3's folder 527; the backlog, AGENTS.md and the plugin cite 21 of the supporting folders.
**Options:** Keep, rewritten (Recommended) — Every record stays. The home path becomes ~/…, the user name a placeholder, the project names neutral labels, this deliverable's own intake record included. Every link still works. | Drop past records — The snapshot holds the plugin, the live docs and this deliverable; docs/supporting/ and release 3's folder stay only in the private repo. Links into the 21 cited folders break. | Drop, keep cited — Drop the records nothing cites; rewrite the 21 cited folders and release 3's folder as in the first option.
**Answer:** Keep, rewritten (Recommended)

## Q4

**Asked:** Which licence? Your project-c repos use MIT (a LICENSE-MIT file), and AMC's earlier open-source prep, before the restart, used MIT with "Copyright (c) 2026 ChironMind".
**Options:** MIT (Recommended) — Same as your other repos. Anyone may use, change and sell it, keeping the copyright notice. Holder: ChironMind. | Apache-2.0 — Permissive like MIT, plus an explicit patent grant and a NOTICE file; longer text. | GPL-3.0 — Copyleft: anyone who shares a changed copy must share its source under the same licence.
**Answer:** MIT (Recommended)

## Q5

**Asked:** At the first question you chose "Other projects' names", whose description listed four. The records also name project-af, project-ag and project-ah once each, and call project-a "project-a", 4 times in the Claude edition's code and tests too. Which names go?
**Options:** Every other project (Recommended) — Any of your projects except AMC's own folders (amc, amc-release, amc-probes), short names like project-a included, found by searching against the folder names in your Projects folder. | Only the four listed — project-a, project-p, project-v and project-t in full; project-a and the three others stay.
**Answer:** Every other project (Recommended)

## Q6

**Asked:** Your line: "Need a readme, slogan is "Builde rof worlds, devourer of tokens"". I read the slogan as "Builder of worlds, devourer of tokens". What does the README cover? Installing is by cloning and loading the folder, as you do today: AMC's skills read the shared folder next to the plugin, which a marketplace install would not copy.
**Options:** Both editions (Recommended) — What AMC is, the slogan, how a deliverable runs (one vendor builds, the other reviews), install and first run for the Claude Code and the Codex editions, the commands, the licence. | Claude edition only — The same for the Claude Code edition; the Codex edition gets one line pointing to its folder. | Short pitch — What AMC is and the slogan, then links to AGENTS.md and each edition's folder.
**Answer:** These are plugins, wouldn't they eventually go into the official marketplace?

## Q7

**Asked:** You asked: "These are plugins, wouldn't they eventually go into the official marketplace?" Yes, but not as they are. Claude Code's docs: a marketplace install copies only the plugin folder, and Anthropic's directory refuses symlinks and needs everything the plugin runs inside that folder. The Claude edition reads the shared folder beside it; the Codex edition already has a package step that copies it in. Submitting is a manual step at claude.ai/directory/manage. Does this release make the Claude edition directory-ready?
**Options:** Later, on the roadmap (Recommended) — This release: README and MIT licence, and licence and author in each plugin's manifest. A new roadmap item: a self-contained Claude package, like Codex's, then the directory submission. | Ready in this release — This release also builds a Claude package that carries the shared folder inside the plugin, with its own README and licence, and passes the directory's validation. You submit it yourself. | Clone-and-load only — Install stays clone and load the folder; no marketplace work and no roadmap item.
**Answer:** So i would have been better off with two repos? Either way, yes, making this plugin ready for both vendors is an item for the backlog

## Q8

**Asked:** Back to the README. Your line: "Need a readme, slogan is "Builde rof worlds, devourer of tokens"" — I read the slogan as "Builder of worlds, devourer of tokens". Install is described as it works today: the Claude edition by cloning and loading its folder, the Codex edition by its package step and a local marketplace. What does the README cover?
**Options:** Both editions (Recommended) — What AMC is, the slogan, how a deliverable runs (one vendor builds, the other reviews), install and first run for the Claude Code and the Codex editions, the commands, the licence. | Claude edition only — The same for the Claude Code edition; the Codex edition gets one line pointing to its folder. | Short pitch — What AMC is and the slogan, then links to AGENTS.md and each edition's folder.
**Answer:** Both editions (Recommended)

## Q9

**Asked:** Besides the README, MIT licence and a code-owners file naming you for every path, which other open-source files does the repo get? AMC's earlier open-source prep, before the restart, had all four below.
**Options:** Security policy (Recommended) — SECURITY.md: report a vulnerability privately through GitHub's private reporting, not a public issue. | Contributing guide (Recommended) — CONTRIBUTING.md: issues and PRs are welcome; you decide what goes in, and AMC builds its own changes through its process. | Issue and PR templates — Bug report and feature request forms, and a PR checklist, under .github/. | Code of conduct — CODE_OF_CONDUCT.md, the standard Contributor Covenant. (multiple choice)
**Answer:** Security policy (Recommended),Contributing guide (Recommended),Code of conduct,Issue and PR templates

## Q10

**Asked:** Does CI come back? Today there is none: the repo has no .github/ folder, and the checks (the common, Claude, Codex and tools test suites, the backlog check, Claude Code's plugin validation) run only on this machine. GitHub Actions is free for public repos.
**Options:** CI on PRs and main (Recommended) — GitHub Actions runs the four test suites, the backlog check and the plugin validation on every PR and every push to main; branch rules can then require it to pass, so an outside PR shows its result. | No CI — Checks stay on this machine only; an outside PR shows no result until you run them.
**Answer:** CI on PRs and main (Recommended)

## Q11

**Asked:** Does a lasting check keep personal data out after the cleanup? The 1,996 home-path lines came from agents quoting absolute paths in records, and they will keep doing so. A committed check cannot list your user name or project names, since the repo is public.
**Options:** Check in tests and CI (Recommended) — Committed patterns catch any absolute home path, Claude's transcript folder names and emails other than GitHub noreply, in the checks and CI. Run here, it also reads your user name and Projects folder names from this machine, never written down. | One-time scan only — The cleanup is checked once before the new repo is pushed; nothing stops a new leak later.
**Answer:** Check in tests and CI (Recommended)

## Q12

**Asked:** Which branch rules go on the new repo? Your ruleset from this morning (switched off) covers every branch, AMC's own included, and asks for 2 approvals, your code-owner review and CodeQL; you bypass it always, and so do AMC's agents, since they act through your login. GitHub never lets a PR's author approve it, and only you can push to the repo.
**Options:** Guard main and release (Recommended) — On main and release only. No deletion or force-push for anyone, you and your agents included. Outside PRs need CI and CodeQL to pass and your code-owner approval. You keep direct pushes and local merges. | Your ruleset as it is — Switch it on unchanged: every branch, 2 approvals, code-owner review, CodeQL. It never applies to you or your agents; an outside PR can't get 2 approvals. | PRs for everyone — No bypass: your own changes also reach main by PR with CI green and 0 approvals, and AMC's phase merges become PR merges.
**Answer:** Guard main and release (Recommended)

## Q13

**Asked:** Where do the GitHub steps happen: renaming the current repo and making it private, creating the new public repo, pushing the cleaned files as its first commit, the branch rules, and re-cloning this checkout and the release checkout (their old history must never reach the new repo)? AGENTS.md says release steps are done by hand, planned like release 3's, each outward command at your word.
**Options:** In the release, by hand (Recommended) — The deliverable builds everything in the files through AMC's phases: the cleanup, the open-source files, CI and the leak check. The GitHub steps are this release's by-hand plan, run after the last phase merges. | A phase of this deliverable — A last phase whose briefs run the gh commands, each at a stop for your approval. AMC's builders work in worktrees on files, so this stretches what a brief is.
**Answer:** In the release, by hand (Recommended)

## Q14

**Asked:** Which phases does the deliverable have? Each phase ends with a closeout and a merge into main. The work: the leak check and the rewrite (about 330 record files, plus 4 files in the Claude edition's code and tests; the Codex edition and the charter are already clean), then the README, licence, code owners, security policy, contributing guide, code of conduct, issue and PR templates, and CI.
**Options:** Two phases (Recommended) — 1. Personal data: the leak check and the rewrite. 2. Open-source files: the README and the other files, and CI, which runs the leak check once the repo passes it. | Three phases — 1. The leak check. 2. The rewrite. 3. The open-source files and CI. One more plan, closeout and merge. | One phase — Everything in one plan and one merge; the largest review per lap.
**Answer:** Two phases (Recommended)

## Q15

**Asked:** How does each phase merge into main? Release 3 merged locally. The checks on every brief and merge are AGENTS.md's (the common, Claude and tools test suites, Claude Code's plugin validation, the backlog check), plus the leak check once phase 1 adds it; the Codex suite runs before each merge question. CI arrives only in phase 2.
**Options:** Local git merge (Recommended) — As release 3: the session merges the phase branch into main locally after your approval at the merge stop; nothing goes to GitHub until the release. | GitHub PR — Each phase opens a PR to main on the current public repo and merges it there; its diff, with the personal data being removed, shows on GitHub until the repo is made private.
**Answer:** Local git merge (Recommended)

## Q16

**Asked:** You said: "making this plugin ready for both vendors is an item for the backlog". It becomes a new roadmap deliverable: each edition's plugin folder self-contained, with its README, licence and manifest fields, passing Anthropic's directory validation and Codex's equivalent. Where does it go in the roadmap? Today's order after this release: both editions in one plan, then run flow, then review.
**Options:** Right after this release — Roadmap item 2, priority Next, ahead of both editions in one plan. | After both editions in one plan — Roadmap item 3, priority Next. | Later, end of the list — Last roadmap item, priority Later.
**Answer:** Right after this release
