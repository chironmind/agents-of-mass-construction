---
type: log
summary: Exploration for d0001's intake - the demo tools and tools/backlog.py: what each does, when it was last used, and what each part costs.
---

> Written during intake on 2026-11-22, before the owner's answers. Where it differs from `../intake.md`, the intake record decides.

# Demo tools and backlog tooling: what they do and whether they are needed

Scope: `claude/demo/`, `common/demo/`, `tools/backlog.py`, their tests, `docs/templates/`, the guide
sections about them, and `docs/supporting/backlog/`. Read-only. **V** = verified (read or searched),
**I** = inferred. "Calls" means Bash calls in this repo's Claude transcripts (`~/.claude/projects/-home-user-Projects-amc`), counted raw, so repeats may be included.

## 1. Demo tools

| | `restart.py` (557) | `audit.py` (469) |
|---|---|---|
| What | Archives a finished demo run in `~/Projects/project-t`. It tags old main `run-N/amc-X`, renames the `amc/*` branches, builds `archive/amc-X/` (files, outputs, memory, `--add` files, `.git` state, usage.json, audit.json, RUN.md) and commits it as the single root commit of a new main. `--clean` deletes the leftovers after a byte-for-byte compare. **V** | Splits a window's Claude context tokens into fixed start, own output, new input and after a drop, then estimates where the new input came from by category (reads, reports, bookkeeping, …). Also gives turn types and a chars-per-token check. `--keep DIR` copies the window's Claude and Codex transcripts, with a byte check. **V** |
| Created / last changed | 2026-11-02 / 2026-11-15 (`d6f27a06`, archives deliverable start journals) **V** | 2026-11-03 / 2026-11-15 (`4a8e46f0`, deliverable attribution) **V** |
| Last run | **2026-11-21 20:29–20:42**, from `~/Projects/amc-release`: dry run, `--apply`, `--clean` to archive demo run 6 (a Codex 0.1.1 run of 2026-11-05/06). Logs are in `~/.local/share/amc/runs/project-t/run-6/restart/`, and project-t's commit is `20d7a15`. Also a dry run 2026-11-20 16:50. **No record of it in this repo** (no file names `amc-codex-0.1.1`). **V** | Standalone: **2026-11-14** on `project-a` (window 11-07 to 11-09), with no record in `docs/` **V**. Through restart.py, 2026-11-21 (`--keep`: 218 Codex files, 105 MB). **V** |
| Who refers to it | `claude/AGENTS.md:37,53,197`; nothing in `common/reference`, `claude/reference`, the skills or the agents **V** | `claude/AGENTS.md:37,54,179-200,311-313` (step 4 of the RULE-30 release checklist: run it as a transcript-format check) **V** |
| Charter tie | `:37` cites RULE-26. RULE-26 only defines the demo project; it says nothing about restarting (`CHARTER.md:315-318`) **V**. "v1 is done when" is met "on its own demo run" per edition (`CHARTER.md:376-386`) **V** | `:37` cites RULE-32. RULE-32's "token use per stage, role and model" is met by `usage` (`amc_host.py:384-458`) **V** |
| Ships in the plugin | Yes: `claude/` is the plugin root, and `~/Projects/amc-release/claude/demo/` holds both **V** | same |

