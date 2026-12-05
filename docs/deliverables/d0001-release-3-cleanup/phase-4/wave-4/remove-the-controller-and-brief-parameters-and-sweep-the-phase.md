---
type: brief
summary: Remove Context.branch's brief parameter and the controller and controller_pid parameters of Lifecycle.boundary and start in common/scripts/amc_context.py, then run the phase's leftover sweep S1 to S5 over the whole tree.
phase: 4
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/drop-the-controller-lock-from-the-deliverable-start, wave-3/remove-the-codex-only-review-code-from-the-check-script]
files: [common/scripts/amc_context.py]
test: "mkdir -p ~/Projects/amc-probes/remove-the-controller-and-brief-parameters-and-sweep-the-phase && export TMPDIR=~/Projects/amc-probes/remove-the-controller-and-brief-parameters-and-sweep-the-phase PYTHONDONTWRITEBYTECODE=1 && python3 -I -c \"import sys,inspect; sys.path.insert(0,'common/scripts'); import amc_context as m; assert list(inspect.signature(m.Context.branch).parameters)==['self','number']; assert list(inspect.signature(m.Lifecycle.start).parameters)==['self','title','slug','idea']; assert list(inspect.signature(m.Lifecycle.boundary).parameters)==['self','context']\" && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && ! git grep -q -E \"\\b(check|core|amc_core)\\.(immutable_review_text|_immutable_review_data|validate_review_scope|validate_review_session|review_policy)\\b|import .*\\breview_policy\\b|'placeholder'\\)|controller=True|controller_pid\" -- codex && python3 -m unittest discover -s codex/tests; rc=$?; rm -rf ~/Projects/amc-probes/remove-the-controller-and-brief-parameters-and-sweep-the-phase; exit $rc"
status: merged
---

# Remove the controller and brief parameters and sweep the phase

## Task

In `common/scripts/amc_context.py`, drop `Context.branch`'s `brief` parameter and the `controller` parameter (with the `controller_pid` it sets) of `Lifecycle.boundary` and `Lifecycle.start`. Then run the phase's leftover searches S1 to S5 over the whole tree and report every hit outside the allowed lines in `unsettled:` (only S3 is proved by `test`).

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md` → `## Waves`, "Wave 4", row 5; `## Approach` → "The controller lock", "Leftover check", "Checks". Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Constraints` (Codex in step), `## Decisions`, "Reviewer". Line numbers below are at `861aafe4` before row 2 (wave 1) merged; row 2 shifts them. Recheck with `git grep -n -E "controller|brief" -- common/scripts/amc_context.py`.

