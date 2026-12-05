---
type: brief
summary: Make `review` always run ledger admission, drop the `deliverables` command, `context --deliverable`, `review --reviewer*`/`--codex-session`, the three saved-lap scope keys and `review_source`, and reword the `pre-v1` work-record text.
phase: 1
wave: 2
model: sonnet
effort: high
depends_on: [wave-1/remove-the-demo-tools, wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex]
files: [common/scripts/amc_check.py, common/tests/test_amc_check.py, common/reference/readiness.md]
test: "mkdir -p ~/Projects/amc-probes/d0001-b4 && TMPDIR=~/Projects/amc-probes/d0001-b4 python3 -m unittest discover -s common/tests -p 'test_amc_check.py' && TMPDIR=~/Projects/amc-probes/d0001-b4 python3 -m unittest discover -s common/tests -p 'test_common_layer.py' && python3 tools/backlog.py check"
status: merged
---

# Close the review bypass and drop unused options

## Task

In `common/scripts/amc_check.py`: `cmd_review` always resolves the subject ledger and runs
`review_admission` (S4, B23); remove the `deliverables` command (S1), `context --deliverable` (S2),
`review --reviewer`, `--reviewer-session`, `--codex-session` (S3), the scope keys `authorizations`,
`split`, `source_revision` and `render_lap`'s `review_source` (S11), and the `pre-v1` wording (S13).
Move the tests as below. Nothing else changes.

## Context

Line numbers are at the branch head (`amc_check.py` unchanged by waves before this; brief 2 of wave 1
adds two names, so lines may shift by a few: find each by its text). All paths are in `common/`.

First step, before any change, read-only on `codex/` (no file there is in `files`): run S11's
handoff 1 search from the plan's `### Codex handoff 1` and `## Waves` (plan `### What each item
removes`, row S11):
`git grep -n "authorizations=\|split=\|source_revision=\|'authorizations'\|'split'\|'source_revision'\|old scope fields" -- codex ':!codex/scripts/amc_sites.py' ':!codex/tests/test_sites.py'`
It may return only lines of a Codex test asserting such a sidecar is refused (Codex's commit message
names each). Any other hit (before Codex's change it was `codex/tests/test_review_policy.py:268, 271, 272`,
a saved sidecar with the three keys passed to `review.verify_lap`) breaks that test once the keys go:
build nothing, report a blocker naming S11. Never edit `codex/`.

Items (`scripts/amc_check.py`):
- S1: drop `cmd_deliverables` (991-993), `sub.add_parser('deliverables')` with its `--root` (1636-1637)
  and `"deliverables": cmd_deliverables` in `commands` (1742). `deliverable_states` (972) and status's
  `deliverables` key (1414, 1444) stay: `status` and `amc_context.py:315` use them. The `deliverable-start`,
  `-recover` and `-resolve` commands stay.
- S2: drop `p.add_argument('--deliverable')` of `context` (1635) and pass no `deliverable=` in
  `cmd_context` (984: `deliverable_context(args.root)`). `deliverable_context(deliverable=)` and
  `Source(deliverable=)` stay (`_phase`, `common/tests/test_deliverables.py:92, 204`). Codex's `host_boundary` passes
  only `--boundary` (`codex/scripts/amc_manage.py:318-319`).
- S3: drop `--reviewer`, `--reviewer-session`, `--codex-session` (1679-1681) and their checks in
  `cmd_review` (847-851: the `args.reviewer` and `session` blocks). Keep `--reviewed` (852) and
  `REVIEWERS` (677, read at 739-740). No procedure passes them (`common/reference/stage-common.md` → `## Review lap`, the `<check> review` step, does not). Codex's
  tests set the three to `None` in a `SimpleNamespace` for `record_lap` and read none: no Codex change.
- S4: `cmd_review` (809-816) runs `review_location(output)`, the context check and `review_admission`
  with no `re.search(r'/docs/...supporting/reviews/', output)` condition, so an `--out` outside a
  subject ledger is refused with `review_location`'s 'Review output must stay in the shared subject
  ledger' (1032-1036). Dedent the block; keep the `lap-{args.lap}.md` name check and the `subject`
  line. Admission refuses without the adopted policy (1153-1155) and when `--lap` is not the highest
  committed lap plus one (1157-1160). Codex records laps only inside a ledger, so its tests are unchanged.
