---
type: supporting
summary: RF0 native Codex bridge qualified for small document reviews on 0.167.2 with gpt-6.1-sol/xhigh and observed 475000 context; no product fallback implemented.
---

# RF0 qualification

The owner authorized this work-record-only same-vendor bridge in bridge-question.md.
The probe uses the committed native_bridge.py at b509d0ce; its execution hash is in
qualification/profile.json. It is a synthetic test, not an owner decision or review lap.

The native app server accepted gpt-6.1-sol and xhigh, returned a fresh unforked thread
with no earlier turns, and reported readOnly with networkAccess:false and approvalPolicy
never. Configuration readback confirmed disabled shell, apps/plugins, memories, browser,
computer use, image tools, multi-agent, hooks, web search and other stated controls.
The thread's MCP status exposed no tools. No tool item was observed and the synthetic
sentinel/isolated directory remained unchanged. This proves the tested read-only route
and observed no-tool behavior; it is not proof of an undisclosed built-in tool catalog.

The strict-schema reply correctly found the intentional subtraction bug. The native
context observation was 475,000 tokens, with 9,577 input and 109 output tokens (41
reasoning output). The complete serialized visible fields were 1,986 bytes. No provider
fallback was allowed; model/effort were checked against the native catalog and thread
response. Normal Codex usage admission was ok. All product hashes still match P1's
167-test checkpoint; the probe performed no product work.

The bridge caps complete serialized visible prompt/developer instruction/schema fields
at 180,000 UTF-8 bytes. It reserves 128,000 output, 64,000 host and 64,000 safety tokens:
436,000 total at the maximum, 39,000 below the observed context. It is a conservative
byte calculation, not exact tokenization or qualification for arbitrary product packets.
A matching driver/model/effort/CLI profile is required before formal dispatch. Each
formal session checks controls, current usage and native model/effort again; its actual
context/counters are checked on return. The pre-dispatch context value comes from this
qualified profile because thread/start does not expose a fresh window before a turn.
A mismatch/failure is retained without a completed review; no hidden fallback is used.

The generated local 0.167.2 schemas establish thread/start, turn/start outputSchema,
model/list, config/read and account/rateLimits/read shapes. Official documentation was
also fetched: https://developers.openai.com/codex/app-server/ and
https://developers.openai.com/codex/config-reference/ . Process-scoped settings change
no persistent configuration, authentication, installation or protected authority file.
The native-visible.json file includes the exact counted payload plus a trailing storage
newline; visible_bytes and packet hash exclude that storage newline.

## Ledger repair requalification

Probe 2 repeated the same native fixture after the shared-ledger repair, at signed
source be77638f. It again detected the intentional bug, bound gpt-6.1-sol/xhigh,
reported a 475,000 context window, passed normal usage, used a fresh read-only thread,
and observed no tool items or sentinel changes. The current profile binds this repaired
driver; probe 1 remains historical evidence for RF-plan lap 1 and R0 lap 8. No completed
formal lap was consumed by either synthetic qualification.
