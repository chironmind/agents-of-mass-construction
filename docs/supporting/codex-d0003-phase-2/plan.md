---
type: plan
summary: Implement d0003 phase 2's Codex reviewer choice and narrowly evidenced cannot-run fallback, preserving old receipts and review safety.
---

# d0003 phase 2 Codex reviewer choice on main

Authority: `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md`
→ `## Task`, `## Context`, `## Tests that pin this behaviour`, `## New names`;
its approved shared plan → `### Design`, `### Lookups (2026-12-07)`, `### Codex brief`;
the spec → `### Same-vendor reviewer`, `## Checks`.
This is the by-hand Codex companion after phase 2 merged, following `codex/AGENTS.md`
and the phase-1 companion plan's format. Verified before drafting: `main` is
`b9e17384f8cb7a4d740747508db0057641d0ce01`; `docs/deliverables.md` SHA256 is
`dc30e826e610aa04f642061c526934168e563a8ef7a01f5d79f8d168f7631b83`.
Recheck those pins before implementation. Code citations below refer to that baseline.

## Decisions

- Use sidecar key `codex_reviewer: fallback|always`, default `fallback`. It never goes
  into `amc.json`. Keep `review_fallback: usage-only|never` and both model/effort bindings.
  The sidecar's new key controls who reviews; `reviewer_fallback` binds Codex.
- `always` selects provider `codex`, route `configured`, reason `setting: always`, even
  with `review_fallback: never`: the user selected Codex directly. Its own measured
  `stop:` still stops, retaining an attempt and making no review call. Unknown usage
  follows existing policy. Every actual Codex lap remains fresh and independent.
  Do not inspect Claude's executable, budget, profile or continuity binding, or start
  Claude for a new `always` lap or selection probe. Prior-attempt recovery and pending
  result guards may read existing Claude records/history: import a completed result
  without another call; live or indeterminate prior attempts stop before new selection.
- Add one cannot-run trigger: positive proof that the configured Claude executable is
  absent before Claude packet/profile admission or review dispatch. Exact reason:
  `Claude cannot run: configured executable absent`. Default selection first measures
  Claude usage; a measured `stop:` wins and skips absence probing. Native quota refusal
  retains its existing trigger. `never` stops on absence. Authentication and generic
  command/preflight failures remain blockers, never new fallback triggers.
- Use one injectable tri-state helper: `present`, `absent`, `indeterminate`. Any usable
  executable resolved on the effective invocation PATH is present, including one after
  a non-executable/stale candidate, inaccessible entry, or empty/relative entry. Only
  absent changes routing; indeterminate preserves today's Claude route and invoke
  behavior. On a resolution miss, call existing `amc_review_budget.cli_version` for the
  configured Claude executable: success keeps Claude. Absence requires both its
  `ValueError` cause being `OSError` with `errno == ENOENT` and strict filesystem proof;
  any other probe failure is indeterminate. No diagnostic or finding text is evidence.
  Thus existing synthetic version boundaries also keep tests independent of installed CLIs.
- Strict absence requires an accessible existing resolution directory and ENOENT for
  the exact path or every candidate on effective PATH. A PATH directory proven absent
  beneath an accessible ancestor is harmless. Existing non-executable candidates,
  EACCES/EPERM, inaccessible parents, dangling/ambiguous symlinks, invalid cwd and
  uncertain resolution prevent proof. Resolve relative paths only against the actual
  invocation directory; if unknown, relative/empty entries make a miss indeterminate.
  Never mistake a lookup miss for absence. Public evidence stores only the bounded
  category; private evidence retains details, not arbitrary error text in policy.
- No transfer after a host approval denial. A missing CLI does not grant authority to
  send project evidence to Codex: retain the normal destination/payload announcement,
  scoped authorization and host approval flow. Do not catch a generic failure and
  retry elsewhere. Negative verdict, malformed reply, bad metadata, packet overflow,
  unqualified profile, authentication error, arbitrary nonzero exit, timeout,
  interruption or indeterminate completion stays a blocker. Preserve pending results.

## Implementation and evidence

1. Have Claude independently review this plan before implementation, using
   `codex/AGENTS.md`'s preferred binding and the authorized normal approval route.
   Record verdict, findings and corrections in this folder. Implementation is limited
   to the brief's twelve paths: `codex/codex-defaults.json`,
   `codex/reference/host-codex.md`, the six named `codex/scripts/` files (policy,
   state, review, preflight, records, session) and four named `codex/tests/` files.
   Records stay here. No shared/Claude files, charter edits, push, installation or release.

