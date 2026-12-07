---
type: log
summary: briefs-phase-3-codex-root-marketplace-file: the user's answer, word for word.
---

**Asked:** Phase 3's Codex brief: may Codex create the one repo-root file its marketplace install needs, `.agents/plugins/marketplace.json`?

Now: the approved plan lets the Codex brief touch only `codex/`. Today's read-only look-ups (codex-cli 0.174.0's help and binary strings, plus Codex's public source on main) show that `codex plugin marketplace add chironmind/agents-of-mass-construction` only finds a marketplace at the repo root. It checks `.agents/plugins/marketplace.json` first, and if that is absent it falls back to `.claude-plugin/marketplace.json`, which is the Claude marketplace file this phase adds. Codex's existing `codex/.agents/plugins/marketplace.json` is never found that way. So the brief tells Codex to hand you that file's path and content rather than write it. Codex's reviewer still blocks on this in lap 2 of 5: the brief can't meet its install line, and its discovery test checks a file nobody creates. The other briefs are clear (lap 2 resolved the rest, and the one new finding is fixed and gated).

Suggested (the reviewer): widen the brief's allowed files to cover that file.

Recommended: let Codex create it. Its content depends on choices the plan leaves to Codex (its package branch and plugin source), and the glossary already lets each vendor change the repo root. Once the file exists, Codex also stops falling back to Claude's marketplace file.

This changes the approved plan's "Codex brief" section (files under `codex/` only, plus this one root file). It also settles the open candidate issue that this file has no owner.

**Options:** Codex creates it (Recommended) — The Codex brief's files gain `.agents/plugins/marketplace.json` at the repo root. Codex writes it, and its discovery test checks the real file. Recorded as an approved plan change; the brief is fixed and gated, then reviewed in lap 3. | You add it by hand — The brief stays as it is: Codex hands you the file's path and content. The reviewer's finding stays open as a known issue, and the Codex install line is unproved until you add the file. | Stop — Save the work and stop the briefs stage here. Resume later with /amc:pbbm.

**Answer:** Codex creates it (Recommended)
