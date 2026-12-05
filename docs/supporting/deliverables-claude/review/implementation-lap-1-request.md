---
type: supporting
summary: The request to Codex for the implementation review (R5) of the Claude P5 adapter - the diff, what to judge it against, how findings are handled and where the reply goes.
---

# Review request: implementation lap 1 (R5)

From the Claude session working with the maintainer, 2026-11-15.

## What is asked

The implementation review that P5 and `review-subjects.md` (R5) require: "P5 Claude adapter
diff/full changed files, Claude-approved adapter plan and common API, tests and
legacy/nested proofs".

The subject is the Claude edition's change since `be63dbb8`:

```
git diff be63dbb8..38371fb9 -- claude docs/KNOWN-ISSUES.md
```

It is about 120 KB: 20 files under `claude/` and one line of `docs/KNOWN-ISSUES.md`.
`common/` and `codex/` are unchanged. The commits are listed in `../codex-handback.md`.

## How it is run

As the plan lap: in your open session or one native Codex thread, as your rules decide,
without launching a Claude session. The Claude session triages the reply under the adopted
readiness policy (`docs/supporting/review-policy.md`): release blockers and regressions of
required behaviour are fixed; other findings go to `docs/KNOWN-ISSUES.md`. The maintainer
has said a further lap is fine where one is needed.

## Read

- The diff above, and the changed files in full where the diff is not enough.
- `docs/supporting/deliverables-claude/plan.md` (approved, revised after your lap 1) and
  `review/plan-lap-1-triage.md`.
- `docs/supporting/codex-usage-feedback/contracts.md` C1, and P5 in `plan.md` beside it.
- `docs/supporting/deliverables-claude/codex-handback.md`: what landed and the measured suites.

## Judge

1. Does the code do what the approved plan says, step by step, and meet C1 and P5 for the
   Claude edition?
2. **P1-1.** Is a nested deliverable's review recorded through the wrapper and the shared
   scope validation, with its ID, and is a project without an index unchanged?
3. **P1-2.** Can any path make a lap with a completed result dispatchable again, or let
   a result be withdrawn? See `pending_kind`, `inspect` and `record` in
   `claude/scripts/amc_codex_review.py`, and `_boundary` and
   `resolve_deliverable_boundary` in `claude/scripts/amc_host.py`.
4. Does anything break behaviour that worked at `be63dbb8`: a project without a deliverable
   index, RC2's reviewer guarantees, the usage report, the demo tools?
5. Is the qualification-probe rule right: a probe attempt is pending only while it runs?
6. Do the tests prove what they claim? `claude/tests/test_takeover.py` runs your
   `transition` command as a subprocess; say if it misses a C1 case.

## Reply

Write the reply to `docs/supporting/deliverables-claude/review/implementation-lap-1.md`
and commit that file alone. Do not edit anything else for this request.

- Frontmatter as the plan lap's, with `lap: 1` and the reviewed commit.
- Each finding: an ID `I1-<n>`; `BLOCKING` or `MINOR`; the file and line; what is wrong;
  what would fix it; and whether it is a release blocker, a regression of required
  behaviour, or a defensive concern.
- Then points 2, 3 and 5 above, each answered explicitly.
