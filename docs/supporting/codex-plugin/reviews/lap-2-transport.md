---
type: probe
summary: Exact Opus 5.5 model and extra-high effort verified for successful review lap 2.
status: observed
---

# Lap 2 transport

Used argv-based subprocess invocation, plan/feedback prompt on stdin, and isolated cwd
`<review-dir>/empty-cwd`. No repository source or other supporting documents were sent.
The child-only `CLAUDE_CODE_EFFORT_LEVEL=xhigh` setting matched `--effort xhigh`.
A preliminary `/effort status` call with the same model/options/environment reported
`Current effort level: xhigh (Deeper reasoning than high, just below maximum (on supported models))` and used zero model tokens. Managed caps were not bypassed.
The substantive session's init and final model usage both identified `claude-opus-5-5`.

```json
[
  "claude",
  "-p",
  "--model",
  "claude-opus-5-5",
  "--effort",
  "xhigh",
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
  "<review schema JSON>"
]
```

## Observed result

```json
{
  "process": {
    "exit_code": 0,
    "timeout": false,
    "elapsed_seconds": 124.23,
    "requested_model": "claude-opus-5-5",
    "requested_effort": "xhigh",
    "child_environment_overrides": {
      "CLAUDE_CODE_EFFORT_LEVEL": "xhigh"
    }
  },
  "effort_status": "Current effort level: xhigh (Deeper reasoning than high, just below maximum (on supported models))",
  "resolved_model": "claude-opus-5-5",
  "session_id": "9a37f5e4-aba6-47e0-b083-1bcde91195e0",
  "tools": [
    "StructuredOutput"
  ],
  "mcp_servers": [],
  "subtype": "success",
  "is_error": false,
  "num_turns": 2,
  "duration_ms": 123524,
  "usage": {
    "input_tokens": 2,
    "cache_creation_input_tokens": 10862,
    "cache_read_input_tokens": 2471,
    "output_tokens": 13233,
    "output_tokens_details": {
      "thinking_tokens": 11710
    },
    "server_tool_use": {
      "web_search_requests": 0,
      "web_fetch_requests": 0
    },
    "service_tier": "standard",
    "cache_creation": {
      "ephemeral_1h_input_tokens": 10862,
      "ephemeral_5m_input_tokens": 0
    },
    "inference_geo": "global",
    "iterations": [
      {
        "input_tokens": 2,
        "output_tokens": 13233,
        "cache_read_input_tokens": 2471,
        "cache_creation_input_tokens": 10862,
        "cache_creation": {
          "ephemeral_5m_input_tokens": 0,
          "ephemeral_1h_input_tokens": 10862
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
      "outputTokens": 13233,
      "cacheReadInputTokens": 2471,
      "cacheCreationInputTokens": 10862,
      "webSearchRequests": 0,
      "costUSD": 0.3520582,
      "contextWindow": 1000000,
      "maxOutputTokens": 128000,
      "thinkingTokens": 11710,
      "cacheCreationEphemeral5mInputTokens": 0,
      "cacheCreationEphemeral1hInputTokens": 10862,
      "canonicalModel": "claude-opus-5-5",
      "provider": "firstParty",
      "costBasis": "list"
    }
  },
  "permission_denials": [],
  "rate_limits": [
    {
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
    }
  ],
  "event_counts": {
    "system": 91,
    "assistant": 2,
    "user": 1,
    "rate_limit_event": 1,
    "result": 1
  },
  "stderr_bytes": 0,
  "schema_and_resolution_validation": "PASS"
}
```

Validation checked process/result success, actual model identity, the schema, all carried
finding numbers, and verdict consistency with remaining findings. The list-price cost
estimate is not a subscription invoice. This is plan-only review, not runtime qualification.
