---
type: agents
summary: Develop, review, test and package the Codex edition.
---

# Codex edition development

The common charter is authoritative. Only the maintainer edits it and the host addenda.
Edit shared procedures, checks and templates in `common/` and Codex implementation in
`codex/`. Only Claude edits `claude/`. Keep work records in `docs/supporting/<work>/`
and keep the runtime independent of them. [Repository guide](../AGENTS.md) · [Charter](../common/CHARTER.md)

Have Codex plans and implementations independently reviewed. Prefer Claude Code,
`claude-opus-5-5` at `xhigh`, unless settings select another binding. When Claude usage
blocks review, follow the recorded fallback policy using a qualified fresh Codex reviewer
and its packet limit.

From the repo root run `python3 -m unittest discover -s codex/tests`. Follow the root
guide's disposable `TMPDIR` rule for every suite and disable bytecode writes. A shared
change lands only after every suite passes in a separate process. Build with
`python3 codex/scripts/amc_package.py` before installing. Make edits in the sources
that the package manifest hashes. [Install locally](README.md#install-locally)

Codex 0.166.0 and Claude Code 2.1.319 were verified for the vendor split. At CLI upgrades
repeat the affected probes with the existing signing, authentication and permission settings. [Native workflow evidence](../docs/supporting/codex-plugin/run6-iteration) · [Packaging and reviewer evidence](../docs/supporting/vendor-split-codex)
