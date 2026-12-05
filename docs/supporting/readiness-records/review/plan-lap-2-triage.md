---
type: log
summary: Triage of Codex's lap 2 on the plan for the readiness records - verdict not ready; seven of lap 1's eight findings resolved and L1-6 standing as deferred; the new blocking finding L2-1 is confirmed and fixed in the plan; the new minor finding L2-2 is confirmed and fixed in the plan at the maintainer's choice.
---

# Plan lap 2 disposition

The raw verdict is **not ready**. Codex reports L1-1 to L1-5, L1-7 and L1-8 RESOLVED,
which closes the five findings lap 1's triage held as blocking and the two minor ones
fixed at the maintainer's choice. It reports L1-6 NOT RESOLVED with its standing deferral
and no changed evidence. The Claude session that wrote the plan checked both new findings
against the code at `6870f1d9` and against AMC's saved records.

- **L1-6, MINOR, deferred as before.** A known-issues line reworded without its triage
  row would be reported as resolved. The maintainer left it unticked on 2026-11-18 when
  asked which minor findings to fix ("any left unticked gets a known-issues line and no
  fix"). Its line is in `docs/KNOWN-ISSUES.md`; its provenance is lap 3's triage.
- **L2-1, BLOCKING, confirmed, fixed in the plan.** The plan let `review-admit` accept a
  dated heading, `## User decision (2026-11-09)`, which is how `project-a`
  writes one. Two readers that stay know only the exact headings. `_immutable_review_data`
  (`common/scripts/amc_check.py:604-608`) refuses any other `## ` line after the
  reviewer's bytes when the lap's metadata carries `selection`, which the Codex edition's
  does: such a lap would be admitted and then could not be read for the next one.
  `_split_review_hash` (`:1168-1174`) cuts the appendix only at an exact heading, so a
  dated section appended after a triage is committed would change the hash the triage
  binds. Fix: one pattern for an appendix heading, used by the three readers, with tests.
  Checked: of AMC's 22 saved review triages none binds a review with an appendix heading
  of either kind, and the two live projects hold no triage, so the fix changes no saved
  hash. Lap 3 reviews this fix.
- **L2-2, MINOR, confirmed, fixed in the plan at the maintainer's choice.** Behind the 16
  lines the plan removes stand six review triages (8 lines), two `amc-issue-triage`
  records (7 lines: RC2-A1 to A6 and RC2-DOC-1) and, for P5,
  `docs/supporting/deliverables-claude/plan.md`, which has no triage block. `readiness
  --review` reads only the first kind. Asked on 2026-11-18, the maintainer chose "Fix it
  in the plan (Recommended)" over "Defer it" (word for word in `../plan.md` → "Review and
  approval state", interview 3); "Verification" now lists the three kinds. Today's row
  has no way to say "minor, fixed", so its row in lap 3's triage is `deferred` and its known-issues
  line says the finding was scheduled by the maintainer and fixed, as group 1's two
  route-removal lines do. The plan's step 6 removes that line with the others.

## How the lap ran

With the line in `claude/reference/host-claude.md`, from the repository root:
`codex exec --json -s read-only -C <repo> -m gpt-6-astra -c model_reasoning_effort=xhigh -c model_context_window=500000 --output-schema common/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`,
then `<check> codex-meta --session 01a1ecde-1aca-7481-917e-6d9504d23fad --out "$P.meta.json"`
and `<check> review` with `--lap 2 --previous plan-lap-1.md`. The prompt was
`plan-lap-2-request.md`, whole. Nothing was committed: the reviewer read the working tree,
so the lap file has no `reviewed` commit. The session (Codex CLI 0.167.2) records
`gpt-6-astra` and `xhigh`. It ran from 04:15:41 to 04:20:31 UTC, 4 min 50 s, and took
1,286,864 tokens: 1,276,070 input, of which 1,157,504 cached, and 10,794 output. The
estimate given to the maintainer beforehand was 1.2M to 1.6M.

**The usage gate.** Before: `stop: codex_weekly 94% resets 2026-11-21T10:22:29+00:00
(needs 39.5% + reserve 3%, max 95%)`. The maintainer had chosen "Second plan lap now",
knowing the reading. After: `stop: codex_weekly 95% resets 2026-11-21T10:22:29+00:00
(needs 39.5% + reserve 3%, max 95%)`.

**No block here.** The subject has one triage with a block: `plan-lap-3-triage.md`, written
after the subject's last lap. It carries L1-6 and L2-2 forward with the findings of lap 3,
and the known-issues lines link it.

The lap file's SHA-256 when this was written:
`4466bcad6886382a1842ce8bb0c1c15895eb055b9047b237fe279b69766acc1e`.
