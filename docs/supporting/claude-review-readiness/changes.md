---
type: log
summary: Claude edition's adaptation to the approved release-readiness policy - changed files, behaviour, tests run, dependencies on the shared work and limitations (RULE-25, RULE-37).
---

# Claude edition changes: review readiness

Source: `docs/supporting/review-readiness/proposal.md` step 4, approved in `approval.json`,
after `plan-triage.md`; handoff: [handoff.md](handoff.md). This was authoring only: no
reviewer or other model was called, and nothing was staged or committed. Built on
`714719d1` plus Codex's uncommitted `common/` and `codex/` work as it stood during this
session (`common/reference/readiness.md`, `common/scripts/amc_readiness.py`, and the stage,
template and status changes).

## Inventory

| Consumer | Old semantics found | Action |
|---|---|---|
| `claude/agents/amc-checker.md` | blocking = contradiction or next agent unable to act; no evidence, origin or policy | changed |
| `claude/agents/amc-builder.md` | fixes whatever notes are given; "the user decides each" candidate; no regression protection | changed |
| `claude/agents/amc-writer.md` | same candidate wording; `KNOWN-ISSUES.md` only with an owner decision record | changed |
| `claude/templates/project-agents.md` | known issues = "accepted limitations" | changed |
| `claude/templates/progress.html` | raw verdict only; "Accepted limitations go in …" | changed |
| `claude/AGENTS.md` (edition guide, pre-v1 process) | no triage rule for the plugin's own reviews | changed |
| `claude/reference/host-claude.md` | only host mechanics; approval and question content defer to `stage-common.md` | unchanged |
| `claude/scripts/amc_host.py`, `amc_statusline.py`, `demo/restart.py`, `demo/audit.py` | no review or issue semantics; `register` adds only `usage` and `budget` and wraps no common command | unchanged |
| `claude/agents/amc-scout.md`, `amc-designer.md`, skills, `GLOSSARY.md`, `PROPOSALS.md`, `defaults.json` | none | unchanged |
| `claude/CHARTER.md` (maintainer addendum) | restates none of RULE-11/12/13/36; still keys Draft 9, which the charter still is | unchanged; no contradiction found |

## Changed files and practical behaviour

- `claude/agents/amc-checker.md`
  - The task names the review policy. `release-readiness-v1` tags `[blocking]` only for a
    demonstrated failure that stops the deliverable or the next stage, a broken essential
    release constraint, or an unintended regression of previously working required
    behaviour. Defensive concerns and other defects are `[minor]`, recorded and deferred.
    A missing safeguard against credible serious harm can still block.
  - `legacy`, or no policy named, keeps the old tag rule, so a project that has not adopted
    the policy is not reinterpreted.
  - Every note's problem gives its trigger, consequence and evidence (`reproduced`,
    `code path` or `unverified`), plus its origin when known. A regression names its
    before revision. Unknowns are stated, not invented.
  - Given notes keep their ids and raw tags. A disagreement about a tag is argued inside
    the note, and the orchestrator records any change.
  - New note type in a full check: required behaviour broken, or a test or check weakened,
    skipped or removed.
  - A recheck also reads any affected-boundary evidence its task names.
  - The wire format is unchanged: `G<r>-<n> [blocking|minor] …`, ending in `pass` or
    `notes:`.
- `claude/agents/amc-builder.md`
  - When the task gives notes or findings, the builder fixes exactly those. It does no
    deferred, hardening or redesign work.
  - It never dismisses a given finding and never calls its work reviewed. Disagreement or
    inability goes in `unsettled:` with evidence.
  - A fix pins the before revision, uses a reproducer (a test that fails before and passes
    after, or a named code path with that limit disclosed) and stays narrow.
  - A test or check that newly fails is a regression: repair, narrow or revert the fix,
    and never weaken a test.
  - New optional report line `fix evidence:`, one per fixed item. The lines `build.md`
    requires keep their order.
  - `candidate issue:` keeps its four parts, the same shape as the Codex edition's. The
    issue part now carries trigger, impact, evidence, origin (the five origins
    `amc_readiness.py` accepts) and recovery or "unknown". It is a report for triage: not
    an acceptance, not a task. Only the user schedules its fix.
- `claude/agents/amc-writer.md`
  - Same fix-only, no-dismissal and candidate-evidence rules as the builder.
  - It may write `docs/KNOWN-ISSUES.md` only when its task names the committed record it
    applies: the user's decision or a validated policy triage. This matches the shared
    hand-in.
  - In a closeout or approval brief, each issue keeps its recorded standing: deferred
    under policy, accepted by the user, scheduled, or resolved. A deferred or accepted
    issue is never called fixed, and a policy deferral is never called the user's
    acceptance.
- `claude/templates/project-agents.md`: new projects' `AGENTS.md` describe known issues as
  disclosed limitations, each deferred under the recorded policy or accepted by the user,
  as its linked record says.
- `claude/templates/progress.html`
  - Brief cards and the reviews panel keep the raw verdict. When `status` provides them,
    they add `effective <verdict>`, `N deferred` and `N accepted`, and the colour follows
    the effective verdict.
  - Legacy status records render exactly as before (harness below).
  - New empty-list text: "Deferred limitations and accepted risks go in docs/KNOWN-ISSUES.md."
