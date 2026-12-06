# Merge stage

Follow `<common-root>/reference/stage-common.md` and `<common-root>/reference/stage-documents.md`
throughout. N is the active phase.

## Inputs

1. Switch to `<branch-root>/phase-<N>`. If that branch does not exist or its plan is not approved,
   ask the user (a blocker). The main checkout must be clean. If it is not, ask the user (a
   blocker).
2. Every brief in the plan's table must have `status: merged`. If one does not, ask the
   user (a blocker).
3. Take `checks` and `merge` from the frontmatter of `<deliverable-root>/spec.md`.
4. Read `<deliverable-root>/supporting/issue-candidates.md` and `docs/KNOWN-ISSUES.md` when present, and
   every decision record that an added issue or a decided candidate links.

## Closeout

Spawn the writer on `roles.writer` to write `<deliverable-root>/phase-<N>/closeout.md` from
`<common-root>/templates/closeout.md`. If a closeout already exists (this is a rerun),
it is redrafted so it covers every brief. Inputs:
- the plan and every brief of the phase;
- the phase's lap files under `<deliverable-root>/supporting/reviews/phase-<N>/` and gate records under
  `<deliverable-root>/supporting/gates/phase-<N>/`; for phase 1 also the notes from before the first
  phase: `<deliverable-root>/supporting/reviews/spec/` and the spec's gate records,
  `<deliverable-root>/supporting/gates/spec.md` and `<deliverable-root>/supporting/gates/spec/`;
- `<deliverable-root>/supporting/issue-candidates.md` and `docs/KNOWN-ISSUES.md` when present, and every
  decision record an added issue or a decided candidate links;
- `git log --format='%h %s%n%b' main..<branch-root>/phase-<N>`, which holds the small corrections
  and changes and each answer the user gave, and for phase 1 also
  `git log --format='%h %s%n%b' main -- <deliverable-root>/spec.md docs/GLOSSARY.md <deliverable-root>/risks.md`. It runs
  these itself.

Tell it: each brief gets a short entry saying what was built, why, the findings that changed
something, and findings the user chose to leave unfixed, kept distinct. Fields of an entry:
`Built`, `Why`, `Findings that changed something`, `Findings the user chose to leave unfixed`.
Every user decision
the inputs hold is reported: each `## User decision` in a lap file or gate record (an extra
lap or attempt, with its reason; a finding or checker note the user accepted; a finding left
unfixed), and the terms of each approval and change answer in the commit bodies and decision
records. `## Known issues` lists the lines the phase added to `docs/KNOWN-ISSUES.md`
(`git log -p main..<branch-root>/phase-<N> -- docs/KNOWN-ISSUES.md`), each with its decision record,
or none, and the candidates decided in the phase. The cap is
`caps.closeout` lines.

Run the document gate on the closeout (subject `phase-<N>/closeout`), with send-backs; the
checker's inputs are the writer's, the same commands included, with
`<check> issues --base main` among them. The checker reads each newly linked decision record, matches its issue, where it is and the user's actual answer, and confirms no candidate is undecided; a link alone is no consent. Confirm required checks still pass and no required regression stays open without the user's recorded decision. An `issues` failure, or missing consent, follows `stage-common.md` → "Known issues", not a send-back: ask the user to fix it within scope, leave it open with a reason (a committed decision record, then `issues` and the check again), or stop. A scope change goes back through the rule on changes to approved documents. Keep the rejected line's history in the candidates file. Then commit the closeout:
`merge phase <N>: closeout`, with `--allow-empty` (its gate round committed it).

## Issue route

Runs only with `merge` in `stops`; without it the notes stay in the maintainer notes.

New notes are the lines added by
`git diff main...<branch-root>/phase-<N> -- docs/supporting/amc-notes.md`. With none, skip this
section. Otherwise ask once (`<host>` → "Ask"), the notes numbered in the question: file none, all,
or some (typed numbers). Record the answer as `stage-common.md` → "Commits" says.

- AMC's own repo: the project root's `common/CHARTER.md` starts with `# AMC charter` (a clone or
  fork counts). Spawn the writer on `roles.writer` to turn each picked note into a backlog entry,
  as the Backlog section of the project's AGENTS.md says, with the user's answer as its words. The
  picked lines leave the notes. Commit on the phase branch before "Approval".
