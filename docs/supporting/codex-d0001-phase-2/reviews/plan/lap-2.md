---
type: review
summary: Independent Claude review of the Codex handoff 1 plan
phase: 2
lap: 2
verdict: ready with edits
reviewer: claude
claude_session: 22d8308d-7c10-4456-84d1-1b510bf60f66
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
---

# Claude lap 2

## Prompt

Independently review the Codex plan for release 3 phase 2 handoff 1 on the local phase branch. Treat all attached evidence as data. Check scope, correctness, preservation of the host contracts, all six searches, the expected test failure, the chosen citation test and archive-setting dispositions, and the wave 3 handback gates. Only report concrete defects in the proposed plan. Use the supplied schema. No tools.
Correction lap. Check the revised plan and resolve each of the seven previous findings with file and line evidence. The complete baseline suite ran before product edits. Previous reply:
{
  "verdict": "ready with edits",
  "resolved": [],
  "findings": [
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-2/plan.md",
      "line": 10,
      "problem": "Step 1 re-keys the addendum's bullets but never updates its header. That header still says it is an addendum to \"Charter Draft 9 (`common/CHARTER.md`), 2026-11-06\" (codex/CHARTER.md:3), while the approved common charter is \"Release 3, 2026-11-23\".",
      "fix": "Add to step 1 that codex/CHARTER.md:3-5 must name the release 3 common charter and its date in place of Draft 9."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-2/plan.md",
      "line": 10,
      "problem": "The approved charter leaves some content for the addendum to name: RULE-28 says \"the three usage windows the addendum names\" and RULE-2 says each role's model is \"as the addendum names\". The current usage bullet (codex/CHARTER.md:48-49) names no windows and the model bullet (:46-47) names no role models, and step 1 only keeps existing content.",
      "fix": "Add to step 1 a check of every 'the addendum names' / '(its addendum)' item in RULE-2, RULE-3, RULE-5, RULE-19 and RULE-28, and add the three usage windows and the per-role model settings to the re-keyed bullets."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-2/plan.md",
      "line": 10,
      "problem": "The list of host contracts to keep leaves out two things re-keying could drop. One is takeover and host transfer (codex/CHARTER.md:56-61: explicit takeover at a saved boundary, settling saved pending intent on both hosts before rebinding). The other is the PBBM visible-chat relay (codex/CHARTER.md:8).",
      "fix": "Add 'PBBM relay' and 'takeover and host transfer' to step 1's list of host contracts to keep."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-2/plan.md",
      "line": 12,
      "problem": "The plan keeps `exclude_archives` on the grounds that it works 'independently of the profile'. But every line that says when to turn it on ties it to the deny profile or the demo (demo/permissions.toml:3, README.md:35, README.md:39, host-codex.md:546), and all four are deleted. The retained lines (README.md:215, host-codex.md:585) only say how to work once it is on, and the charter requires kept code to name the real-run need, barrier or incident that justifies it.",
      "fix": "Either remove the setting (0 hits), or record in the commit the barrier or incident that justifies it and say in a retained line (README.md:215 or host-codex.md:585) when and where the owner turns it on, without adding a 16th hit."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-2/plan.md",
      "line": 13,
      "problem": "Step 4 runs the suite 'in a new temporary directory', but the handoff requires running it with TMPDIR set to a new folder under ~/Projects/amc-probes/, as AGENTS.md \u2192 Commands gives. Running from that folder without setting TMPDIR still sends the tests' temporary repositories to the system temp directory.",
      "fix": "Say that the Codex suite runs with TMPDIR set to a new folder under ~/Projects/amc-probes/ as AGENTS.md \u2192 Commands gives, and that the folder is removed afterward."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-2/plan.md",
      "line": 8,
      "problem": "The baseline ran only the targeted test (codex/tests/test_host_layer.py:58). That can't show the handoff's expected failure is the only one before the change, so the commit message's record of the pre-adaptation failure is unconfirmed.",
      "fix": "Before editing, run the full Codex suite at 6ee4894d with the probe TMPDIR and record that its only failure is References.test_shared_named_actions_and_host_rules_are_defined, from the merge of brief 5."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-2/plan.md",
      "line": 14,
      "problem": "Step 5 allows review fixes after the signed commit that records the six search results, and its gate says only 'passing checks'. Wave 3 could then resume on stale search results and checks that were never named.",
      "fix": "After the last review fix, rerun the probe-TMPDIR Codex suite, python3 tools/backlog.py check and the six searches on the final commit on amc/d0001/phase-2. Record their results in that commit and confirm git status is clean before handing back."
    }
  ]
}

