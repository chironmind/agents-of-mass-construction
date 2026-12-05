---
type: supporting
summary: The request to Codex for review lap 1 of the backlog plan (B1, B2) - one backlog file replacing the open-work lists, its check script, the overlap rule, the two-version plan form, the release set-up (main = release, ~/Projects/amc-release, a dev branch) and the migration of every open item. What to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-20; queued to run at the maintainer's word after Codex's reset (2026-11-21 10:22 UTC).
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of `docs/supporting/backlog/plan.md`
in this repository, as it is in the working tree, committed or not, with its one-page
`summary.md` beside it. It is a plan: none of its changes has been made. You run
read-only. Write no file, and launch no other agent or session.

**When it runs.** Written for Codex, after its reset (2026-11-21 10:22 UTC). Changed on
2026-11-20 at the maintainer's answer "Fresh Claude reviewer now (Recommended)". The lap
runs now with a fresh, independent, read-only Claude reviewer under RULE-3, because
Codex's weekly usage reading is 98% (its last session, 2026-11-19 16:50 UTC). Where this
request says "your edition", read "the Codex edition": you may read it, and you are not
its author. Codex reviews the built change after its reset, before the release.

## What the plan must do

On 2026-11-20 the maintainer asked for these, in their words at `plan.md` lines 19 to 79:
- one backlog replacing the open-work lists, with each item's priority and the detail
  needed to build it
- plans in two versions, a concise one for a person and a full one for agents
- tracking of which work touches which file ("That was one of our major issues")
- `main` as the release, with a dev branch

The plan designs:
- `docs/BACKLOG.md` and its entry format
- `tools/backlog.py`, standard library only: `check`, `list`, `overlaps`, `commits`,
  `drift`, `touched`
- the rule for overlapping entries, and the plan-summary template
- the release set-up, and how the live projects move to a release checkout
- one known-issues line

It migrates every open item into 36 entries (Appendix A).

Decided by the maintainer and not under review:
- the priorities of the interview (lines 40 to 79)
- the decisions quoted under "Your words": the lists replaced, Now / Next / Later / Known
  gap, main = release with a dev branch, finish the in-flight work then release, AMC
  builds AMC after the release

Under review:
- whether the plan's account is true
- whether the design does what it says
- whether the release set-up works for your edition
- whether the migration is complete and faithful to its sources

## Read

- `docs/supporting/backlog/plan.md`, in full, and `summary.md` beside it.
- The design: lines 106 to 276. Then lines 277 to 346, covering "Shared with", Codex's
  side, the steps, verification, cost, choices and open items.
- Appendix A (lines 347 to 1437). Check its entries against their cited sources as far as
  you choose. In particular:
  - `docs/supporting/claude-usage-feedback/changes.md` (C, S and D lists)
  - `docs/supporting/consistency-audit/pass-3.md`, `pass-2-texts.md`, `pass-2-scripts.md`
    and `pass-1.md`
  - `docs/supporting/codex-work-review/findings.md`, lines 1114 to 1242
  - `common/PROPOSALS.md` and `claude/PROPOSALS.md`
  - `docs/supporting/codex-usage-feedback/proposal.md`
- `AGENTS.md`: "Areas and who edits them", "How changes are made", "Commands" and
  "Proposals" (lines 18 to 67). `claude/AGENTS.md`: "Commands" and "How changes are made"
  (lines 41 to 84).
- `common/CHARTER.md`: RULE-24 and RULE-25 (lines 275 to 305).
- `docs/KNOWN-ISSUES.md`, the line format of its first lines.
- Your edition, as far as you need, to judge whether the section keys fit its files and
  whether anything in it assumes it is loaded from `~/Projects/amc`. That
  includes `codex/scripts/`, `codex/reference/`, and the install refresh behind
  `~/.codex/config.toml`'s `amc-local` marketplace.

## Judge

1. **The account.** Is every statement the plan makes about the current files, commits and
   load paths true? The "What was measured" section (lines 81 to 105) is where most of
   them are. Name any the files do not bear out.
2. **The entry format and the section keys** (design 1).
   - Can every kind of file in the three areas be keyed this way: Markdown headings, the
     charter by RULE id, the glossaries by term, Python by function or `Class.method`, test
     files by class, other files whole?
   - Does any file of your edition need a different key?
3. **The script** (design 2).
   - Does each command do what it says?
   - Is the quote check (a quote must occur word for word, whitespace collapsed, in the
     repo file it cites) sound?
   - Is the commit-to-section mapping (`git diff -U0`, new side for added lines, old side
     for removed ones) right for renames, deletions and new files?
   - Are the drift and commits checks free of false alarms that would make them ignored?
4. **The overlap rule** (design 3). Does it catch the case that hurt: groups building one
   after another on the same sections, as group 5 did on group 4's unreviewed code? Is the
   split between entries with a plan and entries without one sound?
5. **The release set-up** (design 5), from your side.
   - Will your edition run from a clone at `~/Projects/amc-release` once the `amc-local`
     source points there?
   - Does anything in it hard-code the working checkout's path?
   - Is the gate (three suites, the `tools` tests, no entry still `built`) one you can
     meet?
6. **The migration** (Appendix A, B, C).
   - Is any open item from the listed sources missing, or closed without reason
     (Appendix B)?
   - Is any quote not the maintainer's own words, or any option answer shown as words?
   - Are the touches of B3 and B4 (your adaptations) right as far as you can tell?
   - Is the claim that your 2026-11-12 proposal is built on this branch true (Appendix B)?
7. **Scope.** The plan changes no plugin behaviour and edits nothing in `codex/`. It
   changes `common/PROPOSALS.md` and `claude/PROPOSALS.md` to pointers, and RULE-24 still
   names those files until the charter sitting. Is anything there your edition reads? If
   your edition has something to adapt, report it as a finding.
8. **Choices and open items.** Are the decisions the plan made without the maintainer
   sound (`summary.md`, "Decisions this plan made without you")? Is "Not verified, and
   open" complete?

Explicit question: does anything in the Codex edition assume it is loaded from
`~/Projects/amc`?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when evidenced impact prevents this change from working as
planned or the next authorized step from proceeding, violates an essential release
constraint, or is an unintended regression of previously working required behaviour.
Other defects and defensive improvements are MINOR. The orchestrator decides by context
whether to fix each one or record it in the known issues list, and asks the maintainer when
it cannot decide. A defensive safeguard against credible serious harm can still block.

Report at most 10 findings, most important first, each with its file, its line (null if
none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. The orchestrator records the final disposition.

## Reply

This is lap 1: `resolved` is an empty list. Verdict: "ready", "ready with edits" or "not
ready". Use "ready" when no blocking edit is required, even with MINOR findings. The reply
must match the JSON schema you were given.

## How it is run (for the Claude session that runs it)

With `claude/reference/host-claude.md` → "Review lap"'s command, from the repo root, with
this file as the prompt. Outputs go in `~/Projects/amc-probes/backlog-lap/`, deleted once
the reply and the session's metadata are recorded beside this file as `plan-lap-1.md`.
State the lap's cost and Codex's weekly reading before running it.
