---
type: log
summary: Triage of Codex's implementation lap 1 on the backlog and the release set-up (B1, B2) - verdict ready, no blocking finding; its two minor findings are both fixed. L1-1 - backlog entry B24 declared the class Lifecycle, which does not key its methods; B24, and B10 and B21 with the same pattern, now name the methods, and the two texts on touch keys say so. L1-2 - the build record gave 27 tools tests where the committed suite has 28. Also what the reviewer said it checked, how the lap ran, its tokens and Codex's weekly reading. In prose, with no machine block. No further lap.
---

# Implementation lap 1 disposition

The raw verdict is **ready**. It was the first lap on the change: the plan's records
`384073ff`, the build `7b243764`, `d4612855` and `72dd2024`, their record `ae89e129`, the
pre-review fix `d2b3ef92` and the overlap settlement `516f950c`, read at `54985d0c`. No
blocking finding is open.

## The findings

Both are MINOR, so the session decided each by context (RULE-36). Both are fixed, in the
commit that holds this record. Neither gets a known-issues line or a backlog bullet
(release 1, rule 4).

### L1-1, fixed: a class name does not key its methods

B24's entry declared `common/scripts/amc_context.py` → `Lifecycle`. The script keys a
method as `Class.method`, and a class name alone keys only the class's lines outside its
methods. So the declaration left out every method S32 changes, and `overlaps` did not show
what B24 shares with B20, B21 and B22. The reviewer calls it MINOR "because B24 is
unplanned Later work and does not block the release".

- **B24** now names S32's methods one by one: `save`, `records`, `pending`, `_next_id`,
  `start`, `_committed`, `_resume`, `decision`, `recover` and `_abandon`. They come from
  S32's line ranges (`docs/supporting/consistency-audit/pass-2-scripts.md`: lines 204 to
  225, 283 to 289, 362 to 372 and 375 to 510), mapped with the script's own `section_keys`.
  `amc_context.py` has not changed since the audit. `Lifecycle` stays, for the class's
  docstring.
- **The same pattern elsewhere.** A scan of every entry found four class names declared
  alone on a script:
  - B21's `_Core` gains `_Core.__getattr__`, its one method (S35).
  - B10's `Source` gains `Source._path`, `Source.exists`, `Source.list` and
    `(new) Source._tree`, the methods its approved plan's design 1 changes. B10's plan is
    revised before its lap, and the revision rewrites its touches with the rest; its entry
    says so.
  - B4's `Controller` (`codex/scripts/amc_run.py`) is right as it is. B4 declares it
    beside the seven methods its commits touched, and `commits B4` finds every touched
    section declared.
  - B24's `Lifecycle` is the finding.
- **So that it is not declared again,** the two texts on touch keys say that a class name
  alone keys only the lines outside its methods: `AGENTS.md` → "Backlog" and
  `docs/templates/backlog-entry.md`.
- **The script is unchanged.** A class name is a valid key, for a change to a class's own
  lines.
- **After the fix:**
  - `check`: 57 entries, 0 errors.
  - `overlaps` exits 0 and shows 88 shared sections, four more than before:
    `Lifecycle._committed` (B21, B24), `Lifecycle._next_id` (B22, B24),
    `Lifecycle.decision` (B22, B24) and `Lifecycle.recover` (B20, B24). None of those
    entries has a plan, so the planned pairs are the same 11, each naming the other.
  - `drift B10`: no declared section changed after approval.

### L1-2, fixed: 28 tests at the build, not 27

The build record gave the `tools` suite as 27 tests in two places ("Step 1" and
"Results"). The committed suite has 28 test methods at `7b243764` and at `72dd2024`, and
`7b243764`'s message says 28; `d2b3ef92` adds three, which gives today's 31. The
pre-review's finding 9 had asked for this, and its fix corrected the commits and added "31
after the pre-review's fixes" but left the 27. The reviewer calls it MINOR "because it does
not affect release behavior", and says it did not rerun the old suites.

- Run again here at `7b243764`, in a temporary worktree under `~/Projects/amc-probes/`,
  removed after: 28 tests, OK. `tools/` is the same at `72dd2024`.
- Both counts in the build record now say 28, with a note under "Results". No record says
  where the 27 came from.
- This lap's request repeated the 27 from the build record, under "Verified by the build,
  and at `HEAD`". It is left as sent: the lap's record holds it as the prompt.

## What the reviewer found sound

Said in its progress messages (below):

- the script "appears to implement the requested section keys and commit-range rules"
- the section keys on the Codex edition's files are sensible (`touched d8541ee4,045c8dd8`)
- the migration keeps all 38 entries' priorities, dates, areas and quoted words
- the 19 entries from the projects' notes keep their triage sources and priorities
- the settlement of `516f950c` for B1 with B6 and B11 "matches the history"

Asked, and not reported on either way: whether the Codex edition can follow the guides
(point 4 under "Judge"), and whether any plugin behaviour changed (point 5). The reply
holds the two findings and nothing else.

## What the reviewer said it checked

The session's five progress messages are quoted here because the lap's event file is
deleted once recorded. Its sixth message is the reply.

1. "I’ll review the scoped commits and the current files against the approved design, then
   check the backlog commands where the read-only sandbox permits."
