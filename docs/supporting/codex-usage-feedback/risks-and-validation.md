---
type: supporting
summary: Planning risk mitigations and outcome-based acceptance checks for the usage-feedback work.
---

# Risks and validation

This is a RULE-25 development risk assessment, not a claim that an AMC product risk
stage or independent checker ran. Mitigations below are incorporated in the plan.

| Risk | Required mitigation | Proof |
|---|---|---|
| New delivery inherits old approval/completion | Bind ID and spec revision everywhere authority is consumed | Two specs with identical bytes and matching phase/brief names still cannot share grants, decisions, completion or markers |
| Migration loses audit links | Legacy resolver; no moves; exact old handoff snapshot | Retain every old tracked byte/link except the explicitly listed index/project-handoff/AGENTS AMC-pointer edits; snapshot the old handoff unchanged |
| Interrupted index creation duplicates work | Journal, expected HEAD, exact paths/hashes, commit receipt | Faults before/after each write and commit resume one ID or preserve an actionable blocker |
| Stale worktree/controller crosses deliverables | Pin context; compare main and stored identity before mutations | Paused A worker/answer/grant cannot mutate B |
| Token estimate mistaken for exact fit | Qualified model/version profile, reserves, explicit estimate label, provider failure handling | Hash-heavy rejection; observed estimate checks; unknown/model-upgrade profile refuses safely |
| Evidence shortened past review coverage | Full canonical text, path aliases, required-input map; approved scope split | Tool-free reviewer gets each unique necessary source and cross-part interactions |
| Choice normalization grants unintended authority | Exact per-question mapping, raw answer, condition handling, scope check | Conditional approval, stale answer, walkthrough and denial never approve |
| Hosted presentation leaks source or becomes authority | Opt-in projection allowlist; private default; existing decision channel | Private fixtures never appear in payload; page actions cannot create grants |
| Shared change breaks another edition | Claude-owned adapter, cross-vendor review, all suites before landing | Bidirectional transition and legacy/nested runs with both hosts |
| Tests mistaken for user acceptance | Separate automated, native-host and owner outcomes | Handoff names each result and any pending qualification independently |

## Acceptance matrix

| ID | Scenario and expected outcome | Step |
|---|---|---|
| A1 | Native option selection, terminal number, label and `keep guided` select the same offered choice once, preserving exact raw wording | P1 |
| A2 | Conditional/free-text answer, missing answer, stale question, changed scope and replay cannot produce a new approval; even an attached approval ID requires an exact permitted raw-answer mapping | P1 |
| A3 | Real host permission adapters preserve denial/cancel and request-specific scope | P1 |
| A4 | Complete assembled synthetic hash packet below old 4 MB cap exceeds budget and never launches Claude | P2 |
| A5 | Schema/instructions/line-number overhead counts; runtime preflight requalifies changed versions using synthetic probes, or checkpoints with the exact resume command; model/effort/schema checks remain required | P2 |
| A6 | Duplicate text appears once with aliases; unique authority/deliverable/diff evidence remains complete; failed attempt is not a lap | P2 |
| A7 | Finish A, intake/spec/approve/build/merge B, start C; A/B records remain readable and scoped | P3–P5 |
| A8 | Existing no-index projects resume draft intake, revised spec and mid-wave build unchanged; completed ones can start nested B | P3–P5 |
| A9 | Corrupt/missing index paths, symlink escape, wrong main/index, active workers and interrupted transaction preserve work and refuse unsafe progress | P3–P5 |
| A10 | Same-text specs in A/B cannot share grants, pending decisions, markers, risk/review results or completion | P4/P5 |
| A11 | Both directions refuse source or inactive-target pending state and missing source adapters without changing state; diagnostics give exact withdrawal/root-retry commands; scoped inactive-host withdrawal and explicit source-root recovery permit takeover only after both hooks clear, preserving ID, history, owner guidance and actual review attribution | P5 |
| A12 | Optional Sites disabled/absent/failing permits workflow; successful projection shows source revision and scoped records | P6 |
| A13 | Interrupted Site creation reuses ID; out-of-order update cannot replace newer data; no private scratch or permission/recovery commands, paths, JSON or options appear in payload even under malicious model-supplied labels | P6 |
| A14 | Selected design export is complete, hashed, linked to its actual Site/version and decision; later hosted edits do not change it | P6 |
| A15 | Generated package resolves common context without the source checkout; all named actions/paths resolve | P7 |
| A16 | Boundary hooks detect saved pending questions/revisions/wave gates/chains, not only processes; answer or scoped recorded withdrawal resolves them; non-pending unapplied-input records do not block start | P3–P5 |
| A17 | Each C1 routing-table cell behaves identically in skills and terminal/PBBM entry points; complete specs cannot reopen, differing ideas receive Resume/Revise/Stop, and preserved text is a non-pending record the next intake can cite | P3–P5 |
| A18 | Recovery after changed HEAD/files offers explicit choices, archives original bytes, reserves abandoned IDs, refuses committed-start rollback and exposes status/resume instructions | P3–P5 |
| A19 | Representative baseline spec/plan/brief/code packets and in-flight reviews remain admissible; routine regression blocks P2 until a reviewed, approved revision | P0/P2 |
| A20 | Code/document/brief-set splits after lap 2 assign every carried ID once; dispatch/recording enforce child/shared quotas and refuse new parent laps; status reports effective lap/budgets and parent aggregate, blocks for unstarted cross-part or follow-up-due reviews, and completes only after all child/cross-part findings settle under RULE-12; exhausted-quota/shared-remainder fixes require passing checks and blocking apply-fix decisions, disclose not-re-reviewed coverage and preserve verdicts; missing checks/decisions or newly authorized follow-ups block | P2 |
| A21 | P1 legacy/null v2 pending scopes invalidate after indexing; both usage readers distinguish indexed A/B markers while accepting legacy syntax | P4/P5 |
| A22 | Without successful hosted qualification, both `sites` settings reject; transition preserves dedicated Site bindings; disabled release still supports native/local/export behavior | P6 |

## Required implementation commands

Run separately from the repository root. Set `TMPDIR` and `PYTHONPYCACHEPREFIX` to
this work's ignored scratch before any suite, especially Claude's; never edit its files.

```text
python3 -m unittest discover -s common/tests
python3 -m unittest discover -s claude/tests
python3 -m unittest discover -s codex/tests
python3 codex/scripts/amc_package.py
git diff --check
```

P0 records baseline and final CLI versions and source ownership hashes. Tests use synthetic
projects and evidence; they do not mutate project-p or project-t. Native hosted Sites and
live project trials require their own authorization. No missing native capability is
reported as a passed test. Plan validation checks links, inventory, line cap and review
schema; it does not claim implementation suites have run.
