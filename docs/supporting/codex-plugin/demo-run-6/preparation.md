---
type: log
summary: Codex run 6 prepared with reviewed AMC 0.1.1, clean signed bootstrap and verified archive/network profile; owner launch pending.
status: prepared; awaiting fresh owner session
---

# Run 6 preparation

Continues the maintainer's request to archive run 5 and start run 6. After cleanup they asked:
"ok, are we ready to proceed with run 6?" No product stage or model session was started
by this observer. The observer remains in the AMC checkout to avoid usage contamination.

The installed `amc@amc-local` is 0.1.1. All 74 source files match the final Claude-reviewed
manifest from `../run5-fixes/reviewed-package.json`. Qualification: 137 Codex tests and
124 original Claude tests passed; Claude Opus 5.5/xhigh returned ready. The original Claude
plugin remains unchanged. The plugin fixes are still local/uncommitted; the saved package
hashes, not the source repository HEAD alone, identify the tested 0.1.1 bytes.

project-t main now contains the signed setup commit
`128d894adb712e601af353be15d6abfae58988f2`, above the preserved run-5 archive root. It adds
only `.codex/config.toml` and `amc-codex.json`. The latter explicitly excludes historical
archive paths from active-project Git checks; it was committed before the profile was
loaded. The profile uses the reviewed 0.1.1 template, explicit command networking and
the same three historical-data exclusions as run 5. No global settings or remote refs changed.

The native sandbox check loaded the actual trusted project profile, with no inline policy
or trust overrides. Reads of the project archive, private run archives and run-4 app data
were denied. Anthropic DNS resolved, and the installed checker's scoped dirty inventory
was empty. See `environment-probe.json` and its stdout/stderr records. No active app-data
directory exists for this new run; old app data remains preserved and denied.

## Owner launch

Open a fresh Codex session in `~/Projects/project-t`, using the project's `amc-demo` profile.
Then invoke:

```text
$amc:intake ~/Projects/amc/codex/demo/rough-idea.md
```

Use the installed 0.1.1 skill. AMC performs normal project/evidence setup and its actual
host preflight before the first intake question. That session must verify Claude review,
configured signing, account telemetry and its own native identity through its normal
permission route. A required preflight failure stops before intake; preserve its attempt
records and diagnostic. This observer's earlier successful synthetic preflight is not a
substitute for that fresh-host gate.

The run's start time and native session ID are recorded when the owner launches. No
previous interview answers or source files are injected into the new run.
