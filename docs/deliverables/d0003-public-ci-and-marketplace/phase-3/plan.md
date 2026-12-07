---
type: plan
summary: Phase 3 (marketplace) - author and a README in the plugin, the repo's marketplace file pointing at branch claude-package, tools/release_package.py building that package offline with git plumbing and proving it passes the directory profile, then the release re-check last (risk questions, CI's Claude Code pin, tool facts); plus its Codex brief; three decisions for the owner.
phase: 3
status: draft
ui: no
---

# Phase 3 plan: marketplace

## Approach

Phase marketplace (spec → `## Phases`): the release script that builds the package branch, the
marketplace file, the package passing the plugin directory's validation, then the release
re-check last, over the final content (spec → `### Marketplace`, `### Phases and Codex's half`).
Six briefs in three waves (rows 1-6 below are the briefs table's rows, in order); the re-check
is wave 3. Nothing is pushed, tagged or opened as a PR: the release script only writes a local
branch, and the owner pushes it at release (spec → `### Checks and merge`). Phase 2 left no open
candidate; its one known issue (Claude laps on the progress page) is not this phase's (phase-2
closeout → `## Known issues`).

### Lookups (2026-12-07, read-only, network allowed)

Scratch only in the folder `<check> temp --label package-lookup` made under
`docs/supporting/temp/`, with `TMPDIR` set to it.
1. **A marketplace can point at a branch: confirmed.** Docs
   (`curl https://code.claude.com/docs/en/plugins/marketplace-reference.md`, "Plugin sources"): a
   `github` plugin source takes `repo`, `ref`, `sha`; "`ref`: a branch or tag. Defaults to the
   repository's default branch"; a `github` source has no `path`, so the plugin sits at the
   branch's root. On Claude Code 2.1.337, `claude plugin validate <dir>` (and `--strict`, `--json`)
   on a scratch `.claude-plugin/marketplace.json` with source
   `{"source": "github", "repo": "chironmind/agents-of-mass-construction", "ref": "claude-package"}`
   exits 0, no errors or warnings; `"ref": 5` fails (`plugins.0.source: Invalid input`), but an
   unknown key (`"rev"` for `"ref"`) passes even with `--strict`: tests compare the source object
   exactly. The repo is `chironmind/agents-of-mass-construction`, public, default branch `main`
   (`gh repo view`, `git remote -v`). Top-level `name`, `owner` (`name` required) and `plugins` are
   required; validate warns without `description`; an entry with `version` while `plugin.json` sets
   one is warned; before install users see only the entry's own fields (marketplace reference →
   "Display fields").
2. **Directory profile on the package as built.** Scratch package: every tracked file of `claude/`
   at its root and of `common/` under `common/`, both `tests/` folders left out, plus `README.md`
   and `LICENSE` (no symlink, 60 files). `claude plugin validate <pkg> --profile directory`:
   - as-is: exit 0; manifest warning `author: No author information provided`; directory warning
     `ICON_MISSING` (`"blocking": false`); advice `This README has no line that installs "amc"
     from a marketplace`, suggesting `/plugin install amc --marketplace <owner>/<repo>`;
   - with `author` set and that install line in the README: exit 0, `manifest.errors` and
     `manifest.warnings` empty, `advice` empty, `directory.findings` codes exactly
     `["ICON_MISSING"]`, `directory.notes` empty;
   - `--strict`: exit 1 while `ICON_MISSING` stays;
   - without README and LICENSE inside the repo: still exit 0, with the note "README.md and
     LICENSE were taken from" the enclosing repo's root. With the folder its own git repo
     (`git init`), it exits 1 with `README_MISSING` and `LICENSE_MISSING`. So tests validate a
     clone of the package branch, whose own `.git` makes it the repo root the validator reads;
   - a symlink added inside the package still passed: tests assert tree modes themselves.
   - `python3 <pkg>/common/scripts/amc_check.py --host <pkg> settings --raw` exits 0: the check
     script finds both roots inside the package.
3. **Versions.** `claude --version` 2.1.337; `codex --version` codex-cli 0.174.0; git 2.43.0;
   Python 3.12.3. CI step "Install the CLIs" pins `@anthropic-ai/claude-code@2.1.333` and
   `@openai/codex@0.172.0`; the runner's git 2.56.1 is from the spec. `risk-questions.md` says
   `claude_code: 2.1.317`, `codex: 0.166.0`, `reviewed: 2026-11-03`.
