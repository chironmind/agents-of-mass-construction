---
type: log
summary: Phase 1's proposed changes to approved documents, applied only on approval.
---

# Phase 1: proposed changes to approved documents

## Change 1

- Document: `docs/deliverables/d0002-release-4-open-source/spec.md`
- Section: `## Constraints`, the bullet "No committed file lists the user name or the other projects' names."
- Why: the Codex edition, which no brief may change, holds the placeholder home path
  `/home/private/command` (`codex/tests/test_sites.py:51-52`) and `example.invalid` emails
  (`codex/tests/test_runtime.py:36`, `codex/tests/test_review_migration.py:54,315`); a check that
  flags them can never pass on the whole repo. Intake Q14 found `codex/` clean with them in it.
  The rewrite's user-name placeholder `user` turns a transcript folder name into `-home-user-…`,
  which the committed pattern must also leave alone. The email exception is a finite list of exact
  domains: the three reserved by RFC 2606, the fixtures' `example.invalid` and the 6 copies cut to
  `example.inval` in `docs/supporting/claude-reviewer-continuity/` records; the tracked files hold no
  other domain but GitHub noreply (`git grep -o`, at `ca185cf0`). 8 lines, 2 more (spec: 199 to 201).

Current text:

```
- No committed file lists the user name or the other projects' names. The leak check's committed
  patterns catch any absolute home path, Claude's transcript folder names and emails other than
  GitHub noreply; run on this machine, it also reads the user name, the `~/Projects` folder names
  and the private list at run time (intake Q11;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md`).
  CI runs the committed patterns only.
```

Proposed text:

```
- No committed file lists the user name or the other projects' names. The leak check's committed
  patterns catch any absolute home path and Claude's transcript folder names, but the placeholder
  users `user` and `private`, and emails other than GitHub noreply or at exactly `example.com`,
  `example.net`, `example.org` (reserved), `example.invalid` (test fixtures) or `example.inval`
  (six records' cut copies of them); run here, it also reads the user name, the `~/Projects` folder
  names and the private list (intake Q11;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md`).
  CI runs the committed patterns only.
```

## Change 2

- Document: `docs/deliverables/d0002-release-4-open-source/spec.md`
- Section: `## Constraints`, the bullet "The leak check's run-time names", its item "the names it matches".
- Why: `~/Projects` holds 4 dot-folders; three are tool folders that tracked files name as such
  (`.claude` in 305 files, `.codex` in 285, `.agents` in 50; `git grep -lw -F` at `24b996a7`),
  `codex/` among them. As names they would flag every `.claude/settings.json`, and as never-flag
  words their path form (`.claude/…`) is still flagged, so the check could never pass. Same line
  count (3).

Current text:

```
  - the names it matches: each folder name except `amc`, `amc-release`, `amc-probes` and the
    private list's never-flag words, plus every always-flag short name, whether or not a folder
    has it;
```

Proposed text:

```
  - the names it matches: each folder name not starting with `.`, except `amc`, `amc-release`,
    `amc-probes` and the private list's never-flag words, plus every always-flag short name,
    whether or not a folder has it;
```

## Change 3

- Document: `docs/GLOSSARY.md`
- Section: `# amc glossary`, the entry **leak check**.
- Why: keeps the term as Changes 1 and 2 leave the spec, and names the private list it reads.
  Same line count (1).

Current text:

```
| **leak check** | The committed check that fails on personal data in the repo's tracked files: its committed patterns catch any absolute home path, Claude's transcript folder names and emails other than GitHub noreply; run on the owner's machine it also reads the user name and the `~/Projects` folder names at run time, never written down. In the checks and CI (d0002 intake Q11). |
```

Proposed text:

```
| **leak check** | The committed check that fails on personal data in the repo's tracked files: its committed patterns catch any absolute home path and Claude's transcript folder names, but the placeholder users `user` and `private`, and emails other than GitHub noreply or at the exact example domains the spec lists; run on the owner's machine it also reads the user name, the `~/Projects` folder names not starting with `.` and the private list at run time, never written down. In the checks and CI (d0002 intake Q11). |
```
