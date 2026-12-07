---
type: log
summary: Pre-review gate of phase-2/brief/review-lap-fallback: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

I checked the draft against the plan row, the Design, the glossaries, both charters, and the current repo files. The line ranges and the file claims hold (host-claude.md 62-80, 106-125 and 208-211; session.md 62-68; stage-common.md 123-133; AGENTS.md 36; ReviewLap 283-328; the Run boundary quote exists).

Extra checks 1-3, 5, 6 and 10 pass:
- Wave, title and `files` match the plan's `## Briefs` row.
- Nothing is created twice. `ReviewLapFallback` is unique, and `ReviewerAgent`, `ClaudeMeta` and `ReviewerWording` are other names.
- `depends_on` lists all four earlier briefs.
- The pinning-tests list is complete: `git grep` finds no other test on these phrases, and codex/tests is named.
- The leftover check matches `### Lines that stay`, less the exception the session said no longer holds.
- The `test` has no `rm`.

Extra check 4 passes. The test names `ReviewLapFallback`, so it fails when that class is missing.

Extra checks 7 and 9 pass. Every trigger, the chat line, the summary prefix, the usage-gate call, `claude-meta`, both settings questions and the preflight condition are in the Task. `section` collapses whitespace.

Extra check 8 does not pass (G1-1), and extra check 11 raises notes G1-3 and G1-4.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, common/CHARTER.md, claude/CHARTER.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md:62 — Several things the Task tells the builder to write are not in the `ReviewLapFallback` assertions, so a minimal edit that skips them passes. Evidence: code path, reading the Task (§1-§6) against the §7 list. Not asserted:
- the Claude reviewer paragraph: the task's four paths, `$P.json`, `review.schema.json`, "writes only `$P.json`";
- under `always`, the Codex preflight and `budget --codex-laps` are not run;
- the "tell the user what failed and that the Claude reviewer takes the laps" text;
- `session.md` keeping "AMC v1 requires the reviewer" for the stop case, and the replaced sentence being gone;
- `reviewer` offered in "Which to change", and `claude_reviewer` written at the top level;
- the Usage bullet's Run boundary citation;
- the whole `claude/AGENTS.md` "Verified tool facts" entry, which no test reads, so it can be skipped with every test green.
Origin: new in this work. Change: add an assertion for each item, or for the AGENTS.md entry at least its date line, `agentId:` and `amc:amc-reviewer`. State in the brief any item left untested on purpose.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md:62 — The trigger-order test names no strings and no bullet placement. Evidence: code path. The Task keeps the Codex bullets ("Preflight: `codex --version`…", "The usage gate: `<check> budget --codex-laps 1`", the `codex exec` lap) in the same section as the new "Who reviews" bullet. §1 lists the bullets without saying where the kept ones go. So `index("budget --codex-laps 1")` can hit an old bullet, and "preflight" appears in several places. The strictly-increasing check can then pass or fail by layout, not by the triggers' order. Origin: new in this work. Change: name the three exact strings, and say they are searched from the start of the "Who reviews" bullet (or give the order of all bullets).

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md:29 — The reason text for the non-zero `codex exec` trigger is the brief's own choice, and the brief does not say so. It is also spelled two ways: `<command and exit>` for trigger 3, `<failed command and exit>` for trigger 1 and in §1's reason list. The test says "every Claude-lap reason string … exactly as spelled" and asserts only `Codex cannot run`. Evidence: code path. The plan's Design leaves trigger 3's reason open and lists only `Codex cannot run: <failed command and exit>`. Reusing that string fits the design. Origin: new in this work. Change: use the one spelling `Codex cannot run: <failed command and exit>` for triggers 1 and 3, say once that trigger 3's reason is the brief's choice (the plan gives none), and assert the full string.

G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md:57 — The "Verified tool facts" entry is not what the plan's row says ("a dated entry with lookup 1"), and the brief does not say so. It adds lookup 2 and 3 content (docs from curl) and lookup 6 content (`perTurnEffort`, `requestedModel`, record types) under the header "python3 over this repo's transcripts". That header misdescribes the docs-derived facts. The closing sentence, "add `amc-reviewer` to this entry list", is ambiguous: "this entry" is the new entry, but the list at lines 93-95 is in the 2026-11-01 entry. The wave-2 reviewer-agent brief updates only the Layout row, not that list. Evidence: code path, comparing the row, the lookups and the wave-2 brief. The extension fits the Design, which cites lookups 2 and 3 under "Read-only by text". Origin: new in this work. Change: say the entry carries lookups 1-3 and 6 by choice; make the header cover both sources (transcripts via python3, docs via curl) or split into two dated lines; replace the last sentence with "add `amc:amc-reviewer` to the 2026-11-01 entry's list of plugin agents (lines 93-95), since wave 2 does not".

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok
- Diff: `git diff 6cf458d -- docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-3/review-lap-fallback.md`; notes given: G1-1 to G1-4

read: diff

I read only the fix's diff, as the recheck requires. It settles all four open notes, and I found no new note on a changed line.

- G1-1 [minor] resolved. The new "Further tests" bullet asserts each item the note listed:
  - the Claude reviewer bullet's four paths and `writes only`;
  - `not run` beside `budget --codex-laps` under `always`;
  - the Preflight bullet's `tells the user what failed` and `Claude reviewer takes the laps`;
  - `session.md` keeping `AMC v1 requires the reviewer` with the replaced sentence gone;
  - Settings holding `reviewer` and `claude_reviewer` with `top level`;
  - the Usage bullet's citation text;
  - the `claude/AGENTS.md` entry's `Checked 2026-12-07`, `agentId:` and `amc:amc-reviewer`, plus `amc:amc-reviewer` in the 2026-11-01 entry's plugin-agent list.
  The brief also states that nothing is left untested on purpose.
- G1-2 [minor] resolved. The order test names three exact strings: `codex --version`, `budget --codex-laps 1` and `` `codex exec` exits non-zero ``. It searches from the start of the "Who reviews" bullet. §1 places that bullet first and the kept Codex bullets after it, so no kept bullet can match earlier.
- G1-3 [minor] resolved. Triggers 1 and 3 now both use `Codex cannot run: <failed command and exit>`. §1 says the reuse is this brief's choice because the plan gives trigger 3 no reason. The test asserts the full reason strings.
- G1-4 [minor] resolved. §6 says the entry carries lookups 1-3 and 6 by this brief's choice. Its header now names both sources, transcripts via python3 and docs via curl. The closing sentence now says to add `amc:amc-reviewer` to the 2026-11-01 entry's plugin-agent list (lines 93-95), since wave 2 does not.

pass
