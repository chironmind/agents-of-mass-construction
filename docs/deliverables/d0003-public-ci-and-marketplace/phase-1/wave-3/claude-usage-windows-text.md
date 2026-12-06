---
type: brief
summary: Text for Claude's usage windows being unknown: host-claude.md "Usage" rewritten with a once-per-run notice, session.md step 3 trimmed, the status-line mentions removed from claude/AGENTS.md, claude/GLOSSARY.md and CLAUDE.md, the B38 known issue removed.
phase: 1
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/test-temp-folder-in-project, wave-2/claude-usage-windows-unknown]
files: [claude/reference/host-claude.md, claude/AGENTS.md, claude/GLOSSARY.md, common/reference/session.md, CLAUDE.md, docs/KNOWN-ISSUES.md]
test: "python3 -c 'import re,sys\nn=lambda s:re.sub(r\"\\s+\",\" \",s)\nr=lambda p:open(p).read()\nu=n(r(\"claude/reference/host-claude.md\").split(\"\\n## Usage\\n\")[1].split(\"\\n## \")[0])\na=r(\"claude/AGENTS.md\")\nlay=a[a.index(\"\\n## Layout\"):].split(\"\\n## \")[1]\ns=n(r(\"common/reference/session.md\"))\nok=[\"--install\" not in u,\"5-hour and weekly windows are unknown\" in u,\"once per run\" in u,\"amc_statusline.py\" in u,\"no longer\" in u,\"statusLine\" in u,\"deleting that\" in u,\"amc-usage.json\" in u,\"AMC changes neither\" in u,\"only that one key\" in u,\"say nothing\" in u,\"usage.default_lap_pct\" in u,\"default_spawn_pct\" not in u,\"its own ledger and Codex\" in u,\"session files under `~/.codex/sessions/`\" in u,\"status-line snapshot\" not in u,\"amc_statusline\" not in lay,\"amc_statusline\" not in r(\"claude/GLOSSARY.md\"),\"vendor split\" not in s,\"it is idempotent\" in s,\"status line at this checkout\" not in r(\"CLAUDE.md\"),\"B38\" not in r(\"docs/KNOWN-ISSUES.md\")]\nprint(ok)\nsys.exit(0 if all(ok) else 1)' && T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && TMPDIR=\"$T\" python3 -m unittest discover -s common/tests && TMPDIR=\"$T\" python3 -m unittest discover -s claude/tests && TMPDIR=\"$T\" python3 -m unittest discover -s tools && python3 tools/backlog.py check"
status: approved
---

# claude-usage-windows-text

## Task

After `claude-usage-windows-unknown` (merged first), make the text say Claude's 5-hour and weekly windows are unknown and nothing is written to the user's Claude Code settings. Rewrite `claude/reference/host-claude.md` → "Usage"; trim `common/reference/session.md` → "Setup" step 3; delete the status-line mentions in `claude/AGENTS.md` → "Layout", `claude/GLOSSARY.md` and `CLAUDE.md`; remove the B38 entry from `docs/KNOWN-ISSUES.md`. Edit no other file: the charters and addenda are the maintainer's (plan → `### Wording for the maintainer`), `claude/AGENTS.md` → "Verified tool facts" → "The status line" stays (a Claude Code fact).

## Context

The plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows` row 9, `### Lines that stay`. After the earlier brief: `claude/scripts/amc_statusline.py` and its test are gone; `budget --role R --count N` prints `unknown: claude_five_hour (not read); claude_weekly (not read)`, exit 0; `claude_five_hour_max`, `claude_weekly_max`, `default_spawn_pct` are dropped from `claude/defaults.json`.

- `claude/reference/host-claude.md:107-128` (`## Usage`):
  - :108-117 the status-line bullet with `--install` and its `installed`/`present`/`updated`/`other`/`FAIL` sub-bullets: replace with one bullet: Claude's 5-hour and weekly windows are unknown; AMC reads and writes nothing for them and changes nothing in `~/.claude`.
  - Add the notice, once per run (the first time the usage gate runs in a run): when `~/.claude/settings.json`'s `statusLine` command names `amc_statusline.py`, tell the user once that AMC no longer uses it, and that deleting that `statusLine` key and `~/.claude/amc-usage.json` removes it; AMC changes neither. Read only that one key of that file; if the file or key is missing or unreadable, say nothing. The words `no longer`, `statusLine` and `amc-usage.json` appear in it.
  - :118-125 usage gate bullet: keep; replace "the settings' `usage.default_spawn_pct` or `default_lap_pct`" (:123) with "the settings' `usage.default_lap_pct`". Leave `unknown …` as is.
  - :126-128: `<check> budget` reads "its own ledger and Codex's session files under `~/.codex/sessions/`", no status-line snapshot. Keep the `usage` token-report sentence.
  - Do not change the `## Usage` heading (claude/tests/test_host_layer.py:50 lists it).