2. Write `CodexReviewerChoice` in `codex/tests/test_review_policy.py` and
   `CodexReviewerSettings` in `codex/tests/test_host_layer.py` before product changes.
   Use expected literals from the brief and these decisions; separate new behavior
   assertions from existing preservation assertions. Collapse host text whitespace and
   isolate named sections. Run both classes before implementation, from the repo root:
   `T="$(python3 common/scripts/amc_check.py temp --label reviewer-choice-before)" && TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=codex/tests python3 -m unittest test_review_policy.CodexReviewerChoice test_host_layer.CodexReviewerSettings`.
   Retain baseline, command, failures and preservation passes. Both classes must expose
   missing new behavior; correct assertion defects against the brief without weakening it.

   `CodexReviewerChoice` covers:
   - Literal default `fallback`, settings result, sidecar `always`, invalid value
     `ValueError`, and rejection of the new key by shared `check.load_settings`.
     Keep `select('claude','always','ok','ok')` invalid for `review_fallback`.
   - Actual `review_selected` under `always` with both fallback policies; patch
     `usage.budget` to raise on Claude, new-Claude transport/qualification/lookup to
     raise if touched (prior-attempt recovery stays enabled); use the existing
     qualified synthetic fixture for successful Codex transport.
     Require provider, route, exact reason, receipt basis, `policy_config` key,
     `reviewer_fallback` binding, valid receipt and accepted canonical lap metadata.
     Do not make the successful Codex transport raise; separately patch `native.run`
     to raise if called in stopped cases, as the existing stop test does.
   - Codex `stop:` preserves a stopped attempt without model call under `always`,
     including with `never`; two recorded actual Codex laps have distinct native
     sessions, continued numbering and carried findings.
   - Budget preflight under `always` never reads/launches Claude, qualifies the Codex
     binding, and stops without qualification on Codex `stop:`. Ordinary preflight
     likewise uses the selected route and records actual provider/binding; preserve
     its required Git/signing checks and diagnostic/attempt evidence on failure.
   - Missing absolute executable and missing bare executable on a controlled absolute
     PATH, with native version ENOENT and strict candidate absence: default selects
     Codex before Claude profile/packet admission, exact reason; `never` stops. Cover
     dispatch and budget preflight; assert real measured Claude admission in receipts.
     A successful version probe or usable later PATH executable keeps Claude. For
     non-executable file, denied lookup, inaccessible entry, dangling symlink, bad cwd
     and unresolved relative/empty PATH, assert indeterminate retains Claude with no
     alternative call; pair applicable PATH cases with a usable later executable.
     Mock permission errors where filesystem modes are unreliable. Test ENOENT cause
     without strict absence and strict absence without ENOENT cause cannot transfer.
   - Default measured Claude stop skips absence/version lookup and wins even on an
     absent controlled PATH; native quota refusal retains its old behavior;
     `never` stops. Negative verdict does not trigger fallback. Parameterized transport
     failures cover authentication, host denial, ordinary nonzero exit, timeout,
     malformed reply, bad metadata, packet overflow and unqualified profile; fallback
     is never called. Finding text containing trigger words is inert.

   `CodexReviewerSettings` covers exactly the brief's strings and absence assertions:
   new question/key/default/options/recommendation in Settings; `setting: always`, the
   chosen cannot-run predicate and `negative verdict`, `malformed reply`, `packet overflow`
   in Review lap; both sections exclude the two Claude-only key names. Also pin
   always/never precedence, Codex stop, new-Claude probe exclusion/recovery exception
   and selected-binding preflight reuse rules in the relevant text.

3. Add the default and validation in `codex/codex-defaults.json` and
   `codex/scripts/amc_state.py:112-149`. No shared-key migration is added; existing
   sidecars missing the key inherit `fallback`. Never consume the Claude edition's
   keys. Check existing shared settings handling without adding disguised key names;
   the sidecar and selected provider must remain unchanged. Keep the brief's direct
   negative assertions on the named host sections.

