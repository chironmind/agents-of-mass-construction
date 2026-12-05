---
type: reference
summary: Submit a Codex-edition review lap, handle admission and retries, and record its result.
---

# Codex review procedure

## Submit and record a lap

Run `python3 <plugin-root>/scripts/amc_review.py --root <project-or-worktree> --prompt "$P"
--input <path> ... --out "$P.json" --stage "<stage> phase <N>" --subject <subject> --lap <k>` through the normal host execution/
network permission flow. Inputs must include every document named by the review template,
plus its bounded relevant sources. The helper reads those explicit paths without model
read-in. For code add `--base <phase-branch> --head HEAD`: the helper resolves and records
both revisions. Add one `--path <pattern>` for every entry of the brief's `files` (document
reviews: every reviewed document path); the diff is scoped to that subject on every lap. From lap 3 use the previous reviewed head
as base for the fix diff, plus the carried findings. Supply needed full files explicitly;
Both reviewers receive explicit evidence without tools to discover omitted context.
Oversized/missing inputs stop, never truncate. Use the same canonical subject from the common
procedure across providers. Its lap/metadata pairs form one ledger; the next lap must follow
them in order. A lap past `review_laps` requires the owner's answer committed on the
preceding lap of that subject.
A completed result awaiting recording blocks redispatch. Preserve existing parent/probe
links and pending subjects; inspect qualification processes on retry too. Budget
qualification uses the same dispatch lock and leaves the unfinished subject/lap intact.

Before normal review, run `python3 <plugin-root>/scripts/amc_preflight.py --review-budget
--root <project>` through the existing host permission flow when admission reports
`Review profile unqualified`. It selects the same usage-admitted provider; it does not
change quota, select a different provider for packet size, or consume a review lap.
The finite baseline/prose/code/hex/Unicode/structured probes each contain at most 8 KiB
of complete visible prompt/schema and no project content. Unknown model windows, native
counter underestimates or insufficient overhead reserves fail qualification. Native
CLI/model/effort/profile/package/counter/schema identities and retained probe hashes bind
the receipt. Any changed binding requires another explicit preflight. Safe qualification
receipt/execution records are committed separately; unrelated staged work is preserved.
A failed signing/commit step can resume the completed probes without another model call.
Successful reuse and budget-preflight records are also committed with only their scoped
paths. Commit failed/stopped execution records with the blocker checkpoint. Resume commands
are offered only for the next unfinished formal subject/lap; connectivity probes and
completed/stale laps are excluded. Budget probes retain usage with role `probe`, never
accepted-review credit; estimator deltas use first-request input, with peaks retained for
window/reserve evidence.

The closed Codex `review_budget` setting contains `version`, `model`, `context_window`,
`visible_input_budget`, `output_reserve`, `host_reserve`, `safety_margin` and `count_mode`.
All amounts are positive integers, and visible + output + host + safety must fit the
window. Shipped Claude values are candidate parameters (672,000 visible byte estimate,
128,000 output, 100,000 host and 100,000 safety in a verified 1,000,000 window), never a
qualified CLI claim. `utf8-bytes-v1` counts the whole serialized prompt/schema, escaping
and numbered source included; it is conservative estimation, not exact tokenization.
The separate existing Codex native profile retains its qualified 600,000 aggregate-byte
guard, 475,000 context and 128,000/64,000/64,000 output/host/safety reserves. Admission
counts its complete logical serialization plus 12,000 transport allowance; native
per-turn counters and exact aggregate envelope guards remain authoritative during sending.

Identical evidence bodies appear once with every original source/path/revision alias.
Every unique body and required diff remains available to the tool-free reviewer. Existing
file/diff/bundle resource guards still apply. Refusals retain the complete private packet,
method, digest, totals, budget, largest contributors and required reduction, with no
reviewer verdict or completed lap. Provider `prompt_too_long`, matching native context
errors and staged-capacity refusal retain their distinct diagnostics. The same overflow
packet cannot be redispatched unchanged. Re-prepare the complete evidence within budget
and resume the unfinished subject at the same lap.

Unqualified attempts retain the exact qualification command and original review resume
command. Successful budget preflight lists pending commands whose scope still matches.
Common `review-admit` checks the subject, next lap and limit before
dispatch. The recording command checks admission again. Commit each lap before starting
the next one.

