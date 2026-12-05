---
type: supporting
summary: S13, the look that opens group 8 (status and bookkeeping) - what the text embedded in project-a's shell commands is. Shell commands were $71.3 of project-a's $294 output cost; most of their text is records and edits written through the shell (gate records, files written with cat, find-and-replace edits in Python), and only $3.7 of it reaches amc_check.py. Measurement only; no change proposed.
---

# S13: the text embedded in project-a's shell commands

Measured 2026-11-19 from project-a's Claude Code transcripts
(`~/.claude/projects/-home-user-Projects-project-a/`): the 32 run sessions
and their 734 subagents. The 33rd session (the owner's policy adoption of 2026-11-19; 18
calls, 5.6k characters) is left out and changes no figure. Input to group 8's plan in the
map of open work; it proposes nothing.

## Method

- Every Bash command, counted once by its tool-use id, is split into here-document bodies,
  quoted text of three or more words, and the command text around them (paths, flags, `cd`,
  variable setup, short quoted values).
- Each embedded piece is traced through temp files and shell variables, within a command and
  to later commands of the same transcript, to the command that takes it: the
  `amc_check.py` subcommand and option, `git commit`, `codex exec`, a script, or else the
  file written. Commands that only show or check a file (`cat`, `grep`, `git add`,
  `amc_check.py frontmatter`) are not counted as its destination.
- Output tokens are recorded per response, not per tool call. A piece's tokens are its
  characters times the 2026-11-17 rate (the 10th percentile of output tokens per visible
  character over responses with 6,000 or more visible characters: 0.417, about 2.4
  characters per token), scaled down where a response's visible text would exceed its
  output. Cost is at each model's list output price per million (Fable 5.2 $40, Fable 5.1
  $50, Opus 5.5 $20, Sonnet 5.5 $10). **Every token and cost figure is an estimate.**
