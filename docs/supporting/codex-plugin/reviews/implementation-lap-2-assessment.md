---
type: log
summary: Seven minor edits resolved, plus corrections demonstrated by final native qualification.
status: revised
---

# Implementation lap 2 disposition

All 23 lap-1 findings were resolved by Claude in lap 2. Its seven new minor findings are
fixed as follows; the current diff is implementation-lap-3.diff.txt.

1. Guided selection revokes the shared receipt before the clean-tree check; dirty work is
   preserved and cannot leave a one-shot grant active. Regression added.
2. Authorization defaults to remaining phases and requires an explicit subset to start at
   the first unfinished phase. Impossible initial subsets are rejected before asking.
3. Invalidated one-shot scope returns a normal saved pause with the specific reason and
   the guided command, including phase-local approved spec changes.
4. Controller recovery and takeover refuse an incomplete transition journal. It retains
   all affected files; recovery must resolve them, validate target settings/status and
   commit, then explicitly mark the private journal recovered before releasing its lock.
5. Raw evidence prompt files are created O_EXCL with mode 0600; a regression checks mode.
6. Settings instructions prohibit writing effective/overlaid output back to shared amc.json.
7. The rough-idea argument reaches intake only; repeated controller invocations cannot
   reinterpret it as a later spec revision. Regression verifies the next prompt omits it.

Additional qualification corrections, included in this bounded review:

- Native ThreadStartResponse supplies actual model and reasoningEffort (verified in the
  0.166.0 probe: gpt-6.1-sol/low). Controller verifies them before starting a turn and
  records actual values. A mismatched response is rejected before model execution.
- A saved phase may have approved local spec corrections, but must contain current main
  before takeover; otherwise the old phase could carry a stale main spec. Tests cover
  both the permitted correction and a newly advanced main.
- The real Codex-origin takeover fixture emitted /amc:merge and passed the unchanged Claude
  checker, but had no CLAUDE.md. Transition now creates that missing pointer; it never
  edits an existing CLAUDE.md. Both creation/preservation are tested.
- The thin spec entry point explicitly retains the original approved-spec revision
  argument behavior. This complements the controller's intake-only rough-idea argument.

The live arithmetic phase has completed: independent/dependent briefs, actual Claude
reviews and fixes, native checker rechecks, automatic fresh build-to-merge thread,
four passing tests, local merge 93167b4 and handoff 5fdec41. Working tree clean, all workers
finished, stage lock released. Seed approvals and two fixture-correction answers are
explicit synthetic test data, not maintainer demo acceptance. A source-checkpoint copy
is being used for a cold Claude read-only handoff audit and reverse target preparation.
