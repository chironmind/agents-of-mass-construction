---
type: brief
summary: Re-check "Verified tool facts" in claude/AGENTS.md at Claude Code 2.1.337 and Codex CLI 0.174.0 - a mark paragraph on each of the 12 older blocks, a new Checked block from phase 3's lookups, step 3's simplifications to docs/PROPOSALS.md; the host-layer test pins the marks.
phase: 3
wave: 3
model: opus
effort: high
depends_on: [wave-1/plugin-manifest-readme, wave-2/install-route-texts]
files: [claude/AGENTS.md, claude/tests/test_host_layer.py, docs/PROPOSALS.md]
test: "python3 -m unittest claude.tests.test_host_layer.ReviewLapFallback.test_the_tool_facts_name_the_reviewer claude.tests.test_host_layer.ReviewLapFallback.test_the_tool_facts_are_rechecked_at_phase_3"
status: approved
---

# tool-facts-recheck

## Task

Do row 6 of the release re-check for Claude Code 2.1.337 and Codex CLI 0.174.0: re-check each fact in `claude/AGENTS.md` → "Verified tool facts", mark each of the 12 older blocks, add one new `Checked` block, add step 3's simplifications to `docs/PROPOSALS.md`, and add the test `test_the_tool_facts_are_rechecked_at_phase_3` (the existing `test_the_tool_facts_name_the_reviewer` stays as it is).

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md` → `### The release re-check` (row 6), `### Lookups` (1, 2, 4, 6, 7 feed the new block), `### Decisions` 2 and 6. Procedure: `claude/AGENTS.md` → "At each new Claude Code or Codex release", step 2 (re-check) and step 3 (simplifications).

**Version gate.** Run `claude --version` and `codex --version` first. Not `2.1.337` and `codex-cli 0.174.0`: stop and report, change nothing.

