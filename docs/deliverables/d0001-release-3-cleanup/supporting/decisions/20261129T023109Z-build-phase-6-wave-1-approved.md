---
type: log
summary: build-phase-6-wave-1-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Wave 1 of phase 6 (scripts) is merged into the phase branch: three changes. (1) The common checks now have one reader per record (known-issue lines, review records, the run lock, labels and dates), with the progress page's known-issue "fix when" fix. (2) The Claude host's status returns only the three window meters: usage by deliverable and the token report are out of it. (3) The progress page shows only the window meters.

Readiness: Codex reviewed each change once (1 of 5 laps each) and found nothing: ready, three times, and the effective result is ready with nothing open, deferred or accepted. The checkers raised one note, a minor one: the merged reader of review records treated unusual line breaks as line starts, so it could count an owner's answer as recorded where the old code did not. Under your standing word it was fixed before Codex's review, passed a checker's reading of the fix, and Codex reviewed the change with the fix in it. Each change passed its own test and the five checks; the five checks also pass on the phase branch with the three changes together, and the Codex suite (304 tests) passed on that same combination. Worth knowing: Codex's reviews took about 50, 55 and 95 seconds. On the two smaller changes its session read the whole diff and every touched file; on the common checks change it read the whole diff, and the script and its main test file in ranges around the changed code, not whole.

Next is wave 2, one brief (Sonnet, high effort): trim the compact status and the stage marker, skip the usage read for compact status, and put the Claude host's lap reader on the shared pattern. Continue, or stop?

Approval brief (from a fresh read-only writer, word for word):

**Approval brief: wave 1, phase 6 "scripts", d0001 (branch amc/d0001/phase-6 at ded198db)**

**1. What wave 1 built**
1. Common checks: each record now has one reader, in `common/scripts/amc_check.py`. That covers known-issue lines, list files, lap files and the open-findings split, the run lock, labels, stamps and dates. The page's "fix when" no longer ends with "— decision: <path>". The lock record is now `{time, what[, deliverable]}`. (brief merge-the-duplicated-readers → Task, Context; commit 3848f7d7)
2. Status listing laps and the lock now call `review_root` once. This is checked by new index-call-count tests. (same brief → Tests (b); gate record, Round 1)
3. Claude host: status returns only the three window meters and no longer runs the token report. Usage by deliverable is gone. `usage` runs on request only, and `_epoch` is loaded from the status-line script. Files: `claude/scripts/amc_host.py`, `claude/tests/test_usage.py`. (brief take-usage-by-deliverable → Task; commit 69a6bff1)
4. Progress page: the heading is "Usage windows" and shows only the meters. Both token tables and their helpers, constants and CSS are removed. The host file's "Usage" bullet and one page test were updated. (brief show-only-the-window-meters → Task; commit 87f46b74)
5. The diff for the wave is 8 files, +364 and −395 lines. (`git diff --stat 28756b69..ded198db`)

**2. Deliberately not done, or left for later**
- A five-part known-issue line is not parsed and shows as the fallback. (plan → `## Approach`, "For the owner at the plan stop")
- There is no single atomic-write helper. `write_atomic` in the status-line script stays, because common cannot import from `claude/`. (brief merge-the-duplicated-readers → Context, S27)
- No Git-read cache is built. (plan → `## Approach`, "The re-measure")
- Wave 1 did not touch `codex/`, `docs/KNOWN-ISSUES.md` or `docs/BACKLOG.md`. The Claude host's own lap pattern waits for wave 2. The stage marker's "deliverable <id>" in `stage` waits for wave 2. The compact trim also waits for wave 2. Codex's matching change is one handoff in wave 3. (plan → `## Waves`; take-usage brief → Context)

**3. Judgement calls**
- The builder's first unsettled point was the lock file's mode and trailing newline. `lock take` now makes a 0o600 file, and the start's lock now ends with a newline. The checker settled it as no note: the brief gives no mode, and no test pins the old one. (gate record, merge change, Round 1)
- The builder's second point was `_lap_parts` cutting at every `splitlines()` break in strict mode. The checker raised it as note G1-1 (minor), with an example where `_owner_answer` could return True after a lone `\r`. (same gate record)
- G1-1 was fixed now under the owner's standing answer, as send-back 1 of 2. Commit 0c564054 cuts the strict branch at `\n` only, and a new test covers it. The checker confirmed the fix by reading the code, not by running it. (gate Round 2; decision `20261122T175241Z-intake-minor-findings-fixed-now.md`)
- A fresh builder did the fix after the phase branch was merged into the brief's branch (d52dcd38). Its new test fails at d52dcd38 and passes at 0c564054. (gate Round 2)

**4. Checks that ran and passed**
- Each brief's own `test` passed at its gated revision. The merge change's also ran the Codex suite of 304 tests. (gate and lap Outcomes)
- All three changes together at ded198db, run by the session: common 136 tests, Claude 56, tools 32, plugin validation passed with warnings, backlog 62 entries with 0 errors. (your task text; spec → `checks`)

**5. Limitations**
- None. No gate or review record shows a finding that is deferred, accepted or open. Every lap has "Findings: None" and nothing open. (lap files → `## Open findings`)
- Not exercised: the take-usage checker says nothing was tried against real transcripts, only code paths. (gate record, take-usage, Round 1)

**6. Review coverage** (every lap used 1 of 5 and had Codex gpt-6-astra at xhigh)
- Merge readers: gate Round 1 found one minor (G1-1). Round 2 resolved it and passed, with 1 of 2 send-backs used. The lap reviewed 0c564054, verdict ready. Codex read the brief, glossary and whole diff, `test_deliverables.py` whole, and only line ranges of `amc_check.py` and `test_amc_check.py`. (lap-1 → `## Outcome`)
- Take usage: gate Round 1 passed with no note and 0 of 2 send-backs. The lap reviewed 69a6bff1, verdict ready. Codex read the brief, glossary, whole diff and each file the diff touches. (lap-1 → `## Outcome`)
- Progress page: gate Round 1 passed with no note and 0 of 2 send-backs. The lap reviewed 87f46b74, verdict ready. Codex read the same set as for take usage. (lap-1 → `## Outcome`)

**7. What "continue" permits**
- Wave 2 is one brief, "Trim the compact status and the stage marker, and share the lap-file pattern". It makes compact status carry deliverable `{id, title}` and deliverables `{id, title, complete}`. Compact status skips the usage hook, `stage` names no deliverable, and the Claude host reads lap files with the shared `LAP_FILE` pattern. Model sonnet, effort high. (wave-2 brief → Context items 1-4)
- It starts in a fresh context, and its brief is still `approved`, not building. (wave-2 brief → frontmatter)

**Unsettled or contradicted**
- Nothing is contradicted. The merge change's `status: merged` and its final commit ded198db agree with the lap files.
- Gaps in the records:
  - The take-usage and page gate records do not list the commands run. They say only "pass", and their lap Outcomes say the checks passed. (gate records, Round 1)
  - I did not read the source files, so I could not independently check the diff or the leftover greps.
  - The five-check results at ded198db come from your task text, with no record in a file I read.

No file was written. No candidate issues.

**Options:** Continue (Recommended) — Commit the wave approval; wave 2 then starts in a fresh context after you clear (/clear, then /amc:pbbm). | Stop — Write the handoff note, commit it, and end the run; /amc:pbbm resumes at wave 2.

**Answer:** Continue (Recommended)
