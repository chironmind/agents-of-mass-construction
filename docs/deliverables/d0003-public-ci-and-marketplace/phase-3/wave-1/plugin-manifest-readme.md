---
type: brief
summary: Claude plugin folder gains manifest author, a plugin README, the owner's icon PNG, two claude/AGENTS.md edits and a test class pinning them, so the directory profile has nothing to flag in the plugin's own files.
phase: 3
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [claude/.claude-plugin/plugin.json, claude/README.md, claude/.claude-plugin/icon.png, claude/AGENTS.md, claude/tests/test_host_layer.py]
test: "cd claude/tests && python3 -m unittest test_host_layer.PluginManifest -v"
status: approved
---

# plugin-manifest-readme

## Task

Add `author` to the plugin manifest, write the plugin's README, write the owner's icon into the
plugin folder as a lossless re-encode of the owner's PNG, update `claude/AGENTS.md` (Layout rows, "Commands" sentence), and add the test class
`PluginManifest` to `claude/tests/test_host_layer.py`. Write the test first and see it fail.

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md` → `### The package and
its branch`, `### Tests that prove it`, `### Decisions` (decision 1), `## Briefs` (this row).
Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Constraints` (the
directory's checklist), `### Marketplace`.

- `claude/.claude-plugin/plugin.json` (lines 1-5) has `name` `amc`, `version` `0.1.0`,
  `description`, no `author`. Add `"author": {"name": "ChironMind", "url":
  "https://github.com/chironmind"}`; `name` is the copyright holder on `LICENSE` line 3
  (`Copyright (c) 2026 ChironMind`). Leave `name`, `version`, `description` unchanged: the
  `marketplace-file` brief's test reads `name` and `description`. No `icon` field.
- `claude/README.md` (new). The package's README: `claude/` becomes the package root, so it
  describes the Claude edition only (the root `README.md` describes both and is the other brief's).
  Must hold 40 words or more (validator: 38 words gives blocking `README_TRIVIAL`), and:
  - the line `/plugin install amc --marketplace chironmind/agents-of-mass-construction` (the validator
    looks for a line installing "amc" from a marketplace);
  - the two-step route: `/plugin marketplace add chironmind/agents-of-mass-construction`, then
    `/plugin install amc@amc`;
  - the eight commands `/amc:intake`, `/amc:spec`, `/amc:plan`, `/amc:briefs`, `/amc:build`,
    `/amc:merge`, `/amc:pbbm`, `/amc:settings`, one line each (use the lines in the root `README.md`
    → `## Claude Code edition`, now on this branch, as the source);
  - Codex as the reviewer, Claude Code orchestrating and building;
  - the licence: MIT, file `LICENSE`.
  Terse; no path in it outside the repo. Use terms as `common/GLOSSARY.md` and
  `claude/GLOSSARY.md` define them.
- `claude/.claude-plugin/icon.png` (new): a lossless re-encode of `~/Downloads/amc-icon.png`, not
  a copy: copied bytes hold a run-time name the leak check flags (decision record
  `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T154136Z-build-phase-3-icon-lossless-reencode.md`).
  - Before: the source is PNG 1024 x 1024 RGB, 1,378,017 bytes, sha256
    `03bf61b90345777885d46a9d8f070547e024d394fd5200a06800bafa330751df`. **If it is missing or its
    sha256 differs, stop and report it; do not substitute another image.**
  - Re-encode with Python: decompress the source's IDAT chunks' data joined, recompress the result
    with `zlib.compress(data, 6)` into one IDAT chunk, and write the PNG signature, the source's
    IHDR unchanged, that one IDAT and IEND, each chunk with its CRC (`zlib.crc32`). No resizing
    or other change.
  - After: the new file's IDAT data decompressed equals the source's; it is 1,437,475 bytes,
    sha256 `03e906c7b3bb9ffb754088ae4f5948eb2673d20669a3b64ea45f3bf6b85dc768` (re-encode sha256).
- `claude/AGENTS.md`:
  - Layout table (lines 18-40): add a row for `claude/README.md` (the plugin's README, which is
    the package's README) and one for `claude/.claude-plugin/icon.png` (the listing icon, the
    owner's PNG); put them after the `plugin.json` row (line 20). Keep `plugin.json`'s row, adding
    "author" is not needed there.
  - "Commands" (lines 52-53): replace the two lines "`claude plugin validate` also lists
    directory-submission problems (README, LICENSE, icon). Marketplace distribution is not in v1,
    so those are expected." with what `claude plugin validate claude --profile directory` reports
    now on Claude Code 2.1.337: exit 0; README.md and LICENSE are taken from the repo root's when
    the plugin folder has none (the plugin folder has a README now; `LICENSE` is still the repo
    root's); no `ICON_MISSING` once the icon is present. Say only that; do not touch the "Verified
    tool facts" section (line 206's "not in v1" is wave 3's).
- `claude/tests/test_host_layer.py`: file ends with `SmallItems` (lines 562-590) then
  `if __name__ == "__main__":` (line 593). Add class `PluginManifest(unittest.TestCase)` between
  them, one method per item. `CLAUDE` (line 15) is the plugin folder; the repo root is
  `CLAUDE.parent`. Add `import hashlib, json, struct` at the top (stdlib only; lines 11-13 are
  the imports). Assertions, each expected value from this brief, not from the files built:
  - `plugin.json` `author` equals `{"name": "ChironMind", "url": "https://github.com/chironmind"}`;
    `author["name"]` also equals the name on the `Copyright (c) 2026 ` line of the repo's `LICENSE`;
    `name` is `amc`; no `icon` key.
  - `README.md`: with whitespace collapsed, 40 words or more; a line that starts with
    `/plugin install amc --marketplace chironmind/agents-of-mass-construction`; contains
    `/plugin marketplace add chironmind/agents-of-mass-construction` and `/plugin install amc@amc`;
    each of the eight command names above; `Codex`; `MIT`.
  - the icon: first 8 bytes `\x89PNG\r\n\x1a\n`; IHDR chunk type at bytes 12-16; width and height
    (big-endian `>II` at bytes 16-24) equal each other and lie in 512..2048; size under 2,000,000
    bytes; sha256 equals the re-encode sha256 above,
    `03e906c7b3bb9ffb754088ae4f5948eb2673d20669a3b64ea45f3bf6b85dc768` (a literal in the test),
    never the source's.
  Fails on the current tree: the manifest test at `author` (KeyError), the README test and icon
  tests at the missing files (`FileNotFoundError`).
- Whole-folder check afterwards (not in `test`): `claude plugin validate claude` exits 0.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` (in `files`): `ReviewLap` line 383-384 and `ReviewLapFallback`
  line 474 read `claude/AGENTS.md`, and `ReviewLap` slices from `\n## Layout`; the Layout row edit
  must keep that heading and the `` `claude/agents/` `` row (line 337) intact. Run the whole file
  once before returning.
- `codex/tests/test_review_sessions.py` lines 227-228 writes its own `plugin.json` fixture; does
  not read the real one. No other test reads `plugin.json`, `claude/AGENTS.md`'s "Commands" or the
  icon (`git grep`, 2026-12-07).

## New names

- `claude/README.md`: the Claude plugin's README, the package's README.
- `claude/.claude-plugin/icon.png`: the listing icon, the owner's PNG.
- `author` key in `claude/.claude-plugin/plugin.json`.
- `PluginManifest`: test class in `claude/tests/test_host_layer.py` (author, README, icon header,
  size, sha256).
