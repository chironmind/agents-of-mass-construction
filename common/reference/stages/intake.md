# Intake stage

Read by `amc:intake`, after `session.md`. `<plugin-root>`, `<common-root>`, `<check>` and `<host>` are as
`session.md` defines them. Follow `session.md` → "Setup". Run `<check> stage intake` in the
same Bash call as your first command: it marks intake in the transcript for token use. Keep the progress page current, as `session.md` → "Progress page" says.

## Before the first question

1. The current directory must be the root of a git repository. If it is not, ask the user
   how to proceed: how a project starts is the user's choice. Intake runs on
   `main`; if another branch is checked out, switch to `main` with a clean working tree,
   or ask the user.
2. Run the reviewer preflight (`session.md` → "Reviewer preflight"). Then, if `amc.json` is not committed, run
   `session.md` → "Project setup" with the defaults.
3. Resolve `context` and `status` before inspecting the intake. A completed delivery stays
   complete. An explicit intake request with a new idea starts the next delivery; an empty
   request asks for the idea first. For an unfinished intake with different new input,
   offer Resume, Revise current scope, or Stop. Preserve the exact input and answer;
   Resume/Stop leave the input in a project decision record (`<check> decision --project`). Revise appends an intake change when intake is open, otherwise follows
   the rule on changes to approved documents for this unfinished deliverable. Identical saved input simply resumes.
4. For an empty project or completed delivery, put the exact idea into a temporary input
   file and run `<check> deliverable-start --root <project root> --title <short title>
   --slug <stable-kebab-slug> --idea-file <file>`. This is the only initialization path;
   do not hand-write an index or copy an old spec. It checks clean main and that the
   previous deliverable is complete, and commits the index, the intake and both handoffs at
   once; if interrupted, `git status` shows what it wrote. It takes the run lock itself and
   fails "Project run lock is held" while any run holds it. A session holding it from
   `session.md` → "The loop" step 4, sent here by step 5's exception, releases it first and
   takes it again after success. Never release another run's lock. Re-resolve context after
   success.
5. The argument is the command's argument, as its entry point gives it. Before starting:
   - If it is the path of a readable file (expand a leading `~` to the home directory; a
     relative path is from the project root), the rough idea is that file's whole content,
     word for word. Under the heading `## Rough idea`, write `Source: <the path as given>`,
     a blank line, then the content unchanged.
   - Otherwise the rough idea is the argument itself. If it is empty, ask the user in plain
     text to describe it.
   - Preserve it word for word under `## Rough idea`. The start does this
     once for new deliveries. Existing interview answers keep their numbering and bytes.

## The interview

- Ask one question at a time (`<host>` → "Ask"), each with two to four options to pick from.
  Put your recommended option first when you have one. Keep independent constraints
  independent: free or public sources do not mean no AI, no local tool already installed,
  or no history. Ask only the choices that matter, but never bundle unrelated decisions
  into one attractive option (run 6's scope drifted from an earlier demo's that way).
- Choose each question from what the spec still needs: goals, non-goals, constraints,
  phases, the commands that check the code and, optionally, any commands that check
  documents, and the decisions those depend on.
  Always ask how each phase merges into main: a local `git merge` or a GitHub PR.
  Always ask once whether the project should resemble an existing repo (the user names one
  by path, or none); only a repo named in the answer is read, and no repo, file, memory or
  transcript of another project is read otherwise (the reads list is `stage-common.md` →
  "Run boundary"). The answer is recorded as the `## Q<n>` block below and appears in the
  spec as the `Resembles:` decision.
- Right after each answer, before the next question, append to the record:

  ```
  ## Q<n>

  **Asked:** <the question, exactly as asked>
  **Options:** <each option's label and description, as offered>
  **Answer:** <the answer exactly as returned, including any notes>
  ```

  Replace any key, token or other secret with `[SECRET:<name>]` before writing.
  Then update the progress page, with the activity "Intake: question <n> answered".
- The record on disk is the checkpoint between answers: never `git add` or commit after an
  interview answer, an exception to `stage-common.md` → "Commits"; "Finish" commits it. A
  question that is not an interview question, such as a blocker, still commits the intake
  work so far before it is asked, as "Commits" says. Only a usage stop or a stop answer
  follows "Stopping"; a blocker alone does not end the stage. If the run ends unexpectedly,
  the record on disk is recovered as `session.md` → "Resume" says; never claim it was
  committed when it was not.
- Ask only what the spec needs. Leave how each phase is built to its plan.
- End the interview when you judge the spec can be written, with every section of
  `<common-root>/templates/spec.md` backed by an answer. When "Design" will run, leave the
  interface's look and layout to it. Then go to "Design".

## Design

When the answers describe a user interface and the settings' `design` is `ask`, run this
host's design step as `<host>` → "Design" says; otherwise, or when the host has none, go to
"Finish". Every exchange in it is an intake question, recorded in the intake record as the
interview's are. An approved design is saved in `<deliverable-root>/design/` with every file it needs and
committed alone, as `intake: design saved`; the intake record stays on disk until
"Finish". Then go to "Finish".

## Finish

Set the intake record's frontmatter `status: open` to `status: done`, then commit
`<deliverable-root>/supporting/intake.md` together with every decision record and allowed side note this
stage wrote (the proposals list, the AMC notes), and nothing else, with the message
`intake: record`. Tell the
user in one line how many questions were recorded. Then finish as `session.md` → "Finishing
a stage" says, with `amc:spec` as the next command.