The helper launches `claude -p` in an empty persistent directory outside every Git repository
under `~/.local/share/amc/reviewer-cwd/`, with `--safe-mode`
(disables customizations, hooks, memory, plugins and CLAUDE.md), `--restricted` (ignores
user/project/local settings), no tools except the schema output tool, and strict empty
MCP configuration. Managed policy/auth still apply. `--bare` is not used because it changes
subscription authentication. The helper checks effective effort and actual model, refuses
silent model substitution, validates strict JSON and records session, model, effort, base/head and bundle
hash. Use `<check> review --meta "$P.meta.json" --prompt "$P"` to write actual
reviewer/model/effort/session, base/head and bundle hash into the lap automatically. It
also writes the committed metadata sibling with labelled relative inputs and content hashes.
New routed laps also retain the policy/configuration hashes, actual selection reason, usage
snapshot, native binding, subject/lap and known author/orchestrator session exclusions.
Historical Claude lap/metadata pairs remain readable and count in the same subject ledger.
New recording always requires a scoped routed native attempt; missing route fields cannot
turn a new result into a legacy import. Synthetic preflight results cannot become laps.
New records bind instructions, the complete submitted packet and structured reply to
their saved native attempt before rendering. Pass the original instruction file as
`--prompt`; the helper separately verifies its retained assembled packet's hash.
The immutable review record is hash-bound and tied to its canonical subject/lap path;
normal appended Outcome or User decision sections remain permitted. Appendices cannot
redefine review sections, and carried findings come from the immutable review bytes.

For a lap past the limit, follow step 6 of
`<common-root>/reference/stage-common.md` → "Review lap". Commit the owner's verbatim answer on the preceding lap.

The Codex route starts an unforked read-only native session in the same empty external
directory layout. It disables shell, apps/plugins, memories, hooks, web, image/browser,
computer and delegation features, verifies effective controls and empty MCP status, and
rejects unexpected tool/compaction events. All evidence stays in the fresh review session.
A provider/model/effort/CLI/source-bound profile is qualified before use. To explicitly
requalify after a CLI/profile change, use the budget preflight command above. It also
refreshes the native staged transport qualification when required. The lower-level
`amc_review_codex.py --qualify` probe alone does not qualify normal budget admission.
All probe evidence remains retained; a probe never consumes a formal lap.

Complete evidence can arrive in lossless numbered chunks in that one session. Each chunk
gets only an acknowledgement; a final control turn requests the single review verdict.
Admission uses the prior native last-turn token total plus the next complete serialized
UTF-8 byte count and explicit output/host/safety reserves. Cached tokens are not counted
twice. The profile's aggregate byte guard includes every transport envelope and schema;
the Claude packet allowance is never used for Codex. Missing counters, changed context,
compaction or capacity refusal retain an incomplete attempt without dropping evidence.
Normal usage is rechecked before every native turn. Observed no-tool behavior and verified
configuration do not claim inspection of an undisclosed built-in tool catalog.
The host overrides common review, so direct `<check> review` has these same strict checks.
Run `<check> verify-lap <lap-file>` before committing both files. A failed/partial pair is
not a completed lap. Keep
the raw bundle private in the main checkout's ignored `docs/supporting/temp/amc/`; never
hand it to a closeout writer. The empty external cwd holds no inputs or resumable scratch.
Each transport attempt gets its own manifest, full submitted prompt, phase-specific streams
and a concise main-checkout record under `docs/supporting/executions/`. Failures, timeouts
and interrupted helpers retain evidence. A retry is a new attempt in the same unfinished
lap; do not rerun unchanged gates. Commit the safe execution records with each lap, before
the next worker/review. On a failed attempt, commit its safe records in the blocker checkpoint
before reporting the stop, even when no review verdict exists. Include records from all retries;
never commit their private temp inputs/streams. A started record requires checking its recorded processes
before retry; it is not a completed attempt. Builder worktree removal cannot remove evidence.
The caller must redact secrets before supplying inputs; review isolation is not secret detection.
Raw native transcripts stay outside the repository. No remote shell review.