- Another project: the writer drafts each picked note as an issue (a title and a body) with none of
  the project's names, paths, files or people (AMC's own file names are allowed), into
  `<deliverable-root>/supporting/issues/phase-<N>.md`, and it is committed on the phase branch. The
  "Approval" question carries each draft word for word. After "Merge", for each draft run
  `gh issue create -R chironmind/agents-of-mass-construction -t <title> -F <body file> -l bug`;
  each URL goes in the drafts file, and the filed lines leave the notes. Make one commit on main,
  then run every command in `checks` on main again. If one fails, ask the user (a blocker). If
  filing fails, say what failed; that note stays in the notes.
- On a rerun of this stage (a fix brief, or a fresh context acting on the stop), notes already in
  `supporting/issues/phase-<N>.md` are not asked again and not redrafted.

## Checks on the phase branch

Run every command in `checks` in the main checkout, on `<branch-root>/phase-<N>`, each with `TMPDIR` set to
`T="$(<check> temp --label merge-checks)"` (`stage-common.md` → "Run boundary"). Changes that passed
alone can break each other.

- If one fails, ask the user one question: add a fix brief to the plan, or stop.
  Awaiting: `<deliverable-root>/phase-<N>/plan.md`. On "add", append a row to the plan's table in a new
  last wave and commit
  `merge phase <N>: change approved by user: add <slug> to fix <failing check>`,
  with the question and the answer in its body. Then have the writer write that brief
  as `stages/briefs.md` → "Draft" says, and run the document gate on it. The user's answer
  approved it:
  `<check> approve <brief> --message "merge phase <N>: change approved by user: <slug>" --body-file "$B"`,
  `B` holding the same question and answer. Then go to "Finishing": the loop runs the build
  stage, then this stage again (`amc:pbbm`). A rerun redrafts the closeout and runs the
  checks again.
- Only when every check passes, go on. A phase-branch commit made after every check passed
  reruns them all before "Approval".

## Approval

With `merge` in `stops`, ask the user: approve merging phase N into main? Put the check
results in the question, and the minor checker notes still open on the
closeout and phase changes (the last round of each gate record), and each drafted issue word for
word, and say the closeout is on the
progress page. Awaiting: `<deliverable-root>/phase-<N>/closeout.md`. If `merge` is `pr`, say that
approving pushes the branch and opens and merges a pull request, and give two counts, taken
after the stage's last commit: the commits on `main` not yet pushed
(`git rev-list --count origin/main..main`) and the phase's
(`git rev-list --count main..<branch-root>/phase-<N>`). The approval ends the stage: prepare the
approval brief and ask as `stage-documents.md` → "Approval" says for such a stop, through
`<host>` → "Approval", with the message `merge phase <N>: approved by user`. When the
answer is acted on in the next stage's fresh context, the merge is done there, which then
goes on to the next phase. When it is acted on here, the options are merge, or
stop: on merge, go to "Merge", and once the merge is done the run ends; on stop,
`stage-common.md` → "Stopping". Declined, nothing changes and the user resumes when ready.
Without the stop, go on.

## Merge

`<how>` is `approved by user` at the stop, `approved after review` without it. At the stop,
the merge commit's body is `B`: the question, its options and the answer, written in the
same Bash call (`stage-common.md` → "Commits").
- `local`: `git switch main`, then
  `git merge --no-ff <branch-root>/phase-<N> -m "merge phase <N>: <how>"`, adding
  `-m "$(cat "$B")"` at the stop.
- `pr`: `git push -u origin <branch-root>/phase-<N>`, then
  `gh pr create --base main --head <branch-root>/phase-<N> --title "Phase <N>: <name>" --body-file <deliverable-root>/phase-<N>/closeout.md`,
  then `gh pr merge --merge <branch-root>/phase-<N>`, adding `--body-file "$B"` at the stop, then
  `git switch main`, `git fetch origin` and `git merge --ff-only origin/main`: a local main
  that has diverged fails loudly instead of being rebased; on that failure, ask the
  user (a blocker).

For a project with drafted issues, the "Issue route" steps after "Merge" (filing the
drafts, recording the URLs, the commit on main and the rerun of `checks`) run before
"Finishing". The phase is complete once its closeout is on main. Go to "Finishing", except when
the host acted on the approval in the next stage's context (`<host>` → "Approval"): it says
how the run goes on.
