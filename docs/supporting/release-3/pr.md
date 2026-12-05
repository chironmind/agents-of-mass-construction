Release 3: everything on `main` since release 2 (`11c7ac85`, tag `release-2026-11-22`). It
is the release 3 cleanup, the deliverable in `docs/deliverables/d0001-release-3-cleanup/` (eight
phases, 67 briefs), and the records made by hand around it. Merge with a merge commit, never a
squash.

Release 3 removes what no real run needs. It keeps no compatibility with earlier releases: a
project moves to the new layout before its next run ("What breaks").

## What is in it

**Both editions (`common/`)**
- **A lean charter** (`common/CHARTER.md`, phase 2): 31 rules numbered from 1 in 190 lines,
  against 37 rules in 386 lines, approved word for word by the maintainer. No procedure, agent,
  template, script or test cites a rule id now; ids appear only in the two charters and in one
  Claude test that pins the addendum.
- **Every finding is fixed** (phase 3). Every finding, minor included, is fixed before its
  subject is approved or merged, and every fix gets a lap while laps remain. The deferral
  machinery is gone: the review policy, its adoption, triage, effective readiness and the
  `readiness` command.
- **One reviewer route for the Claude edition** (phases 4, 8): a fresh Codex session per lap, no
  fallback reviewer, no continued session. The Codex-only review code moved to Codex's area. A
  lap file always carries the reviewer's provider, session, model and effort (`render_lap`
  needs `meta`).
- **A one-commit deliverable start** (phase 5). `start_deliverable` takes the run lock and
  commits the index, the intake and both handoff notes in one commit. A deliverable is
  `{id, title, slug}`, with its records under `docs/deliverables/<id>-<slug>/`. A project with no
  `docs/deliverables.md` has no deliverable yet: `status` says intake, and approval, markers
  and review admission refuse with "No deliverable yet: intake starts one".
- **`review` admission always runs** (phase 1): a lap written outside its subject's ledger is
  refused.
- **One reader per record** in the check script, a smaller compact `status`, and no token
  report computed on every `status` (phase 6).
- **The procedures split by when they are read** (phase 7): the new
  `reference/stage-documents.md` holds the risk check, approval and the spec-change proposal,
  read by the spec, plan, briefs and merge stages.
- **Six risk questions, from nine** (phase 7). "Shared resources" and "Terms and licences" are
  dropped, and "Sandbox limits" is merged into "Live content and sandbox limits". "Missing
  tools" also compares this machine's tool versions with those the project's CI pins.
- **Barrier sentences** in the plan, briefs and spec stages and the change review (phase 7):
  `git grep` for deleted or renamed names, prefer changing or removing code, expected values
  from an independent source, a formatter in check mode, cover what CI runs; and the habit of
  handling an edge case only once it has happened.

**The Claude edition (`claude/`)**
- The addendum re-keyed to the new rule numbers (phase 2).
- The host file split by when it is read (phase 7): `reference/host-claude-stops.md` (at a stop
  and after its approval) and `reference/host-claude-intake.md` (at intake and by
  `amc:settings`).
- The agents (phase 7): the builder prefers changing or removing code, deletes code left
  without a caller and reports each added lint suppression on a `suppression:` line; the
  checker flags orphaned code and unexplained suppressions; the writer adds a glossary term
  only when its task allows new terms.
- The progress page shows the raw review verdict and only the three usage-window meters
  (phases 3, 6). The host's `status` gives the usage windows only; the token report runs on
  request (`usage`), with no split by deliverable (phase 6).

**The Codex edition (`codex/`)**
- Codex made the matching change in step with each phase, from a handoff note, and Claude
  reviewed it ("How it was reviewed"). New files: `reference/host-approval.md`,
  `reference/host-review.md`, `scripts/amc_codex_review_policy.py` (common's
  `amc_review_policy.py`, moved) and `scripts/amc_review_records.py`. `review_fallback` is a
  Codex setting. Its charter addendum lost the host takeover entry (`be0ab55f`, release 3's own
  step 1). Its package is rebuilt from this release.
- Not in it: Codex's branch `fix/codex-review-approval-handoff`, built on release 2. Its port
  onto `main` is backlog entry B71 (Next).

**This repo**
- `tools/backlog.py` is `check` and `list` only, 234 lines from 667 (phase 8). An entry's text
  reaches intake by copying it into a file.
