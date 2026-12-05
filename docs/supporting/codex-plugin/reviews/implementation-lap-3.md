---
type: review
summary: Implementation fixes and qualification corrections ready.
lap: 3
verdict: ready
reviewer: claude
claude_session: 40da0371-b176-405d-b0e3-f0d939f3f651
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
bundle_hash: d8d44b871d5a395778f097b06e777883e02227cedc4c2b1276d84b1fbbe9fb11
---

# Claude lap 3

## Prompt

Final bounded re-review of AMC Codex implementation fixes. Lap 2 resolved all 23 original findings and left seven MINOR findings. Use the seven items in its final Open findings list (L2-1 through L2-7) as resolved numbers 1-7. Review those fixes and the supplied diff, plus the narrowly documented qualification corrections (native actual model/effort check, main/phase coherence, missing Claude pointer creation without modifying existing files, explicit spec revision entry behavior). Do not reopen unchanged code or cosmetic preferences. Full current changed files and relevant tests are provided. The live Codex-build/Claude-review arithmetic phase now completed with four passing tests, automatic fresh merge context, local merge and clean released checkpoint. A cloned saved boundary is undergoing cold-host inspection; maintainer project-t demos remain separate acceptance. Check concrete behavior and remaining findings, return ready if settled. User explicitly requested iteration until ready, so this follow-up is authorized despite minor-only lap-2 edits. Exact model requirement: claude-opus-5-5, xhigh.

## Reply

### Earlier findings

1. **RESOLVED** — codex/scripts/amc_manage.py:288 now calls revoke(root) before clean(root), and codex/tests/test_runtime.py:284-288 shows a dirty `guided` exits 1 with the grant invalid and the user's file preserved.
2. **RESOLVED** — codex/scripts/amc_manage.py:87-95 derives the unfinished phases from main closeouts, uses them as the default and rejects subsets whose min is not remaining[0] before asking; codex/tests/test_runtime.py:289-293 covers rejection and the post-closeout default [2].
3. **RESOLVED** — codex/scripts/amc_run.py:220-229 saves state and returns 'paused' with a specific reason (spec changed, phase outside grant, or receipt/record) plus the guided command, and codex/tests/test_runtime.py:300-303 confirms no model launch.
4. **RESOLVED** — codex/scripts/amc_state.py:119-127 refuses a 'writing'/'failed' journal and is called first in amc_run.py:162 recover(), amc_manage.py:141 boundary() and :177 transition(); the journal records all changed_files before revoke (amc_manage.py:247-250,268), tested at test_runtime.py:294-299.
5. **RESOLVED** — codex/scripts/amc_review.py:157-158 creates the prompt file via os.open with O_CREAT|O_EXCL|O_WRONLY and 0o600, and codex/tests/test_runtime.py:304-310 asserts mode 0600.
6. **RESOLVED** — codex/reference/settings.md:15-17 restricts edits to amc.json's own keys and forbids writing effective `<check> settings` output (with the stops: [] overlay) back into it.
7. **RESOLVED** — codex/scripts/amc_run.py:251 passes the argument only when status['stage'] is 'intake', and codex/tests/test_runtime.py:204-209 shows the sentinel in the intake prompt but not the next stage's prompt.

### Findings

None.

**Verdict:** ready

## Open findings

None.

## Input archive

Exact supplied source/test bundle: implementation-lap-3.bundle.txt.
