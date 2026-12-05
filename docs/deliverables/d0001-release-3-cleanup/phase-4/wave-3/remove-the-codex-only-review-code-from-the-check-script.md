---
type: brief
summary: Remove the Codex-only review code (amc_review_policy.py, review provenance and continuation, review_fallback) from common's check script, defaults and tests, keeping the previous-lap check, after Codex's handoff-1 change.
phase: 4
wave: 3
model: opus
effort: high
depends_on: [wave-1/remove-continuation-and-fallback-from-the-review-texts, wave-2/write-codex-handoff-1]
files: [common/scripts/amc_check.py, common/scripts/amc_review_policy.py, common/defaults.json, common/tests/test_amc_check.py, common/tests/test_common_layer.py]
test: D=~/Projects/amc-probes/remove-the-codex-only-review-code-from-the-check-script; mkdir -p $D && (export TMPDIR=$D && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests); s=$?; rm -r $D; exit $s
status: merged
---

# Remove the Codex-only review code from the check script

## Task

Delete the Codex-only review code and the `review_fallback` setting from common, keep the previous-lap check for every lap, and replace the tests that pinned the removed code with the four new ones below.

## Context

D = `docs/deliverables/d0001-release-3-cleanup`. Plan: `D/phase-4/plan.md` → `## Waves`, "Wave 3", row 4; `## Approach` → "What goes", "Codex in step", "Leftover check". Line numbers are at `861aafe4`; recheck each with `git grep -n` before editing.

