---
type: brief
summary: Append B65 to B70 to docs/BACKLOG.md (four practices, the G7 check, the progress-page station name) and rewrite the "Now:" line of B44, B48 and B53, leaving every other entry as row 4 leaves it.
phase: 8
wave: 3
model: sonnet
effort: medium
depends_on: [wave-2/remove-finished-entries-and-the-tracking-fields-from-the-backlog]
files: [docs/BACKLOG.md]
test: "mkdir -p $HOME/Projects/amc-probes/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones && export TMPDIR=$HOME/Projects/amc-probes/add-the-new-backlog-entries-and-rewrite-the-re-checked-ones && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check | grep -qx '44 entries, 0 errors' && python3 tools/backlog.py list | grep -c -E '^  B(65|66|67|68|69|70) ' | grep -qx 6 && python3 -c 'import re,subprocess as s\nb=s.check_output([\"git\",\"merge-base\",\"amc/d0001/phase-8\",\"HEAD\"],text=True).strip()\nold=s.check_output([\"git\",\"show\",b+\":docs/BACKLOG.md\"],text=True)\nnew=open(\"docs/BACKLOG.md\").read()\nsp=lambda t:{re.match(r\"## (B\\d+)\",p).group(1):p.rstrip() for p in re.split(r\"(?m)^(?=## B\\d+ · )\",t)[1:]}\no,n=sp(old),sp(new)\nassert list(n)==list(o)+[\"B65\",\"B66\",\"B67\",\"B68\",\"B69\",\"B70\"],list(n)\nnw=lambda e:[l for l in e.split(\"\\n\") if l.startswith(\"- Now:\")]\nrest=lambda e:[l for l in e.split(\"\\n\") if not l.startswith(\"- Now:\")]\nR=(\"B44\",\"B48\",\"B53\")\nfor k in o:\n    assert (rest(o[k])==rest(n[k])) if k in R else o[k]==n[k],k\nfor k,v in {\"B44\":[\"issue_provenance\",\"mentions\",\"word for word\",\"unprompted\"],\"B48\":[\"Pre-review gate\",\"next subagent that revises the work\",\"previous round\"],\"B53\":[\"added only by a user\",\"cannot share a wave\",\"Known issues\"]}.items():\n    assert len(nw(n[k]))==1 and all(x in nw(n[k])[0] for x in v) and \"readiness\" not in n[k],k\nI=\"docs/deliverables/d0001-release-3-cleanup/supporting/intake.md\"\nD=I.replace(\"intake.md\",\"decisions/20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md\")\nw=lambda q,l=\"option you chose\",p=I,d=\"2026-11-22\":\"- \"+d+\" · \"+p+\" · \"+l+\"\\n  > \"+q\nS=lambda p,l:\"- Source: \"+p+\" (\"+l+\")\"\nq22=lambda t,a,*f:[\"## \"+t,\"- Date: 2026-11-22\",S(I,\"Q22\"),\"- Area: \"+a]+list(f)\nreq={\n\"B65\":q22(\"B65 · A choice says what happens now, what is suggested and what is recommended\",\"common\",w(\"Now, suggested, recommended\"),\"Asking the user\",\"AskUserQuestion\"),\n\"B66\":q22(\"B66 · Things are said to the user in words, never ids\",\"common\",w(\"Words, not ids\"),\"a few words on each blocking finding\"),\n\"B67\":q22(\"B67 · Only the user\\x27s words are theirs\",\"common\",w(\"Only the user\\x27s words are theirs\"),\"common/reference/session.md\"),\n\"B68\":q22(\"B68 · Close against the ask\",\"common\",w(\"Close against the ask was a good idea but executed poorly it will need to be revisited and improved on\",\"typed answer\"),\"common/templates/closeout.md\",\"rough idea\",\"Practices to the backlog\"),\n\"B69\":[\"## B69 · Every `## User decision` links a decision record\",\"- Date: 2026-11-22\",S(I,\"Q20, gap G7\"),\"- Area: common\",w(\"Sentences now, scripts later (Recommended)\"),\"RULE-1 and RULE-18 ask for a decision record for every answer\",\"_owner_answer\"],\n\"B70\":[\"## B70 · Progress page: a station name sits a few pixels off\",\"- Date: 2026-11-30\",S(D,\"plan stop Q7\"),\"- Area: claude\",w(\"A Later backlog entry (Recommended)\",\"option you chose\",D,\"2026-11-30\"),\"claude/templates/progress.html\",\"test_host_layer.py\"]}\nfor k,v in req.items():\n    for x in v+[\"- Priority: Later\",\"- Status: open\",\"- Plan: none\",\"### What is known\",\"### What is still missing\"]:\n        assert x in n[k],(k,x)\n    assert \"### Touches\" not in n[k] and \"Approved at\" not in n[k],k\nP=r\"overlaps|\\bdrift\\b|backlog\\.py (commits|show|touched)|Approved at|Touches|show B<n>|Shared with\"\nc=lambda t:sum(bool(re.search(P,l)) for l in t.split(\"\\n\"))\nassert c(new)==c(old)\n'"
status: merged
---