- `docs/BACKLOG.md` holds 44 entries, against 61 at release 2 (phase 8). A finished entry
  leaves the file, and git history is its record. New entries: B62 to B70 from the run, B71
  from release 3's step 2; B62 is already closed.
- `docs/KNOWN-ISSUES.md` holds 4 lines, against 64, each a maintainer decision (phase 8).
- The guides are cut to instruction (phases 7, 8). The release condition now reads "no entry
  going in is `planned`, `approved` or `built`". A release record lists what the release
  removed, by path: this text.
- From the run's intake: AMC's own section in `AGENTS.md` and `CLAUDE.md`, `amc.json` and
  `.claude/settings.json` (`e76d5ff0`, `b5939fe9`). AMC is built with AMC.
- Records: the deliverable's in `docs/deliverables/d0001-release-3-cleanup/` with its index
  `docs/deliverables.md`; Codex's per phase in `docs/supporting/codex-d0001-phase-<N>/`;
  release 3's plan, laps and handbacks in `docs/supporting/release-3/`; the run's 105 notes in
  `docs/supporting/amc-notes.md`.

## What it removed, by path

### Whole files: 238

From `git diff --no-renames --diff-filter=D --name-only origin/release main`.

**Outside `docs/`: 13**
- `claude/demo/audit.py`, `claude/demo/restart.py`, `claude/tests/test_audit.py`,
  `claude/tests/test_restart.py`: the demo tools (a demo run's token audit, the demo
  repository's restart) and their tests (phase 1).
- `claude/tests/test_takeover.py`: host takeover between the editions, with the real adapters
  (phase 5).
- `common/scripts/amc_readiness.py`: the readiness module, merged into `amc_check.py` (phase 1)
  and then removed with the deferral machinery (phase 3).
- `common/reference/readiness.md`, `common/tests/test_readiness.py`: review readiness and
  triage, and their tests (phase 3).
- `common/scripts/amc_review_policy.py`: reviewer provider selection. It moved to
  `codex/scripts/amc_codex_review_policy.py` (phase 4), the one file git shows as a rename.
- `common/tests/fixture_host/scripts/amc_host.py`: the fixture host's deliverable boundary
  hooks (phase 5).
- `codex/demo/permissions.toml`: the Codex demo's permission profile (Codex, phase 2).
- `codex/scripts/amc_policy_adoption.py`, `codex/tests/test_review_readiness.py`: Codex's
  review-policy adoption check and its readiness tests (Codex, phase 3).

**Under `docs/supporting/`: 225,** every one a Python script in a record folder (record code).
The records' own text stays; no `.py` file is left under `docs/supporting/`.

| Folder | Files |
|---|---|
| `codex-usage-feedback/` | 115 |
| `claude-reviewer-continuity/` | 77 |
| `codex-plugin/` | 24 |
| `vendor-split-codex/` | 4 |
| `v1.2-build/` | 3 |
| `review-readiness/` | 2 |

Codex removed 222 (`42ab24b5`); phase 8 removed the 3 in `v1.2-build/run1-usage/` (`d7979238`).

### Parts of kept files

**The charter and the addenda**
- `common/CHARTER.md` (phase 2): the sentences on citing rule ids and never reusing them;
  `## Not in v1`, `## v1 is done when` and `## Where records live`; old rule 26 (the demo
  project); the deferral sentences (old 11, 12, 13 and 36), the fallback reviewer, token use
  (old 28 and 32), the legacy tree and its rules, and old 23's hook promise. Old 25 (AMC is
  built with its own process) and old 30 (each release is a review point) now stand only in
  the guides, `AGENTS.md` → "How changes are made" and `claude/AGENTS.md` → "At each new
  Claude Code or Codex release"; old 13, 31 and 34 merged into 4, 2 and 5.
- `claude/CHARTER.md` (phase 2): the "Scope" entry with its host transfer, usage read from
  session transcripts, and the legacy `docs/design/` path.
- `codex/CHARTER.md`: the host takeover entry under "One command runs a phase" (release 3,
  step 1).

**`common/scripts/amc_check.py`**
- Subcommands `deliverables` (phase 1), `readiness` (phase 3), `deliverable-recover` and
  `deliverable-resolve` (phase 5).
- Options `context --deliverable` and `review --reviewer`, `--reviewer-session` and
  `--codex-session` (phase 1); `context --boundary` (phase 5).
- The admission bypass for a `review --out` outside a subject's ledger; the constants
  `DECISIONS` and `REVIEW_ROOT`; `_saved_review_json`; status's `review_policy` (phase 1).
