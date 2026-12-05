---
type: evidence
summary: Actual run-5 guided spawn returned a task path; native metadata retains the UUID and exact parent, and this host exposes its own thread ID in the environment.
---

# Native identity contract

Read-only verification on 2026-11-05, Codex 0.166.0. This reuses the completed live demo
instead of dispatching another model merely to reproduce an existing observation.

Parent session `01a1ab63-937b-7103-92ec-4196e4c237a6`, transcript line 145, timestamp
`2026-11-05T11:18:21.030Z`: native `spawn_agent`, call
`call_3c554dc5aca74d61a5e7e55e9d61f1d0`. Its actual tool output is:

```json
{"task_name":"/root/amc_writer_intake_record"}
```

The child's `session_meta.payload` supplies:

```json
{
  "id": "01a1ab6e-6473-7ce2-ae58-9b1f09bd2f82",
  "timestamp": "2026-11-05T11:18:21.049Z",
  "cwd": "~/Projects/project-t",
  "source": {
    "subagent": {
      "thread_spawn": {
        "parent_thread_id": "01a1ab63-937b-7103-92ec-4196e4c237a6",
        "depth": 1,
        "agent_path": "/root/amc_writer_intake_record"
      }
    }
  }
}
```

The archived transcripts are indexed and hashed in `../demo-run-5/native-usage.json`.
The observer's current process exposes `CODEX_THREAD_ID` and `CODEX_SESSION_ID`, both
`01a19e5f-e820-7f33-95fb-6baff95aecb6`, equal to its own native session ID. This provides
a host-supplied confirmation mechanism, not permission to infer identity from cwd or
the newest transcript. Hosts without it must retain explicit unresolved coverage.
