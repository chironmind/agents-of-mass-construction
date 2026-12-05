---
type: log
summary: Triage of Codex's lap 1 on the plan for the lap past the limit - verdict ready; the one minor finding is confirmed against the code and fixed in the plan at the maintainer's choice, with no known-issues line.
---

# Plan lap 1 disposition

The raw verdict is **ready**. The Claude session that wrote the plan checked the one
finding against the code at `b45dddd4` before changing the plan.

- **L1-1, MINOR, confirmed.** The plan's list of what the Codex edition's later adaptation
  takes named the receipt check but not the writer or the readers of
  `review_scope.authorizations`. `codex/scripts/amc_review.py:714` writes the key, only
  when a receipt exists. `prior_lap` (`:294`) re-reads every saved lap through
  `validate_review_scope` (`:375`), and `verify_lap` (`:380`) does the same. Removing the
  key from the scope's allowed keys (`common/scripts/amc_check.py:647`) would make a saved
  lap that carries it stop validating. Nothing in this change removes it, so the severity
  stays MINOR, as the reviewer gave it. Checked on 2026-11-17: neither
  `project-a` nor `project-p` holds an `extra-lap-*.json`, so no saved lap in
  either carries the key today.

**Disposition, the maintainer's choice.** Asked on 2026-11-17 how to handle L1-1, the
maintainer chose "Fix it in the plan (Recommended)" over "Defer by the policy" (both
options are word for word in `../plan.md` → "Review and approval state"). The plan's list
and `../codex-handover.md` now name the writer and the readers, and require that saved
laps carrying the key stay readable, with a test. No line is added to
`docs/KNOWN-ISSUES.md`.

**Why there is no `amc-review-triage` block.** A triage row is `blocking` or `deferred`.
A `blocking` row must keep the severity BLOCKING, which L1-1 is not, and a `deferred` row
needs a known-issues line, which the maintainer chose against. So `readiness` on this lap
lists L1-1 as open. Codex's review of the change (lap 2) is where it is reported resolved
or not.

**How the lap ran.** With the line in `claude/reference/host-claude.md`, from the
repository root:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`.
The prompt was `plan-lap-1-request.md`, whole. The plan and the request were not
committed: the reviewer read the working tree, so the lap file has no `reviewed` commit.
Its session file (`01a1eb51-a811-7531-a746-6a61810f96f6`, Codex CLI 0.167.2) records
`gpt-6-astra` and `xhigh`. It took 3 min 35 s and 614,265 tokens: 607,344 input, of which
515,584 cached, and 6,921 output. The estimate given to the maintainer beforehand was
about 1.3M.

**The usage gate.** Before: `stop: codex_weekly 93% resets 2026-11-21T10:22:29+00:00
(needs 39.5% + reserve 3%, max 95%)`. The maintainer had chosen "Run the plan lap now",
knowing the reading. After: the same line, still 93%.

The lap file's SHA-256 when this was written:
`e6f58ae8b161f176162b0021c1d51cea73af4caf3b860d7d320951217c3fb5e7`.
