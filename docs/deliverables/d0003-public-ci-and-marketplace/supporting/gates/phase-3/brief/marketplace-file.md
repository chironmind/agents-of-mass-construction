---
type: log
summary: Pre-review gate of phase-3/brief/marketplace-file: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok (no `rm`). The checker was given this repo's `common/CHARTER.md` and `claude/CHARTER.md`, as at phase 2's briefs stage (the release's copies lag the merged phases; maintainer note of 2026-12-07).

The brief is sound against the plan, the spec and both glossaries, and the extra checks are met, apart from one ambiguity in the README test.

Checks that came out clean:
- `wave`, title and `files` match row 296 of the plan.
- It creates nothing the other wave-1 brief (`plugin-manifest-readme`) also creates. That brief makes `claude/README.md`, `icon.png`, the `author` key and the class `PluginManifest`; this one makes the marketplace file and the class `MarketplaceFileTest`. The `description` and `name` this brief reads from `plugin.json` are left unchanged by the other.
- The `test` command, `python3 -m unittest discover -s tools -p test_marketplace.py`, is a subset of CI's "Tools tests" step, `python3 -m unittest discover -s tools`. `test_validate_strict` does not skip when `claude` is missing. The test file has no `__init__.py` dependency.
- All the plan's Row 2 items are asserted: the exact source object by dict equality, the owner taken from the `LICENSE` holder, `description` equal to `plugin.json`'s, no `version`, `validate --strict` exits 0, and both install lines in the README. Expected values come from the plan's literals, `LICENSE` and `plugin.json`, never from the new file, and each test fails before the build.
- Citations checked on this branch:
  - `README.md` lines 22-40 hold the section, and the clone route is at 24-29, with `claude --plugin-dir` at line 28.
  - `LICENSE` line 3 is `Copyright (c) 2026 ChironMind`.
  - `plugin.json` line 4 is the `description`.
  - `tools/test_leak_grep.py` lines 1-40 are the layout described.
- "Tests that pin this behaviour: none" holds. No test in `tools`, `claude/tests`, `common/tests` or `codex/tests` reads the root README or a root marketplace file.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md:67-70 — The `test_readme_install_lines` spec says "README text with whitespace collapsed" and then requires whole-line matches anchored with `^...$` per line. Collapsing whitespace across the whole text turns newlines into spaces, so no line anchor could match. A builder could implement either reading, and the whole-text one would make the test fail after the build. Evidence is the code path in the brief's own wording; the origin is new in this work. — State that whitespace is collapsed within each line only (newlines kept), for example `re.sub(r"\s+", " ", line).strip()` per line, and that the index of each match is its line number.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/plugin-manifest-readme.md, common/CHARTER.md, claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, README.md, claude/.claude-plugin/plugin.json, LICENSE, tools/test_leak_grep.py, .github/workflows/ci.yml

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok (no `rm`)
- Diff: `git diff 5e64ee1 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/marketplace-file.md`; notes given: G1-1, and L1-2 (review lap 1)

G1-1 resolved: the diff now says the README is split into lines and whitespace is collapsed within each line only (newlines kept, `re.sub(r"\s+", " ", line).strip()` per line, match index = line number), which matches the `^...$` per-line anchoring.

L1-2 resolved for this brief's `test` (line 10): the command is now `cd tools && python3 -m unittest test_marketplace.MarketplaceFileTest`. With `tools/test_marketplace.py` absent, this fails with an ImportError. Line 58 of the brief names the class `MarketplaceFileTest`, so the explicit class name is defined. The other three briefs named in L1-2 were not in this diff and were not checked.

Boundary checks:
- Strict validation: line 66 says the test sets `cwd` to the repo root from `Path(__file__)`, so `claude plugin validate .claude-plugin/marketplace.json --strict` still runs against the repo root even though the `test` runs from `tools`.
- CI: `.github/workflows/ci.yml:38` runs `python3 -m unittest discover -s tools`. Its default `test*.py` pattern picks up `test_marketplace.py`, so CI still finds the file.

No new notes.

pass