- `claude/AGENTS.md`
  - New bullet: the plugin's own review feedback is triaged under AMC's adopted
    `docs/supporting/review-policy.md`, as `common/reference/readiness.md` says. Blockers
    and regressions are fixed. Other findings are deferred to `docs/KNOWN-ISSUES.md` with
    no fix or extra lap. The builder fixes only what triage selects, and only the
    maintainer schedules deferred work. Raw replies, ids, lap limits and review stops are
    unchanged.
  - Adds this folder to the list of records.
- `claude/tests/test_host_layer.py`: new `AgentReplies` class.
  - The builder report contains every line `build.md` → "Report" requires, in order, plus
    `candidate issue:`.
  - Builder and writer candidates keep the four-part shape and name trigger, impact,
    evidence and recovery. Their origin list equals `amc_readiness.ORIGINS`.
  - The checker keeps its note format and defines tags under both policies, with legacy
    as the default.
  - The existing reference test now also resolves the checker's
    `readiness.md` → "Classify and record".

Policy adoption itself (intake question, `docs/supporting/review-policy.md`, legacy until
recorded, no fabricated answer) is in the shared `session.md`, `stages/intake.md` and
`readiness.md`. The Claude host asks it through its ordinary "Ask" action, so nothing is
duplicated here.

## Tests actually run

All runs were from the repo root on the working tree with Codex's in-progress changes:

- `python3 -m unittest discover -s claude/tests`: 72 tests OK, before and after the final
  wording edits.
- `python3 -m unittest discover -s common/tests`: 122 tests OK, run twice.
- `python3 -m unittest discover -s codex/tests`: 255 tests OK. This ran before the final
  two-sentence wording edits to the builder and writer agents; `codex/tests` reads no
  `claude/` agent file (grep).
- `claude plugin validate claude`: passed. The only warnings are the expected icon,
  README and licence directory checks.
- `claude --plugin-dir claude plugin details amc`: 8 skills and 5 agents load.
- Do the new tests catch problems? Against the `HEAD` agent files, the two semantic tests
  fail and the report-shape guard passes. A mutant builder with `unsettled:` moved above
  `permission:` fails the guard.
- Progress page:
  - `node --check` on its inline script: OK.
  - A node harness ran `verdictText`/`verdictClass` on sample records. Legacy records are
    unchanged (`ready with edits`/`c-info`; `?`/none). Adopted records show
    `ready with edits · effective ready · 2 deferred`/`c-ok`, and an open blocker stays
    `not ready`/`c-bad`.
  - Not exercised in a live claude.ai artifact; headless runs offer none.

Scratch (not for commit), in
`docs/supporting/codex-usage-feedback/dump/review-readiness/claude-author/`:
`progress-inline.js`, `verdict-harness.js`, `old-claude/`, `mutant/`, `codex-tests.log`.

## Dependencies on the shared work (for the orchestrator)

1. **The checker's policy comes from its task.** `session.md` Setup step 4 and
   `readiness.md` say to give workers the selected policy, but the checker task list in
   `stage-common.md` → "Pre-review gate" step 2 does not name it. If it is not passed, an
   adopted project's checker uses the legacy rule. That is stricter: more blocking tags
   and send-backs, but never a silent deferral. A shared fix would be to name the policy
   in step 2.
2. **Status field names** (`effective_verdict`, `deferred_findings`, `accepted_findings`)
   are taken from the in-progress `amc_check.py` and `amc_readiness.py`. If they are
   renamed, the page falls back to raw verdicts and its tests won't notice.
3. **The Claude suite now reads shared files:**
   - It imports `common/scripts/amc_readiness.py`, untracked when I last checked, so that
     module must land with this change.
   - It parses `build.md` → "Report" up to "Without them".
   - It resolves the `readiness.md` heading "Classify and record".
   A change to any of these fails `claude/tests`, as intended for a cross-edition
   contract.
4. **`fix evidence:` exists only in the Claude edition.** The Codex builder says "report
   verification limits" without a line. `build.md` requires neither. Where the session
   records it is the shared procedure's choice ("Record actual results and verification
   limits").

## Remaining limitations (none blocking this adaptation, as far as I can tell)

- **Some new rules also apply to legacy projects.** The builder's reproducer, the
  regression rule and the checker's new note type cover legacy fixes too, minor ones
  included. This protects working behaviour but adds work: a minor fix needs a reproducer
  or a named code path. It changes no recorded disposition.
- **Old wording persists in existing projects.** Setup leaves an existing `AGENTS.md` AMC
  section untouched, so projects set up earlier keep "accepted limitations" until edited.
  The procedures and agents carry the actual semantics.
- **L1-6 is not addressed.** The root `AGENTS.md` still has no known-issues pointer; it is
  outside my scope and still deferred. The new `claude/AGENTS.md` bullet covers only this
  edition's own process.
- **Review coverage.** As plan triage L1-8 says, the one authorized implementation review
  gives this Claude-authored portion independent same-provider coverage, not cross-vendor
  coverage.
- **Not done:** no demo run, no review, no commit. `host-claude.md` and the addendum are
  unchanged, and no maintainer change is requested.
