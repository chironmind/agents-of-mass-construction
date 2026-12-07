---
type: plan
summary: Phase 3 (marketplace) - author, README and the owner's icon in the plugin, the repo's marketplace file pointing at branch claude-package, tools/release_package.py building that package offline with git plumbing and proving it passes the directory profile, install texts for both routes with project files naming no versioned plugin folder, then the release re-check last (risk questions, CI's Claude Code and Codex pins, tool facts); plus its Codex brief; the owner's six decisions applied.
phase: 3
status: approved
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
closeout → `## Known issues`). The owner's answers of 2026-12-07 add the C7 fix, CI's Codex pin,
the icon and the install texts ("Decisions (the owner, 2026-12-07)").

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
   `risk-questions.md`, the root `.claude-plugin/` or `tools/`. C7: only `session.md` → "Project
   setup" step 5 writes the roots, into `claude/templates/project-agents.md`'s status line and
   `project-claude.md`'s summary and load line; no test pins them or step 5's words.
   `codex/tests/test_host_layer.py` needs each `common/reference` `<host>` → heading in
   `host-codex.md` ("Project files" is there).
6. **Versions, plugin cache (`curl`).** `https://code.claude.com/docs/en/plugins/publish.md` →
   "Release a new version" (with `version` set, "increment it and push") and "Prepare your plugin
   for release" step 2 (unchanged, "users keep the old copy"); `plugin.json` has `0.1.0`.
   `https://code.claude.com/docs/en/plugins/loading.md` → "Find plugins on disk": a copy in
   `cache/<marketplace>/<plugin>/<version>/`, "a plugin's root path changes with every version";
   "Cleanup of previous versions": the old one removed 14 days after an update. 2.1.337's
   `claude plugin list --json` gives each install's `installPath`, that folder (read here).
7. **Icon (2.1.337).** Lookup 2's scratch package, own git repo, with `author`, a 40-word README
   with the install line and a generated 512 px PNG at `.claude-plugin/icon.png`, no `icon` field:
   `--profile directory --json` exit 0, `findings` and `advice` empty; `--strict` exit 0. A 400 px
   PNG drew no finding either. A 38-word README: `README_TRIVIAL`, blocking, exit 1.
8. **Commit identity (git 2.43.0; risk report → `## 4. Missing tools`).** `git clone --bare` of a
   repo with repo-local `user.name`/`user.email` has neither. With `HOME` an empty folder,
   `GIT_CONFIG_GLOBAL=/dev/null`, `LC_ALL=C`, no `EMAIL`/`GIT_AUTHOR_*`/`GIT_COMMITTER_*`:
   `commit-tree` in a bare repo with repo-local identity exits 0; without it, 128 only as the
   auto-detected host name was bogus. Repo-local `user.useConfigOnly=true` too: 128 on any host, no
   ref, stderr `*** Please tell me who you are.` and `fatal: no email was given and auto-detection
   is disabled` (`ident.c` `fmt_ident` and `config/user.adoc` alike at v2.43.0 and v2.56.1).
   A system `user.email` (via `GIT_CONFIG_SYSTEM`): exit 0; plus `GIT_CONFIG_NOSYSTEM=1`: 128 (`git.txt`/`git.adoc` alike at both tags).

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
  Identity from the repo's config as git resolves it; when `commit-tree` fails (no identity,
  lookup 8) the script exits non-zero with git's message and writes no ref.
- **CLI:** `python3 tools/release_package.py --from <ref>` in the repo it is run in; prints the new
  commit and the push command `git push origin claude-package`. It never pushes, fetches or tags.
