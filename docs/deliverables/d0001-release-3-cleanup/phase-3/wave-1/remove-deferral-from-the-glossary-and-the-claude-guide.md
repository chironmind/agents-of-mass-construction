---
type: brief
summary: Delete the glossary rows "readiness policy" and "triage", reword "outcome" and "candidate issue", and rewrite claude/AGENTS.md's review-feedback bullet to the every-finding-fixed rule.
phase: 3
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [common/GLOSSARY.md, claude/AGENTS.md]
test: "D=~/Projects/amc-probes/remove-deferral-from-the-glossary-and-the-claude-guide; mkdir -p $D && export TMPDIR=$D && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && ! git grep -n -i -E 'readiness|review-policy|triage|polic|defer|adoption' -- common/GLOSSARY.md claude/AGENTS.md | grep -v -e 'claude-review-readiness/' -e 'deferred_tools_record' && python3 -c \"G=open('common/GLOSSARY.md').read(); A=' '.join(open('claude/AGENTS.md').read().split()); O=[l for l in G.splitlines() if l.startswith('| **outcome** |')]; C=[l for l in G.splitlines() if l.startswith('| **candidate issue** |')]; assert len(O)==1 and len(C)==1; assert '**readiness policy**' not in G and '**triage**' not in G; assert all(x in O[0] for x in ['appended after a fix: the unchanged raw verdict;','fix commit and gate round or later lap','laps used and left','the reviewed and fixed commits','not performed: lap limit reached','Never rewrites the original reply.']); assert 'triage' not in O[0] and 'effective readiness' not in O[0]; assert 'A reported limitation, kept verbatim in' in C[0] and 'triage' not in C[0]; assert all(x in A for x in ['follows the review rule','every finding and checker note is fixed, and only the maintainer','recorded decision leaves one open, which adds a line to','. Raw replies, finding ids, lap limits and review stops stay as they are.'])\"; s=$?; rm -rf $D; exit $s"
status: merged
---

# Remove deferral from the glossary and the Claude guide

## Task

Edit two files so they no longer define or describe triage, the readiness policy or deferral, and say what the
phase restores: every finding and note is fixed, and only the user's recorded decision leaves one open.

## Context

Run from the repo root on branch `amc/d0001/phase-3`. Do not touch any other file, `codex/` included. Line
numbers below are at the branch's HEAD (they match the plan's); recheck with `grep -n` before editing.
`TMPDIR` is a folder outside the worktree (`.git/amc-worktrees/`), as `test` sets it: a sandbox refusal
shows at the first run.

Edit `common/GLOSSARY.md` (a table, one `| **term** | meaning |` row per line):
- Delete the row `readiness policy` (`:44`) and the row `triage` (`:45`) whole. Keep the table's order and
  every other row. No other row cites either term (checked with `grep -n` over the file).
- Row `outcome` (`:38`): rewrite the meaning. Today: "A dated `## Outcome` appended after a fix or triage:
  unchanged raw verdict, effective readiness, laps used/left, each finding's fix or the user's recorded decision
  on it, and actual follow-up coverage. Never rewrites the original reply." New meaning, exactly (the test
  asserts its phrases): "A dated `## Outcome` appended after a fix: the unchanged raw verdict; each affected
  finding id with its fix commit and gate round or later lap, or the user's decision and known-issues line; laps
  used and left; the reviewed and fixed commits; and `follow-up review: due`, `complete` or `not performed: lap
  limit reached`. Never rewrites the original reply." No "triage", no "effective readiness".
- Row `candidate issue` (`:12`): delete "awaiting orchestrator triage" from the first sentence (it becomes
  "A reported limitation, kept verbatim in …"). Keep the rest: fixed, or open only by the user's own recorded
  decision, which lists it as a known issue; "A worker report is not acceptance or authority to fix."
- The rows `finding`, `checker note`, `follow-up lap`, `lap`, `known issue`, `known issues list` and `closeout`
  already hold the new rule: leave them as they are.

Edit `claude/AGENTS.md`:
- The bullet at `:81-86` ("Review feedback on the plugin's own work is triaged under the readiness policy …
  stay as they are.") is replaced by one bullet, same position, same indentation style, reading exactly (line
  breaks free; the test joins whitespace): "Review feedback on the plugin's own work follows the review rule
  (`common/CHARTER.md` → `## Review`): every finding and checker note is fixed, and only the maintainer's
  recorded decision leaves one open, which adds a line to `docs/KNOWN-ISSUES.md`. Raw replies, finding ids, lap
  limits and review stops stay as they are." Name no `docs/supporting/review-policy.md`, no
  `common/reference/readiness.md`, no policy, triage, deferral or selected fix.
- Keep `:78` (`claude-review-readiness/`, a record folder name) and `:180` (`deferred_tools_record`, a Claude
  Code attachment) unchanged.

The `test` runs the suites, then fails unless: the leftover grep below finds only the two kept lines (matched by
content), the rows `readiness policy` and `triage` are gone, and the `outcome`, `candidate issue` and bullet
wording above is present. Leftover grep: `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption" -- common/GLOSSARY.md claude/AGENTS.md`
returns only `claude/AGENTS.md:78` and `:180` (lines holding `claude-review-readiness/` and `deferred_tools_record`). A hit in another file goes in your report as `unsettled:`; do
not edit it.

Not in this brief: `docs/GLOSSARY.md` (the project's) keeps its own rows "Codex-only review code" and
"deferral machinery". Wave 2 deletes `common/reference/readiness.md`; this brief removes the last reference to
it from `claude/AGENTS.md`.

## Tests that pin this behaviour

none. `grep -rn` over `common/tests`, `claude/tests`, `tools` and `codex/tests` for "readiness policy",
"triage", "awaiting the orchestrator" and the outcome and candidate-issue wording finds no test reading these
rows or the bullet. Read but not pinning: `claude/tests/test_host_layer.py:214` reads `claude/AGENTS.md` only
for the removed-reviewer-route words (`codex-review`, `reviewer_cwd` and the like), which this edit does not
touch; the candidate-issue test (`:166-177`) reads the agents, not the glossary.

## New names

none
