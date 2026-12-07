---
type: brief
summary: Add the repo's marketplace file pointing at branch claude-package, put both marketplace install lines in the root README before the clone route, and a tools test that pins the file's exact content and validates it.
phase: 3
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [.claude-plugin/marketplace.json, README.md, tools/test_marketplace.py]
test: "cd tools && python3 -m unittest test_marketplace.MarketplaceFileTest"
status: approved
---

# marketplace-file

## Task

Create `.claude-plugin/marketplace.json` and edit the root `README.md` so the Claude Code edition
installs from the marketplace; write `tools/test_marketplace.py` first, see it fail, then build.

## Context

- Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md` → `### The package and
  its branch` (branch `claude-package`, marketplace name `amc`, both install commands), `### Tests
  that prove it` (Row 2), `### Lookups` item 1 (source object; an unknown key such as `rev` passes
  even `--strict`, so compare the source object exactly). Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md`
  → `### Marketplace`. Terms: `docs/GLOSSARY.md` → "marketplace file", "package branch".
- `.claude-plugin/` does not exist at the repo root yet; `tools/` holds `backlog.py`,
  `leak-check.sh`, `test_backlog.py`, `test_leak_grep.py`. No `__init__.py`. Tests are run by
  `python3 -m unittest discover -s tools` (spec → `checks`; CI step "Tools tests"), from the repo
  root. Layout to copy: `tools/test_leak_grep.py` lines 1-40 (module docstring citing its plan,
  `unittest.TestCase`, `Path(__file__).resolve()`). No test here needs a temp folder; none
  writes under `/tmp`.
- File content (exact), indented 2 spaces:
  `name` `amc`; `owner` `{"name": "ChironMind"}` (the copyright holder, `LICENSE` line 3);
  `description` equal to `claude/.claude-plugin/plugin.json`'s `description` (line 4, copy it; the
  other wave-1 brief leaves it unchanged); `plugins`: one entry with `name` `amc` (equal to
  `plugin.json`'s `name`), the same `description`, `source`
  `{"source": "github", "repo": "chironmind/agents-of-mass-construction", "ref": "claude-package"}`;
  no `version` anywhere (plan: the version lives in `plugin.json`; the entry's would be warned).
- `README.md` lines 22-40, `## Claude Code edition`: line 24-29 is the clone route (`Clone
  https://github.com/chironmind/agents-of-mass-construction` and `claude --plugin-dir <path>/claude`
  at line 28). Insert before it, in that section, both marketplace routes, each as a code line:
  `/plugin marketplace add chironmind/agents-of-mass-construction` then `/plugin install amc@amc`;
  and the one-step `/plugin install amc --marketplace chironmind/agents-of-mass-construction`.
  Keep the clone route after them, labelled as the local-copy route; keep the command list
  (lines 31-40) and every other section. Plain text, terse; no personal data (`bash tools/leak-check.sh`).
- Do not create the branch, the release script or `claude/README.md`; do not touch `codex/`.

## Tests that pin this behaviour

none (searched `git grep` for `marketplace.json`, `plugin marketplace`, `README.md` in test files:
no test reads the root README or a root marketplace file; `codex/tests` hits are fixtures).

## New names

- `.claude-plugin/marketplace.json`: the repo's marketplace file.
- `tools/test_marketplace.py`: class `MarketplaceFileTest`, in these tests (each fails now, as the file is absent):
  - `test_marketplace_file_content`: parse the JSON; `name` == `amc`; `owner.name` == the text after
    `Copyright (c) <year> ` on `LICENSE`'s copyright line; `len(plugins)` == 1; entry `name` and
    `description` == `claude/.claude-plugin/plugin.json`'s, and top-level `description` present;
    entry `source` == `{"source": "github", "repo": "chironmind/agents-of-mass-construction", "ref": "claude-package"}`
    (dict equality); no `version` key in the entry or top level. Expected values are the plan's literals,
    `LICENSE` and `plugin.json`, never the new file. Fails now: `FileNotFoundError`.
  - `test_validate_strict`: `claude plugin validate .claude-plugin/marketplace.json --strict` run with
    `cwd` the repo root (from `Path(__file__)`, as the `test` runs from `tools`) exits 0 (plan lookup 1; `claude` on `PATH`; do not skip when missing). Fails now: exit 1, file absent.
  - `test_readme_install_lines`: README split into lines, whitespace collapsed within each line only
    (newlines kept: `re.sub(r"\s+", " ", line).strip()` per line; the index of each match is its line number); inside the `## Claude Code edition`
    section (up to `## Codex edition`) each of `/plugin marketplace add chironmind/agents-of-mass-construction`,
    `/plugin install amc@amc` and `/plugin install amc --marketplace chironmind/agents-of-mass-construction`
    is found as a whole line (anchored with `^...$` per line, not a substring of another), and each index
    is before that of `claude --plugin-dir`. Fails now: the lines are absent.