- Shell parsing is by pattern. 157k characters of embedded text (3.5%) went to temp files
  whose reader was not traced (mostly copies of the checker's reply).
- One stdlib script, run from outside the repo and deleted afterwards (owner's choice,
  2026-11-19).

## Totals

7,527 commands, 6.85M characters, about 2.85M output tokens, about $71.3: 24.2% of project-a's
$294 output cost (11.57M output tokens).

| | Characters | Cost |
|---|---|---|
| Embedded text | 4.40M (64%) | $44.2 |
| Command text around it | 2.45M (36%) | $27.1 |
| Orchestrator, 2,149 commands (Fable 5.1 and 5.2, a little Opus 5.5) | 2.63M | $47.3 |
| Subagents, 5,378 commands (Sonnet 5.5 and Opus 5.5) | 4.21M | $24.1 |

## 1. Which commands carry the text

Share of the $71.3. "Orchestrator" is its part of each cost.

| Destination | Share | Characters | Est. tokens | Cost | Orchestrator |
|---|---|---|---|---|---|
| Command text (paths, flags, `cd`, variable setup) | 38.0% | 2,448k | 1,021k | $27.1 | $19.2 |
| Files written through cat, tee or echo | 20.6% | 1,572k | 655k | $14.7 | $8.6 |
| Python scripts (here-document or `-c`) | 17.6% | 1,711k | 714k | $12.6 | $3.8 |
| Other (grep patterns, echo to the terminal, ...) | 6.7% | 362k | 151k | $4.8 | $4.0 |
| `amc_check.py` arguments and bodies | 5.2% | 215k | 89k | $3.7 | $3.7 |
| Temp files with no traced reader | 3.5% | 157k | 66k | $2.5 | $2.2 |
| Arguments of the session's own scripts (`gate.sh`, `finish.sh`, ...) | 3.3% | 141k | 59k | $2.3 | $2.3 |
| `git commit` messages (1,207) | 3.2% | 159k | 66k | $2.3 | $2.0 |
| Codex review prompts (temp file, then `codex exec`) | 2.0% | 80k | 33k | $1.4 | $1.4 |

Inside the larger rows:

- **Command text:** inspection (grep, sed, awk, head, ...) $6.0; variable setup $5.0;
  `amc_check.py` calls $3.6; git $3.3; `cd` $2.6; cat, echo and printf $2.3. The
  `amc_check.py` path with `--host` takes 177k characters; absolute project-a and worktree paths
  485k.
- **Files written:** gate records $5.1 (orchestrator); code and data files $4.1 (builders,
  whole test files through `cat >`); review records $1.4; `KNOWN-ISSUES.md` and
  `issue-candidates.md` $1.1; briefs $0.9 (writers); phase plan, amc-notes, intake and other
  documents about $2.
- **Python scripts:** find-and-replace edits of code $6.0 (builders, 321 scripts); edits of
  documents $2.5; read-only checks $1.8; text handed to a script as input $1.8.
- **Own scripts:** the orchestrator wrote `gate.sh` in its scratchpad and passed each
  checker's notes to it as a here-document: $1.9.

By role, embedded text then command text: orchestrator $28.1 and $19.2; builders $11.2 and
$4.2; writers $4.7 and $2.4; checkers $0.1 and $1.0.

By stage, all shell text: build phase 1 $29.9; build phase 2 $8.1; build phase 3 $6.1;
briefs phases 1 to 3 $9.8; every other stage $3.4 or less.

Examples (first characters):

- Gate record: `type: log` / `summary: Pre-review gate of spec/risks: each round's checker
  notes, word for word (RULE-11).`
- Python edit (builder): `p='tests/gpu_parity_momentum_cci.rs'` / `s=open(p).read()` /
  `s=s.replace("""        &[cases[0].config_for_mismatch()], ...`
- Decision body: `Question: Spec revision 1, open point 1 of 7. Parity becomes "GPU and CPU
  agree within 1e-6 relative". ...`
- Codex prompt: `You are the adversarial reviewer (RULE-3) of the change for one brief, in
  this worktree. Read only: ...`
- Commit: `build phase 1: outcome of lap 1 on phase-1/wave-22/port-chart-trends-targets`

## 2. What reaches `amc_check.py`

| Subcommand and option | Share | Characters | Cost | Pieces | How |
|---|---|---|---|---|---|
| `decision --body-file` | 57% | 129k | $2.1 | 67 | here-document to a temp file |
| `status --activity` | 18% | 34k | $0.7 | 270 | inline, about 125 characters each |
| `status --question` | 12% | 25k | $0.4 | 82 | inline |
| `review --summary` | 6% | 10k | $0.2 | 95 | inline |
| `status --out`, `lock --what`, `approve --message`, `issues -m`, ... | under 7% | | | | |

The 1,195 commands that name `amc_check.py` are 2.04M characters and $17.5 (37% of the
shell cost). Of that, $3.7 is text going to `amc_check.py`. The rest is work chained into
the same command: command text $6.4, gate records $2.7, commits $1.3, Codex prompts $0.7,
review records $0.6.

Calls by subcommand: `temp` 596, `budget` 446, `status` 327, `mark` 279, `frontmatter` 128,
`codex-meta` 100, `review` 96, `snapshot` 90, `caps` 84, `stray` 83, `diff` 81, `decision`
77, `lock` 74.

## 3. How much is said twice

Each line of embedded text with 20 or more characters, checked against the same transcript:
first against its earlier shell calls, then its earlier messages and launch prompts, then
files it wrote with Write or Edit, then everything that had entered its context (reads,
command output, subagent reports).

| | Share | Characters | Cost |
|---|---|---|---|
| New | 68.7% | 3,017k | $28.4 |
| Already in the context | 16.6% | 731k | $8.8 |
| Repeat of an earlier shell call | 7.3% | 321k | $4.5 |
| In a file the session wrote with Write or Edit | 0.5% | 24k | $0.2 |
| Repeat of an earlier message or launch prompt | 0.2% | 9k | $0.2 |
| Short lines, not tested | 6.6% | 290k | $2.2 |

Pieces identical to an earlier piece anywhere in the run: 140k characters, $2.4.

Where it concentrates:

| Destination | Already in context | Repeat of an earlier call |
|---|---|---|
| Copies of the checker's reply (temp files) | 94% | 0% |
| Gate records | 59% | 2% |
| Codex review prompts | 24% | 42% |
| Decision bodies | 24% | 1% |
| Python edits of code (the old side of each replace) | 17% | 5% |
| `git commit` messages | 1% | 27% |
| Read-only Python checks (re-runs) | 0% | 32% |
| Briefs written through cat | 1% | 0% |

## 4. The 2026-11-17 figures

They reproduce: 6.85M characters (6.85M); 68.4% in commands with a here-document (68%);
28.4% `amc_check.py` (28%); 24.2% of $294 at 2.40 characters per token (24%).

Two of them measure less than their wording says:

- **68%** counts the whole of every command that contains `<<`. The here-document bodies
  are 56.4% of the characters.
- **28% `amc_check.py`** labels each command by the first `.py` or `.sh` name in it, so a
  command that writes a gate record, commits and then calls `amc_check.py` counts whole.
  Text that reaches `amc_check.py` is 3.1% of the characters (5.2% of the cost).

So S13's "much of it to `amc_check.py`" does not hold: most of the text is records and
edits written through the shell.
