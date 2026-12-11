# AMC settings

Read by `amc:settings`, after `session.md` for `<check>`, `<host>`, "Project setup" and
"Progress page".

## Before the questions

1. The current directory must be the root of a git repository, on `main`, with a clean
   working tree. If it is not a repository, ask the user how to proceed: how a project
   starts is the user's choice. If another branch is checked out, switch to
   `main` with a clean working tree, or ask the user. If the tree is not clean, ask the user.
2. Run `<check> settings --raw`: its JSON holds the current values (the defaults, or what
   `amc.json` sets). If it prints `FAIL`, show the user that line and ask how to proceed.

## The questions

One question each (`<host>` → "Ask"), two to four options. In each, name the current value
and put it first; add ` (Recommended)` to the label of the default below.

1. **Which to change.** Show the current values in the question, and let the user tick
   several of: stops; limits (review laps, send-backs and document caps); steps (the risk
   check and the design step); the roles' models and efforts. Nothing ticked: nothing
   changes; commit the answer's decision record alone as `settings: unchanged by user`, with
   the question and the answer in its body, and go to "Finish". The host's own settings, if `<host>` → "Settings" names any,
   are offered and asked the same way.
2. For each one ticked, its questions, in this order:
   - **Stops**, the user may tick several, options in this order (default: `plan`, `merge`).
     Say that with none ticked, a phase runs through, pausing only for blockers, usage stops
     and changes to approved documents.
     - `plan`: pause for your approval of each phase's plan.
     - `briefs`: pause for your approval of each phase's brief set.
     - `wave`: pause for your approval at each wave of briefs.
     - `merge`: pause before each phase merges into main. Without it, a phase whose spec says
       `merge: pr` is pushed and its PR opened without asking.
   - **Review laps**: laps per document, brief set or change before you decide on
     blocking findings still open. `5` (default), `3`, `2`.
   - **Send-backs**: send-backs before the checker's open blocking notes come to
     you. `2` (default), `1`, `3`.
   - **Document caps**: keep them (the defaults: spec 400, plan 300, brief 150,
     closeout 200, risks 150 lines), or set others, typed in the answer's notes.
   - **Risk check**: `spec-and-plans` (default), after the spec and each phase's
     plan; `spec`, after the spec only; `off`, never.
   - **Design step**: `ask` (default), offer the host's design step during intake
     when the project has a user interface (`<host>` → "Design"); `off`, never offer one.
   - **Roles**: for each of `design_writer`, `writer`, `checker` and `scout`, its
     model and effort, from the settings' `models` and `efforts`; the current pair first,
     the default per role from `<check> settings --raw`.

Each answer is recorded word for word in the commit that writes it and in a decision record
(`stage-common.md` → "Commits"), never in `docs/` otherwise.

## Write the settings

Write only the keys the answers changed into `amc.json`, keeping every other key; never
write `<check> settings` output back, since a host may overlay it (`<host>` → "Settings").
Run `<check> settings`; on `FAIL`, show the user that line and ask how to proceed.
Then run `session.md` → "Project setup" from step 2: its step 4 commits `amc.json`, with
anything setup wrote to it, as `settings: changed by user`, with the questions, their options
and the answers in its body and their decision records; its commit for `AGENTS.md`
and the pointer file is `settings: AGENTS.md and <pointer file>`. When `amc.json`
did not change, its step 4 commits the decision records alone, as `settings: unchanged by
user`, with the questions and answers in its body, so no answer goes unrecorded. Then update the
progress as its "Update" says, with the next command as the activity.

## Finish

- If `<deliverable-root>/spec.md` says `merge: pr` and `merge` is not a stop, tell the user plainly: each
  phase will be pushed and its PR opened without asking; re-running `amc:settings` can add it.
- Tell the user in one line the choices, where the progress is shown if that is new, and
  the next command that `<check> status` names.

## Deliverable settings scope

Settings are project-wide. Starting another deliverable does not copy them.
Resolve the active intake/spec through `context`; record setup choices as project decisions.
