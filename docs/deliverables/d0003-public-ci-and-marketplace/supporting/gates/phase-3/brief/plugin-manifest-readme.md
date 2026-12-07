---
type: log
summary: Pre-review gate of phase-3/brief/plugin-manifest-readme: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok (no `rm`). The checker was given this repo's `common/CHARTER.md` and `claude/CHARTER.md`, as at phase 2's briefs stage (the release's copies lag the merged phases; maintainer note of 2026-12-07).

The brief `plugin-manifest-readme` passes: no new note.

- **Row match:** `wave`, title and `files` match the plan's row 1 (line 295 of the plan).
- **No shared names with `marketplace-file`:** the two briefs' `files` do not overlap, and their new names differ (`claude/README.md` against the root `README.md`; the `PluginManifest` test class against `tools/test_marketplace.py`). `marketplace-file` reads `plugin.json`'s `name` and `description`, which this brief leaves unchanged.
- **Test:**
  - The values come from the brief and the plan, not from the files built. They are the author object, the `LICENSE` copyright line, 40 words, the install lines, the PNG signature, IHDR at bytes 12-16, 512-2048 px, under 2 MB, and the literal sha256.
  - It fails before the build: `KeyError` at `author`, `FileNotFoundError` at the missing README and icon.
  - It asserts every item the plan fixes for this row.
- **Stop condition:** it carries the plan's rule to stop and report if the icon is missing or its sha256 differs, and not to substitute another image.
- **Tests that pin this behaviour:** the brief names `ReviewLap` and `ReviewLapFallback` in `claude/tests/test_host_layer.py`, which read `claude/AGENTS.md`. `git grep` finds no other test reading `plugin.json`, "Commands" or `ICON_MISSING`, apart from the Codex fixture the brief already names.
- **Citations:** I checked these against this branch and all hold. They are:
  - the `claude/AGENTS.md` Layout table at lines 18-40 with the `plugin.json` row at line 20;
  - the "Commands" sentence at lines 52-53, and the "not in v1" fact at line 206;
  - `test_host_layer.py` imports at lines 11-13, `CLAUDE` at line 15, `SmallItems` at lines 562-590 and `__main__` at line 593;
  - the `LICENSE` copyright line at line 3, and the `plugin.json` fields;
  - the root `README.md` section at lines 22-40.
- **Icon on disk:** `~/Downloads/amc-icon.png` has the expected sha256, size 1,378,017 bytes, PNG signature and IHDR at bytes 12-16 (1024 x 1024).

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/plugin-manifest-readme.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md, common/CHARTER.md, claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok (no `rm`)
- Diff: `git diff fbf7f03 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/plugin-manifest-readme.md`; notes given: L1-2 (review lap 1)

L1-2 resolved (for this brief). The test is now `cd claude/tests && python3 -m unittest test_host_layer.PluginManifest -v`. It names the class explicitly, so a missing class or file fails. `test_host_layer.py` line 15 sets `CLAUDE = Path(__file__).resolve().parent.parent`, so paths do not depend on the working directory. The class `PluginManifest` matches the entry in `## New names`. No new notes.

The same finding also covers the other three briefs. I only checked this brief's diff, so their fixes need their own rechecks.

pass
