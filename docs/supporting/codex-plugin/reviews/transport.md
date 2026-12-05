---
type: probe
summary: Claude headless plan review succeeded with schema-only tooling and returned structured findings, session identity, usage and account-limit events.
status: observed
---

# Claude review transport observation

Date: 2026-11-04. This was the real plan review requested by the maintainer, not a
synthetic success fixture. Only the plan was supplied; original project files were not
available to the reviewer. The source-backed attempt was rejected before execution.

## Invocation

The host used Python `subprocess.Popen` with an argv list, prompt on stdin, stdout/stderr
in local scratch files and cwd `<review-dir>/empty-cwd`. No shell evaluated the payload.
The schema argument contained the existing review schema, not the literal placeholder below.
Normal CLI authentication was retained; no credentials or account identity were printed.

```json
[
  "claude",
  "-p",
  "--model",
  "opus",
  "--effort",
  "high",
  "--safe-mode",
  "--restricted",
  "--tools",
  "",
  "--permission-mode",
  "dontAsk",
  "--strict-mcp-config",
  "--mcp-config",
  "{\"mcpServers\":{}}",
  "--output-format",
  "stream-json",
  "--verbose",
  "--json-schema",
  "<contents of schemas/review.schema.json>"
]
```

A 900-second process timeout was configured; it did not fire. Safe mode disabled optional
customizations; restricted mode and the empty tool list further limited the invocation.
Managed policy still applies. The observed init tool inventory contained only
`StructuredOutput`, and that was the only tool invoked; MCP inventory was empty.

## Return contract observed

- Stdout was a stream of JSON objects, ending with one `type: result` object.
- The process exited 0; the result had `subtype: success` and `is_error: false`.
- Review content was an object in `structured_output`. The `result` string also encoded
  the same JSON in this run; use the object and validate it instead of relying on prose.
- `validate_reply` from the unchanged checker accepted the object. Additional checks
  confirmed list fields and an empty lap-1 `resolved` list. Verdict matched the findings.
- Session identity, resolved model, turn count, timing and usage were present. The CLI's
  `modelUsage.costUSD` uses `costBasis: list`; it is not proof of a subscription charge.
- A separate `rate_limit_event` exposed five-hour and seven-day windows. A weekly warning
  was compatible with a successful review; its overage rejection did not mean the request
  failed. This demonstrates a headless usage source without an idle interactive session.
- No file/shell tools ran. The reviewed snapshot and original plugin files were unchanged.
  This does not prove a future reviewer with Read enabled is confined correctly.

## Selected response fields

```json
{
  "cli_version": "2.1.318",
  "requested_model": "opus",
  "requested_effort": "high",
  "resolved_model": "claude-opus-5-5",
  "session_id": "58c0cb83-1f8f-4880-8fe8-c6e65a3fcf21",
  "process": {
    "exit_code": 0,
    "timeout": false,
    "elapsed_seconds": 68.1
  },
  "result_subtype": "success",
  "is_error": false,
  "num_turns": 2,
  "duration_ms": 67309,
  "enabled_tools": [
    "StructuredOutput"
  ],
  "mcp_servers": [],
  "permission_mode": "dontAsk",
  "permission_denials": [],
  "stderr_bytes": 0,
  "event_counts": {
    "system": 39,
    "assistant": 2,
    "user": 1,
    "rate_limit_event": 1,
    "result": 1
  },
  "usage": {
    "input_tokens": 2,
    "cache_creation_input_tokens": 10761,
    "cache_read_input_tokens": 0,
    "output_tokens": 6539,
    "output_tokens_details": {
      "thinking_tokens": 4812
    },
    "server_tool_use": {
      "web_search_requests": 0,
      "web_fetch_requests": 0
    },
    "service_tier": "standard",
    "cache_creation": {
      "ephemeral_1h_input_tokens": 10761,
      "ephemeral_5m_input_tokens": 0
    },
    "inference_geo": "global",
    "iterations": [
      {
        "input_tokens": 2,
        "output_tokens": 6539,
        "cache_read_input_tokens": 0,
        "cache_creation_input_tokens": 10761,
        "cache_creation": {
          "ephemeral_5m_input_tokens": 0,
          "ephemeral_1h_input_tokens": 10761
        },
        "type": "message"
      }
    ],
    "speed": "standard",
    "fallback_credit": null
  },
  "modelUsage": {
    "claude-opus-5-5": {
      "inputTokens": 2,
      "outputTokens": 6539,
      "cacheReadInputTokens": 0,
      "cacheCreationInputTokens": 10761,
      "webSearchRequests": 0,
      "costUSD": 0.216876,
      "contextWindow": 1000000,
      "maxOutputTokens": 128000,
      "thinkingTokens": 4812,
      "cacheCreationEphemeral5mInputTokens": 0,
      "cacheCreationEphemeral1hInputTokens": 10761,
      "canonicalModel": "claude-opus-5-5",
      "provider": "firstParty",
      "costBasis": "list"
    }
  },
  "rate_limit_info": {
    "status": "allowed_warning",
    "resetsAt": 1794034800,
    "rateLimitType": "seven_day",
    "utilization": 0.76,
    "overageStatus": "rejected",
    "overageDisabledReason": "org_level_disabled",
    "isUsingOverage": false,
    "surpassedThreshold": 0.75,
    "unifiedWindows": {
      "five_hour": {
        "utilization": 0,
        "resetsAt": 1793817600,
        "status": "allowed"
      },
      "seven_day": {
        "utilization": 0.76,
        "resetsAt": 1794034800,
        "status": "allowed_warning",
        "surpassedThreshold": 0.75
      }
    },
    "overageEnabled": false
  },
  "schema_validation": "PASS",
  "result_text_matches_structured_output": true,
  "plan_sha256": "ddb388c905cca14c8cd596d03943931905b359f4f4bcdbac0f16d8a5e09c548e"
}
```

## Scope and limits

This proves successful plan-only transport on this CLI/account, schema handling and observed
usage events. It does not prove diff/file-reading review, failed-auth handling, malformed
responses, timeout recovery, provider-independent review-record parsing, or Codex stage
transitions. The stream's raw scratch files and normal CLI session are local runtime data;
the durable review prompt, reply and input snapshot are in this folder.

The response handling agrees with the current [headless documentation](https://code.claude.com/docs/en/headless)
and [CLI reference](https://code.claude.com/docs/en/cli-reference). No root runtime code was changed.