**Use after 2026-11-06:** only the run-6 archive (restart, plus audit's `--keep` and an audit.json) and the ad hoc project-a audit of 11-14. **V**
The audit's own split last fed a recorded decision in v1.4 step 7 (`v1.4-build/run3-audit-fixed.txt`, 2026-11-04) and run 4's report (`v1.5-build/run4-report.md:27`, 2026-11-05: totals and the unresolved share). **V** Nothing since. **I**

**What audit.py gives that `usage` does not:** the exact context split, the estimated split by source, turn types, drops, start and largest context, and the format checks (unresolved share, chars per token). **V**
`usage` gives what audit lacks: the model column, deliverable attribution, Codex tokens per lap and Codex's weekly reading. audit.py's per-role totals equal `usage`'s by design (`audit.py:13`). **V**
For Codex runs, audit.json is **empty** (runs 5 and 6: 0 requests), so only `--keep` did anything. **V**
audit.py imports amc_host's private helpers (`_json_lines`, `_line_time`, `_session_stage`, `_usage_paths`, `_parse_time`, `_main_root_time`; `audit.py:209-217,449-453`), so any cleanup of `amc_host.py` must keep them or break it. **V**

**What each run's archive actually used** (`git-state/manifest.json` in each `archive/amc-*`). **V**

| Run | outputs | memory files | symlinks | `--add` | .git state | audit.json |
|---|---|---|---|---|---|---|
| 1 (v1.1) | 5 | 4 | 0 | – | 0 | no |
| 2–4 (v1.2–v1.4) | 0 | 0 | 0 | run 4 | 10–20 (`amc-runs`, usage log) | runs 3–4 |
| 5–6 (Codex) | 0 | 0 | 0 | yes | 0 / 10 | empty |

**Parts with no evidence of use:**
- Symlink handling (`restart.py:86-110,278-279,440-452`, about 20 lines **I**; tests `test_restart.py:343-366`): no symlink in any archive. **V**
- The deliverable-start journal gate and its archiving (`restart.py:43-45,143-150`; test `:267-279`): no archive holds `amc-deliverable-starts`. **V** B24 proposes dropping the start journal altogether. **V**
- The `amc-worktrees` rmdir (`:509-510`), and the lock and worktree preconditions (`:139-142`): no record that they ever fired. **I**
- Outputs and memory (about 40 lines **I**): used by run 1 only. **V**

audit.py's context-split engine (about 400 lines, 14 tests **I**) has no use after 11-14. Its `--keep` (`:379-434`, about 66 lines with main and the docstring **I**) is what restart.py needs.

**Verdicts:**
- **restart.py:** not needed unless the owner still runs the demo. A demo run from the release is noted as waiting on the owner's word (auto-memory). If it is kept, it could be somewhat smaller (about 35 lines with no evidence of use, plus about 40 used once, **I**), but it cannot be cut much while it deletes files on a machine with no backups. Its RULE-26 citation is wrong.
- **audit.py:** not needed as is. Keep `--keep` (about 66 lines) only if restart.py stays. The split engine (about 400 lines) stays only if the owner still wants token composition, or the RULE-30 format check.
- **`common/demo/rough-idea.md`:** needed for as long as there is a demo. The Codex package ships it (`codex/scripts/amc_package.py:14`). **V**

## 2. `backlog.py` by subcommand

Line counts come from function spans (**V**). The split of the shared code is mine: the git helpers, the section keys and `Entry.touches/declared` count as "touches machinery".

| Sub | Own code | Tests | Purpose | Real catch on record | Would a sentence or `grep` do? | Verdict |
|---|---|---|---|---|---|---|
| `check` | about 216 incl. parsing and main (plus 44 lines of touch, Approved at and Commits checks, counted under machinery) | 10 tests, about 100 lines | fields, ids, sources exist, quotes word for word, Known gap has its KNOWN-ISSUES line | 3 runs with errors, 208 calls (**V**, transcripts): B7, B37 and B38 lines not yet written (build order, 11-20); B1's touch heading renamed (machinery, 11-20); B60's Source label split on "; " (11-22). **No retyped quote caught outside deliberate breaks** (**V**) | The quote check: no plain grep replaces it (**I**). The field checks: a sentence | owner's call; at most the quote check |
| `list` | 20 | 1 test, 11 lines | open entries by priority, 52 lines (6.8 KB) against a 97 KB file | – (54 calls) | `grep -nE '^## B\|^- (Priority\|Status):' docs/BACKLOG.md` gives 183 lines, unsorted (**V**) | marginal |
| `show` | 21 | 2 tests, 17 lines | prints one entry for `/amc:intake` | none. Added 11-22 (`c639103d`). d0001's intake took the owner's message, not an entry (**V**). The owner called it "useless stuff" | Read with an offset, or "copy the entry to a file" | remove |
| `overlaps` | 67 | 4 tests, 45 lines (+ SectionKeys: 7 tests, 48 lines) | sections shared by open entries; planned pairs must name each other | exited 1 once (11-21, B1 against B6 and B11). It produced "Shared with" lines and "no design is shared" (`516f950c`). Codex L1-1: it *missed* shares (class keys), so entries were edited (`32fdad1a`) **V** | "name any open entry that changes the same files" | remove (see B60) |
| `drift` | 35 (+23 shared with commits) | 1 test, 28 lines | commits after approval that touch the declared sections | release 1: every hit was the entry's own handed-over change or a fix it asked for; the rest "none" (`release-1/plan.md:373-516`) **V** | only `approved`/`built` entries qualify, so only B10 and B11 are left (`AGENTS.md:198`) **V** | remove |
| `commits` | 40 (+23) | 4 tests, 49 lines | a built entry's commits against its declared touches | found undeclared touches 3 times (B3–B6 test changes; B3 `_saved_review_text`; B8 `(module)`). Each time the entry's Touches were edited, nothing more (**V**) | the plugin's `diff` already checks each brief's files (`amc_check.py:353`); `git log -E --grep='^Backlog: .*\bB8\b'` finds 23 commits (**V**) | remove |
| `touched` | 10 | 2 tests, 28 lines | prints a commit's touch lines, to fill Touches | helper (28 calls); missing from `AGENTS.md` Commands (**V**) | `git show --stat` | remove with Touches |

## 3. The "touches" machinery

- **`backlog.py`:** about 452 of 708 lines (64%): the git helpers, section keys (`:83-195`), `Entry.touches/declared/is_open`, the touch, Approved at and Commits checks, overlaps, commits, drift, touched, and their argparse. **V** (tally)
- **Tests:** about 225 of 434 lines, 20 of 33 tests. **V**
- **Guides:** about 43 lines in `AGENTS.md` (Commands `:137-139`, Statuses `:174-175`, Touches `:177-184`, "An entry as a deliverable" `:186-198`, "Overlapping entries" `:200-216`). Also `CLAUDE.md:14`, `BACKLOG.md:13`, about 17 of the entry template's 50 lines, and 5 of plan-summary's. **V**
- **`docs/BACKLOG.md`** (61 entries; 1,967 lines): **V**
  - **Touches:** 61 headings + 307 item lines + 61 blank lines = **about 429**.
  - **Approved at and Commits:** **122** lines, of which 16 are filled in (9 Approved at, 7 Commits).
  - **"Shared with":** 6 lines.
  - **Total:** about **557 lines (28%)** exist to feed the machinery.
  - Not counted above: Plan (61 lines, 9 filled in; also shown by `list`) and Area (61; only `check` validates it).
- **Did any report change a decision?** None found in the build record (`backlog/plan.md:430-500`), release 1's progress, the B8 record, or the commit messages since 11-20 that mention overlaps or drift. **V** Every report ended in edits to the entries themselves. The pre-review's 10 findings include 4 bugs in this machinery, and Codex's L1-1 found a fifth (`implementation-lap-1-claude-prereview.md`, `32fdad1a`). **V** The group 4/5 overlap the owner raised was measured before the tool existed (`backlog/plan.md:138`). **V**
- **Structure:**
  - RULE-33's run lock allows one deliverable at a time (**V**).
  - A deliverable entry goes from `planned` to `done` (`AGENTS.md:189-195`), so drift never applies to one (**I**).
  - The owner chose two things that pull in different directions:
    - B58 (11-21): the project list keeps "your words, date, priority, what is known, what is missing", and "Touches and the overlap checks stay this repo's own tooling".
    - B60 (11-22): "Overlap tracking" picked as a question for the process. **V**

## 4. Floor for the backlog tooling

| Step | `backlog.py` | Tests (lines/tests) | Guide lines | BACKLOG.md | What is lost |
|---|---|---|---|---|---|
| 0 today | 708 | 434 / 33 | about 51 (AGENTS) + 3 (CLAUDE) + 7 (BACKLOG header) + templates 89 | 1,967 | – |
| 1 drop the touches machinery and the Approved at/Commits fields | about 256 | about 209 / 13 | about 8 | about 1,410 | automatic overlap, drift and commit reports (none changed a decision). Commits stay findable through `Backlog: B<n>` lines |
| 2 also drop `show` and `list` | about 215 | about 180 / 10 | about 4 | same | the sorted 52-line view (grep: 183 unsorted lines, or reading 97 KB, about 24k tokens **I**); exact extraction of one entry |
| 3 no script | 0 | 0 | one paragraph | could also drop Source/Area | the word-for-word quote check (the one barrier against agents paraphrasing the owner), the id/status validation, the Known gap ↔ KNOWN-ISSUES pairing, and the `check` line in every deliverable's spec (`AGENTS.md:76-77`) |

Step 2's script is mostly field validation. A quote-only check would be roughly 60–80 lines (**I**).

## 5. Tests

| File | Lines | Tests | Only for code removed above |
|---|---|---|---|
| `tools/test_backlog.py` | 434 | 33 | about 225 / 20 (touches) + 28 / 3 (`show`, `list`) **V** |
| `claude/tests/test_restart.py` | 377 | 20 | all, if no demo; otherwise about 37 lines / 3 (symlinks, the deliverable start) **V** |
| `claude/tests/test_audit.py` | 336 | 18 | all, if no demo; about 280 / 14 if only `--keep` stays **I** |
| **Total** | 1,147 | 71 | |

## 6. Guides

- **Lines that only explain these tools:**
  - `AGENTS.md`: about 51 for `backlog.py` (`:26,60-61,77,133-139,174-175,177-216`).
  - `claude/AGENTS.md`: 28 for the demo tools (`:37,53-54,179-200,311-313`) and 1 for the tools suite (`:49`).
  - `CLAUDE.md`: 3 (`:13-15`).
  - The backlog commands appear in three places: `AGENTS.md:133-139`, `CLAUDE.md:13-15` and `BACKLOG.md:10-14`. **V**
- **Where they disagree** (all **V**):
  1. The entry template (`:39`) says a "Shared with" line is "only for a plan saved before the backlog". `AGENTS.md:191-192` says a deliverable declares it in the entry.
  2. "Approved at" is "the commit that saved the approved plan" (`AGENTS.md:174`, template `:29`), but "the commit that approved its spec" for a deliverable (`AGENTS.md:193`).
  3. When to run `overlaps`:
     - `CLAUDE.md:14`: before planning.
     - `AGENTS.md:187`: before intake.
     - `AGENTS.md:201`: before writing a plan.

     The plugin's plan stage never mentions `backlog.py`.
  4. `AGENTS.md:198` limits drift to hand-made plans. Rule 5 (`:213`) states it with no such limit.
  5. Intake's input:
     - `AGENTS.md:60-61`: `show B<n> > file`, then `/amc:intake <file>`.
     - `claude/AGENTS.md:62-66`: "the entry's text", with no `show`.
  6. `touched` is in the docstring (`backlog.py:12`) but not in Commands.
  7. `claude/AGENTS.md:37` ties restart.py to RULE-26 and audit.py to RULE-32. Neither rule asks for them.
  8. `claude/AGENTS.md:78-82` lists `demo-restart/` among the record folders but not `backlog/` or `release-1/`.

## Could not tell

- Whether the 11-14 project-a audit informed anything: there is no record.
- Whether Codex prunes its session files, which decides whether `--keep` matters for Codex runs.
- Whether release 1's "drift: none" readings prevented a mistake: a negative result is not recorded as a decision.

## Questions only the owner can answer

1. Will the demo be run again, and with which edition? If so, must it reset the same `project-t` repo with in-repo archives, or could each run start in a new folder?
2. Do you still want the per-source token audit, or are `usage`'s totals enough? Should it stay the format check at each Claude Code release?
3. You picked "Overlap tracking" for the process (B60, 11-22). Should this repo's touches machinery live until then, or go now that one deliverable runs at a time?
4. Is the word-for-word quote check worth a script, or is a sentence to the agent enough?
5. Is a grep or a sentence enough in place of `list`?
6. Can Approved at and Commits go, with commits found through the `Backlog: B<n>` lines?
7. B10 and B11 (the last `approved` entries): when they become deliverables, does drift still matter for them?
