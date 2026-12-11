# Build stage

Follow `<common-root>/reference/stage-common.md` throughout. N is the active phase.

## Inputs

1. Switch to `<branch-root>/phase-<N>`. If that branch does not exist or its plan is not approved,
   ask the user (a blocker). The main checkout must be clean. If it is not, ask the user (a
   blocker).
2. Every brief in the plan's table must exist with `status` approved or merged. If one does
   not, ask the user (a blocker). If all are merged, go to "Finishing".
3. Take `checks` from the frontmatter of `<deliverable-root>/spec.md`.

## Markers

Run `<check> mark <N> <S> <state>` at each transition of brief S: `building` before spawning
its builder, `gate` before its gate, `lap-<k>` before lap k, `fixing` before a send-back
or a fix builder, `merged` after its merge commit. `<check> status` shows each
marker as the brief's `run`. Continue each brief that is not merged from its marker; its
gate record is subject `phase-<N>/wave-<M>/<S>`:
- none or `building`: steps 1 and 2 (the worktree is reused);
- `gate`: from the gate record's last round, as `stage-common.md` → "Setup" step 4 says,
  while its `Checked:` is the worktree's HEAD; otherwise, or with no round, step 4;
- `lap-<k>`: lap k, unless its lap file is committed; then act on its findings (step 5);
- `fixing`: reuse a saved fix and its gate while unchanged, run a follow-up lap that is due
  instead of repeating the fix, and carry the user's recorded decisions to leave a finding
  unfixed (a decision record each). Otherwise a fresh builder with the open findings of the
  brief's last lap file and the gate's open notes, then step 4;
- `merged`: the rest of step 6, from setting `status: merged`.

A brief worktree the user kept at resume goes to a fresh builder (marker `building`), told
that the worktree holds uncommitted work from an interrupted run.

## Waves

The current wave is the lowest-numbered wave that still has a brief not yet merged. Its ready
briefs are the approved briefs whose `depends_on` are all merged. For each ready brief, with
path B and file name S (without `.md`):

1. **Worktree.** Create it from the phase branch:
   `git worktree add <worktree-root>/phase-<N>-<S> -b <branch-root>/brief/phase-<N>/<S> <branch-root>/phase-<N>`.
   If it already exists from an earlier run, reuse it. It lives under `.git/`, so the
   project's `git status` stays clean.
2. **Build.** Spawn the builder (`<host>` → "Subagent") with B's `model` and `effort` as its
   model and effort. Give it B's path from the project root, the worktree's path
   `<worktree-root>/phase-<N>-<S>`, `<branch-root>/phase-<N>`, the checks and its test temp folder,
   made with `<check> temp --root <worktree-root>/phase-<N>-<S> --label brief-test`; it sets `TMPDIR`
   to that folder for every test run (`stage-common.md` → "Run boundary"). Spawn every ready brief's builder in parallel,
   as many at once as the usage gate admits (`stage-common.md` → "Usage gate").

When a builder returns:

3. **Stray check.** If `git status --porcelain` in the main checkout shows changes, the
   builder worked outside its worktree. Ask the user (a blocker).
   **Report.** Every builder's final message (a send-back or fix builder's too)
   ends with the lines `agents/amc-builder.md` gives: `commits:`, `test:`, `checks:`, a
   `permission:` line for each command its brief says needs the user's permission, and
   `unsettled:`. Without them, continue the same builder once (`<host>` → "Continue a
   subagent"), asking for its report in that shape and nothing else. Still without them: ask
   the user (a blocker) before the gate. Each `candidate issue:` line goes to the candidates file, committed at once as
   `build phase <N>: candidate issues from <S>`, and then as `stage-common.md` → "Known
   issues" says; never straight into `docs/KNOWN-ISSUES.md`. Each `proposal:` line goes to
   `docs/PROPOSALS.md` (the format `- YYYY-MM-DD — idea — why it is not planned`), committed
   with the candidates file commit (`build phase <N>: candidate issues from <S>`).
4. **Gate.** Run the pre-review gate in the worktree (subject `phase-<N>/wave-<M>/<S>`, its
   gate record in the main checkout), using `diff B --base <branch-root>/phase-<N> --repo <worktree>`.
   The checker's task also gives the builder's `suppression:` lines, word for word.
   A send-back goes to a fresh builder in the same worktree, with the open notes.
5. **Review.** Run review laps with `review-change`, the brief's worktree and `--reviewed`.
   Subject: `phase-<N>/wave-<M>/<S>`. Every finding is fixed: a fix goes to a fresh
   builder in the same worktree with the gate's open notes, then the gate again (a
   recheck), then the next lap within the laps left; past the limit, as `stage-common.md`
   → "Review lap" says. Preserve required behaviour with before/after evidence and
   existing tests.
6. **Merge.** Once `stage-common.md` → "Review lap" step 8 says the review is done and the
   required checks pass, run in the main checkout
   `git merge --no-ff <branch-root>/brief/phase-<N>/<S> -m "<B>: merge into phase <N>"`. On a
   conflict, run `git merge --abort` and ask the user (a blocker). Then set B's
   `status: merged` and commit `<B>: merged`. Remove the worktree with
   `git worktree remove` and delete the brief's branch.

The next wave starts only when every brief in the current wave has merged. With
`wave` in `stops`, after the merge that completes a wave, ask the user: continue, or stop. On continue, commit `build phase <N>: wave <M> approved by user` with
`--allow-empty`, the question and the answer in its body and its decision record; then the
next wave gets its context as `<host>` → "Clear" says for a wave. On stop:
`stage-common.md` → "Stopping". When all briefs have merged, go to "Finishing".

## Phase branch first

Before spawning any builder into an existing worktree (reused at step 1, a send-back, a
fix), run `git merge-base --is-ancestor <branch-root>/phase-<N> HEAD` in it. If that
fails, run `git merge --no-ff <branch-root>/phase-<N> -m "<B>: merge phase <N> before fix"` there.
On a conflict, run `git merge --abort` and ask the user (a blocker).
