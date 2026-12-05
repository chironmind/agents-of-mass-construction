---
type: brief
summary: Replace the committed-and-unchanged checks at four sites (`issue_provenance`, `_bound_review_record`, `_saved`, `Lifecycle.decision`) with one `committed(src, path)` in `amc_check.py`, each keeping its text and error type, with no behaviour change, then run the leftover check.
phase: 1
wave: 4
model: opus
effort: high
depends_on: [wave-3/remove-readiness-and-status-leftovers, wave-2/remove-unused-host-code]
files: [common/scripts/amc_check.py, common/scripts/amc_readiness.py, common/scripts/amc_context.py, common/tests/test_readiness.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py, claude/tests/test_takeover.py]
test: "mkdir -p ~/Projects/amc-probes/b6 && (TMPDIR=~/Projects/amc-probes/b6 python3 -m unittest discover -s common/tests -p 'test_readiness.py' && TMPDIR=~/Projects/amc-probes/b6 python3 -m unittest discover -s common/tests -p 'test_amc_check.py' && TMPDIR=~/Projects/amc-probes/b6 python3 -m unittest discover -s common/tests -p 'test_deliverables.py' && TMPDIR=~/Projects/amc-probes/b6 python3 -m unittest discover -s claude/tests -p 'test_takeover.py' && python3 tools/backlog.py check); s=$?; rm -rf ~/Projects/amc-probes/b6; [ $s -eq 0 ]"
status: merged
---

# Merge the committed checks into one

## Task

S22: add one `committed(src, path) -> bytes` to `common/scripts/amc_check.py` and make four
sites call it (`issue_provenance`, `_bound_review_record`, `_saved`, `Lifecycle.decision`), each keeping its error text and error type. No behaviour change; no function is removed or
renamed, so `python3 tools/backlog.py check` still passes. Then the leftover check.

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md` → `### S22 and S35`
(brief 6 part), `### Leftover checks` (row 6), `### Notes for the brief writers`. Spec:
`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Constraints` (no change to
`codex/`; tests must not be weakened, skipped or deleted). Brief 5 has removed
`_saved_review_json` (S10); wave 2 has dropped host code. Line numbers below are at the
plan's base and shift after briefs 4 and 5: find each site by its name.

`committed(src, path)`, one signature, no text parameter:
- Returns the bytes `_review_bytes(src, path)` returns (`amc_check.py:1055-1069`).
- When `src.ref is None` and those bytes differ from `_review_bytes(Source(src.root, 'HEAD'), path)`,
  raises `NotCommitted` (new, a `CheckError` subclass, text `Not committed and unchanged: <path>`).
  With `src.ref` set it returns the bytes at that ref and compares nothing.
- A record missing at HEAD raises `_review_bytes`'s `CheckError('Missing committed review evidence: <path>')`
  (pinned at `test_amc_check.py:832`); a record missing in the working copy raises its
  `CheckError('Missing review evidence: <path>')`. Neither is `NotCommitted`.