4. **Git plumbing on a bare repo (2.43.0).** `hash-object -w`, `update-index --index-info` with
   `GIT_INDEX_FILE`, `write-tree`, `commit-tree`, `update-ref refs/heads/claude-package <new> ""`
   built a branch in `git init --bare`; `git clone --branch claude-package` of it gave the files.
   `commit-tree` with `commit.gpgsign=true` and `gpg.program=false` still exited 0: it does not
   sign by config here. The owner's global config has `commit.gpgsign=true`.
5. **Searches** (`git grep`). No tracked symlink or submodule (`git ls-files -s`, no
   `120000`/`160000`). `${CLAUDE_PLUGIN_ROOT}/../common`: the 8 `claude/skills/*/SKILL.md`,
   `claude/reference/host-claude.md` → "Plugin root", `claude/AGENTS.md` → "Verified tool
   facts"; pinned by `claude/tests/test_host_layer.py` `EntryPoints` (main keeps it).
   "Marketplace distribution is not in v1": only `claude/AGENTS.md` → "Commands" and its
   2026-11-06 tool fact. `--plugin-dir <plugin root>` as a restart hint:
   `claude/reference/host-claude.md` "Clear", `claude/reference/host-claude-stops.md` "Approve
   form", `claude/templates/project-claude.md`, `claude/GLOSSARY.md` "plugin root"; no test pins
   them. The tool-facts dates are pinned by `test_host_layer.py`
   `test_the_tool_facts_name_the_reviewer` ("Checked 2026-11-01", "Checked 2026-11-02",
   "Checked 2026-12-07"). `risk-questions.md` keys are pinned by `common/tests/test_amc_check.py`
   `RisksReport`; no test reads its values or CI's pin. No `codex/tests` file reads
   `risk-questions.md`, the root `.claude-plugin/` or `tools/`.

### The package and its branch (rows 1, 3)

- **Branch** `claude-package`. **Marketplace** name `amc`, so users type
  `/plugin marketplace add chironmind/agents-of-mass-construction` then `/plugin install amc@amc`,
  or in one step `/plugin install amc --marketplace chironmind/agents-of-mass-construction`
  (`claude plugin install --help`; validator advice: works from 2.1.275).
- **Contents** (tree of the `--from` commit, never the working tree): every blob under `claude/`
  at the package root and under `common/` as `common/`, except `claude/tests/` and
  `common/tests/`, plus `LICENSE`. The package's README is `claude/README.md` (row 1): the root
  `README.md` describes both editions and a clone. Modes kept; any `120000` or `160000` entry in
  the result fails the tests (spec → `## Constraints`, the directory's checklist; lookup 2: the
  validator misses symlinks). No guard code for them: none exist (lookup 5).
