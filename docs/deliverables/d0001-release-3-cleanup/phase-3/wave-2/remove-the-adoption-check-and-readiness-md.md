---
type: brief
summary: Remove the review-policy adoption check from common/reference/session.md and delete common/reference/readiness.md, keeping the loop's eight steps and numbers.
phase: 3
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/restore-the-review-rule-in-stage-common, wave-1/remove-deferral-from-the-stage-files, wave-1/remove-deferral-from-the-agents-and-the-build-stage, wave-1/remove-deferral-from-the-templates, wave-1/remove-deferral-from-the-glossary-and-the-claude-guide]
files: [common/reference/session.md, common/reference/readiness.md]
test: "mkdir -p ~/Projects/amc-probes/remove-the-adoption-check-and-readiness-md && export TMPDIR=~/Projects/amc-probes/remove-the-adoption-check-and-readiness-md && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; rc=$?; { ! test -e common/reference/readiness.md && ! git ls-files --error-unmatch common/reference/readiness.md >/dev/null 2>&1 && ! git grep -q -i -E 'readiness|review-policy|triage|polic|defer|adoption' -- common/reference/session.md && ! grep -q '^## Adoption check' common/reference/session.md && awk '/^## The loop/{f=1;next} /^## /{f=0} f&&/^[1-8][.] /{n++} f&&/^9[.] /{x=1} END{exit n!=8||x}' common/reference/session.md && tr '\n' ' ' < common/reference/session.md | tr -s ' ' | grep -q -- '4[.] .Run lock. → take[.] When this context began with an approval the host carried over from the stage before (`<host>` → .Approval.), act on it now as that section says[.]' && tr '\n' ' ' < common/reference/session.md | tr -s ' ' | grep -q -- 'Ask the user as `stage-common[.]md` → .Asking the user. says[.]' && tr '\n' ' ' < common/reference/session.md | tr -s ' ' | grep -q -- 'Every project has a committed `amc[.]json`[.] `amc:intake` runs this with the defaults when `git cat-file -e HEAD:amc[.]json` fails; `amc:settings` runs it from step 2, once it has written the user.s answers (`settings[.]md` → .Write the settings.)[.]'; } || rc=1; rm -rf ~/Projects/amc-probes/remove-the-adoption-check-and-readiness-md; exit $rc"
status: merged
---

# Remove the adoption check and readiness.md

## Task

In `common/reference/session.md`, remove every text of the review-policy adoption check, and
`git rm common/reference/readiness.md`. Write nothing else: no other file changes.

## Context

- No design folder. Spec: `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions`;
  plan: `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md` → `### Wave 2`, item 6.
- Wave 1 has merged: it removed every other reference to the headings deleted here, from
  `stage-common.md`, the stage files, the agents, the templates and `claude/AGENTS.md`. Today's line
  numbers (`ddf51a43`) are a guide: find each place by its text. Write no rule id and no policy name.
- `common/reference/session.md` edits, in file order:
  1. Setup, the paragraph at `:29-32`: in "Glossary, proposals, known issues, policy, settings, usage
     ledger, ...", drop "policy,".
  2. The records tree: delete the line `review-policy.md  recorded project policy adoption, when present`
     (`:48`). Keep the other lines as they are.
  3. Setup, numbered step 4 (`:65-71`, "Read `readiness.md` → ...") goes whole. Steps 1 to 3 stay.
  4. Project setup, the opening paragraph (`:83-89`): it becomes
     "Every project has a committed `amc.json`. `amc:intake` runs this with the defaults when
     `git cat-file -e HEAD:amc.json` fails; `amc:settings` runs it from step 2, once it has written the
     user's answers (`settings.md` → "Write the settings")." The two sentences on the selected review
     policy and "Adoption check" go. Its steps 1 to 5 stay.
  5. Progress page, `:134`: "(run lock, resume, review policy)" becomes "(run lock, resume)".
  6. Asking the user, `:141-142`: "for a change to an approved document, for the run lock or resume, for
     the review policy of a project that has none recorded, or for a blocker" loses the policy clause:
     "..., for the run lock or resume, or for a blocker".
  7. `## Adoption check` (`:181-214`) goes whole, heading and its three parts, with its blank line.
  8. The loop (`:216-247`) keeps its eight steps and their numbers: `claude/reference/host-claude.md:243, 268`
     and the stage files cite steps 4, 5, 7 and 8, and the skills cite "The loop". Step 4 becomes:
     `"Run lock" → take. When this context began with an approval the host carried over from the stage
     before (`<host>` → "Approval"), act on it now as that section says.` (the adoption sentences,
     `:221-224`, go; it keeps acting on a carried approval). Step 7 loses the sentence from "When the
     stage file's branch step changed the branch" through "...gates or reviews anything." (`:241-244`,
     with its `stages/spec.md`, `stages/plan.md` references) and keeps "Ask the user as `stage-common.md`
     → "Asking the user" says." Steps 1-3, 5, 6, 8 are unchanged.
- Model wording: the same file before the readiness feature, `git show f7e6c6cb^:common/reference/session.md`
  (loop steps 4 and 7 there). Adapt, never copy: it carries rule ids, and later changes unrelated to
  deferral (deliverable roots, `<worktree-root>`, the `done` exception in step 5) stay.
- `common/reference/readiness.md` (168 lines): delete it with `git rm`. After wave 1 only `session.md`
  cites it, and its headings go with it.
- Left for other rows, not yours: `common/scripts/amc_check.py:1395` (row 8); `codex/` texts naming
  `readiness.md` or "Adoption check" (`codex/reference/host-codex.md:152, 164`, `codex/agents/amc-checker.md:8`,
  `codex/scripts/amc_run.py:675`: Codex's handoff 1); `docs/BACKLOG.md` Touches stay.
- Leftover check, last step after the suites. Over your files, `git grep -n -i -E
  "readiness|review-policy|triage|polic|defer|adoption" -- common/reference/session.md` returns nothing.
  `git grep -n -E "readiness\.md|Adoption check" -- common claude tools AGENTS.md CLAUDE.md docs/templates`
  returns only `common/scripts/amc_check.py:1395` (row 8's). Any other hit is outside your files: report
  it in `unsettled:`, never edit it.
- Run the `test` with `TMPDIR` in `~/Projects/amc-probes/remove-the-adoption-check-and-readiness-md/`,
  outside the worktree (`.git/amc-worktrees/`) and outside `/tmp`, so a sandbox refusal shows at the
  first run. It is removed after. The Codex suite is not run by this brief.

## Tests that pin this behaviour

- `common/tests/test_common_layer.py` → `References` (more than 30 `` `<file>.md` → "<heading>" `` found,
  73 now) and `claude/tests/test_host_layer.py` → `References` (more than 40, 150 now) resolve every cited
  heading in these texts. Wave 1 removed every citation of "Adoption check" and of `readiness.md`
  headings, so deleting them leaves none unresolved. Read, not edited. If one fails, a citation is left in
  a file outside yours: `unsettled:`.
- `common/tests/test_common_layer.py` → `OnePolicy` read `readiness.md`; wave 1 (templates row) removed it.
  Confirm with `git grep -n "readiness.md" -- common/tests claude/tests`: nothing.
- No test reads `session.md`'s text for the adoption check (`git grep -n "session.md" -- '*/tests/*' tools`:
  none). Codex's tests name neither file.
- Pinned tests found: none that this row must edit.

## New names

none