- Review policy and triage: `review_readiness`, `cmd_readiness`, `_saved_review_text`,
  `_review_hash`, `_bound_review_record`, `review_admission`'s "No review policy" refusal,
  effective verdicts and `unsettled` (phase 3).
- Codex-only review validation: `immutable_review_text`, `_immutable_review_data`,
  `validate_review_scope`, `validate_review_session`, the `review_fallback` setting, and the
  lap frontmatter keys `bundle_hash`, `reviewed_base`, `reviewed_head`, `review_subject`,
  `review_lap_limit`, `preferred_reviewer` and `review_route` (phase 4); `review_source`
  (phase 1).
- Deliverables: `require_current_context`, `validate_deliverable_history`,
  `cmd_deliverable_recover`, `cmd_deliverable_resolve`, status's `pending_starts` and
  `start_blockers`, the inactive-deliverable review guard, every `index_hash` branch, and the
  legacy roots `docs/supporting/reviews` and `docs/supporting/decisions/` (phase 5).
- Compact status's `slug`, `base`, `paths` and `run_root` in `deliverable`, and the deliverable
  in `stage`'s line (phase 6).
- `render_lap`'s lap without metadata: the default `meta=None` and the `"codex"` fallback
  (phase 8).

**`common/scripts/amc_context.py`**
- Class `Lifecycle` (phases 4, 5): the start journal under `.git/amc-deliverable-starts/`,
  `recover`, `_abandon`, `resolve_boundary`, the legacy hand-over, the writer of the
  `AGENTS.md` deliverable block, and the controller flock `.git/amc-controller.lock`.
- `Context.branch`'s `brief=` (phase 4); `Context.layout`, `index_hash`, `pin`, `_unique`,
  `parse_index`'s validity checks and the implicit legacy d0001 "Initial delivery" (phase 5).

**`common/` texts**
- `defaults.json`: `review_fallback` (phase 4).
- `reference/session.md`: `## Adoption check` and the `review-policy.md` line (phase 3); the
  legacy base, branch and worktree roots, the `index_hash` pin, and host transition, start
  recovery and withdrawal (phase 5); the setup step for older projects and the private
  execution store (phase 7).
- `reference/stage-common.md`: the adopted-policy preamble, triage, recorded deferral and the
  release-risk question in "Review lap" (phase 3); continuation adapters, retained sessions and
  the fallback reviewer (phase 4); the older `known issue:` line and creating the known-issues
  file for an older project (phase 7).
- `reference/stages/intake.md`: the review-policy question (phase 3); the pending intent,
  `deliverable-recover`, the legacy draft and the start transaction (phase 5).
- `reference/stages/spec.md`, `plan.md`, `briefs.md`, `build.md`, `merge.md`: the
  adoption-check re-runs and the deferral text (phase 3).
- `reference/settings.md`: the review fallback option (phase 4), boundary recovery and
  transition choices (phase 5), the execution grant (phase 7).
- `reference/risk-questions.md`: "Shared resources" and "Terms and licences" (phase 7).
- `templates/review-document.md`, `review-briefs.md`, `review-change.md`: the release-readiness
  policy paragraphs (phase 3) and the continued reviewer session (phase 4).
- `templates/closeout.md`: "Policy-deferred findings and consequences" and "Risks explicitly
  accepted by the owner"; `templates/known-issues.md`: the four dispositions (phase 3).
- `GLOSSARY.md`: the rule-id promise and "demo project" (phase 2), "readiness policy" and
  "triage" (phase 3), "index hash" (phase 5).
- Every `RULE-<n>` citation in reference texts, templates, schemas, scripts and tests
  (phase 2).

**`common/tests/`**
- `test_amc_check.py`: `CharterCitations` (phase 2); `LapNeedsThePolicy` and
  `ReviewRecords.test_review_hash_is_the_same_before_and_after_a_dated_appendix` (phase 3); the
  `--reviewer` and `--codex-session` mismatch cases (phase 1).
- `test_common_layer.py`: `OnePolicy` (phase 3), `SessionMetadata` (phase 4).
- `test_deliverables.py`: `test_nested_policy_deferral_remains_linked_after_next_delivery`
  (phase 3); the interrupted-start, abandon, legacy-start and continuation-guidance tests
  (phase 5).

