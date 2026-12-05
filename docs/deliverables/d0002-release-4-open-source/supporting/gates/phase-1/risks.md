---
type: log
summary: Pre-review gate of phase-1/risks: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

I re-ran the cheap checks and most of the evidence holds. The versions, the missing `~/.config/amc`, the file counts and the settings-file results all match the report. Three minor notes follow. The risk levels (2 medium, 4 low) and the frontmatter counts are consistent. The report holds no personal data: no home path, user name, other project's name or email other than synthetic ones; only the synthetic names the spec itself uses.

What I confirmed:
- `claude --version` gives 2.1.334 and `codex --version` gives 0.172.0, as `checked_with` says.
- `~/.config/amc` does not exist.
- `git ls-files | wc -l` gives 3312, as the report says.
- `tools/` holds `backlog.py` and `test_backlog.py`, and there is no `.github/`.
- Python is 3.12.3, and `git` and `gh` are present.
- The `sandbox` count is 0 in both the user's and the project's Claude Code settings files. The project's `.claude/settings.local.json` does not exist.
- `amc.json` has `stops` of plan, wave, merge.
- The host file's review lap uses `codex exec ... -s read-only`.
- The "Verified tool facts" in the plugin's agent guide begin at 2.1.316 and 0.165.0.

Notes:

read: docs/deliverables/d0002-release-4-open-source/phase-1/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc-release/common/templates/risks.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, docs/deliverables/d0002-release-4-open-source/supporting/phase-1-spec-change.md, ~/Projects/amc-release/claude/AGENTS.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

notes:
G1-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/risks.md:73 — The report says "Brief 1 has nine test groups". The plan's `### The leak check` → `Tests` lists 7 bullets (acceptance examples; classes and exceptions; dot-folder, `amc*` and `ChironMind` plus the beside-file; absent private list; both `always` forms plus malformed and unlistable; stdout holds no name; file-name hit withheld). Evidence is code path (plan read). Origin: new in this work. — Say 7, or name the nine groups, so the medium for size rests on a correct count.
G1-2 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/risks.md:41-44 — Part of the section 2 mitigation is already in the plan, and one clause is unclear as written. The plan already has brief 2's test run `python3 tools/leak_check.py tools` and require exit 0 with `run-time names: read`. It also has each cleanup brief's test 2 require exit 0 and `run-time names: read`. The report gives these as new additions, so the writer will not know which parts the plan already covers. "Not a read-only lap" also does not match the plan, where builders are not Codex read-only laps. Evidence is code path (plan, `### Rewrite mode` and `### Cleanup briefs`). Origin: new in this work. — Keep the one real addition: the session asks for the private list at the plan stop's approval. For the rest, say the plan already covers it, or name only what is missing (brief 8's whole-repo run failing on `not checked`; the plan already says "run-time names: read" for it). Drop or fix the "unsandboxed session, not a read-only lap" clause.
G1-3 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/risks.md:94-95 — The section 6 mitigation says to add the plan's sandbox probe to the plugin's "Verified tool facts" at closeout. That list is in the plugin's agent guide, and agents never write to the plugin's folder during a run (charter RULE-25). The plan's closeout cannot make that edit. Evidence is code path (charter RULE-25; project instructions). Origin: new in this work. — Say the probe goes to the project's maintainer notes, `docs/supporting/amc-notes.md`, for the maintainer to add to the list at the next release re-check.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of gate round 1

G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved

Checks: the plan at 739099c3 lists seven test bullets for brief 1. Its brief 2 test runs `python3 tools/leak_check.py tools` and requires `run-time names: read`. Each cleanup brief's test 2 requires the same. Brief 8's whole-repo run requires exit 0 and `run-time names: read`. The reworded section 2 mitigation matches the plan and no longer claims those requirements as new. The section 6 mitigation now sends the probe to `docs/supporting/amc-notes.md`. Its RULE-25 citation holds, because the charter's "agents never write to the plugin's folders" sentence sits inside RULE-25.

read: diff, plan at 739099c3 (brief 1 tests, brief 2 test, cleanup briefs' test 2, brief 8), charter RULE-25 at 739099c3

pass
