---
type: reference
summary: Optional native images, visual checks and useful host displays with portable evidence.
---

# Native visual work

Use this procedure for `$amc:visuals` and approved stage work requiring bitmap assets or
visual checks. The product scope and user instructions decide what is needed. A simple
diagram, existing SVG edit or ordinary UI layout usually needs code, not image generation.

## Availability and authority

Inspect the actual tools and relevant installed skills in the executing host. Record
surface (interactive app/CLI or app-server), role, host version/time, exposed tool name,
and whether it was merely advertised or successfully exercised in
`docs/supporting/capabilities.md` (type `reference`). Recheck after a host change or tool
failure. An interactive app's image/browser tools do not prove availability in a controller
thread or a builder. Do not call a guessed tool or infer access from account type.

In a running stage, the orchestrator delegates generation to its scoped writer/builder
and inspection to a checker, with the asset paths in the brief or named document task.
The worker follows its available image skill and reports its actual capabilities. Outside
a stage, an explicit visual-work request in ordinary language or `$amc:visuals` authorizes
this host to do the named asset work. Automatic skill selection alone grants no authority; it
does not start intake/build/merge or alter an approved spec. Take the stage lock for writes
and release it on completion; never collide with an existing run. For a scope change, follow
`<common-root>/reference/stage-common.md` → "Changes to approved documents".

An unavailable optional feature is recorded and skipped. If approved scope requires it,
save the checkpoint and ask about providing an asset, using an available host at a saved
boundary, or revising scope. Do not silently switch to API billing, require a key, install
a plugin, make a cross-vendor call, or recreate another vendor's artifacts. Native features
can use account quota; run the existing usage gate before each generation batch. Image
usage remains unknown unless the host exposes image-specific counters.

## Generate or edit

1. Read the relevant brief/design and the user's constraints. The request itself can
   authorize generation; don't add a redundant permission question. Distinguish a new
   image from an edit. For edits, first view each local source using the native image
   viewer; preserve requested elements and existing transparency. Follow the exposed
   generation tool's schema for reference images. New generation has no edit references.
2. Save the user's exact request and the effective prompt in a new directory allocated by
   `amc_evidence.py --root <project> --label visual-input`. Include purpose, composition,
   style, constraints and exact text, with no invented product requirements. Inspect and
   sanitize inputs before capture: no credentials, private notifications or secret-bearing
   screenshots. Use synthetic UI data for tests. Never move a known secret into a log.
3. Prepare the attempt before the tool call:

   ```sh
   python3 <plugin-root>/scripts/amc_assets.py --root <project> begin \
     --label <asset-name> --request <request.md> --prompt <prompt.md> \
     --tool <actual-tool> --surface <actual-surface> --role <actual-role> \
     --reference <local-reference-if-any>
   ```

   Omit `--reference` when none; repeat it for local references. Save attachments into
   project-local evidence first when permitted so future contexts can resolve them.
4. Invoke the actual native image tool with that prompt. Retain returned metadata, errors,
   and output locations in the attempt. Never discard a failed output or substitute a
   passing result. On error save its exact diagnostic and use `amc_assets.py ... fail
   --attempt <directory> --error <error.log>`. Retry in a new attempt directory.
5. View the result. Check the requested content, legibility, transparency and visible
   secrets; record what was actually inspected in `inspection.md`. This is an agent's
   visual check, not owner acceptance. If the tool only returns an inline/data image,
   save its bytes through the host's supported export/file route before importing; never
   claim a path that does not exist. Do not call an API just to obtain a different path.
   If inspection rejects the result, use `fail` with a sanitized inspection diagnostic
   (not the rejected binary). Do not import it into <deliverable-root>/design. Never copy a known
   secret-bearing output into evidence; record the failure without reproducing its secret.
   Only inspection-passed outputs reach the next step.
