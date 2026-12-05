---
type: log
summary: Phase 3's proposed changes to approved documents, applied only on approval.
---

# Phase 3 spec change

Source: `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md` → `### Spec and glossary changes`.

## Change 1

- Document: `docs/deliverables/d0002-release-4-open-source/spec.md`
- Section: frontmatter, `checks` (spec → `## Checks` asks the plan to propose it)
- Current text:

```
checks: ["python3 -m unittest discover -s common/tests", "python3 -m unittest discover -s claude/tests", "python3 -m unittest discover -s tools", "python3 tools/backlog.py check", "claude plugin validate claude", "python3 tools/leak_check.py"]
```

- Proposed text (same line count):

```
checks: ["python3 -m unittest discover -s common/tests", "python3 -m unittest discover -s claude/tests", "python3 -m unittest discover -s tools", "python3 tools/backlog.py check", "claude plugin validate claude", "bash tools/leak-check.sh"]
```

## Change 2

- Document: `docs/deliverables/d0002-release-4-open-source/spec.md`
- Section: `## Checks`, the leak check's bullet
- Current text:

```
- `python3 tools/leak_check.py` — the repo's tracked files hold no personal data (the leak check).
```

- Proposed text (one line more; the spec goes from 359 to 360 lines, cap 401):

```
- `bash tools/leak-check.sh` — the repo's tracked files hold no personal data (the leak check);
  `python3 tools/leak_check.py` until phase leak-check-rework's plan was approved.
```

## Change 3

- Document: `docs/GLOSSARY.md`
- Section: the `hand-in` entry
- Current text:

```
For a file outside the project, such as the plugin's charter and glossaries, that phase's plan settles the form;
```

- Proposed text:

```
A file outside the project under the home folder, such as the plugin's charter and glossaries, it gives as `~/…`, one outside the home folder too by its path from the project root (`../…`) (d0002 phase 3 plan, `### C18: the hand-in's path form`);
```

## Change 4

- Document: `docs/GLOSSARY.md`
- Section: the `leak check` entry
- Current text:

```
that phase replaces it with a short committed grep script with the same rules, which also flags an other project's name written as two words or joined to the rest of a compound name (backlog B117)
```

- Proposed text:

```
that phase replaces it with `bash tools/leak-check.sh`, a short committed grep script with the same rules, which also flags an other project's name in its two-word form or joined form (backlog B117)
```
