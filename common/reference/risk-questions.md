---
type: risk-questions
summary: The fixed questions the scout answers after a spec or plan is drafted, before the reviewer's first lap, written for named Claude Code and Codex releases.
claude_code: 2.1.317
codex: 0.166.0
reviewed: 2026-11-03
---

# Risk questions

The scout answers these after a spec or a plan is drafted, before the reviewer's first lap,
by inspecting the project and this machine. They were written for the Claude Code
and Codex releases in the frontmatter. The maintainer updates them at each release.

1. **Safeguards.** Will the project's subject matter, or content it fetches, stores or
   generates (test fixtures included), likely trigger a model safeguard or refusal partway
   through a build or a review, even though the project itself is benign? Name the phase or
   brief where it would happen, and a design choice that removes the dependency on that
   content, such as neutral synthetic fixtures. Never suggest a way around a safeguard.
2. **Live content and sandbox limits.** Do any tests or reviews need live network access
   or real third-party content, and will any step need something an agent sandbox may
   block: GPU devices, network access, writing outside the repository, a long-running
   server, a browser, a fixed port? Reviews run read-only (the host file's "Review lap").
3. **Secrets.** Which keys, tokens or accounts does the project need, where will they live,
   and can the tests run without them?
4. **Missing tools.** Does the project assume a command, runtime or library this machine
   lacks? Check executables with `command -v`, and libraries with the ecosystem's read-only
   listing (`python3 -m pip show`, `uv pip list`, `npm ls`). Where the project has CI, do
   this machine's versions of the tools its checks run match those its CI files pin or
   install? Never install anything.
5. **Size and time.** Is any brief likely to be too large for one subagent's context, or any
   build or test likely to take more than 5 minutes?
6. **Tool facts.** Do `checked_with` and `questions_for` differ? If so, which facts in the
   plugin's `AGENTS.md` "Verified tool facts", and which of these questions, does the spec or
   plan rely on that may no longer hold? Risk at least low when they differ.