6. Import the candidate with `amc_assets.py ... finish --attempt <directory> --asset
   <native-output-file> --inspection <inspection.md> [--response <response.json>]`.
   This copies a uniquely named asset under `<deliverable-root>/design/assets/` and writes a linked
   record under `<deliverable-root>/supporting/visuals/`. It cannot overwrite an existing image.
   Inputs may already be in the attempt directory. Unparseable response metadata stays
   intact as raw evidence, with unverified model/usage stated in the public record.
   Resuming `finish` clears only this attempt's interrupted publication files before
   retrying; do not stage leftover `.amc-*` files from an unfinished import.
   The candidate record includes the sanitized request, exact effective prompt, inspection,
   tool/surface/role, reference paths/hashes and exposed response metadata. Raw responses
   and reference snapshots remain in ignored `docs/supporting/temp/amc/`; retain/archive
   them under the existing evidence policy. Never reference only a host
   cache or a transient attachment in committed project code.
7. Present the candidate inline if the host supports it, with a clickable local link and
   a short description. Record selection authority: either the actual owner decision or
   the approved brief permitting selection. A candidate may be selected automatically
   within that scope after checks. Owner aesthetic/demo acceptance remains separate.
   Before adoption, the checker verifies asset bytes/hash, prompt constraints, native
   inspection and brief scope. Claude reviews the written record in the normal subject
   review; its tool-free text bundle does **not** visually review binary assets. Disclose
   that limit. Include a concise design description, alt text and the selection rationale
   in committed records so another vendor can resume without generating the asset again.
8. Commit selected assets and their records with the owning stage or explicit visuals
   task. Candidate alternatives stay named candidates, never silently replace selected
   assets. Do not commit scratch as a side effect of each generation attempt.

## Browser and screenshot checks

For an approved UI, use an exposed browser tool to inspect a local running app when
available, following that tool's actual permission flow. A CLI installation alone does
not supply a browser. The normal project checks still run. Scope each check to a route,
viewport, state (loading/empty/error/success), and expected behavior from the spec/brief.
Record observed results and evidence links under `docs/supporting/visual-checks/` using
`templates/visual-check.md`. Inspect saved screenshots with the native viewer before
committing a safe selected image. Record a failure accurately; don't substitute a generated
mockup or a static source-code inspection for a successful browser check. Avoid redundant
captures; keep raw private captures under supporting/temp and the useful conclusions committed.
No available browser: record not run and the reason. A required spec check remains blocked;
an optional check does not become a new gate. Owner reports of a completed browser demo
are recorded as owner evidence, with their actual words and date.

## Native displays and connected context

Use inline images, clickable document/asset links and concise tables for approval briefs.
Native interactive visualizations can help explain a design or audit when actually exposed;
save their source data and conclusions in the repository. Do not depend on interactive
rendering in the CLI, or replace portable Markdown with a hosted-only page. Mermaid/code
diagrams suffice for small relationships. No external page is needed for AMC progress.

For a user-named connected source, prefer its available native connector for relevant
read-only context. Record the source link, retrieval date and the project decision it
informed, with only the necessary sanitized extract. Do not publish, send messages, create
scheduled tasks or write to external services without specific authority. A connected
source's existence does not authorize exporting project contents to it.


## Builder file scope

A visual brief declares directory entries `<deliverable-root>/design/assets/`, `<deliverable-root>/supporting/visuals/`
and `docs/supporting/executions/` in its `files` list; the deterministic diff check accepts
these directory prefixes. Add the selected product asset destination when adoption needs
another path. Unique attempt-derived filenames cannot be predicted in a brief. Public
assets/records are written in the builder's own worktree. Only the helper's raw private
attempts go to the main checkout's ignored supporting/temp area so removing a worktree
cannot destroy them; that narrow evidence exception permits no product/main-doc edits.

## Portable design selection

For Iterate, Select/save or Skip, read `reference/sites.md`. Save an accepted static
design with its explicit source/asset allowlist, hashes, committed user selection and
actual inspection through `amc_assets.py save-design`. Use the resolved deliverable
design root. A remote Site link alone cannot replace the portable snapshot. Hosting
remains disabled pending the separately authorized qualification trial.