- **One rewrite:** in `skills/*/SKILL.md` only, `${CLAUDE_PLUGIN_ROOT}/../common` becomes
  `${CLAUDE_PLUGIN_ROOT}/common`, since a marketplace copy has nothing beside it (B116 → "What is
  known"). Main keeps `../common` (spec → `## Constraints`, one copy). Every other file is
  byte-identical to its source.
- **Commit by plumbing** (lookup 4), so it works on a bare repo and avoids porcelain that differs
  between 2.43.0 and 2.56.1: a temporary index inside the repo's git dir (removed after), parent
  = the branch's tip when it exists, `update-ref` with the old value, message
  `package: <from> <full source sha>`. `-S` is passed when `git config --bool commit.gpgsign` is
  true, so the package commit is signed as the owner's other commits are (lookup 4: not otherwise).
- **CLI:** `python3 tools/release_package.py --from <ref>` in the repo it is run in; prints the new
  commit and the push command `git push origin claude-package`. It never pushes, fetches or tags.
- **Versions reach users only when `version` changes** (`host-marketplace.md` → "Release a new
  version", read 2026-12-07); a release bumps `claude/.claude-plugin/plugin.json` `version` by
  hand, said in `AGENTS.md` (row 4). No script check: no incident yet.

### Tests that prove it (rows 2, 3)

Fixture repos as `claude/tests/test_usage.py` makes them: `init -q -b main`, repo-local
`user.name`, `user.email`, `commit.gpgsign false`; nothing parses porcelain output or relies on
`init.defaultBranch`. The validator tests use `claude` on `PATH` (installed in CI).
- Row 3, fixture: a source repo with a small `claude/` (one skill with the `../common` lines, a
  `tests/` file, an executable script), `common/` (with `tests/`), `LICENSE`, `README.md`,
  `codex/`, `docs/`; bare clone with an `origin` remote to a second bare repo. Assert: the tree's
  paths equal the mapped `git ls-tree -r` of the source minus `tests/`, `README.md`, `codex/`,
  `docs/`; modes kept; the SKILL.md rewrite and no other change; first run a root commit, second
  run its child; the message; `origin`'s refs unchanged; with `commit.gpgsign=true` and
  `gpg.program=false` the script exits non-zero and the branch is unchanged.
- Row 3, real content: the working tree's tracked `claude/`, `common/`, `README.md`, `LICENSE`
  copied into a fixture repo and committed; script run in its bare clone; `git clone --branch
  claude-package` into the test's temp folder; there `claude plugin validate <clone> --profile
  directory --json` exits 0 with lookup 2's second outcome (findings per decision 1),
  `provides.skills` 8 and `provides.agents` 6; no tree mode `120000`/`160000`;
  `amc_check.py --host <clone> settings --raw` from the clone exits 0; the script's branch name
  equals the marketplace file's `ref`.
- Row 2: `.claude-plugin/marketplace.json` parsed: `name` `amc`, `owner.name` the `LICENSE`
  copyright holder, one entry whose `name` equals `claude/.claude-plugin/plugin.json`'s `name`,
  `source` exactly `{"source": "github", "repo": "chironmind/agents-of-mass-construction",
  "ref": "claude-package"}`, `description` equal to `plugin.json`'s, no `version`; `claude plugin
  validate .claude-plugin/marketplace.json --strict` exits 0; the root README has both install
  lines.

### The release re-check (rows 5, 6, wave 3)

For Claude Code 2.1.337 and Codex CLI 0.174.0 (lookup 3); a builder seeing another version
installed stops and reports it. `claude/AGENTS.md` → "At each new Claude Code or Codex release":
- Row 5: `risk-questions.md` frontmatter to those versions and the build date; each question read
  for problems newly known or fixed, a change only with its reason. CI step "Install the CLIs":
  `@anthropic-ai/claude-code@2.1.337` (spec → `### Marketplace`); Codex's pin is not named there.
  A `RisksReport` test: the questions' `claude_code` equals CI's Claude Code pin.
- Row 6: "Verified tool facts" re-checked as decision 2 says; each dated heading gains
  `Re-checked <date> with Claude Code 2.1.337 and Codex CLI 0.174.0`, a fact that no longer holds
  is rewritten, the 2026-11-06 fact's "not in v1" goes; a new dated block holds lookups 1, 2 and
  4's facts (`ref`; the repo-root README fallback; symlinks not flagged; unknown source keys pass
  `--strict`; `commit-tree` ignoring `commit.gpgsign` on 2.43.0). Step 3's simplifications found
  go to `docs/PROPOSALS.md`, one line each. `test_the_tool_facts_name_the_reviewer` follows the
  headings.

### Decisions for the owner (plan stop)

1. **Icon.** Facts (lookup 2's fix text, 2.1.337): `ICON_MISSING` is a warning, not blocking;
   only `--strict` fails on it. An icon is a square PNG or JPEG, 512 to 2048 px, under 2 MB, at
   `claude/.claude-plugin/icon.png` or named by `icon`; "That file may become the listing icon
   only once: the first time the plugin is saved or submitted in the developer portal." The repo
   has no image. Needs you: it is a brand image, and it is fixed at your first submission.
   - No icon now (recommended): you can add one by hand before you submit. Row 1 adds none; row 3
     asserts findings exactly `["ICON_MISSING"]`.
   - You give a PNG by path at the stop: row 1 copies it to `claude/.claude-plugin/icon.png` and
     tests its PNG header (square, 512 to 2048 px) and size; row 3 asserts no findings and
     `--strict` exit 0.
2. **Tool facts a builder cannot probe.** Remote Control on the phone, plan mode's clear-context
   approval, Artifacts and the design artifact need you at the screen; `codex exec` facts use
   Codex's weekly window (97% at phase 2's wave-3 stop, resets 10 December).
   - Recommended: row 6 re-checks by docs, binary strings, `plugin details`, git, `claude -p` in a
     scratch repo under its temp folder, and one small `codex exec --json -s read-only
     --output-schema` probe after the usage gate; the on-screen facts keep their dates, marked
     `Not re-checked at 2.1.337: needs the owner's session`.
   - Or you run the on-screen probes at the wave-2 stop and paste the results; row 6 records them.
3. **Texts that assume `--plugin-dir`** (lookup 5): a marketplace user is told to "restart with
   `claude --plugin-dir <plugin root>`", a route they did not use (its effect on an installed
   copy not probed); the spec names no such text.
   - Recommended: row 4 also rewords them for both routes: `host-claude.md` "Clear",
     `host-claude-stops.md` "Approve form", `project-claude.md` (its load line and summary) and the
     Claude glossary's "plugin root"; a `test_host_layer.py` test asserts both routes are named.
   - Or leave them: row 4 changes only "Plugin root" and `AGENTS.md`.

