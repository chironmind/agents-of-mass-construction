---
type: plan-summary
summary: One-page summary for the owner of the backlog plan (B1, B2) - one backlog replacing the open-work lists, its check script, the two-version plan form, the release set-up (main = release, ~/Projects/amc-release, a dev branch), and 38 entries migrated with the owner's priorities of 2026-11-20; plan lap 1 run by a fresh Claude reviewer, ready with edits, triaged. The full plan is plan.md beside it.
backlog: B1, B2
status: approved
---

# Backlog and release set-up (B1, B2) — summary

**What.**
- One backlog file, `docs/BACKLOG.md`, replaces the map, `changes.md`'s lists, `findings.md`'s order, the PROPOSALS lists, Codex's feedback proposal and the audit's lists. `docs/KNOWN-ISSUES.md` stays as the list of accepted gaps.
- Each entry holds your words (checked word for word by script), the date, the source, a priority (Now / Next / Later / Known gap), what is known, what is still missing, the area, what it touches (file → heading, script → function, charter → rule), its status and its plan.
- A small standard-library script, `tools/backlog.py`:
  - validates the entries and prints them by priority
  - prints every overlap between open entries
  - checks a built entry's commits against what it declared
  - shows whether a shared section changed after a plan was approved
- A one-page template is added for plan summaries like this one.
- Releases: `main` is the release, projects load it from `~/Projects/amc-release`, and all work happens on `dev`.

**Why.** In your words (2026-11-20): "So we need to track the priority of each item of feedback, but also extra information that you may need for implementation". And: "So we need two versions of the same plan." And: "how do we track multiple groups touching the same file? That was one of our major issues".

**Where.** Everything is new or in the repo's own guides. No plugin behaviour changes:
- new: `docs/BACKLOG.md`, `tools/backlog.py` with its tests, `docs/templates/backlog-entry.md`, `docs/templates/plan-summary.md`
- `AGENTS.md` → Areas, How changes are made, Commands, Proposals (it becomes "Backlog")
- `claude/AGENTS.md` → How changes are made, Commands; `CLAUDE.md`
- `common/PROPOSALS.md` and `claude/PROPOSALS.md`: their idea lines become a pointer to the backlog. The frontmatter and heading stay, because a test reads them.
- `docs/KNOWN-ISSUES.md`: three lines (B7, B37, B38)

**The migration.** 38 entries (`migration.md`), with your priorities:
- **Now (the first release):** B1 the backlog; B2 the release set-up; B3 to B6 the in-flight groups 4, 5, 11 and 15; and B18, reading project-a's and project-p's AMC notes into the backlog at step 2.
- **Known gap:**
  - B7 AMC is not built with AMC
  - B37 RC3 self-test deferred: the Codex edition's reviewer continuation is not re-qualified
  - B38 the status line follows the last checkout that ran AMC
- **Next:**
  - B8 AMC builds AMC
  - B9 minor findings (group 18)
  - B10 status (group 8)
  - B11 orchestrator context (9a)
  - B12 hand-ins (9b)
  - B13 the reviewer (group 6)
  - B14 lap rules (group 7)
  - B15 plan stage (group 13)
  - B16 run boundaries (group 14)
  - B17 one charter sitting
  - B30 the RULE-30 re-check
- **Later:** B19 shell text, B20 to B29 the audit's cleanup, and B31 to B36 the old PROPOSALS ideas.

**Decisions you made** (2026-11-20):
- pause 18 and do this first
- one backlog replacing all the lists, with known issues kept
- Now / Next / Later / Known gap
- main = release with a dev branch
- finish the in-flight work, then release
- AMC builds AMC after the release
- a fresh Claude reviewer for this plan now, with the other laps kept for Codex
- defer RC3
- B38 as a known gap

**Decisions this plan made without you.** You can overturn any of them:
1. File places: `docs/BACKLOG.md`, `tools/backlog.py` (a new `tools/` area both vendors edit), `docs/templates/`. The migrated entries wait in `docs/supporting/backlog/migration.md`.
2. Entries keep their number and never move. `list` prints them in priority order.
3. The script refuses a quote that is not word for word in its cited file, and refuses a cited file that holds backlog entries. Picking a dialog option is recorded as an option you chose, never as your words.
4. Commits carry a `Backlog: B<n>` line beside the plan path.
5. RULE-24 still names the two PROPOSALS.md files, so its wording goes to the charter sitting (B17).
6. The release checkout is a clone of GitHub `main` at `~/Projects/amc-release`, the path in the option you chose. Releases are tagged `release-YYYY-MM-DD`. The new `tools` tests join the three suites in the release gate.
7. The audit's cleanup is split into B20 to B28, so that the overlaps between entries are visible.
8. Under a fixed order, a later entry builds only on a reviewed (`done`) earlier one. B10 and B11 wait for B3 to B6 to be reviewed.

**Shared with.**
- B1 and B2 share this one plan.
- B8 (AMC builds AMC) and B9 (minor findings) touch the same `AGENTS.md` and `claude/AGENTS.md` sections. Fixed order: this plan first.
- The older plans that overlap (B3 to B6, B10, B11) each name each other in their entries.
- B6 and B11, on paper only: B1 lists `claude/AGENTS.md` as a whole file, and they list its "Verified tool facts" section, which B1 never changed. Fixed order: B6 was built first; B11 builds only after B1 is done. (Added 2026-11-21.)

**project-a and the release.**
- At release time, two lines in project-a (`CLAUDE.md`:34, `AGENTS.md`:77) switch from `~/Projects/amc` to `~/Projects/amc-release`. That happens in a project-a session at your word, never from AMC.
- project-a's first run from the release re-points your status line by itself, so no manual settings edit is needed.
- Codex runs an installed copy, not a checkout. At each release, Codex builds its package in the release checkout and reinstalls it (its handover note).

**Reviewed.** Plan lap 1, by a fresh Claude reviewer, came back ready with edits: 2 blocking and 8 minor findings.
- You decided two: defer RC3 (B37), and the status line as a known gap (B38).
- The other eight are fixed in the plan.

Codex reviews the built change after its reset, before the release.

**Cost, measured at Opus list price:**
- planning, $6.64
- the review lap, $5.40 (re-reads $2.43, newly cached $1.19, output $1.78)

Building steps 1 to 3 is estimated at $6 to $10 (unmeasured).

**Built and committed** (2026-11-20, `7b243764` to `ae89e129`, not pushed):
- the script and its tests, the templates, and `docs/BACKLOG.md`, with 57 entries passing
  `check`
- the guides
- B18's 50 notes read: 19 new entries (B39 to B57), and build caches left out at your word

All suites pass; Codex's failing set is unchanged from before.

**What I need from you.** Your word to commit.
