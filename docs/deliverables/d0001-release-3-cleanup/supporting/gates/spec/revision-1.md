---
type: log
summary: Pre-review gate of spec/revision-1: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The one minor note, G1-1, goes to a fresh writer and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md` (intake Q7). Its tag is the checker's and is not changed.

The split itself is consistent. I found one gap, a minor note on items the split leaves without a phase.

**What I checked**
- **Phase contents:** the old phase's two clauses appear unchanged in `reviewer` and `deliverables`, the Owner's quote in Decisions → Phase split matches the request record word for word, and the "322 lines against the 300-line cap" account matches the plan-stop record.
- **Phase numbers:** reviewer is 4 and deliverables is 5, so scripts is 6 and the "phase 6's re-measure" non-goal is right. That re-measure also falls after the index guards go in phase 5, as Decisions → Backlog entries requires. Known issues says phase 8 (backlog-and-records), and "the eight phases above" is right.
- **Frontmatter and old name:** the frontmatter `phases:` list matches the eight `## Phases` bullets. A `grep` found no other phase number and no `reviewer-and-deliverables` left in the spec.
- **Outside the split:** the diff changes nothing else, and the spec is 398 lines against the 400-line cap.

Records outside the spec still use the old name, such as phase-1 and phase-2 closeouts and phase-3's plan and handoffs. They are records, not drafts, so I raise nothing on them.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261124T163653Z-spec-revision-1-request.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261124T162714Z-plan-phase-4-split-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261124T163431Z-plan-phase-4-rebuild-from-main.md, ~/Projects/amc/docs/supporting/review-policy.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/core-check-scripts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/host-and-context-scripts.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, diff

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md:120-121 — Trigger: the plan writers for `reviewer` and `deliverables` each read their own phase line. Neither line, nor Decisions → Reviewer or → Deliverables code, nor the glossary term "Codex-only review code", names three Codex-only shared items:
- `Context.branch(brief=)`.
- `Lifecycle`'s controller parameter.
- `_Core`.

Consequence: each plan writer can read these as the other phase's work, or as neither's. A shared edit could then be made in `Lifecycle` in one phase and rewritten in the other, or be dropped. Evidence: code path.
- `host-and-context-scripts.md` → `## 1. Feature tables` says only Codex calls `Context.branch(brief=)`.
- `core-check-scripts.md` → `## 2. The outside plan, checked at HEAD` (step 8) says `_Core` is handed to `amc_host` and `Lifecycle`, and Codex calls it.
- The intake record's attachment 2, step 5, lists the first two as Codex-only review code, in `amc_context.py`, the file the `deliverables` phase rewrites.

Origin: new in this revision. The single old phase held them without needing to choose. The split makes the placement matter.

Change: say in `## Phases` or in Decisions → Phase split which phase removes each item. A natural reading is that `reviewer` takes `Context.branch(brief=)` and `deliverables` takes the `Lifecycle` parameter and `_Core`. Or say that each plan decides and records its choice.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

G1-1 is resolved. The `reviewer` phase line now names `Context.branch(brief=)` and `Lifecycle`'s controller parameter, with Codex first stopping its `brief=` and `controller=True` arguments. The `deliverables` line now covers Codex's direct `Lifecycle(check._Core(), …).start` call and says `_Core` stays in common for `set_host`. The Constraints bullet agrees with both phase lines.

The placement matches the intake record's step 5, which lists both `Context.branch(brief=)` and the controller parameter as Codex-only review code. Code paths agree:
- In `amc_context.py`, the controller parameter appears only in `locked`, `boundary` and `start` (lines 227-316).
- The only `controller=True` caller in `amc_run.py` is the `Lifecycle.start` call at line 709.

The `reviewer` and `deliverables` handoffs both touch that one Codex call line, but each states its own part, so no gap or conflict remains. I raised no new notes.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

I found no new note. The diff removed no fact without restating it in the spec, and there is no contradiction, gap, glossary misuse or line-number citation on the changed lines.

- **Phase order (Decisions):** The removed suites list now lives in Checks, which names the common, claude and tools suites, `claude plugin validate claude` and `backlog.py check`. The removed Codex sentence is covered by Checks ("Not in `checks`: the Codex suite … before each merge question") and Constraints. The new text also keeps the owner approval of plan and merge and cites intake Q24.
- **Phase split (Decisions):** The removed paraphrase ("in this order", "own plan, Codex handoff and merge") is held in substance by the owner's quote that follows. The names `reviewer` and `deliverables` are still given.
- **B9:** All its facts are kept: the closure, the reading of Q2, the reason, the removal phase and Q25.
- **B17:** All its facts are kept. "Phase 8" is `backlog-and-records`, as the Phases list orders it, and the spec uses "phase 8" elsewhere.
- **New mitigation for `## 6. Size and time` (Constraints):** The reference to phase `charter`'s split points at the Rule ids decision, which does contain the one-brief-per-area split. The Records decision carries the scripted `git rm`. The owner questions at plan stops are already in the spec. The wording keeps the work in the plan and does not assign it to the session.
- **New mitigation for `## 7. Shared resources`:** The plans of `reviewer` and `deliverables` name, for each shared call, the handoff and the brief, and the brief's `test` runs the Codex suite. This matches the risk report's mitigation for phases 4 and 5. The `issues` gate and the release-2 reads stay in the earlier Constraints lines.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q24, Q25 only)

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: candidate issue fix (C26, `supporting/issue-candidates.md`)

The diff settles the issue, and I raise no new note.

- **Rule stated once:** spec.md:144-145 (Checks) now says that wherever the Claude side runs the Codex suite, it runs with `PYTHONDONTWRITEBYTECODE=1`. A grep finds `PYTHONDONTWRITEBYTECODE` only there.
- **Other mentions agree:** the Constraints line at spec.md:74-75 (before the merge question) and the brief's `test` line at spec.md:83 both now point to "(Checks)". So both runs the issue names are covered.
- **Removed phrase:** the Constraints bullet at line 74 still says the session runs the Codex suite on the phase branch before the merge question, so nothing is lost by dropping "on the phase branch before each merge question" from Checks.
- **Citations:** the new citations are section headings, not line numbers.

pass