- `common/reference/session.md:59-60` ("Setup" step 3): drop "it repairs a setup whose script moved (the vendor split, 2026-11-06)"; keep "Set up usage as `<host>` → "Usage" says, before anything runs the usage gate: it is idempotent." Name no `.claude/` path or `CLAUDE.md`: common/tests/test_common_layer.py:17-23 forbids host-only tokens in `common/reference/`. Leave "Project setup" step 2 (:78): Codex's "Usage" still sets up its sidecar.
- `claude/AGENTS.md:36`: delete the `claude/scripts/amc_statusline.py` row of "Layout" (`## Layout` :14). claude/tests/test_host_layer.py:263-268 only needs `scripts/amc_host.py` and `` `codex-meta` `` there.
- `claude/GLOSSARY.md:15`: delete the **status line** row.
- `CLAUDE.md:23`: delete the bullet "A trial points the user's status line at this checkout until the next run from the release."
- `docs/KNOWN-ISSUES.md:14`: delete the B38 line (its fix is the status-line removal). Keep the blank-line layout; the file keeps its other entries. `python3 tools/backlog.py check` must still pass.
- Leftover check (`docs/GLOSSARY.md` → "leftover check") over `common claude codex tools docs AGENTS.md CLAUDE.md` for `amc_statusline`, `amc-usage.json`, `AMC_CLAUDE_USAGE`, `SNAPSHOT_MAX_AGE`, `statusLine`, `status line`, `status-line`, `claude_five_hour_max`, `claude_weekly_max`, `default_spawn_pct`: it may return only the plan's `### Lines that stay`: the new host-claude.md "Usage" notice; claude/tests/test_usage.py, whose tests assert `AMC_CLAUDE_USAGE`, `amc-usage.json` and `amc_statusline.py` gone (row 1's, kept); claude/AGENTS.md "Verified tool facts" → "The status line"; `docs/BACKLOG.md` B16 → "What is known", B84 → "What is known" and "What is still missing"; `docs/deliverables/` records; claude/CHARTER.md RULE-30 (maintainer's edit); the shared key list (common/scripts/amc_check.py:202-203, common/tests/fixture_host/defaults.json:5-6, common/tests/test_amc_check.py:1387, :1401) and Codex's usage gate (codex/defaults.json:22-25, codex/scripts/amc_usage.py:334-340); codex/reference/host-codex.md:207, :387 ("no status-line hooks", true as is). Anything else: fix it if it is in `files`, else name it in your report.
- The `test` collapses whitespace (wrapped lines are fine) and asserts these exact strings, so write them as quoted:
  - in "Usage": `5-hour and weekly windows are unknown`, `once per run`, `amc_statusline.py`, `no longer`, `statusLine`, `deleting that`, `amc-usage.json`, `AMC changes neither`, `only that one key`, `say nothing`, `usage.default_lap_pct`, `its own ledger and Codex`, ``session files under `~/.codex/sessions/` ``; and not `--install`, `default_spawn_pct`, `status-line snapshot`.
  - `common/reference/session.md`: keeps `it is idempotent`; not `vendor split`.
  - `claude/AGENTS.md` "Layout" and `claude/GLOSSARY.md`: no `amc_statusline`. `CLAUDE.md`: no `status line at this checkout`. `docs/KNOWN-ISSUES.md`: no `B38`.
- Run every suite with `TMPDIR` set to a `<check> temp` folder (test command below); write nothing under `/tmp`.
- Run the `checks` of the spec (`docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → frontmatter `checks`) after the test.

## Tests that pin this behaviour

none (`git grep` of the names over `claude/tests common/tests tools`: only the deleted `claude/tests/test_amc_statusline.py` and `claude/tests/test_usage.py:516`, both the earlier brief's). The proving test is the `python3 -c` check in `test`: it fails before this change (host-claude.md has `--install`, the notice is absent) and its expected values come from the plan's row 9, not from the files.

## New names

none
