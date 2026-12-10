---
type: roadmap
summary: All work on AMC, both editions, as deliverables in priority order. Intake takes the first item not done; its entries are in docs/BACKLOG.md.
---

# AMC roadmap

In priority order. Each item is one deliverable.

1. Codex's second d0003 follow-ups
   - What the check of Codex's follow-ups left open, fixed before the release (B135)
2. Publishing the Codex package
   - The README's install text and the release step for the Codex package (B134)
3. Both editions in one plan
   - A brief built by the other vendor (B61)
   - The Codex edition builds with AMC (B59)
   - Overlap tracking and a release line, in the process (B60)
4. Run flow
   - pbbm runs on without clearing; the single commands say "clear, then run X" (B78)
   - A stop approved in plan mode's dialog needs a second answer under auto mode (B123)
   - Codex stops to ask too often, even under pbbm (B87)
   - A prioritised project list with intake questions, and plans with a one-page summary (B58)
   - Deliverables and their branches named in words (B76)
   - Phase names settled at the phase's plan, with a summary (B77)
   - A walk-through of the plan, and grilling the user, at its approval (B89)
   - A shipped plan is never edited (B90)
   - Fable recommended as the orchestrator (B79)
   - Questions asked, shown on the progress page; sections that fold (B88)
   - Usage per phase and wave, recorded and charted (B84)
   - Clear, concise sentences in everything agents write (B115)
   - The progress page through the claude-artifacts tools (B127)
5. Review
   - Reviewer kept across laps, review inputs (B13)
   - Risk per file sets how hard a change is reviewed and built (B73)
   - The Claude edition's Codex reviewer on gpt-6.2-astra (B74)
   - The Codex edition's roles on gpt-6.2-astra (B75)
   - Codex: a Claude review its host refuses, handed to the owner (B71)
   - What a change's full round reads (B39)
   - Lap rules: repeated findings, the lap count on additions, the pre-review checker (B14)
   - Reviewers look at images and compare them with the spec (B121)
6. Context and tokens
   - Compaction-proofing: a findings ledger, re-injection after compaction, an archive (B114)
   - Hand-ins: each subagent gets its slice, with the context curator (B12)
   - Two forms of every document: a short summary for people, a dense one for agents (B33)
   - Writers' inputs beyond the stage's list (B94)
7. Briefs and builds
   - Builder reports that come back as placeholders (B105)
   - A brief's test is checked before the build (B92)
   - What a brief's checker compares with the plan (B106)
   - A fix to a brief that has already merged (B93)
   - The plan's briefs table: brace globs and same-wave dependencies (B41)
   - Pinning tests: where to search, and tests kept unedited (B42)
   - More than 20 subagents at once (B46)
   - Worktree commands that `cd` (B47)
   - Builders hand back while a command still runs (B124)
8. Gates and merge
   - "Never name these" covers only denied paths (B95)
   - Check a claim before recommending it (B96)
   - Closeout sections, and no facts that go stale (B107)
   - Gate commands: time limits and commands still running (B40)
   - An approved document at its cap (B43)
   - Known-issue lines the `issues` check accepts (B44)
   - Merge stage: check results, CI and the PR body (B45)
   - The leak check before every push (B118)
   - The leak check reads binary files as text (B120)
   - Private names in records kept word for word (B125)
   - The merge question says the merge is local (B126)
   - Charter and procedure changes a phase makes, in AMC's own runs (B128)
   - The release re-check bumps CI's version pins (B129)
9. Intake and the feedback loop
   - An intake folder, emptied after intake (B81)
   - Plan stage: brief names Claude Code refuses (B15)
10. Measurement
    - Benchmarks: each stage compared across models and vendors (B82)
    - A one-shot end-to-end benchmark: a static note-taking app (B83)
11. Run flow, smaller items
    - The wave stop after a phase's last wave (B109)
    - The plan's own questions at its stop (B112)
    - A lap record's duration and reading (B110)
    - A record of the reading that resumes a stopped run (B111)
    - A spec approval that does not show on the phone (B103)
    - Remote Control after an approval that clears context (B56)
    - The session's name shows where the run stands (B91)
    - A choice says what happens now, what is suggested and what is recommended (B65)
    - Things are said to the user in words, never ids (B66)
    - Only the user's words are theirs (B67)
    - Close against the ask (B68)
12. Review and context, smaller items
    - Checker notes on text outside the change (B48)
    - What a progress-page update costs (B102)
    - A compact status of only the keys texts read (B113)
    - A SessionStart hook on /clear that says where the project stands (B35)
    - Lower reasoning effort for roles doing routine work (B36)
13. Briefs, gates and intake, smaller items
    - The builder's `unsettled:` line (B54)
    - Quoted frontmatter values are not unescaped (B57)
    - Writers' stray check (B108)
    - Notice a subagent that has stopped (B97)
    - Checks on the phase branch (B98)
    - Spec-change proposal: withdrawn and two-passage changes (B99)
    - Small text fixes (B104)
    - A defect the approval brief's writer reports (B52)
    - The diff check reports a deleted path still named elsewhere (B63)
    - The gate lists every added lint suppression for the checker (B64)
    - The demo's rough idea goes (B100)
    - Intake asks which commands check the code (B101)
14. The rest
    - Shell text: builders' edits, files written with cat, command text (B19)
    - Make every hard-coded value configurable (B31)
    - A stale risk report after a plan revision (B49)
    - A spec revision during a phase (B50)
    - Stage bookkeeping: the lock label and a stale handoff note (B51)
    - Known-issue fixes and checks that read the list (B53)
    - Design save: `support.js` (B55)
    - Every `## User decision` links a decision record (B69)
    - Progress page: a station name sits a few pixels off (B70)
    - CI's actions pinned by commit (B130)
    - The Codex edition's checked tool versions (B131)
    - Builder worktrees through the Agent tool (B132)
