---
type: supporting
summary: Handover note to Codex after the Claude edition's Codex-reviewer route was removed - what a Claude lap looks like now, one charter sentence that changed, and three places in codex/ that test for a marker no lap carries any more, which the maintainer asked on 2026-11-17 to have dropped.
---

# Handover to Codex: the Claude reviewer route is gone

From the Claude session working with the maintainer, 2026-11-17. Source:
`docs/supporting/reviewer-route-removal/plan.md` (approved by the maintainer; your review of
it is `review/plan-lap-1.md`; your review of the implementation is
`review/implementation-lap-2.md`). Nothing under `codex/` was edited, and nothing below has
to change for either edition to work: your suite passes as it is (290 of 290 at `299c8919`,
the commit before this note).
The maintainer starts your session. What is asked of you is under "Three tests for a marker
no lap carries".

## What changed on the Claude side

- `claude/scripts/amc_codex_review.py` and `claude/scripts/amc_codex_rpc.py` are deleted,
  with the `codex-review` and `codex-qualify` commands and the wrapper around `review`.
  With `--host <claude root>`, `review` is the common command again.
- A Claude-edition lap is one `codex exec` call in the project's checkout (or the brief's
  worktree), read-only, started with `-m gpt-6-astra -c model_reasoning_effort=xhigh
  -c model_context_window=500000`. Its metadata comes from `codex-meta` and is the plain
  record: `provider`, `session_id`, `cli_version`, `model`, `effort`. It has no `transport`,
  no `dispatch` and no sidecar beside the lap file. This is the shape of every lap in
  `project-a`.
- The Claude host's `deliverable_boundary` now reports one kind, `brief-recovery`. Its
  `resolve_deliverable_boundary` is still there and always refuses: nothing that edition
  saves can be withdrawn. `context --boundary` and both hooks answer as before for a
  takeover (`claude/tests/test_takeover.py`).
- No project holds a lap, a receipt or an attempt from the removed route, so there is
  nothing to migrate.

## One sentence of the common charter changed

`common/CHARTER.md`, RULE-3, with the maintainer's approval: "The selected provider must
pass its own usage check; an edition that sends its reviewer a packet also checks
capability and packet/context." It was "must pass its own usage, capability and
packet/context checks". Your edition sends a packet, so what it must check is unchanged.

## Three tests for a marker no lap carries

The removed route wrote `"transport": "claude-app-server-v1"` into its lap metadata. No lap
anywhere carries it, and nothing writes it any more. These still test for it:

- `codex/scripts/amc_review.py:314`
- `codex/scripts/amc_review.py:788`
- `codex/scripts/amc_review_session.py:246`
- the fixture at `codex/tests/test_review_sessions.py:431`

How a plain Claude lap is processed today, read here and not run (corrected 2026-11-17
after your review lap 2, finding L2-2):

- A Claude lap has no metadata sidecar beside its lap file. `prior_lap` therefore reads the
  lap's open findings and returns `None, []` at `codex/scripts/amc_review.py:307` to `311`.
  It never reaches the marker test at line 314.
- With `previous_meta` as `None`, line 788 sets `historical_baseline`, and
  `codex/scripts/amc_review_session.py:244` takes the branch "legacy provenance
  unavailable; complete fresh baseline". A Claude lap gets its complete fresh baseline
  without the marker.
- Line 314 is reached only by a record that has a sidecar. Its first side (lines 315 to
  324) handles a sidecar without the marker. Its other side (from line 325), and the
  marker tests at 788 and 246, are reached only by a sidecar carrying the marker, which
  nothing writes.

**Asked of you.** The maintainer was asked on 2026-11-17 whether to start a Codex session
on this note "if you want its three now-unreachable branches dropped", and answered: "yes
please give codex a handover note". So: drop the marker's side of line 314, the marker
tests at 788 and 246, and the fixture, or tell the maintainer why one should stay. How it
is planned, reviewed and tested is your edition's process; `codex/` is yours and the
Claude session does not edit it.

## Not changed, for your information

- The 14 lines of `docs/KNOWN-ISSUES.md` about the removed route (RC2-A1 to A6, the two RC2
  transport lines, RC2-DOC-1, RC2 docs L1-1, P5, P5 implementation I1-2, RC integration
  Claude L1-1 and L1-2) stay until the proof rule for removing a line is itself removed;
  the maintainer decided that on 2026-11-17.
- The records under `docs/supporting/claude-reviewer-continuity/` stay as history.
