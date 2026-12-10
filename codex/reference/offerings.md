---
type: reference
summary: Verified OpenAI workflow integrations and honest per-surface availability limits.
---

# OpenAI offerings in Codex edition 0.2

Checked 2026-11-06 against official documentation and exposed tools. Availability is
per host, account and role, not a promise from a product name. Native probe results live
with the package development record; runtime projects keep `docs/supporting/capabilities.md`.

| Offering | AMC use | Limit |
|---|---|---|
| Native skills/local cache | Eight explicit workflow commands plus status and visual assistance | Install from a local build, or through `.agents/plugins/marketplace.json` once the owner publishes the catalog and the `codex-package` branch |
| App-server threads/streaming | Fresh stage and build-wave contexts; real chat decisions | Native CLI protocol must be qualified per release |
| Native collaboration | Scoped writers/checkers/builders/scouts | Tool access must be verified in the executing role |
| Native image generation/editing | Versioned assets, saved prompts/references/attempts and selection records | Exposed native tool required; no silent API/key fallback |
| Image inputs/viewing | Saved design input, asset and safe screenshot inspection | Written-record Claude review is not binary visual review |
| Native browser | Approved UI route/state checks with evidence | Official docs say built-in browser is unavailable in CLI/IDE |
| Inline images and interactive displays | Image previews, linkable approvals, optional diagrams/charts | Interactive visualization rendering is not assumed in CLI/IDE; save portable data/conclusions |
| Native connected tools | Relevant user-named source context and references | No automatic external writes, publication, scheduling or messages |
| Optional Sites presentation | Committed progress HTML export and portable local design snapshots | Hosted settings disabled until a separately authorized private trial; see `sites.md` |
| Model/effort and usage | Explicit role bindings, opposite-provider review, read-only native audit | Text counters do not reveal image costs; missing measurements stay unknown |

Follow `reference/visuals.md`. Do not recreate Claude artifacts or silently make cross-vendor
feature calls. Shared lifecycle paths come from the common resolver.

Sources (retrieved 2026-11-06):
- [Native image generation](https://developers.openai.com/codex/image-generation)
- [Browser surfaces](https://developers.openai.com/codex/browser)
- [Visualization availability](https://developers.openai.com/codex/visualizations)
