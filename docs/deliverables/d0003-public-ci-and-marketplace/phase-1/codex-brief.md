---
type: brief
summary: Codex's half of phase 1 (agent-rules): its builder, writer and scout follow conventions over existing code and stay inside the project, its builder reports `proposal:` lines and sets TMPDIR to the test temp folder its task gives, its scout runs no suite, and its host's "Ask" and builder hand-in carry the pick question and the test temp folder.
phase: 1
wave: 1
model: gpt-6.1-sol
effort: medium
depends_on: []
files: [codex/agents/amc-builder.md, codex/agents/amc-writer.md, codex/agents/amc-scout.md, codex/reference/host-codex.md, codex/tests/test_host_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && TMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest codex.tests.test_host_layer.AgentRules && python3 -I - <<'PY'\nimport re\nQ = chr(39)\ndef n(p):\n    return re.sub(r'\\s+', ' ', open(p, encoding='utf-8').read())\ndef sl(t, a, b):\n    i = t.index(a)\n    return t[i:t.index(b, i + len(a))]\nbad = []\ndef need(label, text, *ss):\n    for s in ss:\n        if s not in text:\n            bad.append(label + ': ' + s)\nOUT = 'read or run nothing outside the project except installed tools, the files and tool build the task gives, and the user' + Q + 's own instruction files'\nb = n('codex/agents/amc-builder.md')\nw = n('codex/agents/amc-writer.md')\ns = n('codex/agents/amc-scout.md')\nh = n('codex/reference/host-codex.md')\nneed('builder step 1', sl(b, '1. Work only inside', '2. Read the brief'), 'test temp folder', '<check> temp --root <worktree> --label brief-test', 'TMPDIR', 'every command that writes temporary files', 'Nothing under `/tmp`')\nneed('builder step 3', sl(b, '3. Do only the brief', '4. A fake'), 'to fit with', 'not a model to copy', 'proposal: <path:line> — <the pattern> — <what the conventions say instead>', 'one per pattern')\nblk = sl(b, 'End with exactly these lines', 'Give one `suppression:`')\npos = [blk.find(k + ': <') for k in ('commits', 'test', 'checks', 'suppression', 'permission', 'unsettled', 'proposal', 'candidate issue')]\nif min(pos) < 0 or pos != sorted(pos):\n    bad.append('builder report block order: ' + str(pos))\nneed('builder closing prose', sl(b, 'Replace every placeholder', 'Deliverable scope'), 'One `proposal:` line per')\nneed('builder', b, OUT)\nneed('writer', w, OUT, 'to fit with', 'not a model to copy', '- YYYY-MM-DD — idea — why it is not planned')\nif not re.search(r'poor pattern[^.]{0,150}docs/PROPOSALS\\.md', w):\n    bad.append('writer: poor pattern goes to docs/PROPOSALS.md')\nneed('scout Inspect bullet', sl(s, '- Inspect; never change anything', '- Answer every question'), 'runs no suite or build', 'never other projects' + Q + ' files', 'question 5', 'briefs and records', OUT)\nask = sl(h, '## Ask ', '## Approval')\nneed('host Ask', ask, 'file none, all, or some', 'typed numbers', 'not an authorization answer')\nj = ask.find('typed numbers')\nif j >= 0 and 'verbatim' not in ask[max(0, j - 400):j + 400]:\n    bad.append('host Ask: typed numbers recorded verbatim')\nsub = sl(h, '## Subagent', '## Continue a subagent')\nneed('host Subagent', sub, 'test temp folder', 'TMPDIR', '<check> temp --root <worktree> --label brief-test', 'its path in the task')\nk = sub.find('test temp folder')\nif k >= 0 and not ('<common-root>/reference/stage-common.md' in sub[max(0, k - 500):k + 500] and 'Run boundary' in sub[max(0, k - 500):k + 500]):\n    bad.append('host Subagent: cite stage-common.md Run boundary')\nif bad:\n    print('\\n'.join(bad))\n    raise SystemExit(1)\nprint('text ok')\nPY"
status: approved
---

# codex-agent-rules

## Task

Codex's matching change for phase 1, built by Codex itself once phase 1 has merged to main. Text
only, in the files above; no script changes. Write `AgentRules` in `codex/tests/test_host_layer.py`
first and see it fail, then make it pass. Delete what the edits leave without a caller. Do not edit
`common/`, `claude/` or the charters (the maintainer edits those; `plan.md` → `### Wording for the
maintainer`).

Common's text lands in phase 1; it already gives the shared half (`common/reference/stage-common.md`
→ "Run boundary", `common/reference/stages/build.md` → "Waves", `common/reference/stages/merge.md`
→ "Issue route"). Read those first and match them. Edits:

1. `codex/agents/amc-builder.md`
   - Step 1 (:14-21) and the evidence line (:16-19): add that `TMPDIR` is the test temp folder the
     task gives (made by `<check> temp --root <worktree> --label brief-test`); set it for every
     command that writes temporary files (a compiler, a test run). Nothing under `/tmp`, the host's
     scratch folder included. The raw-attempts evidence area (:17-18) stays as it is.
   - Step 3 (:25-32): add the rule: follow the spec, the project's guide files, linters, formatters
     and checks; existing code is something to fit with, not a model to copy. A poor pattern in
     existing code is not copied and not fixed: it goes on a new report line, one per pattern, none
     otherwise: `proposal: <path:line> — <the pattern> — <what the conventions say instead>`.
   - Report block (:50-58): add `proposal:` between `unsettled:` and `candidate issue:`; keep the
     other lines and their order; the closing prose (:59-66) gets one sentence for it ("One
     `proposal:` line per …").
   - Outside the project the builder reads or runs only installed tools, the files and tool build
     the task gives, and the user's own instruction files (use the identical sentence in the writer
     and scout, below).
2. `codex/agents/amc-writer.md` (:15-48): the same conventions rule; a poor pattern goes as one line
   to `docs/PROPOSALS.md` in its existing format (`- YYYY-MM-DD — idea — why it is not planned`,
   :38-39); the same outside-the-project sentence.
3. `codex/agents/amc-scout.md` (the "Inspect" bullet, :10-12): it reads the machine's tools, never
   other projects' files, and runs no suite or build (nothing that writes temporary files); question
   5 is answered from briefs and records; the same outside-the-project sentence.
4. `codex/reference/host-codex.md`: check, and add only what is missing:
   - "Ask" (:19-70) carries the pick question: one question, the notes numbered in it, choices
     file none, all, or some (typed numbers); the typed numbers are read as the pick, recorded
     verbatim as the rest of "Ask" does, and are not an authorization answer (the "change request"
     rule at :54-55 is for authorization questions). Today it names no pick question and no typed
     numbers (`grep -n 'typed numbers' codex/reference/host-codex.md` finds nothing): add a short
     paragraph after :71 if the check still shows that.
   - "Subagent" builder hand-in (:77-121, the paragraph at :101-102 beginning "Give the role's absolute worktree path") carries the
     test temp folder: for a builder, make `<check> temp --root <worktree> --label brief-test`, give
     its path in the task and say the builder sets `TMPDIR` to it. Today it names none: add one
     sentence there in that paragraph, citing `<common-root>/reference/stage-common.md` → "Run boundary".
   - "Project files" (:380-392) already routes raw evidence to `amc_evidence.py`; leave it.

## Context

- Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Decisions` → `### Run
  boundaries`, `### No carry-over`, `### Issue route`, `### Phases and Codex's half` (the Codex brief
  covers only new features). Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md`
  → `### Rows` 3, 6, 8, `### Codex brief`.
- Claude side to match (wording, not code): `phase-1/wave-3/agents-follow-conventions.md`,
  `phase-1/wave-2/run-boundary-procedures.md`, `phase-1/wave-4/issue-route-at-merge.md`.
