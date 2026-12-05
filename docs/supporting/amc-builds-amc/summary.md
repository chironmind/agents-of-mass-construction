---
type: plan-summary
summary: The switch that lets AMC build AMC - RULE-25 reworded, the branch names swapped (main = work line, release = the release), the guides rewritten, a small release 2, and the first deliverable (B58) handed to /amc:intake.
backlog: B8, B58, B59, B60, B61
status: approved
---

# AMC builds AMC: the switch (B8) — summary

**What.** After this, a change to AMC is a deliverable run in this repo with the released plugin (`/amc:intake` onwards), no longer a hand-made plan. This plan builds only the switch, by hand. The prioritised list and the one-page plan summary become AMC's first deliverable on itself (new entry B58).

**Why.** In your words (2026-11-20, `docs/supporting/backlog/plan.md`): "Shouldn't that be a known gap and something we should focus on? Surely we're at a point where we could do this." Today RULE-25 forbids it, and the process only works on a branch named `main`, which here is the release.

**RULE-25, proposed (you approve the wording, I apply it word for word).** "**RULE-25 The plugin is built with its own process.** From release 1 (2026-11-21), a change to the plugin is a deliverable of the plugin's own repository, run with the released plugin, never with the copy being changed. Each edition is built by its own vendor (RULE-37) and switches to this at the maintainer's word. Until it has switched, its vendor builds it with a reviewed plan: the plan and the change are reviewed by an independent reviewer selected under RULE-3, within RULE-12, and the maintainer approves the plan. Each release is tried on other projects."

**Where.**
- `common/CHARTER.md` → RULE-25
- `AGENTS.md` → How changes are made; Backlog; Commands
- `claude/AGENTS.md` → How changes are made; Commands
- `CLAUDE.md`; `docs/KNOWN-ISSUES.md` (B7's line goes); `common/reference/stage-common.md` → Pre-review gate (one line: the size check)
- `tools/backlog.py` → a new `show B<n>`, with its test
- GitHub and `~/Projects/amc-release`: the branch names. Nothing in `codex/`; Codex gets a handover note.

**Decisions you made** (2026-11-21, this plan's interview): "Release 1 is the line"; RULE-25 "Now, on its own"; "Swap the names here"; "Switch by hand, features with AMC"; "One list, the backlog's form"; "Priority, then only what can't be looked up"; "Claude first, Codex after one deliverable". On 2026-11-22: overlap tracking and a release line go to the process as B60 (Next), and the guide gains a rule that an improvement to how this repo works gets a backlog entry for the process. On both vendors: your design is one plan for both, Codex building its brief with its own build command; that is a backlog entry, Next (B61). Until then, in your words: "a plan for the Claude change and a plan for the codex change, so they act independently and I will have to manage the drift".

**Decisions this plan made without you.** You can overturn any of them:
1. The switch goes out as a small release 2 before the first deliverable: a run loads the release's charter, which still has the old RULE-25.
2. project-a moves to the release checkout before the first deliverable (a project-a session, at your word): it still loads this checkout, which will sit on phase branches.
3. Everything in `common/`, `claude/`, `tools/` and the guides is a deliverable, however small; you may put small entries into one. The backlog, known-issues lines, records and release steps stay by hand, committed on `main` only while no phase branch is open.
4. B10 and B11 (plans approved by hand) are built as deliverables too; their intake reads the approved plan.
5. One entry is one deliverable. Its text reaches intake through `tools/backlog.py show B<n>`. B58 is Next, as B8 was.
6. The project set-up (`amc.json`, the AMC section in `AGENTS.md` and `CLAUDE.md`) is left to the first `/amc:intake`, which asks you; it is not done by hand.
7. Until B58 is built, lines the process adds to this repo's `docs/PROPOSALS.md` and `amc-notes.md` are read into the backlog after each deliverable.
8. `dev` is deleted after the swap, at your word. Codex's own switch becomes entry B59, also Next.
9. The size check reads the deliverable's own folder (one line of the shared procedure), after your "Why are we checking old plans?". The 36 old plans stay as they are.

**Shared with.**
- B9, B27 (neither has a plan): `claude/AGENTS.md` → How changes are made; this first.
- B17 (no plan): RULE-25 leaves the charter sitting. RULE-24 stays there, shared with B58.
- B59 (no plan): `AGENTS.md` → How changes are made; this first.

**Cost.** Usage at this session's start: session 3%, week 13%, Fable week 22%. Two Codex laps (plan, implementation), about 1.2M Codex tokens each (measured 2026-11-17 on single-group laps; neither moved Codex's week by more than a point). Release 2 needs one Codex session for its package.

**Reviewed.** Codex, 2026-11-22, four laps: not ready three times (6 blocking findings, then 2, then 1, all true), then **ready** on the plan as it stands. Laps 2 and 3 were about a hand-built Codex brief, which your workaround removed. One minor note is deferred: where records go, in Codex's guide and RULE-37 (your charter sitting). The build itself (the branch names, RULE-25, the guides, the backlog tool, the size check) was reviewed by Codex on 2026-11-22: **ready**, with no finding.

**Released.** Release 2 went out on 2026-11-22: PR #235 merged `main` into `release` as the merge commit `11c7ac85`, tagged `release-2026-11-22`. `~/Projects/amc-release` is at it, and Codex's installed package is built from it. The record is `plan.md` → "Released".

**What I need from you.** Nothing more for this plan: you approved RULE-25's wording and each outward command. Before the first deliverable starts: project-a's move to the release checkout (a project-a session), or your word that project-a is not run meanwhile.
