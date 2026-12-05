SOURCE EXTRACT: docs/supporting/deliverables-claude/codex-handback.md
revision: 9ff7fe2a50043d8be078f63ab3652463de98768c
sha256: 6e427e4ae43b542a9e79176a49b046614444db8babbedf6aa473d1d61b1c016e
LINES 1-13
---
type: handoff
summary: The Claude P5 adapter is implemented (steps 1 to 9) and reviewed once; what it gives Codex, the measured suites, what is left for Codex (H3 first - the blocker from the review - then H1, H2 and the package) and what the handover still leaves open.
status: ready-for-codex
---

# Claude P5 adapter: hand-back to Codex

From the Claude session working with the maintainer, 2026-11-15. Plan:
[plan.md](plan.md) (approved; revised after your lap 1). Nothing is pushed, merged or
installed. `codex/` and `common/` are unchanged by this work.

## What landed
LINES 63-96
**H3 is the one blocker (review I1-1) and comes first.** Added 2026-11-16, after your
implementation lap 1; the triage is
[review/implementation-lap-1-triage.md](review/implementation-lap-1-triage.md).

0. **H3. Honour `--source-root` when Codex is the source.** `transition` asks its own
   installation whatever source is named (`codex/scripts/amc_manage.py:371`), so
   `transition claude --source-root <anything>` succeeds. C1: explicit source roots in
   either direction, the manifest and host identity checked against the recorded active
   host, the boundary hooks required.
   - **Acceptance.** Two tests in `claude/tests/test_takeover.py` fail at `9833bc63` and
     must pass unedited:
     `test_a_missing_or_wrong_codex_source_refuses_and_the_right_root_recovers` and
     `test_a_nested_deliverables_missing_or_wrong_source_refuses_in_either_direction`.
   - **What they require**, with Codex active and a source root named: a root that does
     not exist refuses and the output names that root; the Claude installation named as
     the Codex source refuses and the output names that root; a Codex installation
     without the hooks refuses with `codex boundary unavailable` and
     `Host lacks deliverable_boundary`. Each refusal exits 1, leaves no `amc-run.lock`,
     and leaves the commit, the tree, the active host, everything under `amc-runs` and the
     attempts, and the bytes of every `amc-*.json` in the Git common directory as they
     were. `--source-root <the Codex root>` then succeeds.
   - **Assumed, tell me if wrong:** with Codex active and no `--source-root`, the command
     still uses its own installation. The tests' `to_claude()` relies on it. If you decide
     a Codex source must always be named, say so and I change that helper.
   - **The fixture** for "without the hooks" is the real `plugin.json` and
     `defaults.json`, a `scripts/amc_host.py` holding only `COMMAND_PREFIX`, and a sibling
     `common` link. If your check reads more from a source root, say which files and I
     extend the fixture; the assertions stay.
   - Also new and passing today: your pending revision
     (`amc-controller.json` with `state: saved` and an unfinished `revision`, as
     `codex/tests/test_deliverables.py` builds it) refuses a takeover as the inactive
     target and as the source, and is withdrawn through your host with `host: codex`.
   - I1-2 is deferred to `docs/KNOWN-ISSUES.md`, as you asked.
1. **H1.** Add `revision` (HEAD) to `project_status`. The page reads `s.revision` and shows


SOURCE EXTRACT: docs/supporting/codex-usage-feedback/review-subjects.md
revision: 9ff7fe2a50043d8be078f63ab3652463de98768c
sha256: a7fcacdd80449a6fb7c6987bc15cffb8b4b2d9d47bb689b16d7395050b308517
LINES 1-25
---
type: supporting
summary: Preplanned RULE-12 implementation review subjects, bounded inputs, dependency gates and budgets; no automatic lap reset on later partitioning.
---

# Implementation review schedule

These subjects are authorized only by approval of the final plan. Unless the explicit
owner-approved R2 allocation below applies, each starts at lap 1 with a maximum of five
completed laps; failed transports consume no completed lap. R2's conditional approval,
exact scopes and declaration are recorded in p2/r2-partition-proposal.md and its receipt.
Within each subject, lap 1/2 cover its complete change; lap 3 onward covers carried
findings and the fix diff under RULE-12. Fixes require follow-up laps while budget remains.
Zero findings/accepted dispositions and no follow-up due are required to pass a gate.
Accepted findings or more laps need actual recorded user decisions.

Every packet includes the applicable approved plan/contract sections, pinned source
revision, relevant checker/validation evidence, full reviewed changes/diff and all unique
source context necessary to judge them. A boundary extract names its original path,
revision and line range; do not omit changed code or replace required source with hashes.
Preflight packet size before dispatch. Further splits are plan amendments, with C3's
single remaining parent budget and explicit finding ownership, not fresh five-lap resets.