- Not covered here: a `common/` change that breaks the Codex suite is fixed in step on the phase
  branch before the merge, not by this brief. Codex has no status-line script or Claude usage
  windows (`plan.md` → `### Lookups`, Codex edition bullet): nothing to remove. Codex's reviewer
  and usage gate are unchanged.
- `<check>` is `python3 <common-root>/scripts/amc_check.py --host <plugin-root>` (host-codex.md:13).
  `proposal:` is not a required report line in the build stage (`common/reference/stages/build.md` →
  "Waves" step 3), so no script needs a new line.
- Test file: codex/tests/test_host_layer.py (`REPO`, `COMMON`, `HOST` :13-15; `headings` :33; class
  pattern `EntryPoints` :102). Add `AgentRules` before `if __name__`. Read files with whitespace
  collapsed (`re.sub(r"\s+", " ", text)`). `References` (:51) must still resolve any `<file>` →
  "<heading>" you add. The `test` runs `AgentRules` by name (it fails if the class is missing) and
  then a text check of the files. Assert in `AgentRules` the same strings; they are the plan's and
  the Claude briefs' words, not read from the new text, and each fails before. Anchor each to its
  place:
  - builder step 1 (to "2. Read the brief"): `test temp folder`; `<check> temp --root <worktree>
    --label brief-test`; `TMPDIR`; `every command that writes temporary files`; `Nothing under
    `/tmp``;
  - builder step 3 (to "4. A fake"): `to fit with`; `not a model to copy`; `proposal: <path:line> —
    <the pattern> — <what the conventions say instead>`; `one per pattern`;
  - builder report block: `commits:`, `test:`, `checks:`, `suppression:`, `permission:`,
    `unsettled:`, `proposal:`, `candidate issue:` in that order; closing prose: `One `proposal:` line
    per`;
  - writer: `to fit with`; `not a model to copy`; a sentence with `poor pattern` then
    `docs/PROPOSALS.md`; the line format `- YYYY-MM-DD — idea — why it is not planned` stays;
  - scout "Inspect" bullet: `runs no suite or build`; `never other projects' files`; `question 5`;
    `briefs and records`;
  - the outside-the-project sentence, identical in builder, writer and scout: `read or run nothing
    outside the project except installed tools, the files and tool build the task gives, and the
    user's own instruction files`;
  - host-codex.md "Ask" (to "## Approval"): `file none, all, or some`; `typed numbers`; `not an
    authorization answer`; `verbatim` within 400 characters of `typed numbers`;
  - host-codex.md "Subagent" (to "## Continue a subagent"): `test temp folder`; `TMPDIR`; `<check>
    temp --root <worktree> --label brief-test`; `its path in the task`; within 500 characters of
    `test temp folder`: `<common-root>/reference/stage-common.md` and `Run boundary`.
- Leftover check (`docs/GLOSSARY.md` → "leftover check"): the brief removes and renames no name, so
  `git grep -n -e 'amc_statusline' -e 'amc-usage.json' -e 'AMC_CLAUDE_USAGE' -- codex` must return
  nothing (confirmed 2026-12-06: `plan.md` → `### Lines that stay`). Report any hit.
- Run `python3 -m unittest discover -s codex/tests` once with `TMPDIR` set to a `<check> temp`
  folder and `PYTHONDONTWRITEBYTECODE=1`; nothing under `/tmp`.
- No handover document: the brief is enough.

## Tests that pin this behaviour

none. `git grep -n 'amc-builder\|amc-scout\|amc-writer' -- codex/tests codex/scripts` and a search of
codex/tests for `proposal`, `TMPDIR`, `typed numbers` found no test pinning the agent files' text
or these host sections; codex/tests/test_host_layer.py is in `files` for the new class only.


## New names

- `AgentRules` (class, codex/tests/test_host_layer.py): asserts the conventions, `proposal:` line, outside-the-project sentence, scout rule, and the host's pick-question and test-temp-folder text.
- A `proposal:` report line in Codex's builder report: one per poor pattern found in existing code.