- Start condition: this brief builds only after rows 2 and 4 and Codex's change have merged to `amc/d0001/phase-4`. Check first: `git log --oneline -- codex` shows a Codex commit after row 3's merge; `git grep -n -E "controller=True|'placeholder'\)" -- codex` returns nothing. If either fails, edit nothing and report it in `unsettled:`.
- Edit `common/scripts/amc_context.py` only (never `codex/`):
  - `Context.branch(self, number, brief=None)` (`:113-120`) becomes `branch(self, number)`: call `self.phase(number)`, compute `prefix` as now, `return f'{prefix}/phase-{number}'`. The `brief` branch and its 'Invalid brief slug' refusal go.
  - `Lifecycle.boundary(self, context, controller=False)` (`:250`) becomes `boundary(self, context)`: the `if controller: value['controller_pid'] = os.getpid()` line (`:256`) goes, and `import os` with it if nothing else in the method uses it.
  - `Lifecycle.start(self, title, slug, idea, controller=False)` (`:292`) becomes `start(self, title, slug, idea)`: `self.locked()` (row 2 already dropped `locked`'s parameter), `self.boundary(current)` (`:316`).
  - Delete any import or name left without a use (`re` stays: `:14`, `:43`). Change nothing else: `Lifecycle`, `locked`'s run lock, `recover`, `resolve_boundary`, `context --boundary` and the boundary hooks stay for phase 5.
- Callers: no test passes `brief=` or `controller=` (`grep -rn -E "controller=|brief=|\.branch\(" common/tests claude/tests`: only `common/tests/test_deliverables.py:80`, `branch(1)`). `common/scripts/amc_check.py:1136` calls `context.branch(n)`. Codex's `amc_run.py:709` and `:65` stopped passing both in Codex's change, so the Codex suite passes.
- Brief branches are named `amc/d0001/brief/phase-<N>/<slug>` by the build stage's own `git worktree add` (`common/reference/stages/build.md`), not by `branch(brief=)`; nothing else reads that form from this method.
- No new test (no test passes either parameter). `test` asserts the three signatures with `inspect`, then runs the four checks, `claude plugin validate`, and the Codex suite with `PYTHONDONTWRITEBYTECODE=1`; it writes nothing under `codex/`. `TMPDIR` is a folder under `~/Projects/amc-probes/`, outside the worktree (`.git/amc-worktrees/`); `test` removes it.
- S3 is also a check in `test` (`! git grep -q ...`, expected nothing), so a hit fails `test`. S1, S2, S4 and S5 are not proved by `test`: their allowed hits include row 4's new tests, which are not known yet, and Codex-plan lines that must be judged. Report their result in `unsettled:`.
- Last step, the leftover check, after the suites. `A` = `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`. Run each as one `git grep` line:
  - S1: `git grep -n -w -E "amc_review_policy|review_policy|validate_receipt|policy_hash|immutable_review_text|_immutable_review_data|validate_review_scope|validate_review_session|review_fallback|controller_pid|record_bytes|record_sha256|requested_binding|forbidden_sessions|policy_config|usage_snapshot|bundle_hash|review_scope|review_session|reviewed_base|reviewed_head|review_route|preferred_reviewer|review_subject|review_lap_limit" -- A`. Allowed: row 4's new tests (they name removed keys to show them ignored or gone) and `docs/GLOSSARY.md:14`. Anything else, `amc_context.py` included, is yours or goes in `unsettled:`.
  - S2: `git grep -n -i -E "fallback|continuation|continued review|retained|receipt|same-vendor|same-provider|switch providers|vendor switch|\bnative\b" -- A`. Allowed, 13 lines in 10 files (numbers may shift, the lines may not change): `AGENTS.md:227` (phase 5's); `claude/AGENTS.md:197`; `claude/CHARTER.md:17`; `claude/GLOSSARY.md:10`; `claude/reference/host-claude.md:78`; `claude/tests/test_host_layer.py:196, 215`; `common/tests/test_common_layer.py`, the `"continued reviewer session"` entry of the `gone` tuple in `TemplatesFollowReviewRules.test_review_templates` (wave 1's, kept as it is); `common/tests/test_deliverables.py:156, 159, 238` (phase 5's); `tools/backlog.py:232`; `docs/GLOSSARY.md:14`; plus row 4's new tests.
  - S3: `git grep -n -E "\b(check|core|amc_core)\.(immutable_review_text|_immutable_review_data|validate_review_scope|validate_review_session|review_policy)\b|import .*\breview_policy\b|'placeholder'\)|controller=True|controller_pid" -- codex`. Expected: nothing.
  - S4: `git grep -n review_fallback -- codex`. Expected: only lines that read Codex's own setting, each named in Codex's plan.
  - S5: `git grep -n -E "\b(check|core|amc_core)\.(validate_meta|read_open_findings)\b|import .*\bvalidate_meta\b" -- codex`. Expected: none in `codex/tests`; in `codex/scripts` only lines Codex's plan names, each after a Codex-owned check.
- A hit outside this brief's file, or a Codex hit Codex's plan does not name, is not yours to fix: report it in `unsettled:` with path and line. Never edit `codex/`.

## Tests that pin this behaviour

none (`common/tests/test_deliverables.py:80` calls `branch(1)`, which keeps passing; no test passes `brief=` or `controller=`, `grep -rn -E "controller=|brief=|\.branch\(" common/tests claude/tests`).

## New names

none