- Each site keeps its own text by catching `NotCommitted` only and re-raising its text (`from None`);
  the "Missing …" errors propagate unchanged. So "differs from HEAD" gets the site's text and
  "missing at HEAD" gets `_review_bytes`'s, as today, except `issue_provenance` (below).
  `NotCommitted` stays because `_bound_review_record`, `_saved` and `decision` must tell "differs from HEAD" (their
  own text) from "missing" (`_review_bytes`'s text, propagated), as today.

The sites (tests match "committed and unchanged" at `test_amc_check.py:837, 1040`,
`test_readiness.py:203, 478, 505`, and "hash changed" at `test_readiness.py:173`):
- `_bound_review_record` (`amc_check.py:1107-1115`): `raw = _review_bytes(...)`, the sha256 check
  against `ref` (1111-1112, "Review evidence hash changed: …"), then `committed(src, ref['path'])`
  with its result unused, `NotCommitted` re-raised as "Review evidence is not committed: <path>"
  (1113-1114). The hash check stays first so a record changed and uncommitted still says "hash changed".
- `issue_provenance` (`amc_check.py:489-493`): today `git show HEAD:<record>` against
  `target.read_text()`, one `problems.append(f"{where}: the decision record must be committed and
  unchanged")` for missing at HEAD and for changed. It calls `committed(Source(root), record)` and does
  not compare again (`src.ref is None`, so `committed` already compares with HEAD); any `CheckError`
  from it, `NotCommitted` or missing at HEAD, gives that same `problems.append` text and `continue`: it
  keeps today's text for missing at HEAD (`saved.returncode`, 491), as for changed.
  `text = raw.decode()` replaces `read_text()` at 490. The comparison is now bytes, not text.
- `amc_readiness._saved` (`amc_readiness.py:21-25`): `NotCommitted` becomes "Readiness evidence must be
  committed and unchanged: <path>"; returns `raw.decode()`; missing at HEAD keeps today's text
  "Missing committed review evidence: <path>" (`_saved` reads HEAD through `_review_bytes`, `amc_readiness.py:23`).
- `Lifecycle.decision` (`amc_context.py:416-431`), the fourth caller, through `self.core`, still raising
  `ContextError`. Today, in this order: (1) `self.core.Source(self.root, 'HEAD').read_bytes(path)`
  (420-421): missing at HEAD raises `CheckError('Missing committed source: <path>')`
  (`amc_check.py:899-906`; a `CheckError`, not a `ContextError`); (2) `safe_path(self.root, path).read_bytes()`
  (422): missing in the working copy raises the `OSError`; (3) a difference raises
  `ContextError('Decision must be committed and unchanged')` (423). `committed` alone would reverse the
  order (working copy first, `_review_bytes`, `amc_check.py:1061-1068`) and change both texts and the
  `OSError`, so keep the two reads: the HEAD read (420-421) stays first, and the working-copy read at 422
  stays as a bare statement, `safe_path(self.root, path).read_bytes()`, for its `OSError`, with its
  `!= raw` comparison removed. Then replace only the comparison (423) with
  `try: self.core.committed(self.core.Source(self.root), path)` and
  `except self.core.NotCommitted as error: raise ContextError('Decision must be committed and unchanged') from error`.
  The decision folder is under `docs/supporting/`, so `committed`'s `supporting_path` check passes. Both
  reads are kept so no refusal changes (the plan's "no behaviour change"); `committed` reads them again,
  and by then neither "Missing" error can fire. The rest (424-431) is as it is. Lines of `decision` that stay:
  420 (`self.core.Source(self.root, 'HEAD')`, not `Source(root, 'HEAD')`: a `-F` hit needs `Source(` then
  `root`, and here `self.` comes between) and 421; none matches a searched string. 422 loses
  `read_bytes() != raw`, the only line there that matched. Callers: `recover` (446) and `resolve_boundary` (515).
- `amc_readiness._review` (54-63) keeps its own check: it compares reviewer-part hashes
  (`_review_hash`), which ignore an owner appendix, so a byte check would refuse what passes now.
- `amc_readiness.effective` (`amc_readiness.py:212`) builds a ref from the hash `_review` then
  checks against itself. `_review(core, src, path, digest=_UNBOUND)` takes the path and an optional
  digest (`_UNBOUND` is a module-level sentinel in `amc_readiness.py` meaning "no digest given", so a
  `sha256` of null is still compared and refused with "Triage review identity changed"): `effective` calls `_review(core, src, review_path)` (no identity check); `triage` (131)
  first refuses a `data['review']` that is not a dict with `set(ref) == {'path', 'sha256'}` with
  "Triage needs a bound review record" (the shape check moves there, so a triage ref without `sha256`
  is still refused) and calls `_review(core, src, ref['path'], ref['sha256'])`, which keeps "Triage
  review identity changed" and "Triage review must be committed and unchanged" in that order.
- `_Core` stays (`set_host`, `Lifecycle`, Codex's calls). Codex's `check.Source(root, 'HEAD')`
  reads (`codex/scripts/amc_policy_adoption.py:121, 131, 180`) are not S22 sites and stay.
- Codex needs no change: it reaches these sites only through `check.review_readiness`,
  `check.issue_provenance`, `Lifecycle(check._Core(), …)` and `resolve_boundary`, whose names and
  behaviour stay; no Codex test matches their error texts. Do not touch `codex/`.

Use `TMPDIR=~/Projects/amc-probes/<dir>` for every suite, never `/tmp` (`AGENTS.md` → `## Commands`).

Last step, after the suites: the leftover check (plan → `### Leftover checks`, row 6). `git grep -nF`
over `common/scripts` for `Source(src.root, 'HEAD')`, `Source(root, 'HEAD')`, `HEAD:{record}`,
`read_bytes() != raw` and `'sha256': core._review_hash`. Only `committed`'s own HEAD read and
`_review`'s hash check (`amc_readiness.py:61`) may remain (`decision` keeps no hit: its 420 is `Source(self.root, 'HEAD')`, and 422's `read_bytes() != raw` is gone). Also run `git grep -n` of the same
names over `common`, `claude`, `codex`, `tools`, `AGENTS.md`, `CLAUDE.md` and `docs/` less
`docs/supporting`, `docs/deliverables`, `docs/deliverables.md`: Codex's `check.Source(root, 'HEAD')` lines stay;
another hit in this brief's files is removed; any other, `codex/` included, is a blocker in your
report, never edited.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py:832, 837, 1026-1060`: missing committed lap text; "committed and unchanged" for a review and for an `issues` decision record.
- `common/tests/test_readiness.py:173, 203, 478, 505`: "hash changed" and "committed and unchanged" through triage, policy and `effective`.
- New, `common/tests/test_amc_check.py`, no existing test covers them: `committed` alone (below).
- New, `common/tests/test_readiness.py`: a triage whose `review` ref has no `sha256` is refused with "Triage needs a bound review record".
- New, `common/tests/test_readiness.py`: a triage whose `review` ref has a null `sha256` is refused with "Triage review identity changed".
- `common/tests/test_deliverables.py:37, 58-63, 186, 237-274`: `Lifecycle(amc._Core(), …)`, `recover` through `decision`, `issue_provenance`.
- `claude/tests/test_takeover.py:115`: `deliverable-resolve` reaches `decision` with a committed record; passes unchanged.
- No test pins `decision`'s refusal text. `codex/tests/test_deliverables.py:124` passes unchanged (read only).

## New names

- `committed(src, path)` in `common/scripts/amc_check.py`: the bytes of a review or supporting record, refused with `NotCommitted` when the working copy differs from HEAD (`src.ref is None`).
- `NotCommitted(CheckError)` in `common/scripts/amc_check.py`, raised only by `committed`; needed so `_bound_review_record`, `_saved` and `decision` keep their "differs" text apart from the "Missing …" errors.
- New test in `common/tests/test_amc_check.py` (a class `CommittedBytes`, in the module the `test` field runs): in a temp git repo, with a record under `docs/supporting/`: committed and unchanged returns its bytes; changed after commit raises `NotCommitted`; written and not committed raises `CheckError` "Missing committed review evidence: <path>"; `Source(root, 'HEAD')` returns the committed bytes though the working copy changed (nothing compared); a path outside supporting data is refused. It must fail without `committed`.
- New test in `common/tests/test_readiness.py`: the triage-ref-without-`sha256` refusal above.
- New test in `common/tests/test_readiness.py`: a triage `review` ref with a null `sha256` is refused with "Triage review identity changed".
- `_UNBOUND` in `common/scripts/amc_readiness.py`: a module-level sentinel (`object()`), the default of `_review`'s `digest`, meaning "no digest given"; a null digest is not it, so it is still compared.