**First step: the wave-3 condition.** Edit nothing and report in `unsettled:` if one fails: (1) your base holds a commit after row 3's merge that changes `codex/` (`git log --oneline <row 3's merge>.. -- codex`); (2) S3 returns nothing over `codex/`; (3) `git worktree list` shows only the main checkout and this worktree; (4) `git -C <main checkout> status --porcelain` is empty. Codex files are read, never changed.

**Running `test`.** It is one command: it makes the TMPDIR folder under `~/Projects/amc-probes/` (outside the worktree, which is under `.git/amc-worktrees/`), runs the common, claude and tools suites, `claude plugin validate claude`, `backlog.py check` and the Codex suite (`PYTHONDONTWRITEBYTECODE=1`), then removes the folder and exits with the checks' status. Never edit or write under `codex/`. After `test` passes, run the leftover searches S1 and S2 (last step below); `test` does not run them.

**`common/scripts/amc_check.py`**
- `git rm common/scripts/amc_review_policy.py` (`select`, `receipt`, `policy_hash`, `validate_receipt`); remove its import `review_policy` (`:63`).
- Remove `immutable_review_text` (sidecar read, `:562-568`), `_immutable_review_data` (`:577-589`), `validate_review_scope` (`:592-607`), `validate_review_session` (`:654-705`). `read_open_findings` (`:610-612`) reads `Path(path).read_text()`.
- `validate_meta` keeps its four keys (`:708-717`: `provider`, `model`, `effort`, `session_id`) and loses `:718-737` (revisions, selection, session parts). `REVIEWERS` keeps `"claude"`.
- `render_lap` loses `:749-758` (`bundle_hash`, `reviewed_base/head`, `review_subject`, `review_lap_limit`, `preferred_reviewer`, `review_route`). `render_lap(meta=None)` stays.
- `cmd_review` loses the session and scope checks (`:803-809`) and the `--reviewed`/`revisions` check (`:818-819`). Keeps `--reviewed`, `review-admit`, `APPENDIX`, `_Core`, the inactive-deliverable guard (`:782-783`, phase 5's).
- `review_fallback` leaves `validate_settings` (`:178`, `:196-197`) and `common/defaults.json:4`. Remove every import or name left without a use (builder rule: delete code the change leaves with no caller).

**The previous-lap check (`:810-817`) stays, unconditional.** Move it out of `if 'review_scope' in meta:` to right after `:794-797`. Given `--previous`, it parses that file's frontmatter (`parse_frontmatter`, `:263-272`) and exits 1 with "Previous lap must be the immediately preceding lap of this subject" unless the file's resolved parent is `--out`'s, its name is `lap-<k-1>.md` and its `lap` is k-1. The subject is `--out`'s folder (`:784`). `review_subject` (`:816`) goes with the rest. A `--previous` without frontmatter names "bare.md" in the refusal (`common/tests/test_amc_check.py:483-498`); that test keeps passing.

**Why safe.** The Claude edition's `codex_lap_meta` writes only `provider`, `session_id`, `model`, `effort` (`claude/scripts/amc_host.py:615-627`), so no removed branch runs in a Claude lap. Codex stopped calling the removed names in handoff 1 (`D/phase-4/codex-handoff-1.md`); its suite must pass. Add no guard, recovery path or fallback.

**`common/tests/test_amc_check.py`**
- `ReviewCommand.test_the_reviewer_its_session_model_effort_and_reviewed_go_in_the_frontmatter` (`:418-436`): keep the Codex-lap part (`:420-427`); move the Claude-provider part (`:429-436`) into new test (a).
- `test_bad_or_mismatched_metadata_fails_and_writes_nothing`: drop its `revisions` case (`:442`).
- `LapPastTheLimit`: docstring "No receipt file is needed, with plain metadata" (`:746-747`) and the name `test_dated_answer_admits_and_lap_6_is_recorded_with_no_receipt` (`:796`) lose "receipt".
- `ReviewRecords` (`:888-931`): delete `test_a_lap_past_its_limit_validates_and_a_saved_scope_key_of_old_is_refused` and `test_lap_with_selection_metadata_may_carry_a_dated_appendix_and_no_other_heading`. `test_wrong_output_filename_cannot_record_an_unaccounted_review` keeps, its metadata without `review_scope` (`:911-912`). The class docstring says only where a lap may be written. Delete the `scope` helper (`:892-893`) and `hashlib` (`:8`) once unused.
- Delete `Settings.test_review_fallback_is_closed_and_preserves_explicit_preference` (`:1262-1265`).
- New tests, expected values as written here (not read from the code):
  - (a) `ReviewCommand`: lap 2 recorded with metadata `{"provider": "claude", "session_id": "s-9", "model": "m-2", "effort": "xhigh", "bundle_hash": "h1", "revisions": {"base": "b1", "head": "x"}, "selection": {}, "review_scope": {"subject": "other"}, "review_session": {"mode": "continued"}}` and `--reviewed 7c04e0d` exits 0; frontmatter has `reviewer: claude`, `claude_session: s-9`, `reviewed: 7c04e0d` and none of `bundle_hash`, `reviewed_base`, `reviewed_head`, `review_subject`, `review_lap_limit`, `preferred_reviewer`, `review_route`; text holds `# Claude lap 2`.
  - (b) `read_open_findings` of a lap whose `## Open findings` lists `1. **L1-1** **BLOCKING** — x`, then `## User decision` and text, beside a `lap-1.meta.json` holding `{"selection": {}, "record_bytes": 1}`, returns `[("L1-1", "BLOCKING", "x")]`.
  - (c) `Settings`: `passes({})` has no `review_fallback` key; `fails({"review_fallback": "never"})`.
  - (d) `ReviewCommand`, with `META`, each exits 1, prints "Previous lap must be the immediately preceding lap of this subject" and writes no lap: lap 2 with `--previous docs/supporting/reviews/other/lap-1.md` at `lap: 1` (another subject's); lap 3, laps 1 and 2 committed, `--previous` the ledger's `lap-1.md` (an older lap); lap 2, `--previous` the ledger's committed `lap-1.md` rewritten, uncommitted, at `lap: 2` (admission reads `HEAD`).

**`common/tests/test_common_layer.py`**: delete `SessionMetadata` (`:109-167`; pins only `validate_review_session` and the selection appendix). Remove `copy`, `hashlib`, `json`, `tempfile`, `uuid` imports (`:11-16`) that no other line uses. Row 1 (wave 1) already edited this file's `TemplatesFollowReviewRules`; leave that.

**Leftover check (last step, over your own files).** S1: `git grep -n -w -E "amc_review_policy|review_policy|validate_receipt|policy_hash|immutable_review_text|_immutable_review_data|validate_review_scope|validate_review_session|review_fallback|controller_pid|record_bytes|record_sha256|requested_binding|forbidden_sessions|policy_config|usage_snapshot|bundle_hash|review_scope|review_session|reviewed_base|reviewed_head|review_route|preferred_reviewer|review_subject|review_lap_limit" -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` returns only `common/scripts/amc_context.py:256` (row 5's), `docs/GLOSSARY.md:14`, and your new tests (a)-(c) that name removed keys to show them ignored or gone. S2: `git grep -n -i -E "fallback|continuation|continued review|retained|receipt|same-vendor|same-provider|switch providers|vendor switch|\bnative\b" -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` returns no line in your files except those new tests and wave 1's `"continued reviewer session"` entry of the `gone` tuple in `common/tests/test_common_layer.py` (`TemplatesFollowReviewRules`), kept as it is (it matches `continued review`; it matches nothing in S1). A hit outside your files goes in `unsettled:`.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py` (in `files`): `ReviewCommand` frontmatter and bad-metadata tests, `LapPastTheLimit` docstring and name, `ReviewRecords`, `Settings` fallback test; lines above.
- `common/tests/test_common_layer.py` (in `files`): `SessionMetadata` pins `validate_review_session` and the selection appendix.
- Read, kept passing, not edited: `claude/tests/test_usage.py:487` passes `codex-meta`'s output to `validate_meta` (four keys); `common/tests/test_deliverables.py` and `claude/tests/test_host_layer.py` References tests (no heading removed). Codex's pins (`codex/tests/test_review_policy.py` forged-metadata and 'redefines' tests) are Codex's, already adapted in handoff 1.
- Search at `0409a3fe`: `grep -rn` over `common/tests claude/tests tools` for the removed names and for `review_scope`, `selection`, `receipt`, `--previous` found no test outside the two files above.

## New names

- Four tests in `common/tests/test_amc_check.py`, (a) to (d) above, names the builder chooses: they pin a Claude lap ignoring Codex-only metadata, `read_open_findings` ignoring a sidecar, `review_fallback` refused as an unknown setting, and the previous-lap check refusing three bad `--previous` laps.
