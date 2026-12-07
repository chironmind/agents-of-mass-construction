# AMC glossary: the Claude Code edition

The Claude Code edition's own terms, on top of `common/GLOSSARY.md`; every agent is given
both. Where a term comes from `common/CHARTER.md` or its Claude addendum (`claude/CHARTER.md`),
the charter wins over this page.

| Term | Meaning |
|---|---|
| **Claude reviewer** | The subagent (`amc:amc-reviewer`) that reviews a lap in Codex's place: fresh for each lap, never the orchestrator or an agent that wrote, built or checked the work, on `roles.reviewer` (Opus at xhigh by default); the chat and the lap's summary say why it took the lap. |
| **clear** | Ending a stage's context so the next stage starts fresh: approving the next step with plan mode's clear-context option, which carries the run on, or typing `/clear` before the next command. Only the user can clear. |
| **Codex** | The reviewer in this edition by default: each lap is a fresh read-only Codex session on a document, brief set or change; the Claude reviewer takes a lap when Codex cannot run or the usage gate stops it, or every lap when `claude_reviewer` is `always`. |
| **design artifact** | The project's optional Claude Design artifact of its user interface, offered at the end of intake when the project has one; the approved one is saved in the deliverable's `design/` folder with every file its pages load. |
| **designer** | The subagent (`amc:amc-designer`) that makes, revises and saves the design artifact. |
| **plugin root** | `claude/`: this edition's own files. A procedure names them as `<plugin-root>/…`; Claude Code loads it in place with `claude --plugin-dir <plugin root>`, or from the marketplace install `amc@amc` (plain `claude`), whose folder Claude Code versions. |
| **progress page** | A project's private claude.ai artifact showing its progress: opened at the start of every run and updated from the committed records at the points the procedures name; its address is `progress_url` in the settings file. |
