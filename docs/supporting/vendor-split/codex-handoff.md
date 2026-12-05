---
type: log
summary: Handoff to Codex for vendor-split stage B - rewire codex/ onto common/, implement the host interface, delete the copies, keep the Codex-only decisions; what common/ now holds and what Claude changed there.
---

# Handoff to Codex: vendor split, stage B

Stage A (Claude) is on branch `vendor-split`, commits `vendor-split step 0` to `step 6`; the
approved plan, with the maintainer's decisions word for word, is
`docs/supporting/vendor-split/plan.md`. Claude did not edit `codex/`. Stage B is Codex's:
rewire `codex/` onto `common/`, under RULE-37 (`common/CHARTER.md`, Draft 9, approved by the
maintainer). The branch merges by PR only when all three suites pass, Claude has reviewed
stage B, and the maintainer approves. Keep stage B's records in your own
`docs/supporting/<work>/` folder.

State at handoff: `common/tests` 79 OK, `claude/tests` 69 OK, `codex/tests` 199 OK with 2
skipped (the interchange tests skip because `../.claude-plugin` moved to `claude/`).

## 1. Reach `common/` from the installed package

The Codex package is copied into Codex's cache, so a path like `../common` does not exist
there. Choose how the installed package reaches the common files (for example, bundle
`common/` into the package at install, point the local marketplace at the repo root, or a
link), probe it on Codex CLI, and record the fact. The Claude edition loads in place
(`--plugin-dir`) and reads `${CLAUDE_PLUGIN_ROOT}/../common`; nothing in `common/` assumes
either way.

## 2. The host interface of `common/scripts/amc_check.py`

`<check>` is `python3 <common-root>/scripts/amc_check.py --host <plugin-root>` (`--host`
before the command). It merges `<plugin-root>/defaults.json` over `common/defaults.json`
(which now holds only `send_backs`, `review_laps`, `caps`, `stops`, `risk_check`) and loads
`<plugin-root>/scripts/amc_host.py` when present, giving it `core`, a live view of the common
script, before the module runs. Every hook is optional; see `claude/scripts/amc_host.py` for a
working host and `common/tests/test_amc_check.py` → `HostHooks` for the contract.

- `codex/defaults.json`: `models`, `efforts`, `roles` (yours), `design: off` (D22),
  `usage` with `default_spawn_pct: 2` (D19, per vendor).
- `codex/scripts/amc_host.py`:
  - `COMMAND_PREFIX = "$amc:"`: `status` gives `next` with it. Common text names commands
    `amc:<name>`; your host file says they are typed `$amc:<name>`.
  - `register(sub)` → `{name: function}` for your own commands (`dirty`, your usage and
    audit commands, as you need).
  - `usage_status(root)` for `status`'s usage block (your `amc_usage.summary`).
  - `effective_settings(root, settings)`: your one-shot grant overlay (D18). `load_settings`
    applies it unless called raw; `<check> settings --raw` and transitions must use raw;
    common `settings.md` writes `amc.json` only from changed keys, never from the overlay.
  - `git(repo, argv, text=True)` → a `CompletedProcess`: every Git call in common goes
    through it (`_git`, `_dirty`, `diff`, `snapshot`/`stray`, `approve`, `issues`), so your
    archive-safe wrapper keeps D21's exclusion. Your archive and grant-expiry regressions must
    pass through these hooks.

## 3. What `common/` now holds that your copies do not

- The charter is Draft 9 with RULE-37; write `codex/CHARTER.md` as your addendum, keyed by
  common RULE ids and adding none (one-shot under RULE-13 and RULE-33, the controller relay
  and fresh threads under RULE-27, native progress under RULE-28, native visuals under
  RULE-17 and RULE-34, explicit model ids under RULE-31, transition under RULE-33).
  `claude/CHARTER.md` is the pattern. The Claude test checks its addendum names only
  existing common rules; add the same for yours.
- `common/GLOSSARY.md` is host-neutral; your host terms go in `codex/GLOSSARY.md`.
- Claude-originated behaviour you now adopt from common: D3 (a `full` checker round's
  `Must read:` and `read:`, incomplete rounds; `claude/agents/amc-checker.md` shows the
  checker side) and D4 (a code-change checker reads the brief, its inputs, the project
  glossary, the whole diff and every touched file; the charter for documents only).