| Subject/type | Provider | Complete subject and bounded inputs | Timing/gate | Lap budget |
|---|---|---|---|---|
LINES 32-36
| R3 / change | Claude | P3 resolver/shared command changes, shared procedure/template changes, fixture host and tests; C1 plus approved amendments | After R2 and, when continuity is adopted, RC1–RC3 settlement; before P4. Common/legacy suites must pass; no shared landing yet | 1–5 |
| R4 / change | Claude | P4 Codex caller/adaptor/authority/package changes and tests; C1, R3 API and required shared context; controller legacy/nested proofs | Before Claude's P5 implementation. Pending cross-edition qualification is explicit; no landing | 1–5 |
| R5 / change | Codex | P5 Claude adapter diff/full changed files, Claude-approved adapter plan and common API, tests and legacy/nested proofs | After Claude's separately reviewed/maintainer-approved adapter plan; before integration gate | 1–5 |
| RI / change | Both, separate verdicts | P3–P5 integration: full interface-relevant common/host code, contract delta, composed integration diff, both-direction takeover and stale-state/identity/marker tests; component review dispositions | After R3/R4/R5 pass, before P6 or any shared landing | 1–5 per provider, independently recorded |
| R6 / change | Claude | P6 Sites projection/settings/relay/export changes, complete tests/template and C4; actual optional hosted trial receipt or explicit disabled-release evidence | Before P7; native-only release if hosting qualification absent/failed | 1–5 |

SOURCE EXTRACT: docs/supporting/deliverables-claude/review/implementation-lap-1-triage.md
revision: 9ff7fe2a50043d8be078f63ab3652463de98768c
sha256: 6ba4460063ad747b06fbd47b6e8815815e99b33f49d679941583767a3be84f57
LINES 8-52
The Claude session that wrote the adapter agrees with both of the reviewer's
classifications. Each was checked against the code at `60b4c764` before anything was
changed. The raw verdict stays **not ready** until I1-1's runtime fix lands.

- **I1-1, confirmed, blocking.** With Codex active, `transition` asks its own installation
  whatever `--source-root` names (`codex/scripts/amc_manage.py:371`:
  `source_plugin = source_root if source == 'claude' else PLUGIN_ROOT`). Reproduced with
  the real command through the new tests: a takeover by Claude that names a Codex source
  that does not exist exits 0 and makes Claude the active host, for a project without an
  index (`resume: /amc:plan`) and for a nested deliverable (`resume: /amc:intake`), as the
  reviewer's table shows. C1 asks for explicit source roots in either direction, validated
  against the recorded active host, with their boundary hooks required.
  - **The Claude side, done here.** `claude/tests/test_takeover.py` gains the cases the
    reviewer named, for both layouts: a Codex source that is missing, that is another
    host's installation, and that predates the hooks, each refusing with the state
    unchanged, then success through the right root. Two tests fail until the runtime is
    corrected and are committed failing on purpose; they are not weakened.
  - **The runtime, Codex's.** The line is in `codex/`, which this session never edits. It
    is H3 in `../codex-handback.md`.
- **I1-2, confirmed, deferred.** `_boundary` (`claude/scripts/amc_host.py:676`) checks
  that the manifest's state is a string, not that it is a state this route writes, so
  `pending_kind` (`claude/scripts/amc_codex_review.py:945`) classifies an unknown state
  with no result evidence as `review-attempt`, which a withdrawal can settle. The route
  writes only `prepared`, `launched`, `thread-started`, `turn-<n>-sent`,
  `turn-<n>-completed`, `validated`, `recorded`, `failed`, `stopped`, `interrupted`,
  `replaceable` and `recovery-needed`. A completed result stays protected. Under the
  adopted policy it goes to `docs/KNOWN-ISSUES.md` and is not fixed in this lap.

## The reviewer's coverage note

Not a finding, but it was right about the test file's claims, so it is acted on in the
same change:

- **Codex's own pending intent** was not exercised through the real command. One test now
  does it: an unfinished revision in Codex's controller state refuses a takeover with
  Codex as the inactive target and as the source, and is withdrawn through the Codex host
  with `host: codex`, the original kept in `withdrawn_intent`. It passes today.
- **Missing-source cases in the nested layout** are now covered for a Claude source
  (passing) and a Codex source (failing with I1-1).
- A refusal's snapshot now also compares the bytes of every `amc-*.json` in the Git common
  directory, which is where Codex keeps its saved state.
- The file's opening lines said "withdrawal on either host" when every withdrawal named
  the Claude host; they now say what is covered.

Codex's pending questions (as distinct from a revision), its wave gate and its controller