4. Extend the pure policy in `codex/scripts/amc_codex_review_policy.py:12-45` with
   explicitly validated optional reviewer-choice and cannot-run evidence fields.
   New production basis adds `codex_reviewer` and `cannot_run` (only `null` or
   `"configured-executable-absent"`); old basis omits both. Exact new basis semantics:
   - `always`: `preferred: claude`, `preferred_usage: null`, measured string
     `fallback_usage`, `quota_refusal: false`, `cannot_run: null`. Null admission is
     allowed only here. Codex admitted => `codex/configured/setting: always`; Codex
     `stop:` => `null/stopped/setting: always; <literal Codex stop line>`, regardless
     of `review_fallback`. No Claude probe; Codex usage admission is mandatory.
   - `fallback`: both usage admissions remain real measured strings. Default checks
     Claude first; its `stop:` skips absence probing and sets `cannot_run: null`.
     Otherwise absent sets `cannot_run: "configured-executable-absent"`; present or
     indeterminate sets null. Absence => `codex/fallback/Claude cannot run: configured
     executable absent`, or `null/stopped/fallback disabled; Claude cannot run:
     configured executable absent` under `never`; Codex stop appends `; <stop line>`
     under usage-only and stops. Present/indeterminate, measured stops and quota
     refusals retain existing route/reason literals and precedence.
   Reject contradictory basis: null default admission, always with quota refusal or
   absence, absence with Claude stop/quota refusal, partial new fields, or invalid
   literals. Pin these exact shapes/reasons in `CodexReviewerChoice`. Validation
   reconstructs the supplied shape: omitted new fields preserve the old contract
   and hash without normalization. Reject provider/route/reason/hash tampering.

   In `codex/scripts/amc_review_records.py:125-144`, bind the new receipt choice to
   `policy_config.codex_reviewer`; require agreement whenever the new field is present,
   reject one-sided omissions and contradictions, and retain the existing route-to-role
   rule so `configured` uses `reviewer_fallback`. Old receipts/configs lacking both
   fields remain readable as fallback; new config with old basis or the reverse fails.
   Keep binding, independence, usage, submission and canonical-record checks intact.

5. In `codex/scripts/amc_review.py:748-866`, share selection with budget preflight:
   branch on `always` first; otherwise measure Claude usage and skip lookup on stop;
   then use the tri-state helper, collecting measured Codex admission for the receipt.
   Corroborate a resolution miss by accessing `cli_version` through the
   `amc_review_budget` module (no imported-by-name alias), so established mock
   boundaries apply, before `admit`/`qualify` can request Claude profile binding.
   Detect neither absence solely in `invoke` nor by catching arbitrary admission
   failures. Version probing
   may run `--version`, never a Claude review. Keep filesystem inspection out of policy.
   Reuse the selected receipt for execution evidence, metadata and announcement; add the new key to `policy_config`. Explicit caller model/effort
   overrides still bind Claude only; direct Codex uses `reviewer_fallback`.
   Keep quota-refusal retry narrowly classified and record the failed preferred attempt.
   Preserve evidence construction, subject/lap admission, lock, recovery-before-dispatch,
   author exclusions, packet admission and complete replacement baselines.

   In `codex/scripts/amc_preflight.py:16-46`, use that same selector before provider
   qualification. In ordinary preflight (`:49-116`), let review selection determine
   actual reviewer, record it under `checks.reviewer`, and preserve the existing
   top-level configured `reviewer` field for compatibility; add
   explicit choice/selection evidence without relabelling the configured binding.
   CLI review's default Claude model arguments must not override a selected Codex binding.
   Audit reuse read-only: saved preflight is reusable only for current package/host
   route and current choice, selected provider/route and binding. After choice or
   `reviewer_fallback` changes, recompute selection and verify its binding/profile:
   repeat preflight if its saved selection/binding differs. Budget qualification is
   keyed by the actual full `binding_record` (including counter method): reuse an existing
   matching qualified receipt, otherwise qualify that binding. Settings changes do
   not invalidate unrelated immutable profile receipts or historical lap evidence.
   Outside-twelve-path changes require a scope question before edits.

   In `codex/scripts/amc_review_session.py:637-668`, guard continuity qualification
   before Claude binding/profile/version/history reads: `always` returns an explicit
   unavailable/not-applicable qualification result and performs no Claude probe.
   Default uses the same selector before binding/profile/version qualification, then
   retains qualified Claude continuity with new basis and matching `policy_config`.
   Proven absence or Claude stop does
   not qualify Claude continuity or manufacture a Codex continuation qualification.
   Existing recovery of a previously delivered Claude result remains permitted;
   an `always` setting does not authorize another call over an in-flight result.

6. Add compatibility and caller regressions in the four permitted test files, using
   existing native/session/migration fixtures. `test_runtime.Repo` and
   `test_review_budget.ReviewBudget` already patch `amc_review_budget.cli_version`;
   successful synthetic versions retain Claude without host-installation dependence.
   Do not edit those outside-scope files or special-case test modes. New absence tests
   use controlled PATH/cwd and explicit version outcomes. Validate focused existing
   default/negative-verdict/session cases with a controlled PATH containing required
   fixture tools and no Claude, relying on their synthetic version boundary.
   In `test_review_migration.py`, preserve a literal pre-change receipt (no new basis/config fields), its hashes and committed
   canonical lap; verify/read it after the change without rewriting either file.
   Also preserve a completed unrecorded old-shape native attempt, migrate legacy
   settings with the existing initializer, then record/verify it byte-consistently.
   Do not fabricate legacy provenance by deleting fields from a new receipt without
   rebuilding the complete retained native fixture. Test mixed new/old omissions and
   choice/config mismatch as failures. In `test_review_sessions.py`, update current
   manual policy fixtures (`:130-132`) and continuity qualification expectations; keep
   separate old-shape fixtures. Cover switching always/default with a completed pending
   result (recovered without another call), live/indeterminate prior attempt (stops),
   canonical next-lap count and unchanged historical commit-bound verification.