### Not in this phase

Submitting to the directory, pushing anything, the tag (spec → `## Non-goals`); CI's Codex pin
(0.172.0, installed 0.174.0: the spec names only Claude Code's); a version check in the script.

### Codex brief

`phase-3/codex-brief.md`, written with the briefs, outside the table, in phase 2's shape: `type:
brief`, wave 1, a Codex model and effort from its model list, files under `codex/` only, a
`codex/tests` command requiring its new class by name; Claude edits nothing in `codex/`. It covers
Codex's own marketplace package and whatever Codex's directory requires (spec → `### Phases and
Codex's half`):
- In place, kept: `codex/scripts/amc_package.py` builds `codex/.package/amc` (git-ignored) with
  the shared runtime and a hash manifest; `codex/.agents/plugins/marketplace.json` (`amc-local`)
  lists it as a local source; install is from a clone (`codex/README.md` → "Install locally").
- Missing: a package a remote marketplace fetches, committed where the public repo serves it, on
  a branch of its own (never `claude-package`), and a marketplace found by `codex plugin
  marketplace add chironmind/agents-of-mass-construction`; codex-cli 0.174.0 takes "a local path,
  owner/repo[@ref], HTTPS Git URL, or SSH Git URL", `--ref` and `--sparse` (`--help`, 2026-12-07).
  Where and how it is built at release is Codex's to settle.
- Missing: Codex looks up whether OpenAI's plugin directory exists and what it requires, with
  read-only commands, and meets it in `codex/plugin.json` (today `$schema`, name, version,
  description), or records that there is none.
- Not Codex's: `claude-package`, the root `.claude-plugin/marketplace.json`,
  `tools/release_package.py`. Root `AGENTS.md` or `README.md` wording it needs goes to the
  maintainer.
Breakage is separate: the Codex suite runs on the phase branch before the merge question (spec →
`## Checks`); rows 5 and 6 change common files no Codex test reads (lookup 5).

## Waves

### Wave 1

Rows 1 and 2: the manifest and plugin README, and the marketplace file. Independent: row 2's test
reads `plugin.json`'s `name` and `description`, which row 1 leaves as they are; no shared file.

### Wave 2

Rows 3 and 4. Row 3's real-content test needs row 1's `author` and README and row 2's `ref`.
Row 4 names the script and branch the plan fixes; no shared file with row 3.

### Wave 3

Rows 5 and 6, the release re-check, over waves 1 and 2's content. Each asserts the versions this
plan fixes, not the other's file; no shared file.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | plugin manifest and readme | `claude/.claude-plugin/plugin.json` (`author`: `name` as `LICENSE`'s copyright line, `url` `https://github.com/chironmind`), `claude/README.md` (new: 40 words or more, the one-step install line, the commands, Codex as reviewer, the licence), `claude/AGENTS.md` (Layout row for `README.md`; "Commands"' "not in v1" sentence replaced by what `--profile directory` reports now), `claude/tests/test_host_layer.py` (new class: those fields and README facts); with decision 1's second answer, `claude/.claude-plugin/icon.png` |
| 1 | marketplace file | `.claude-plugin/marketplace.json` (new: `name` `amc`, `owner`, `description`, the one entry), `README.md` ("Claude Code edition": both marketplace install lines before the clone route), `tools/test_marketplace.py` (new) |
| 2 | release script | `tools/release_package.py` (new), `tools/test_release_package.py` (new) |
| 2 | install route texts | `AGENTS.md` (Areas `tools/` row; "How an edition reaches `common/`"; "Branches and releases": bump `version`, `git fetch`, `python3 tools/release_package.py --from origin/release`, `git push origin claude-package`; Commands), `claude/reference/host-claude.md` ("Plugin root": `../common` in place, `common` in the package), `claude/tests/test_host_layer.py`; with decision 3's first answer also `claude/reference/host-claude-stops.md`, `claude/templates/project-claude.md`, `claude/GLOSSARY.md` |
| 3 | risk questions and ci pin | `common/reference/risk-questions.md`, `.github/workflows/ci.yml`, `common/tests/test_amc_check.py` |
| 3 | tool facts re check | `claude/AGENTS.md`, `claude/tests/test_host_layer.py`, `docs/PROPOSALS.md` |