**`claude/`**
- `scripts/amc_host.py`: the hidden path options `--claude-projects`, `--codex-sessions` and
  `--claude-usage`, and `cli_version` (phase 1); `deliverable_boundary`,
  `resolve_deliverable_boundary` and `_boundary` (phases 1, 5); `WINDOWS`, `STAGE_MARK`,
  `_session_deliverable`, usage by deliverable, and `usage_status`'s `tokens` and `codex`
  blocks (phase 6).
- `templates/progress.html`: the effective, deferred, accepted and unsettled verdict suffixes
  (phase 3); the start blockers (phase 5); the "Token use" tables, `renderClaude` and
  `renderCodex` (phase 6).
- `reference/host-claude.md`: the deliverable boundary text and `index_hash` in the clear forms
  (phase 5); `## Host-specific files` and the walkthrough sentence (phase 7).
- `agents/amc-builder.md`, `amc-checker.md`, `amc-writer.md`: the review policy input,
  deferral and triage (phase 3).
- `tests/test_host_layer.py`: `CharterCitations` (phase 2). `tests/test_usage.py`: `Boundary`
  (phase 5) and `DeliverableAttribution` (phase 6).
- `AGENTS.md`: the demo tool commands (phase 1), "Every rule in the plugin cites…" (phase 2),
  the by-hand record folder list and the suite commands, now a pointer (phase 7).
- Every `RULE-<n>` citation in agents, skills, templates, scripts and tests (phase 2).

