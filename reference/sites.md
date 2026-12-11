# Optional presentation

Native progress and local design are the release defaults. `amc-codex.json` has closed
`presentation: {"progress":"native","design":"local"}` settings. `sites` is a reserved
choice for each, rejected until a separately authorized private-Site trial qualifies the
native tools and installed Sites skill. Discovery and unit mocks do not qualify hosting.
There is no hosting authority in this implementation, no HTTP client and no credential
setting. Keep project `design: off|ask`; presentation never turns design on.

## Local progress export

Run `python3 <plugin-root>/scripts/amc_sites.py --root <project root> export` on an
initialized project. It creates an immutable `index.html` and `snapshot.json` under
ignored `docs/supporting/temp/amc-sites/progress/<hash>/`. It reads committed HEAD/main
records, labels their revisions and time, and shows the active delivery, completed
history, stages, phases/waves, review verdicts, risk counts and proposal/issue counts.
Usage is outside this committed projection. Read `usage.windows` in full native status
for cached account readings. Use `amc_usage.py report` for session counters and
`amc_audit.py` for read-only totals. The export never copies a transcript, review packet
or arbitrary file.

The local export reads the saved controller question. Only host-classified, validated stage/approval/wave questions with unchanged committed
inputs can show redacted question/options. Permission, recovery, unknown or stale scope
shows only `host decision pending`. Redact secrets before calling the presentation layer;
its additional conservative text filter cannot identify every possible secret. Answers
are always collected through the normal correlated question transport in the owning chat.

## Native relay contract and future qualification

At committed stage/wave/question boundaries the controller can emit version 1
`presentation` events: ID, sequence, source revision/hash, bounded projection, boundary,
mode and `authority: none`. With native/local settings it emits no hosted requests.
The relay retains one unresolved request under the Git common directory. The owning
chat may report `presentation_result` with the exact ID/revision/hash, status and optional
native binding. A result is never an answer, grant or completion. Failed/unavailable
updates retain the last successful snapshot; an uncertain result stays pending for
reconciliation, preventing duplicate creation. Stale results cannot update a new request.

Before any future upload: obtain the project's actual opt-in and exact source allowlist;
discover native Sites tools and read the installed Sites skill in the owning chat; use
an isolated ignored Site-source checkout, never push the product repo. New Sites are
owner-private; preserve an existing Site's audience and ID. Keep returned/uncertain
creation and version receipts. Do not retry uncertain creation as a new Site.
Children and terminal controllers emit facts/requests; only the owning chat calls tools.

In `site_bindings`, `progress` is null or one project
binding, `designs` maps deliverable IDs to bindings. Each binding has only `site_id`,
`version_id`, `url`, `source_hash`, `source_revision`, `updated_at`. No secrets. This release can retain/validate bindings but does
not publish, enable sites settings or record a published result.

The later trial must verify actual access restrictions, complete source export, update
and resume, and bind the tool and skill versions. It requires separate owner authority.
Hosted enablement and a qualified receipt must then be reviewed as release work. A
changed surface falls back until requalified. Native/local/export remain usable.

## Select a portable design

Offer Iterate, Select/save, or Skip only when project design is `ask`. First export a
self-contained static entry (`.html`, `.htm` or `.svg`) and all its assets. Preserve the
actual visual inspection separately. List the relative source files explicitly; do not
copy a whole checkout. Network dependencies or missing referenced assets block selection,
with skip still available. The checker resolves HTML and SVG src, href, xlink:href, poster,
object data and srcset candidates, plus CSS url() and @import references relative to each
source file. HTTP(S) navigation in anchors and areas, namespace declarations, RDF resource
identifiers, display text, titles, alt text and aria-labels can remain. XML stylesheet
instructions must reference an explicit local file. Supply inline document and SVG data
as explicit local files. Base changes, refresh redirects and external DTDs require a static export.
The CSS and script scans conservatively refuse HTTP(S) text even in comments or string
literals. Use explicit CSS url() references for image-set assets.

Hash each file with SHA-256. Hash the canonical sorted compact JSON map of relative paths
to file hashes for `source_hash` (UTF-8, non-ASCII preserved). Record the actual question
and exact answer in a scoped committed decision with one `amc-design-selection` JSON block:
`{"deliverable":"d0002","source_hash":"<sha256>","action":"select"}`. When exported from
a Site, also bind `site: {"site_id":"...","version_id":"..."}` in that block and retain
its binding receipt; a remote URL alone is insufficient.

Run `python3 <plugin-root>/scripts/amc_assets.py --root <project root> save-design
--source <export directory> --file index.html --file <each asset> --decision <record>
--inspection <inspection.md> [--site <binding.json>]`. It saves source/assets, hashes,
decision provenance and inspection under the resolved `design/snapshots/<source_hash>/`.
Commit those files with the intake design selection. Changed source needs a fresh
decision and snapshot; later Site edits cannot modify the accepted local bytes. Supply
bounded textual choices to the reviewer and state what binary inspection did not occur.