2. "The script appears to implement the requested section keys and commit-range rules. I’m
   checking them against the adaptation commits and tests, then checking the migration
   records and release instructions."
3. "The live checks pass: 57 entries, all 11 planned overlap pairs named on both sides,
   B1–B6 touches declared, and no drift for B1 or B2. The sampled adaptation commits also
   produce sensible function, method, heading and test-class keys. I’m finishing the
   source-record checks and looking for gaps those passing checks might miss."
4. "The migration preserves all 38 original entries’ priorities, dates, areas and quoted
   words; the 19 additions retain their triage sources and owner-selected priorities. The
   B1/B6/B11 settlement also matches the history: B1 never changed “Verified tool facts.”
   Seven read-only section-key tests passed; I’m relying on the recorded suite results for
   tests that create temporary repositories."
5. "I found one backlog gap: B24 declares `Lifecycle`, but the script gives its methods
   separate keys, so overlaps with B21 and B22 are missed. I also found a records
   discrepancy: the committed build has 28 tools tests, while the build record still says
   27. Neither blocks this release."

The session ran 66 commands, none of which wrote a file. It ran Python with `-B`, so no
bytecode was written either.

- **Read,** among others: the seven commits' stats and the diffs of `7b243764`, `72dd2024`,
  `d2b3ef92` and `516f950c` in full, and of `d4612855` without `docs/BACKLOG.md`. Then
  `plan.md`, `tools/backlog.py` and `tools/test_backlog.py` in full, the handover, the
  review policy, the release runbook's first 365 lines, `codex/README.md`, `migration.md`'s
  head, the audit's pass 3 and S32, and `docs/BACKLOG.md` lines 1 to 312, 670 to 736, 741
  to 1010 and 1174 to 1320.
- **Ran from the script,** all exiting 0: `check`, `list`, `overlaps`, `commits B1` to
  `B6`, `drift B1`, `drift B2`, `touched d8541ee4,045c8dd8` and
  `touched 72dd2024,d2b3ef92`. The sandbox did not refuse the script's `git` calls.
- **Its own checks:**
  - the seven `SectionKeys` tests, in memory: all passed
  - a comparison of `migration.md`'s 38 entries with `docs/BACKLOG.md`, field by field: no
    difference in priority, date, area or quoted words
  - a count of test methods at `7b243764`, `72dd2024` and `d2b3ef92`: 28, 28 and 31
  - a probe of nine lines of `amc_context.py` against B24's declaration: none covered
- **Exited 1,** three commands, none a failure of the change: two `rg` searches that
  matched nothing, and a `git diff --no-index` of `migration.md` against
  `docs/BACKLOG.md`, which exits 1 when the files differ.
- **Outside the repository,** two reads: a search of Codex's own memory file under
  `~/.codex/`, and `ls -ld ~/Projects/amc-probes`.
- **Not run:** the four suites. It relied on the request's recorded results for tests that
  create temporary repositories.

## How the lap ran

Before the lap, `516f950c` settled the two planned pairs `overlaps` had marked (B1 with B6
and with B11), and the request was updated (`54985d0c`). It names the change's own commits,
`516f950c` among them, in place of a diff to `HEAD`. As context it names Codex's nine
adaptation commits, the release runbook and the later commits on `docs/BACKLOG.md` and
`docs/KNOWN-ISSUES.md`.

The lap ran with the line in `claude/reference/host-claude.md` → "Review lap", from the
repository root. The prompt was `implementation-lap-1-request.md` without its frontmatter,
as committed at `54985d0c`, and the working tree was clean. Then
`<check> codex-meta --session 01a1ff3f-b97a-7081-8149-350ae3f48f88` and `<check> review`
with `--lap 1 --reviewed 54985d0c41c00e6e39f60381264ac7eb3aadc2e4`.

- **Model:** the session records `gpt-6-astra`, `xhigh` and a context window of 475,000,
  with Codex CLI 0.167.2.
- **Time:** 5 min 15 s, from 17:55 UTC on 2026-11-21.
- **Tokens:** 2,503,810. That is 2,494,885 input, of which 2,343,168 cached, and 8,925
  output.
- **The usage gate:** `ok` before the lap. Codex's weekly reading was 4% in the gate's
  record before the lap and 5% in the lap's own session file at its end; it resets on
  2026-11-28 at 12:53 UTC.
- **Said beforehand:** 1.1M to 2.4M tokens, 4 to 6 minutes, and 0 to 1 point of Codex's
  week. The tokens came out just above that range.
- No dollar cost is recorded (release 1, rule 7).

## After the lap

- **Suites**, each as its own process with `TMPDIR` under `~/Projects/amc-probes/release-1/`:
  common 151, Claude 104, Codex 297 and `tools` 31, all passing, before this step's first
  commit and again with the fixes and the lap's record in the working tree.
- **Backlog:** `check` is clean. `commits B1` and `commits B2` find every touched section
  declared; the fix's two guide lines are in sections B1 already declares.
- **Shared sections** (`AGENTS.md` → "Backlog", rule 4): `AGENTS.md` → "Backlog" is
  declared by B1 alone. `drift B1` and `drift B2` show no declared section changed after
  approval.
