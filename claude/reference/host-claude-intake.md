# AMC host: Claude Code, at intake and setup

Read by intake and `amc:settings` (project setup).

## Design

The design is a Claude Design artifact, made and revised by the designer
(`amc:amc-designer`), which needs the Artifact tool; its last line is `url: <url>` or
`unavailable: <why>`. The offer names it as "a Claude Design artifact".

The design step `stages/intake.md` → "Design" runs. `<deliverable-root>` is as `session.md` →
"Setup" resolves it. Every exchange below is an intake
question: one question (`host-claude.md` → "Ask"), appended to the record as `## Q<n>` right after its answer,
word for word, as the interview's are. "Usage gate" and "Stopping" are as
`stage-common.md` says. Each designer is a fresh designer, spawned as `host-claude.md` → "Subagent" says after
the usage gate (`design_writer`, 1), with the description
`amc intake: designer <model>/<effort>` (`host-claude.md` → "Subagent"), and
`model` and `effort` from `roles.design_writer`. Its last line is
`url: <url>` or `unavailable: <why>`. Any `unavailable`: append `**Unavailable:** <why>` to
the record, say so once to the user, and go back to `stages/intake.md` → "Finish". An `unavailable:` may be a refused call and is recorded as any other.

1. The offer. The question: the answers describe a user interface; make a Claude Design
   artifact of it now, so the spec, the plans and the builders work from it? Options: make a
   design; go on without one. "without": go back to `stages/intake.md` → "Finish".
2. "make": a designer, task `create`: the intake record's path from the project root, as its hand-in, and the repository's name (the project root's folder name). Its task also gives a folder, `"$(<check> temp --label design)"`, made for that designer. With a
   URL, append to the record `## Design`, a blank line, then `**Artifact:** <url>`.
3. Gaps: of the gaps the designer names, ask each one the spec needs as an intake question,
   with options. If any were asked, a designer, task `revise`: the URL and those questions
   with their answers, word for word, as the user's words. Its task also gives a folder, `"$(<check> temp --label design)"`, made for that designer.
4. Ask: the design is at <url>; change it there, or tell me what to change; Done saves it to
   `<deliverable-root>/design/` for the spec, the plans and the builders; Skip goes on without it. Options:
   Done; Skip. A change request is the user's own words, the free-text answer.
5. A change request: a designer, task `revise`: the URL and the user's words, word for word. Its task also gives a folder, `"$(<check> temp --label design)"`, made for that designer.
   Then step 4 again.
6. Done: take a snapshot (`S0="$(<check> temp --label design-save)/before.json"` and
   `<check> snapshot --out "$S0"`), then a designer, task `save`: the URL and the output folder `<deliverable-root>/design/`, and a folder `"$(<check> temp --label design)"` made for that designer. Stray check:
   `<check> stray --since "$S0" --allow <deliverable-root>/design/` passes and
   `<deliverable-root>/design/` holds at least one file: the intake record and decision records already on disk are not the
   designer's (plan lap 1, finding 5). Otherwise ask the user (a blocker) with what it shows.
   Commit only `<deliverable-root>/design/`, as `intake: design saved`. Go back to
   `stages/intake.md` → "Finish".
7. Skip: the answer is recorded; go back to `stages/intake.md` → "Finish".

A resumed intake whose record has `**Artifact:** <url>`, with no `**Unavailable:**` after it
and no `<deliverable-root>/design/`, goes on at step 4 with that URL. A usage gate `stop:`:
"Stopping", with `resume: /amc:intake`.

## Create the progress page

- **Publish** (for Create): read the scratch copy whole, then publish it with the Artifact tool exactly as
  it is: it is a finished page shipped with the plugin, so no quickstart and no redesign. Pass
  `icon: "chart"`, a one-line description, and
  `capabilities: {"db": {"rules": [{"path": "state", "read": "view", "write": "owner"}]}}`.
  The result gives the URL.
- **Create**, at project setup, only when `amc.json` has no `progress_url` key (a re-run
  reuses the page): if the page is not available, tell the user once that the progress page
  needs a claude.ai plan with artifacts, and set `"progress_url": null` in `amc.json`.
  Otherwise copy `<plugin-root>/templates/progress.html` to a scratch file
  (`"$(<check> temp --label progress)/progress.html"`), replacing `{{project}}` with the
  repository's name, publish it ("Publish"), write the URL to `amc.json` as `progress_url`,
  commit it with setup's commit, and give the user the link once.