**Where.** `claude/AGENTS.md` → "Verified tool facts" (lines 83-291 before waves 1 and 2; they shift, so find blocks by their `Checked <date>` lines). The 12 older blocks are the `Checked` paragraphs dated 2026-11-01, 2026-11-02 (two), 2026-11-03 (two), 2026-11-04, 2026-11-05, 2026-11-06, 2026-11-17, 2026-11-18, 2026-11-19, 2026-12-03. Two start `Checked … on …` (11-03 transcripts, 11-05 run 4). Last is `Checked 2026-12-07 …` (phase 2's transcript and docs facts): not re-checked, no mark needed. Blocks have no headings. The 2026-11-01 block is a paragraph, then bullets; others have a wrapped `Checked` paragraph (up to 3 lines), a blank line, then bullets.

**Mark paragraph (decision 2).** Each of the 12 keeps its words and gains one paragraph, between the end of the `Checked` paragraph (wrapped lines included) and its blank line then bullets, so: `Checked …` paragraph, blank line, mark paragraph, blank line, bullets. The mark is exactly one of:
- `Re-checked <build date> with Claude Code 2.1.337 and Codex CLI 0.174.0.` (build date = the day you run, `YYYY-MM-DD`);
- `Not re-checked at 2.1.337: <reason>` where the reason names the owner's session (`needs the owner's session`), the usage gate or the sandbox (risk report facts: Remote Control on the phone, plan mode's clear-context approval, Artifacts, the design artifact are screen facts: keep their dates, mark `needs the owner's session`).
A block where one fact is skipped but the rest re-checked takes `Re-checked …` and the skipped fact's bullet says why in its own words. A fact found no longer true is rewritten in place. 2026-11-06's "marketplace distribution is not in v1" goes (phase 3 makes it false: a marketplace install copies the branch `claude-package`).

**How to re-check (decision 2), scratch only.** Docs by `curl` of `https://code.claude.com/docs/en/<page>.md`; binary strings; `claude --plugin-dir claude plugin details amc`; git; `claude -p` in a scratch repo; ONE small `codex exec --json -s read-only --output-schema` probe, after the usage gate (`common/reference/stage-common.md` → "Usage gate"; gate stops: mark the Codex facts `Not re-checked at 2.1.337: usage gate`). Scratch: `python3 common/scripts/amc_check.py temp --label tool-facts` makes a folder under `docs/supporting/temp/`; set `TMPDIR` to it for each command that writes. Leave the folder: it is git-ignored by its own `.gitignore`; no step here removes files. Nothing under `/tmp`, nothing outside the project. A probe that cannot run in the sandbox: `Not re-checked at 2.1.337: sandbox`.

**New block (decision 2).** After the 2026-12-07 block, before "## After a run on a project": `Checked <build date> with Claude Code 2.1.337 and Codex CLI 0.174.0 (phase 3 lookups of d0003):` then bullets, from plan → `### Lookups`: 
- 1: a `github` plugin source takes `ref` (branch or tag; default the repo's default branch), no `path`; `"ref": 5` fails, an unknown key passes even `--strict` (docs `plugins/marketplace-reference.md` → "Plugin sources");
- 2: `claude plugin validate <pkg> --profile directory`: README and LICENSE are taken from the enclosing repo's root unless the folder is its own git repo (then `README_MISSING`, `LICENSE_MISSING`); a symlink inside the package is not flagged;
- 4: `git commit-tree` does not sign from `commit.gpgsign` on git 2.43.0 (needs `-S`);
- 6: a marketplace copy is `cache/<marketplace>/<plugin>/<version>/`, the root changes each version, the old one is removed 14 days after an update; `claude plugin list --json` gives `installPath`; a plugin whose `version` is unchanged is not updated (docs `plugins/loading.md` → "Find plugins on disk", `plugins/publish.md` → "Release a new version");
- 7: a 512 px and a 400 px PNG at `.claude-plugin/icon.png` drew no directory finding; icon size limits not checked; a README under 40 words gives `README_TRIVIAL` (blocking).
Re-verify each against 2.1.337 before writing it (read-only; the lookups are 2026-12-07, so a fact now untrue is rewritten). Facts only, no mark paragraph on this block.

**Proposals (decision 6).** Re-checking may show steps a new capability makes simpler (step 3). Add each as one line to `docs/PROPOSALS.md`: `- YYYY-MM-DD — idea — why it is not planned` (build date). Do not act on them; none found: add none and say so in the final message. Never add backlog entries.

**Test** in `claude/tests/test_host_layer.py`: a new method `test_the_tool_facts_are_rechecked_at_phase_3` in `ReviewLapFallback`, beside `test_the_tool_facts_name_the_reviewer` (lines 473-481, on the current tree), which is left unchanged. The `test` command names both methods by dotted name, so a missing new method fails. The new method holds every phase-3 assertion, reading the section as the old one does (flattened for the phrases): assert the new `Checked <build date> with Claude Code 2.1.337 and Codex CLI 0.174.0` line (assert the versions); assert phase 2's block by its full start `Checked 2026-12-07 with Claude Code 2.1.337 (transcript facts` (not the bare date, which the new block may share); assert `marketplace distribution is not in v1` absent from the section; and assert one distinctive token of each new-block lookup inside the new block's text, from the plan's `### Lookups`: `"ref": 5` (1), `README_MISSING` (2), `commit-tree` (4), `installPath` (6), `README_TRIVIAL` (7); and, on the unflattened section text, for each of the 12 older `Checked` starts (dates in order above; expected values are the plan's, not read from the file) assert the line after the first blank line past the start begins `Re-checked ` + a `YYYY-MM-DD` date + ` with Claude Code 2.1.337` or `Not re-checked at 2.1.337:`. Whitespace collapse only for the existing flattened asserts. Fails before the build (the method does not exist, and today `marketplace distribution is not in v1` is still in the section (claude/AGENTS.md, 2026-11-06 block), the lookup tokens are absent, and the line after the first blank line is a `- ` bullet, so the mark assertion fails on the 2026-11-01 block first, and the new `Checked` line is absent). No other test; no `rm` in the test.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` `test_the_tool_facts_name_the_reviewer` (unchanged): pins `Checked 2026-12-07`, `agentId:`, `amc:amc-reviewer`, and the `Checked 2026-11-01` to `Checked 2026-11-02` slice (so the 11-01 words, and the `Checked 2026-11-02` start, stay as is). Waves 1 and 2 also edit this file; read it as merged.
- `claude/tests/test_host_layer.py` ~lines 262-268: pins the `proposal:` and `docs/PROPOSALS.md` wording of a skill, not the proposals list's lines.
- No test reads `docs/PROPOSALS.md` values; `common/scripts/amc_check.py` only counts its items (`_list_items`).
- No `codex/tests` file reads `claude/AGENTS.md`.

## New names

`ReviewLapFallback.test_the_tool_facts_are_rechecked_at_phase_3` in `claude/tests/test_host_layer.py`. Text only otherwise (the new `Checked` block and mark paragraphs are text).