- **Versions reach users only when `version` changes** (lookup 6:
  `https://code.claude.com/docs/en/plugins/publish.md` → "Release a new version" and "Prepare
  your plugin for release"); a release bumps `claude/.claude-plugin/plugin.json` `version` by
  hand, said in `AGENTS.md` (row 4). No script check: no incident yet.

### Project files after an update (row 4; C7, decision 4)

- **Reason:** a marketplace install's root is versioned, the old one deleted 14 days after an
  update (lookup 6); setup writes the roots into `AGENTS.md` and `CLAUDE.md` and never rewrites
  an AMC section. Not yet seen in a run: no marketplace install exists before this release.
- **Choice: the texts stop naming the versioned folder**; a refresh would need setup re-run after
  each update and a rewrite setup never does. Text only, no code.
- `common/reference/session.md` → "Project setup" step 5: "`<plugin-root>` by the plugin root
  and `<common-root>` by the common root" becomes "`<plugin-root>` and `<common-root>` as `<host>`
  → "Project files" says" (same line count; the Codex brief says what Codex matches).
- `claude/reference/host-claude.md` → "Project files", one bullet: a root inside Claude Code's
  `plugins/cache/` (a marketplace install) is never written: `<plugin-root>` becomes `<installPath
  of amc@amc in claude plugin list --json>`, `<common-root>` `<that installPath>/common`; a local
  copy's (`--plugin-dir`) absolute roots as now. `project-agents.md` is unchanged.
- `claude/templates/project-claude.md` names no root; summary and load line give both routes
  (decision 3): the marketplace's two commands, or `claude --plugin-dir` on a local `claude/`.
- Test (row 4, `test_host_layer.py`, failing before the build): step 5's new words, not the old;
  "Project files" names `plugins/cache/`, `installPath`, `claude plugin list --json`;
  `project-claude.md` has no `<plugin-root>`; decision 3's four texts each name both routes.

### Tests that prove it (rows 2, 3)

Fixture repos as `claude/tests/test_usage.py` makes them: `init -q -b main`, repo-local
`user.name`, `user.email`, `commit.gpgsign false`; nothing parses porcelain output or relies on
`init.defaultBranch`. Row 3 sets the same repo-local identity in the bare clone the script runs in
(a bare clone copies none, lookup 8; CI's runner has no global identity), in both its tests. The
validator tests use `claude` on `PATH` (installed in CI).
- Row 3, fixture: a source repo with a small `claude/` (one skill with the `../common` lines, a
  `tests/` file, an executable script), `common/` (with `tests/`), `LICENSE`, `README.md`,
  `codex/`, `docs/`; bare clone with an `origin` remote to a second bare repo. Assert: the tree's
  paths equal the mapped `git ls-tree -r` of the source minus `tests/`, `README.md`, `codex/`,
  `docs/`; modes kept; the SKILL.md rewrite and no other change; first run a root commit, second
  run its child; the message; `origin`'s refs unchanged; with `commit.gpgsign=true` and
  `gpg.program=false` the script exits non-zero and the branch is unchanged. Every script run,
  here and in the real-content test, has `HOME` an empty folder in the test's temp folder,
  `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1` (all runs: a system `commit.gpgsign` or
  identity, the runner's too, would change any), `LC_ALL=C`, no `EMAIL`, `GIT_AUTHOR_*` or
  `GIT_COMMITTER_*`, so the identity comes from the clone; one run in a bare clone without identity,
  with repo-local `user.useConfigOnly=true` (lookup 8), exits non-zero, stderr has git's
  `auto-detection is disabled` (absent before the script exists), and `git for-each-ref` lists nothing new.
- Row 3, real content: the working tree's tracked `claude/`, `common/`, `README.md`, `LICENSE`
  copied into a fixture repo and committed; script run in its bare clone; `git clone --branch
  claude-package` into the test's temp folder; there `claude plugin validate <clone> --profile
  directory --json` exits 0 with lookup 2's second outcome but `directory.findings` empty, and
  `--strict` exits 0 (decision 1, lookup 7); `provides.skills` 8 and `provides.agents` 6; no tree mode `120000`/`160000`;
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
  `@anthropic-ai/claude-code@2.1.337` (spec → `### Marketplace`) and `@openai/codex@0.174.0`
  (decision 5). No new test: no incident ties the two files; `RisksReport` pins only the keys
  and passes unchanged, and the brief reads both pins with `git grep`.
- Row 6: "Verified tool facts" re-checked per decision 2. The 12 dated lines (`Checked <date> with …`,
  two `… on …`; no headings) before phase 2's `Checked 2026-12-07 …` (`claude/AGENTS.md` lines 85-268)
  keep their words; each gains a mark paragraph between the `Checked` paragraph (wrapped lines too) and
  the bullets: `Re-checked <build date> with Claude Code 2.1.337 and Codex CLI 0.174.0.` or `Not
  re-checked at 2.1.337: <reason>` naming the owner's session, the usage gate or the sandbox (risk
  report → `## 5. Size and time`, `## 6. Tool facts`); a fact skipped in a re-checked block takes that
  mark. After the 2026-12-07 block (not re-checked) a new block `Checked <build date> with` those
  versions holds lookups 1, 2, 4, 6, 7 (`ref`; the repo-root README fallback; symlinks not flagged;
  unknown source keys pass `--strict`; `commit-tree` ignoring `commit.gpgsign` on 2.43.0; `installPath`,
  the 14-day cleanup; icon size unchecked). A fact no longer true is rewritten, 2026-11-06's "not in v1"
  goes. `test_the_tool_facts_name_the_reviewer` keeps its `Checked 2026-11-01`-to-`2026-11-02` slice,
  gains the new `Checked` line and, unflattened, asserts the line after the first blank line past each
  of the 12 starts `Re-checked <date> with Claude Code 2.1.337` or `Not re-checked at 2.1.337:` (a
  bullet today: fails before the build). Step 3's simplifications: one dated `docs/PROPOSALS.md` line
  each (decision 6; `AGENTS.md` → "How changes are made", "What a run notes").

### Decisions (the owner, 2026-12-07)

1. **Icon: a PNG** (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134515Z-plan-phase-3-icon.md`,
   path in `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T135132Z-plan-phase-3-icon-path.md`):
   `~/Downloads/amc-icon.png`, PNG 1024 x 1024 RGB, 1,378,017 bytes, IHDR, IDAT, IEND only, sha256
   `03bf61b90345777885d46a9d8f070547e024d394fd5200a06800bafa330751df` (re-read here). Row 1 confirms that sha256 (moved or different: it stops
   and reports), then writes its lossless re-encode (same IHDR and pixels, one IDAT at zlib level 6) to `claude/.claude-plugin/icon.png` (no `icon`
   field), as the copied bytes hold a run-time name the leak check flags (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T154136Z-build-phase-3-icon-lossless-reencode.md`).
   Its test checks the signature, a square IHDR of 512 to 2048 px, under 2 MB (the fix text; lookup 7) and the re-encode's sha256
   `03e906c7b3bb9ffb754088ae4f5948eb2673d20669a3b64ea45f3bf6b85dc768`. Row 3: no directory findings, `--strict` exit 0. It is the listing icon from the first portal save.
2. **Tool facts: marked not re-checked** (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134515Z-plan-phase-3-tool-facts.md`):
   row 6 re-checks by docs, binary strings, `plugin details`, git, `claude -p` in a scratch repo in
   its temp folder, one small `codex exec --json -s read-only --output-schema` probe after the usage
   gate; screen facts (Remote Control on the phone, plan mode's clear-context approval, Artifacts,
   the design artifact) keep their dates, marked as row 6 says: `needs the owner's session`.
3. **Install texts: both routes** (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134516Z-plan-phase-3-install-texts.md`):
   row 4 rewords "Clear", "Approve form", `project-claude.md` and `claude/GLOSSARY.md` "plugin
   root" to name the marketplace install (plain `claude`) and the local copy (`claude --plugin-dir
   <plugin root>`); its test checks both in each.
4. **C7: fixed in this phase** (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133000Z-plan-phase-3-candidate-c7-plugin-path-after-update.md`):
   "Project files after an update".
5. **C8: CI's Codex pin bumped** (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T133122Z-plan-phase-3-candidate-c8-ci-codex-pin.md`):
   row 5 sets it to 0.174.0 beside Claude Code's.
6. **Re-check ideas: the proposals list** (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T140002Z-plan-phase-3-gate-note-n1-2-ideas-route.md`):
   row 6 adds them to `docs/PROPOSALS.md`, read into the backlog after the merge, not as entries.

### Not in this phase

Submitting to the directory, pushing anything, the tag (spec → `## Non-goals`); a version check
in the script.

### Codex brief

`phase-3/codex-brief.md`, written with the briefs, outside the table, in phase 2's shape: `type:
brief`, wave 1, a Codex model and effort from its model list, files under `codex/` plus the one
repo-root file `.agents/plugins/marketplace.json`, which Codex creates (`docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md`),
a `codex/tests` command requiring its new class by name; Claude edits nothing in `codex/`. Scope:
Codex's marketplace package and what its directory requires (spec → `### Phases and Codex's half`):
- In place, kept: `codex/scripts/amc_package.py` builds `codex/.package/amc` (git-ignored) with the
  shared runtime and a hash manifest; `codex/.agents/plugins/marketplace.json` (`amc-local`) lists
  it as a local source; install is from a clone (`codex/README.md` → "Install locally").
- Missing: a package a remote marketplace fetches, committed where the public repo serves it, on a
  branch of its own (never `claude-package`), and the marketplace (that root file): `codex plugin
  marketplace add chironmind/agents-of-mass-construction` clones the default branch, reads only its
  root, in order `.agents/plugins/{marketplace,api_marketplace}.json`, then
  `{.claude-plugin,.cursor-plugin}/marketplace.json`, never `codex/`; codex-cli 0.174.0 takes "a
  local path, owner/repo[@ref], HTTPS Git URL, or SSH Git URL", `--ref` and `--sparse` (`--help`,
  strings, source; 2026-12-07). Where and how the package is built at release is Codex's to settle.
- Missing: Codex checks read-only whether OpenAI's plugin directory exists and what it requires, and
  meets it in `codex/plugin.json` (today `$schema`, name, version, description) or records none.
- To match (C7, row 4): step 5 of `session.md` → "Project setup" writes the roots "as `<host>` →
  "Project files" says", so `codex/reference/host-codex.md` → "Project files" says how (today the
  absolute roots, in `codex/templates/project-agents.md`'s status line); if Codex's installed copy
  sits in a folder an update removes (its lookup), it names the roots by how to find them.
- Not Codex's: `claude-package`, root `.claude-plugin/marketplace.json`, `tools/release_package.py`;
  root `AGENTS.md` or `README.md` wording it needs goes to the maintainer.
Breakage is separate: the Codex suite runs on the phase branch before the merge question (spec → `##
Checks`); no Codex test reads row 5's common file; row 4's `session.md` keeps the heading it checks
(lookup 5).

## Waves

### Wave 1

Rows 1 and 2: the manifest, plugin README and icon, and the marketplace file. Independent: row
2's test reads `plugin.json`'s `name` and `description`, which row 1 leaves as they are; no
shared file.

### Wave 2

Rows 3 and 4. Row 3's real-content test needs row 1's `author`, README and icon and row 2's
`ref`. Row 4 names the script, branch and marketplace the plan fixes; no shared file with row 3.

### Wave 3

Rows 5 and 6, the release re-check, over waves 1 and 2's content. Each asserts the versions this
plan fixes, not the other's file; no shared file.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | plugin-manifest-readme | `claude/.claude-plugin/plugin.json` (`author`: `name` as `LICENSE`'s copyright line, `url` `https://github.com/chironmind`), `claude/README.md` (new: 40 words or more, the one-step install line, the commands, Codex as reviewer, the licence), `claude/.claude-plugin/icon.png` (new: decision 1's PNG), `claude/AGENTS.md` (Layout rows for `README.md` and `icon.png`; "Commands"' "not in v1" sentence replaced by what `--profile directory` reports now), `claude/tests/test_host_layer.py` (new class: those fields, README facts, the icon's header, size and sha256) |
| 1 | marketplace-file | `.claude-plugin/marketplace.json` (new: `name` `amc`, `owner`, `description`, the one entry), `README.md` ("Claude Code edition": both marketplace install lines before the clone route), `tools/test_marketplace.py` (new) |
| 2 | release-script | `tools/release_package.py` (new), `tools/test_release_package.py` (new) |
| 2 | install-route-texts | `AGENTS.md` (Areas `tools/` row; "How an edition reaches `common/`"; "Branches and releases": bump `version`, `git fetch`, `python3 tools/release_package.py --from origin/release`, `git push origin claude-package`; Commands), `claude/reference/host-claude.md` ("Plugin root": `../common` in place, `common` in the package; "Clear"; "Project files"), `claude/reference/host-claude-stops.md` ("Approve form"), `claude/templates/project-claude.md`, `claude/GLOSSARY.md` ("plugin root"), `common/reference/session.md` ("Project setup" step 5), `claude/tests/test_host_layer.py` |
| 3 | risk-questions-ci-pin | `common/reference/risk-questions.md`, `.github/workflows/ci.yml` |
| 3 | tool-facts-recheck | `claude/AGENTS.md`, `claude/tests/test_host_layer.py`, `docs/PROPOSALS.md` |
