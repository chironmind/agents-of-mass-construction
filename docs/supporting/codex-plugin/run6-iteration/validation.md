---
type: log
summary: Codex 0.2 implementation checks, native probes and explicit qualification limits.
status: READY; final source and preserved boundaries verified
---

# Validation — 2026-11-06

Plan review: `reviews/plan-lap-4/reply.json` is READY, no findings. Laps 1–3 and their
resolutions remain preserved. Reviewer: claude-opus-5-5/xhigh; native Claude 2.1.318.

- Full suite: **199 tests pass**, 34.731 seconds (`private/tests-7.log`). Earlier
  retained failures were the eight-skill inventory assertion and an auto-GC fixture that
  supplied only one sampled object; the corrected test actually triggers auto-GC.
- New tests exercise denied archive merge/switch, conflict and abort, archive-changing
  target rejection, check-only commits, manual flag drift, a real killed wrapper with a
  live inherited child lock, exact recovery, auto-GC and worktree-journal preservation.
- Wave tests cover complete/partial progress, changed scope, committed stop, EOF resume
  and external changes while awaiting an answer. Audit tests cover no writes, missing
  counters, duplicate cumulative counts, versions/peaks and separately reported guardians.
  Asset tests cover copied bytes, exact saved prompt, failed attempts, no overwrite and
  builder worktree isolation. Frontmatter tests retain invalid-summary/type/field failures.
- `native-wave-probe-final.json`: the actual Controller and app-server ran two fresh threads,
  a validated `renew` checkpoint and final build completion. Both native metadata and
  handshake report **0.166.0**, gpt-6.1-sol/high. Deterministic fixture tool writes supplied
  the synthetic stage work; this is not a real product build, subagent test or owner answer.
- `visual-probe.json`: one actual interactive-host native image call succeeded. The
  returned image was inspected and copied into the fixture using amc_assets; prompt,
  inspection, response metadata and SHA-256 survive outside the host image cache.
  The tool did not expose a model identity or image-specific usage. No app-server/subagent
  image or browser capability is inferred. No browser tool was exercised in this iteration.
- Both new skills pass the installed Skill Creator validator. `package-probe-final.json` loads
  all **ten** skills from a relocated standalone package using native skills/list, with
  no errors. No live plugin cache was updated. Raw skill metadata remains private.
- `run6-regression.json`: all three real frontmatter failures now pass. The read-only
  native audit resolves 183 Codex sessions plus 23 Claude entries (22 completed reviews
  and one preflight), and discovers 35 separate unregistered sessions in the explicit run
  window. Before/after HEAD, status, all 153 tracked active-file hashes, archive index flags
  and AMC JSON state are identical. No model ran inside project-t.

Git refresh reproduction is saved in `private/git-refresh-probe.json` and
`private/git-commit-refresh-probe.json`. Git 2.43 traversed denied archive paths for merge,
switch and commit -a; ordinary staged/--only commits did not need flag toggling. Closed
archive journals live in the common Git directory to survive brief worktree removal and
must be included in run archives. Detached custom hooks can retain an inherited lock;
the wrapper reports a live lock and never steals it.

Current CLI executable: `~/.nvm/versions/node/v24.14.0/lib/node_modules/@openai/codex/bin/codex.js`.
Current Claude executable: `~/.local/share/claude/versions/2.1.318`.
Run 6 also used 0.167.0; that is historical evidence, not this CLI's qualification. Actual
native surface version is recorded separately from command PATH stamps. Official capability
references are in `codex/reference/offerings.md`.

The original Claude plugin, shared-base extraction, installed 0.1.1 cache, project-t
archive/reset and publication are outside this iteration. Future full-demo performance,
interactive browser availability and a real user-answer round trip through the PBBM relay
are not proved by synthetic qualification. Owner run-6 browser acceptance is recorded in
`owner-direction.md`; it is distinct from accepting the next demo.

Both core implementation subjects returned READY with no open findings at lap 3:
`reviews/runtime-lap-3/reply.json` and `reviews/features-lap-3/reply.json`.
The remaining package wiring/polish diff received features lap 4; its two minor findings
were resolved at lap 5. Its sole new evidence-count erratum is corrected and receives
one focused sixth development review under the owner's standing until-READY direction.

The final native archive profile test (`archive-profile-final-probe.json`) passed with
archive reads denied, exact original flags/tree restored, and active stray detection.
The default workspace profile made .git read-only; the qualification used a command-local
explicit .git write grant while keeping archive denied and networking disabled. This is
not an automatic permission grant by AMC. The first attempts remain: one blocked on the
read-only .git, one completed the guarded merge but had the wrong fixture-content assertion.
The corrected fresh fixture passed with no permission-denied Git warnings.

The final relocation probe uses skills/extraRoots/set then skills/list, the controller's
actual route. Its first harness attempt put extraRoots into skills/list and returned no
relocated skills; that raw result is retained. The corrected probe loads ten enabled
skills with no errors. This is native skill loading, not marketplace installation.

`visual-portable-record.json` re-imported the one already-generated native image with
request, prompt and inspection in the portable record; no second image call was made.
In-attempt diagnostics, malformed raw metadata and hard-kill leftovers have regression
coverage. The old unanswered chat probe remains incomplete (`prior-chat-probe.json`);
its process was confirmed absent, and no human response or approval was manufactured.

Final Claude-root preservation: `claude-preservation.json` compares all **51** original
Claude package files to `../run5-fixes/claude-baseline-hashes.json`; **zero mismatches**.
That is the applicable original-Claude baseline, while this iteration's `baseline.json`
is explicitly the earlier Codex source snapshot. The original comparison was refreshed
on the final tree. `cache-preservation.json` separately compares all **74** installed
0.1.1 files to `../run5-fixes/reviewed-package.json`; zero mismatches. These JSON results
are public supporting evidence, not hidden only under private/.

After the final instruction-only clarification, both Skill Creator validations and the
focused host-layer suite pass (`private/host-final.log`). The relocated native skill probe
was repeated on the final 86-file source package; its hashes match source-hashes.json.
The Python implementation is unchanged from the 199-test passing full-suite run.

Cache-count erratum: the earlier preservation JSON checked 73 files while the text said
74. It is retained in cache-preservation-before-erratum.json. The corrected complete
comparison includes marketplace metadata: **74 expected / 74 actual**, with explicit
empty missing, added and changed lists and both full hash maps in cache-preservation.json.

Final follow-up: `reviews/features-lap-6/reply.json` is READY, with the evidence erratum
RESOLVED and no findings. `final-verification.json` confirms the 86-file source manifest,
exact iteration patch, relocated package equality, Python parse and whitespace checks.
`reviewed-package.json` is the source delivery identity; the live 0.1.1 cache is unchanged.