- S11: in `validate_review_scope` (620, 626-627) drop `'authorizations'`, `'split'`, `'source_revision'`
  from the allowed set and the first sentence of the comment at 626-627 (keep "A lap past `limit` is
  review_admission's to refuse, not the scope's."); in `render_lap` drop the `source_revision` branch
  (782-783). A saved scope carrying any of the three is then refused: "Invalid shared review subject/lap budget".
- S13: reword `readiness --review` help (1688) from "canonical or pre-v1 work-record review Markdown
  path" to "canonical or work-record review Markdown path"; `review_readiness`'s docstring (516) already
  says "normal/work-record" and keeps that wording. In `reference/readiness.md` (103, `## Committed
  triage records`) "for a pre-v1 work record" becomes "for a work record". The path they name is live.
  Add no "legacy" to that file (`common/tests/test_common_layer.py:66-69` refuses it, except the
  line-broken "That legacy\nfield name"), and leave `## Committed triage records`, "A row saved with the earlier fields" (S12, brief 5), and its line breaks alone.

Tests, `tests/test_amc_check.py` (no weakening beyond removed code):
- `ReviewCommand` (297-470) writes laps to a temp folder outside any ledger, so S4 refuses it. Make it a
  `GitRepo` (685-703; move `POLICY_RECORD` and `GitRepo` above it, keep `META` readable for
  `LapPastTheLimit` 735, 801, 823) with `adopt()` in `setUp`, and write each lap to
  `docs/supporting/reviews/spec/lap-N.md`. Lap N>1 needs lap N-1 committed there (admission): commit the
  previous lap, as `LapPastTheLimit.laps` (712-725) does with `git add -A; git commit`. A committed
  `lap-1.md` must carry frontmatter `lap: 1` and a valid `verdict` (`_subject_laps` refuses it otherwise:
  'Review lap filename and metadata differ'): prepend them to the existing fixture body, keeping its open
  finding and `## User decision`/`## Outcome` tail. The lap-2 `--previous` files are those committed ledger
  laps; `bare.md` stays outside the ledger. Expected values stay as they are. The tests that run the `review` command
  on two laps in a row (`test_a_finding_carries_unresolved_through_three_laps`) commit between laps.
  In `test_previous_and_resolved_numbers_are_checked` the last case (`self.lap(1, ..., extra=["--previous", ...])`)
  must still reach `--previous must not be given for lap 1` (826), not admission's 'Lap 1 is not the next
  lap': run it in a fresh ledger with no committed lap, or also assert its output has 'must not be given for lap 1'.
- Drop `--codex-session abc-123` (385) and `--reviewer claude` (396) from the calls, still expecting the
  metadata's session in the frontmatter; drop the two mismatch cases `--codex-session other` and
  `--reviewer claude` in `test_bad_or_mismatched_metadata_fails_and_writes_nothing` (407-408): they exist
  only for removed options. The other metadata cases stay.
- New test in that class: `--out` outside the ledger (e.g. `self.dir / 'lap-2.md'`) returns 1, output has
  'Review output must stay in the shared subject ledger', no file written.
- `ReviewRecords.test_saved_scope_with_authorizations_and_a_lap_past_its_limit_validate` (868-876): keep the
  past-limit validation and the `selection`/`policy_config` case without `authorizations` (rename it, e.g.
  `test_a_lap_past_its_limit_validates_and_a_saved_scope_key_of_old_is_refused`); assert each of
  `authorizations=[...]`, `split={...}`, `source_revision='a' * 40` raises `CheckError` matching
  'subject/lap budget', as `lap=5` and `receipt='x'` do.
- Add a test that `run('deliverables', ...)` and `run('context', '--deliverable', 'x', ...)` fail (argparse
  exit 2 raises `SystemExit`: assert it as the suite does for unknown options, or `assertRaises(SystemExit)`),
  and that `run('context', '--root', root)` still prints the context.

Last step, leftover check (plan `### Leftover checks`, brief 4): `git grep -nF` each of
`cmd_deliverables`, `add_parser('deliverables')`, `add_argument('--deliverable')`, `args.deliverable`,
`"--reviewer`, `"--codex-session"`, `args.reviewer`, `args.codex_session`, `pre-v1`, `authorizations`,
`source_revision`, `review_source`, and `supporting/reviews/', output` over `common claude codex tools
AGENTS.md CLAUDE.md docs`, leaving out `docs/supporting`, `docs/deliverables`, `docs/deliverables.md`.
Only these may remain: `authorizations` and `source_revision` in `common/tests/test_amc_check.py` only in
the lines of the `ReviewRecords` test that assert a saved scope carrying them is refused (S11's pin);
`_split_source_revision` (B3's done Touches item, `docs/BACKLOG.md` → B3's `### Touches`, which `-F`
matches); in `codex/`, its own `amc-authorizations.json`, its sites' `source_revision` (`amc_sites.py`,
`test_sites.py`, `reference/sites.md`), `codex/reference/host-codex.md` → `## Review readiness` and the lines of a Codex test asserting a
saved sidecar is refused (named in Codex's handoff-1 commit message); `deliverable_states`/status's
`deliverables` key are not names searched. A hit in this brief's files, other than those named, is removed; any other, `codex/`
included, is a blocker in the builder's report, never edited. `python3 tools/backlog.py check` must pass.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py` `ReviewCommand` (297-470) and its uses in `LapPastTheLimit` (735, 801, 823):
  the `review` command, its options, laps written outside a ledger. In `files`.
- `common/tests/test_amc_check.py` `ReviewRecords` (857-920): saved scope keys. In `files`.
- `common/tests/test_amc_check.py` `LapNeedsThePolicy` (809-855): refusal without the policy; passes unchanged.
- `common/tests/test_common_layer.py:66-69`: `readiness.md` has no "legacy"; passes unchanged, run by `test`.
- No test calls `deliverables`, `context --deliverable`, or pins `pre-v1` or line 103's wording
  (`git grep` over `common/tests`, `claude/tests`, `tools`). `claude/tests/test_takeover.py:96, 101` and
  `test_usage.py:528, 550` call `context`, `--boundary` only.
- Codex tests (not in `files`, not edited): `codex/tests/test_review_policy.py:268-278` pins the old scope keys
  (the handoff's); the `record_lap` tests and lap paths under `docs/supporting/reviews/` are unchanged.

## New names

none (new tests only: `ReviewCommand.test_an_out_outside_the_ledger_is_refused`,
the renamed `ReviewRecords` scope test, and `test_a_removed_command_and_option_are_refused`, names the builder may adjust).