# Add the new backlog entries and rewrite the re-checked ones

## Task

In `docs/BACKLOG.md`, append six entries, B65 to B70, in that order after the last entry, and
replace the one `- Now:` line of B44, B48 and B53 with the text below. Change nothing else.

## Context

- Base. This brief builds on wave 2's backlog brief (row 4), merged on the phase branch before it.
  "Row 4's text" means `docs/BACKLOG.md` at `git merge-base amc/d0001/phase-8 HEAD` (this brief's own
  base), not the phase's base `ba08956c`. At drafting row 4 has not been built: it leaves 38
  entries (today's 64 less 26 finished ones, B28 among them), no `- Approved at:` or `- Commits:`
  line and no `### Touches` section, and `docs/templates/backlog-entry.md` without its Touches
  parts. Recheck all of that at your base (`grep -c '^## B' docs/BACKLOG.md` is 38; the last entry
  is B64, today `docs/BACKLOG.md:2019`) and write to what you find; if the base is not that, report
  it in `unsettled:` and stop.
- Form of an entry after row 4: read `docs/templates/backlog-entry.md` and B63 at your base. Fields
  `Priority`, `Status`, `Date`, `Source`, `Area`, `Plan`; then `### Your words`, `### What is known`,
  `### What is still missing`; no `### Touches`, no `Approved at`, no `Commits`. One blank line
  between entries. `python3 tools/backlog.py check` (`tools/backlog.py:check`, `_check_words`)
  requires each quote word for word in the file its line cites, whitespace collapsed, and splits
  `Source` at `; `: put no `; ` inside a source's parentheses (write `(Q20, gap G7)`).
- Fields of every new entry: `Priority: Later`, `Status: open`, `Plan: none`. In "Your words" the
  quote is a `>` line under `- <date> · <path> · <label>`, the label `option you chose` unless stated.
  `I` = `docs/deliverables/d0001-release-3-cleanup/supporting/intake.md`. Write `I` out in full.

| Id | Title (after `## B<n> · `) | Date | Source | Area | Quote (label) |
|---|---|---|---|---|---|
| B65 | A choice says what happens now, what is suggested and what is recommended | 2026-11-22 | I (Q22) | common | `Now, suggested, recommended` |
| B66 | Things are said to the user in words, never ids | 2026-11-22 | I (Q22) | common | `Words, not ids` |
| B67 | Only the user's words are theirs | 2026-11-22 | I (Q22) | common | `Only the user's words are theirs` |
| B68 | Close against the ask | 2026-11-22 | I (Q22) | common | `Close against the ask was a good idea but executed poorly it will need to be revisited and improved on` (label `typed answer`) |
| B69 | Every `## User decision` links a decision record | 2026-11-22 | I (Q20, gap G7) | common | `Sentences now, scripts later (Recommended)` |
| B70 | Progress page: a station name sits a few pixels off | 2026-11-30 | `P` (plan stop Q7) | claude | `A Later backlog entry (Recommended)` |

  - Each quote's file (checked here, whitespace collapsed): B65 to B69 in `I`; B70 in `P` =
    `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261130T103705Z-plan-phase-8-station-name-later-backlog-entry.md`
    (B70's "Your words" line is `- 2026-11-30 · P · option you chose`, `P` written out). The quote
    is the option's label, not typed words (as B63 and B64 give theirs).
- "What is known" and "What is still missing" bullets, copied as written (recheck each cited heading
  or path with `grep -n` at your base; if one is gone, say so in `unsettled:`):
  - B65 known: `- Today \`common/reference/stage-common.md\` → "Asking the user" step 3 asks for the recommended option first and nothing more; the repo's \`CLAUDE.md\` (the AskUserQuestion item) says, for a choice about a finding, to state what happens now, what is suggested and what is recommended (intake Q22).` Missing: `- The sentence, and the text that carries it.`
  - B66 known: `- No AMC text says it. The nearest, \`claude/templates/project-agents.md\` → "Built with AMC", asks for "a few words on each blocking finding" after a review lap (intake Q22).` (row 9 made it "blocking finding"; copy the words at your base.) Missing: same as B65.
  - B67 known: `- \`common/reference/session.md\` → "Asking the user" records every answer word for word with its question; no text covers a summary or a hand-in that passes an agent's own reading or default off as the user's rule (intake Q22).` Missing: same as B65.
  - B68 known: `- \`common/templates/closeout.md\` and \`common/reference/stages/merge.md\` → "Approval" compare nothing with the intake's rough idea; a piece of work should end with what was done, set against the user's own words from intake, and what comes next.` and `- The owner's note, word for word, is the quote above: the first try was a good idea, executed poorly (also \`docs/deliverables/d0001-release-3-cleanup/spec.md\` → "Practices to the backlog").` Missing: `- The redesign of closing against the ask.`
  - B69 known: `- The gaps text, word for word (\`I\` → "G7 · Every user decision has a decision record"): "RULE-1 and RULE-18 ask for a decision record for every answer. \`amc_check.py\` parses \`## User decision\` sections, but no check confirms each links a record in \`docs/supporting/decisions/\`." (release 2's rule numbers)`, `- Proposed: a deterministic check, through step 4's single decision reader.`, `- Today \`common/scripts/amc_check.py\` \`_owner_answer\` reads \`## User decision\` only in a lap file.` Missing: `- nothing`.
  - B70 known: `- A station's name sits a few pixels off its neighbours' when the text under the stations differs in height (no text under Merge, or "closeout written" wrapping to two lines at 360 px); seen in group 15's screenshots of project-a's status, and older than that change; the cause is not tested.` and `- The style is \`.st\` in \`claude/templates/progress.html:96\`. No suite renders the page; \`claude/tests/test_host_layer.py:128, 142, 258\` read its text.` Missing: `- The cause, untested; a fix could only be judged by eye.` (Strip the backslashes; they only escape backticks here.)
- Rewritten lines (each entry's other lines stay as row 4 leaves them; the old `- Now:` line cites
  `readiness.md` or `amc_readiness.py` or removed rules, gone in release 3). Replace the whole line:
  - B44: `- Now: \`common/reference/stage-common.md\` → "Known issues" says a record "names" its issue and place, and \`common/templates/known-issues.md\` gives the line's shape and says nothing about the record, while \`common/scripts/amc_check.py\` \`issue_provenance\` (\`mentions\`) wants each of them word for word. No text covers rewording a line or an issue the user raises unprompted.`
  - B48: `- Now: minor notes are no longer deferred: open minor notes go, word for word, to the next subagent that revises the work (\`common/reference/stage-common.md\` → "Pre-review gate"), and a builder never edits the brief. A change's checker still reads the brief (\`claude/agents/amc-checker.md\` → "full"), and a recheck still diffs from the previous round's commit (same "Pre-review gate" section).`
  - B53: `- Now: a line is added only by a user's decision (\`common/reference/stage-common.md\` → "Known issues"), not recorded at each gate. The brief that fixes a line still lists \`docs/KNOWN-ISSUES.md\` in its \`files\` (same section), so two fixes cannot share a wave.`
  - After the edit B44, B48 and B53 hold no `readiness.md` and no `amc_readiness.py`; "What is still
    missing" stays as it is.
- The new text holds none of `overlaps`, `drift`, `Approved at`, `Touches`, `Shared with` (the
  leftover search S1 over `docs/BACKLOG.md` must find the same lines as at your base).
- The `test` runs the spec's five checks, then the row's checks, with `TMPDIR` set to a folder under
  `~/Projects/amc-probes/` (outside the worktree, never `/tmp`); it does not remove it. It ends with
  the leftover search over `docs/BACKLOG.md`: S1's count equals your base's, since this brief adds
  none. A hit outside `docs/BACKLOG.md` goes in `unsettled:`.
- If a permission refuses a command given here, try no other form: report it in `unsettled:`, a
  blocker for the owner.

## Tests that pin this behaviour

none. `tools/test_backlog.py` builds its own fixture backlogs and does not read `docs/BACKLOG.md`;
no test under `common/tests`, `claude/tests` or `codex/tests` reads it (`git grep -n -i backlog`).

## New names

- `B65` to `B70`: the six new entries of `docs/BACKLOG.md`.