**`codex/`** (Codex's own changes; its records are in `docs/supporting/codex-d0001-phase-<N>/`)
- The adoption controller (`ADOPTION_TOOL`, `RequestRefused`) and `## Review readiness` in
  `reference/host-codex.md` (phase 3).
- `transition`, `deliverable_boundary`, `resolve_deliverable_boundary`, `host_boundary`,
  `require_transition_finished` and the README's "Switch hosts" (phase 5).
- The usage `summary()` by provider and role (phase 6).
- "execution grant" throughout, the README's release history, and six README sections
  condensed into two (phase 7).
- The path for a lap without metadata in `scripts/amc_review_session.py` and
  `scripts/amc_review.py` (phase 8).

**`tools/`**
- `backlog.py`: the Touches check (phase 2); the subcommands `show`, `overlaps`, `commits`,
  `drift` and `touched`, and the `Approved at`, `Commits` and `Touches` fields (phase 8).
- `test_backlog.py`: `SectionKeys`, `Overlaps`, `Commits`, `Drift`, `Touched` and `Show`
  (phase 8).

**This repo**
- `AGENTS.md`: the citation promise (phase 2); "Deliverable boundary hooks" (phase 5);
  history lines (phase 7); "Overlapping entries", the
  backlog commands other than `check` and `list`, and the old release condition (phase 8).
- `CLAUDE.md`: the release start steps and the two-version plan lines (phase 7); the overlaps
  step (phase 8).
- `docs/BACKLOG.md`: 26 finished entries (B1 to B10, B17, B18, B20 to B29, B32, B34, B37 and
  B38) with every `Approved at`, `Commits` and `### Touches` (phase 8).
- `docs/KNOWN-ISSUES.md`: 60 lines (phase 8): 28 out of date; 10 by the maintainer's
  decision; 1 fixed by Claude; 1 moved to backlog entry B70; 20 of Codex's, which it fixed (19)
  or found gone (1).
- `docs/templates/backlog-entry.md`, `docs/templates/plan-summary.md`: the Touches rules,
  `Approved at`, `Commits` and "Shared with" (phase 8).

## What breaks

No compatibility with earlier releases, by the spec's decision. A project built with release 2
adapts before its next run with release 3:
- **The layout.** Release 3 reads only `docs/deliverables.md` entries with an `id`, a `title`
  and a `slug`, with records under `docs/deliverables/<id>-<slug>/`. A project with no index
  (release 2's implicit d0001 under `docs/`) has no deliverable to release 3: its next intake
  starts d0001 in its own folder and leaves the old files alone. An index entry with
  `"layout": "legacy"` has no `slug` and does not load. Move the records and give each entry a
  slug first.
- **A deliverable part-way under release 2** is finished with release 2. An interrupted
  release 2 start (`.git/amc-deliverable-starts/`) cannot be recovered. Release 3 records the
  deliverable in markers, the run lock and admissions as its id, where release 2 recorded a
  pin; reading release 2's records of that kind is not tested.
- **Removed commands are refused:** `deliverables`, `readiness`, `deliverable-recover`,
  `deliverable-resolve`, `context --boundary` and `review --reviewer`, `--reviewer-session` and
  `--codex-session`; the host's hidden path options; Codex's `transition`; the backlog's `show`,
  `overlaps`, `commits`, `drift` and `touched`.
- **No review policy:** a project's `review-policy.md` and its recorded deferrals are not read.
- **No host takeover:** the editions no longer hand a deliverable to each other.
- A leftover `AMC:DELIVERABLE` block in a project's `AGENTS.md` is no longer read or written.

project-a and project-p move to the new layout before their next run; that is not in this release.

## How it was reviewed

Every lap of the run was a fresh Codex session (`gpt-6-astra`, effort `xhigh`): 119 lap files,
4 on the spec (one not ready) and 115 in the phases. Codex's own change in each phase was
reviewed by Claude (Opus 5.5), in Codex's records. Release 3's rule held throughout: every
finding, minor included, was fixed, and each fix had a lap while laps remained.

| Phase | Briefs | Codex laps: plan, brief set, changes | Laps not ready (blocking findings) | Claude's laps on Codex's change: plan, implementation |
|---|---|---|---|---|
| 1, unused code | 7 | 3, 2, 9 | 1: brief set (2) | 2, 2 |
| 2, charter | 12 | 3, 4, 13 | 3: plan (2); brief set, twice (10 findings, 8 defects) | 5, 2 |
| 3, minors fixed | 10 | 3, 3, 12 | 2: brief set (2); the stage files (1) | 3 and 3, 2 and 1 (two changes) |
| 4, reviewer | 5 | 2, 2, 5 | 2: plan (1); brief set (1) | 5, 4 |
| 5, deliverables | 8 | 3, 2, 11 | 3: plan, twice (3, then 2); the index guards (1) | 4, 5 |
| 6, scripts | 6 | 1, 2, 6 | none | 3, 3 |
| 7, procedures | 9 | 3, 1, 10 | 1: plan (1) | 3, 3 |
| 8, backlog and records | 10 | 3, 1, 11 | 1: plan (3) | 3, 3 |

Each phase's closeout (`docs/deliverables/d0001-release-3-cleanup/phase-<N>/closeout.md`)
gives the laps, the checker's gate rounds and every user decision. What they record as left by
the maintainer's word, or disclosed:
- Phase 2: one checker note on the charter's wording (wave 2, G1-1), accepted as it is.
- Phase 4: the controller flock went one phase early, so a Codex controller and a Claude start
  in another process are no longer kept apart (accepted at the plan's approval). The wave 4
  `test` proves one of the plan's five searches; the other four were judged by hand.
- Phase 1: at the wave stops the maintainer chose to continue past four small leftovers; the
  closeout lists them.
- Phase 3: the approval questions of waves 1 to 3 carried no approval brief.
- Phase 6: two checks were not run, listed in the closeout.

Release 3's own steps: the plan by hand had five laps by a fresh Claude reviewer (Opus 5.5), 24
findings, all fixed. Codex's deletion from its charter was checked by Claude in step 2, by the
maintainer's decision that this check is its review.

**Suites at release** (`main` at this PR): common 137, Claude 57, Codex 315 and `tools` 11 tests,
all passing. Release 2 had 151, 104, 297 and 33; the drop is the tests of removed code.
`claude plugin validate claude` passes with one warning (no icon). The backlog check: 44
entries, 0 errors.

## Known gaps shipped

- `docs/KNOWN-ISSUES.md`, 4 lines, each a maintainer decision: approvals and prompts on the
  phone (Remote Control); a progress-page call waiting on a permission prompt; the Codex
  edition's reviewer continuation not re-qualified (B37); the status line follows the last
  checkout that ran AMC (B38).
- Codex's branch `fix/codex-review-approval-handoff` is not in it (B71).
- The run's 105 notes and 3 proposals are read into the backlog after the release.
- The Claude plugin has no README, licence or icon. It matters only for a plugin directory
  submission.
- Release 3 has not yet been tried on another project.

## After merging

Fast-forward `main` to the merge, tag `release-YYYY-MM-DD` and push the tag, pull
`~/Projects/amc-release`, and have Codex rebuild and reinstall its package. The steps are in
`docs/supporting/release-3/plan.md` → "Step 4" and "Step 5".

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01JF7jKVJHPKDLiN4GyiB3Zm