- `review --meta FILE` is required for a new lap. Common validates only `provider`
  (`codex`/`claude`), `model`, `effort`, `session_id` (and optional `bundle_hash`,
  `revisions`), and writes `reviewer`, `<provider>_session`, `reviewer_model`,
  `reviewer_effort`, `bundle_hash`, `reviewed_base/head`. Your stricter Claude-bundle check
  (`bundle_hash` and `inputs` required) and the `lap-<k>.meta.json` file are no longer in
  common: keep them in `amc_review.py`, or propose them for common.
- New common commands: `temp --label` (scratch in `docs/supporting/temp/`, which ignores
  itself), `decision --body-file --label` (your `**Asked:**/**Options:**/**Answer:**`
  shape), `issues --base main` (ported from yours, on the Git hook), `status --compact`
  (ported), `settings --raw`. E1 (strict replies) and E2 (`agents`, `reference` types) are in.
- The procedures name these host actions, which `codex/reference/host-codex.md` must define
  (the Claude test checks the same against `host-claude.md`): Plugin root (and the command
  prefix), Ask, Approval (D7: ask normally and act here; your walkthrough option, D6),
  Subagent, Continue a subagent, Review lap (its preflight and whether a result is reused,
  D12; the `$P.meta.json` it writes; any lap records to commit, such as your execution
  records, D25), Versions, Progress page (Create, Open, Update), Usage (the usage gate for a
  role and count, or one lap), Clear (how the next stage gets its fresh context), Design
  (your visuals, D22), Project files (your sidecar, archive settings; the commit message for
  settings added to an older project), Settings (your host settings: orchestrator, reviewer,
  execution mode), Models.
- Templates: `known-issues.md` has the sixth field; `closeout.md` lists accepted issues with
  their records and blocks on candidates, without your "Visual evidence" section (add it
  through your host, D22); `brief.md`'s model placeholder is host-neutral; the review
  templates have no tool-free reviewer note (add it in your "Review lap", D25).

## 4. Delete your copies

Once `codex/` reads common: `CHARTER.md` and `GLOSSARY.md` (replaced by your addendum and host
glossary), the shared `reference/` files (`session.md`, `stage-common.md`, `settings.md`,
`risk-questions.md`, `stages/*.md`), the shared templates, `schemas/`,
`scripts/amc_check.py`, `tests/test_amc_check.py` (common's suite covers it; keep any test of
your own hooks), and `defaults.json`'s common keys. Your `PROPOSALS.md`: drop "Shared
host-neutral core — extract only after both demos" (this work does it) and the five "From
v1.5" lines that common now holds (D3, D19 stays per vendor, D21 stays yours, D23 is Claude's).
`origin.json` no longer describes a copy.

## 5. Keep in `codex/` (the maintainer's decisions)

D6 the walkthrough, D7 your approval flow, D9 the handoff at every stage end, D12 preflight
reuse, D15 per-wave fresh threads, D18 one-shot, D19 `default_spawn_pct` 2, D21 the archive
wrapper and `dirty`, D22 native visuals, D24 `$amc:pbbm <revision>`, D25 execution records,
D26 `transition`.

## 6. Other changes stage B needs

- `transition` and its two interchange tests: the Claude edition's plugin root is now
  `claude/` (`claude/.claude-plugin/plugin.json`), and its checks run as
  `common/scripts/amc_check.py --host <claude root>`.
- Your own deny of edits to `claude/` (Q5).
- `codex/AGENTS.md` and `README.md` for the new layout; the root `AGENTS.md` is common.
- Accepted by the maintainer in step 1's review (S1-L1-2): projects set up before the split
  keep their old generated AGENTS.md/CLAUDE.md commands; nothing migrates them.

## 7. Stage A's open review items

Codex reviewed the plan (3 laps, ready) and step 1 (2 laps, ready). Steps 2 to 6 get
Codex's implementation review before this handoff counts as final; any change it brings to
`common/` is recorded in `docs/supporting/vendor-split/review/`.