7. Update `codex/reference/host-codex.md` → `## Settings`, `## Review lap`, `## Usage`.
   Ask “Who reviews each lap?”, current value first, ` (Recommended)` on default
   `fallback`; offer `always`, explain sidecar persistence and Codex binding, write
   only answered changes. State exact route/reason, precedence, tri-state predicate,
   safety exclusions and approval behavior above. No new Claude windows/session probes
   under always; prior-attempt recovery/guards still read retained records/history.
   Codex admission remains mandatory. State the selected-provider/binding preflight
   reuse and actual budget qualification matching rules from step 5. Preserve
   heading references and the existing settings migration instructions. Remove only
   newly uncalled code within the twelve paths; report outside-scope leftovers.

8. Run the approved brief's exact `test` command, retained verbatim in that brief,
   including all seven named selectors. Its directory changes are command-local;
   start every command in the repo root. Run the full Codex suite once with a
   controlled PATH containing normal test tools and no `claude`:

   ```sh
   (
     PATH="$(getconf PATH)" || exit 1
     export PATH
     printf '%s\n' "PATH=$PATH"
     for tool in python3 git gpg; do
       command -v "$tool" || exit 1
     done
     if command -v claude; then
       printf '%s\n' 'Unexpected claude on controlled PATH' >&2
       exit 1
     fi
     printf '%s\n' 'Verified: no claude on controlled PATH'
     T="$(python3 common/scripts/amc_check.py temp --label brief-test)" &&
       TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests -v
   )
   ```

   The verified local `getconf PATH` is `/bin:/usr/bin`, with Python3, Git and gpg
   but no Claude. Retain the actual PATH, tool resolutions, absence check and suite
   result, every skip and its reason as evidence. A missing-executable skip makes
   the run incomplete: fix only the test tool PATH with vetted directories that
   expose no Claude, repeat the tool/Claude checks, record the final PATH and rerun
   the full suite if needed. Install nothing and preserve host settings/signing.
   An outside-scope failure requires
   a scope question before step 9's commit.
   Every check/suite uses its own repository-local `<check> temp` folder as `TMPDIR`
   and disables bytecode; no test scratch under `/tmp`. Retain commands, outcomes and
   before/after evidence here. After corrections rerun affected checks; broader repeats
   require a concrete unresolved concern. Run the literal leftover search below.

9. Have Claude independently review the complete product diff, compatibility fixtures,
   initial failures, exact-brief result, full-suite result and leftover output. Resolve
   findings within scope and retain every lap. Check final allowed paths, whitespace
   and repository leak rules. Commit the reviewed plan/product/evidence locally on main
   using existing signing and guarded Git/archive settings; verify commit signatures
   and final tree state. No push. Report any maintainer-only charter wording separately.

### Lines that stay

Run `git grep -n -e 'claude_reviewer' -e 'roles\.reviewer' -- codex` literally.
Only the negative-assertion lines in `CodexReviewerSettings` in
`codex/tests/test_host_layer.py` may match. Report every other hit, production or test.
This brief removes/renames no other name; old receipt compatibility has live callers.

### Wording for the maintainer

Only the maintainer may edit `codex/CHARTER.md`. Its RULE-3, RULE-12 entry currently
limits Codex review to Claude usage blockage. Proposed replacement opening sentences:
“Prefer Claude for independent review. An independent fresh Codex reviewer takes each
lap when `codex_reviewer` is `always`; otherwise it may take a lap under the project
fallback policy when Claude usage is blocked or its configured executable is proven
absent before dispatch. The Codex reviewer's own usage stop still stops the lap.”
Keep the rest of the entry's evidence, metadata, continuity and replacement guarantees.
Add “Codex review laps remain fresh” after its qualified-correction-turn sentence to
make the existing host distinction explicit. No other charter change is proposed.

Open scope question: none identified; any newly demonstrated need outside the brief's
twelve paths must be reported before editing it. Review approval and implementation
authority remain separate from maintainer charter action and publication.
