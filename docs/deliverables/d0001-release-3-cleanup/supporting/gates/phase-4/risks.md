---
type: log
summary: Pre-review gate of phase-4/risks: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The five minor notes, G1-1 to G1-5, go to a fresh scout and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. G1-3's evidence checked by the orchestrator: `git grep -n -E "\.locked\(" -- common claude codex tools` gives `common/scripts/amc_context.py:299` (`self.locked(controller)`), `:439` and `:515` (`self.locked()`), and `codex/scripts/amc_sites.py:207, 220`; `amc_context.py:227-237` takes the flock unless `controller` is true. The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/templates/risks.md; also read for evidence: common/scripts/amc_context.py, codex/scripts/amc_manage.py, codex/tests/test_shared_runtime.py, claude/scripts/amc_host.py (parts)

Evidence checks that held:
- The frontmatter counts match the body (high 0, medium 2, low 4).
- Cited commands reproduce and the machine facts hold:
  - tool versions (Python 3.12.3, Claude Code 2.1.330, codex-cli 0.167.2) and `command -v` on all four commands;
  - `~/Projects/amc-probes` exists;
  - `claude/tests/__pycache__` exists and is git-ignored;
  - `review_fallback` in JSON outside `codex/tests` is `common/defaults.json:4` plus old record metadata;
  - `claude plugin validate claude` passes with the single missing-`author` warning;
  - `git diff --stat 861aafe4 HEAD` shows only the plan and its gate record;
  - line counts (plan 270, `amc_check.py` 1625, `test_amc_check.py` 1370);
  - `amc_context.py:233-237` is the only flock user in `common` and `claude`, `codex/scripts/amc_manage.py:23` takes it, and the run lock at `:238-247` stays.

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md:90-94 — Q9 says `claude/AGENTS.md` "Verified tool facts" "was checked at 2.1.316 and Codex 0.165.0". That is only the first block (2026-11-01). Later blocks were checked at Claude Code 2.1.318, 2.1.325 and 2.1.328, and at Codex 0.166.0 and 0.167.2 (2026-11-17, the reviewer flags and `codex-meta`). Evidence: `claude/AGENTS.md`, headings "Checked 2026-11-17 with Codex CLI 0.167.2" and "Checked 2026-11-19 with Claude Code 2.1.328". Consequence: the report overstates the version gap, and so overstates the re-check the plan needs for the Codex reviewer facts it relies on. Origin: new in this work. Fix: state the latest check per fact the plan relies on (worktree facts at 2.1.316; reviewer flags and `codex-meta` at Codex 0.167.2, which equals `checked_with`), and keep the risk at low.

G1-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md:3 — The `summary` says the medium risk is that rows 2, 4 and 5 change code Codex imports, so "a Codex suite failure in the shared tree is the likely stop". No section analyses that. The two mediums in the body are the shared working tree across the handoff (Q7) and row 2's flock removal beyond the spec's words (Further findings). Evidence: code path, summary against the body's medium sections. Consequence: the reader of the frontmatter is told a risk the body doesn't evidence, and the flock choice the owner must answer is left out of the one-line summary. Origin: new in this work. Fix: make the summary name the two medium risks as the body gives them (shared tree and handoff order; the flock removal for the owner), or add a section that evidences the Codex-suite-failure claim.

G1-3 [minor] docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md:106-107 — The claim "`git grep -n -E "\.locked\("` shows only Codex's own `amc_sites.py` class uses another `locked`" misdescribes the output. It also lists `common/scripts/amc_context.py:299, 439, 515`, which are `start`, `recover` and `resolve_boundary` on the same `Lifecycle` class. `recover` and `resolve_boundary` call `self.locked()` with the default `controller=False`, so they take the flock today and lose it in row 2. Evidence: reproduced (`git grep -n -E "\.locked\(" -- common claude codex tools`; `amc_context.py:227-248`). Consequence: the medium note lists the effect of row 2 as only a start beside a Codex controller. Recover and resolve-boundary lose the same guard in wave 1, before phase 5 removes them. Origin: new in this work, under the plan's own choice. Fix: say that `recover` and `resolve_boundary` also stop taking the flock when row 2 lands, and that phase 5 removes them. Correct the `.locked(` sentence.

G1-4 [minor] docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md:116-117 — It says wave 3 and 4 builders start after rows 1 and 2, "where lines in `amc_context.py`, `stage-common.md` and `test_common_layer.py` will have moved". No brief in waves 3 or 4 edits `stage-common.md` (row 4's files are `amc_check.py`, `amc_review_policy.py`, `defaults.json`, `test_amc_check.py`, `test_common_layer.py`; row 5's is `amc_context.py`). `amc_check.py`, which row 4 mostly edits, is not touched by rows 1 or 2 or by Codex, so its plan line ranges hold. Evidence: code path (the plan's `## Briefs` table). Consequence: the real shift risk is misplaced. It sits in `test_common_layer.py` (row 1's edit, then row 4's) and `amc_context.py` (row 2, then row 5), and the report points a builder at the wrong file. Origin: new in this work. Fix: name `test_common_layer.py` and `amc_context.py` only as the files whose ranges move, and say `amc_check.py`'s ranges hold.

G1-5 [minor] docs/deliverables/d0001-release-3-cleanup/phase-4/risks.md:38-46 — Q4 (and Q2) say nothing about the Codex handoff step (wave 2 to wave 3). Q4 names network access and writing outside the repository, and that step needs both of the following. A Codex session runs, which needs its provider's network. It writes and commits in `codex/` and the phase branch's `.git`. Evidence: unverified. The plan and spec require the step (spec → Constraints, the sequential-handoff rule), but nothing in the report says whether a sandbox may block it. Consequence: unknown. If it is blocked, wave 3 cannot start, since row 4 waits on Codex's commit. Origin: new in this work. Fix: add a sentence to Q4, and to Q2 if judged live-network, giving the level for the Codex handoff step and what the session does if Codex cannot start (a stop to ask, as Q4 already says for the probes folder).

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): every round 1 note, G1-1 to G1-5, is settled by the send-back's diff; no note is open. The gate passes.

read: diff, claude/AGENTS.md, plus the cited `git grep` re-run

- G1-1 settled. Q9 now says the first block is 2.1.316 / Codex 0.165.0 and the latest are 2.1.328 / Codex 0.167.2. It names the latest check per fact (worktree facts at 2.1.316; reviewer flags and `codex-meta` at Codex 0.167.2, equal to `checked_with`). The risk stays low. The "Checked" headings in `claude/AGENTS.md` bear this out.
- G1-2 settled. The summary now names the two medium risks: the shared working tree across the handoff, and the flock removal for the owner.
- G1-3 settled. Re-running `git grep -n -E "\.locked\(" -- common claude codex tools` returns `amc_context.py:299, 439, 515` and `amc_sites.py:207, 220`, as the revised text says. The text now says `recover` and `resolve_boundary` also lose the flock in wave 1 and that phase 5 removes them.
- G1-4 settled. The text now names only `test_common_layer.py` and `amc_context.py` as the files whose ranges move. It says `amc_check.py`'s ranges hold and that no wave 3 or 4 brief edits `stage-common.md`.
- G1-5 settled. Q4 now covers the Codex handoff step: the provider network and the writes in `codex/` and the phase branch's `.git`. It marks these unverified, sets the level to low, and says the session stops and asks the owner if Codex cannot start or commit. Q2 points to Q4. The cited evidence holds: `claude/AGENTS.md` records the two Codex 0.167.2 review laps of 2026-11-17.

No new notes on the changed lines.

pass