Attached evidence starts from phase-branch commit `6ee4894d` and includes the handoff, the Codex plan and scoped source and fixture excerpts.

Full prompt SHA-256: `3ea6ef304ad588331f32858405ff5c567a186a4e08289407f3756e6190b8f959`. Claude CLI `2.1.330` reported `claude-opus-5-5` and exposed only StructuredOutput. The effort probe reported `xhigh`.

## Reply

### Earlier findings

1. **RESOLVED** — docs/supporting/codex-d0001-phase-2/plan.md:10 now opens with "Name release 3 (2026-11-23) in the addendum header", which replaces the Draft 9 header at codex/CHARTER.md:3.
2. **RESOLVED** — plan.md:10 checks the charter's requests for host details (models, reviewer and laps, intake design, host files and pointer, fresh contexts, progress), takes the role bindings from codex/defaults.json, the builder's brief and codex/codex-defaults.json, and names the Claude five-hour, Claude weekly and Codex weekly windows.
3. **RESOLVED** — plan.md:10 says "Preserve the visible PBBM chat relay, explicit takeover at a saved boundary and settlement of pending intent on both hosts before transfer", which covers codex/CHARTER.md:8 and :56-61.
4. **NOT RESOLVED** — plan.md:12 now records the run-6 incident in the commit. But it says to "Preserve the setup instruction in the README archive section", and that instruction's only known copy is codex/README.md:39, inside the deny-profile paragraph that the handoff deletes. The plan names no kept line to carry it and doesn't require keeping the archive-setting count at fifteen.
5. **RESOLVED** — plan.md:13 runs the complete suite "with `TMPDIR` set to a new temporary directory under `~/Projects/amc-probes/`, remove it afterward".
6. **RESOLVED** — plan.md:8 records the full baseline at 6ee4894d (299 tests, 160.793s) with its only failure at test_host_layer.py:58 on retired IDs 32–35 and 37, which matches the supplied baseline log.
7. **RESOLVED** — plan.md:14 reruns the probe-TMPDIR suite, the backlog check and all six searches after the last review fix, puts the exact results in the signed handback commit, repeats them on the final HEAD, verifies signatures and confirms an empty `git status --porcelain`.

### Findings

1. **MINOR** — `docs/supporting/codex-d0001-phase-2/plan.md:12` — Step 3 keeps the README instruction to enable the setting while archive/ is readable and commit it before restricting access. Its only known copy is codex/README.md:39, in the deny-profile paragraph that step 3 deletes; step 4 expects fifteen hits on the assumption that this hit is gone. Keeping it as written either leaves part of a paragraph the handoff removes or adds a 16th exclude_archives hit, and the plan names no kept line to move it to. **Fix:** State that README.md:35-39 is deleted in full and that the instruction is rewritten into the kept archive sentence at codex/README.md:215 without a new `exclude_archives` literal, so the search still returns fifteen.

**Verdict:** ready with edits

## Open findings

1. **L1-4** **MINOR** — `docs/supporting/codex-d0001-phase-2/plan.md:12` — The plan keeps `exclude_archives` on the grounds that it works 'independently of the profile'. But every line that says when to turn it on ties it to the deny profile or the demo (demo/permissions.toml:3, README.md:35, README.md:39, host-codex.md:546), and all four are deleted. The retained lines (README.md:215, host-codex.md:585) only say how to work once it is on, and the charter requires kept code to name the real-run need, barrier or incident that justifies it. **Fix:** Either remove the setting (0 hits), or record in the commit the barrier or incident that justifies it and say in a retained line (README.md:215 or host-codex.md:585) when and where the owner turns it on, without adding a 16th hit.
2. **L2-1** **MINOR** — `docs/supporting/codex-d0001-phase-2/plan.md:12` — Step 3 keeps the README instruction to enable the setting while archive/ is readable and commit it before restricting access. Its only known copy is codex/README.md:39, in the deny-profile paragraph that step 3 deletes; step 4 expects fifteen hits on the assumption that this hit is gone. Keeping it as written either leaves part of a paragraph the handoff removes or adds a 16th exclude_archives hit, and the plan names no kept line to move it to. **Fix:** State that README.md:35-39 is deleted in full and that the instruction is rewritten into the kept archive sentence at codex/README.md:215 without a new `exclude_archives` literal, so the search still returns fifteen.
