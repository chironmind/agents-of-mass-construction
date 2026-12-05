---
type: supporting
summary: Codex rebuilt and reinstalled the 97-file release 2 package from the tagged release checkout and verified its installed bytes and enabled state.
---

# Release 2 Codex package handback

`amc@amc-local` version `0.2.0` is installed and enabled from release `11c7ac85` (`release-2026-11-22`). Start a fresh Codex session in the project's Git repository to load this copy. [Install locally](../../../codex/README.md#install-locally)

| Check | Files | SHA-256 |
| --- | ---: | --- |
| Release build | 97 | `a57c28b185245bdd3dafb44ccb98cc4f49d4f7bb2c16984b4528cdf0a13a3b7c` |
| Installed `amc-package.json` | 97 | `a57c28b185245bdd3dafb44ccb98cc4f49d4f7bb2c16984b4528cdf0a13a3b7c` |
| Installed bytes, `amc_package.py --identity` | | `a57c28b185245bdd3dafb44ccb98cc4f49d4f7bb2c16984b4528cdf0a13a3b7c` |

## Reinstall record

Codex ran all commands on 2026-11-22. The maintainer had no terminal commands to type. Commands ran from `~/Projects/amc` except for the build.

**1. Build from release.** The tagged checkout was clean on `release`. Its ignored build and the installed cache both started at release 1's 97-file hash, `136d96e82071923aac386ea82fe7360df61c0e681a121de4f19bcce21bb21c1f`. The marketplace already pointed to `~/Projects/amc-release/codex`.

<details>
<summary>Read-only checks before the build</summary>

```sh
git status --short --branch
git -C ~/Projects/amc-release status --short --branch
git -C ~/Projects/amc-release log -1 --format='%h %d'
git -C ~/Projects/amc-release check-ignore codex/.package/amc
cat ~/Projects/amc-release/codex/scripts/amc_package.py
python3 - <<'PY'
import json
import re
from hashlib import sha256
from pathlib import Path

base = Path.home()
config = (base / ".codex/config.toml").read_bytes()
print(re.search(rb"(?ms)^\[marketplaces\.amc-local\]\n.*?(?=^\[|\Z)", config)[0].decode().strip())
print("config SHA-256", sha256(config).hexdigest())
for path in [
    base / "Projects/amc-release/codex/.package/amc/amc-package.json",
    base / ".codex/plugins/cache/amc-local/amc/0.2.0/amc-package.json",
]:
    manifest = json.loads(path.read_bytes())
    print(path, manifest["hash"], len(manifest["files"]))
PY
```

</details>

Codex ran this command in `~/Projects/amc-release`. It replaced the previous build in `codex/.package/amc` and returned the release build hash above.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 codex/scripts/amc_package.py
```

**2. Remove and re-add.** Before removal, Codex checked the visible host sessions. Both app servers had `~/Projects/amc` as their working directory. Neither had an open AMC cache handle. An additional open session prompted a pause before removal. A second host check found that every other visible session's last turn had completed.

<details>
<summary>Session check before removal</summary>

```sh
python3 - <<'PY'
import json
import os
from pathlib import Path

current = os.environ.get("CODEX_THREAD_ID")
cache = str(Path.home() / ".codex/plugins/cache/amc-local/")
for proc in Path("/proc").glob("[0-9]*"):
    try:
        name = (proc / "comm").read_text().strip()
        if name != "codex":
            continue
        args = (proc / "cmdline").read_bytes().split(b"\0")
        mode = "app-server" if b"app-server" in args else "exec" if b"exec" in args else "other"
        cwd = os.readlink(proc / "cwd")
        sessions = set()
        cache_open = False
        for fd in (proc / "fd").iterdir():
            try:
                path = os.readlink(fd)
                if path.startswith(cache):
                    cache_open = True
                if "/.codex/sessions/" in path and path.endswith(".jsonl"):
                    with open(path, "rb") as stream:
                        meta = json.loads(stream.readline(1048576))
                    if meta.get("type") == "session_meta":
                        payload = meta["payload"]
                        sessions.add((payload.get("cwd"), "current" if current == payload.get("id") else "other or unknown"))
            except FileNotFoundError:
                continue
        print(proc.name, mode, cwd, "open sessions", sorted(sessions), "AMC cache open", cache_open)
    except (FileNotFoundError, ProcessLookupError):
        continue
PY
```

</details>

During the pause, Codex checked the release checkout and backlog. The checkout was clean at `11c7ac85` and the backlog check reported `61 entries, 0 errors`.

```sh
git -C ~/Projects/amc-release status --short
git -C ~/Projects/amc-release log -1 --format='%h %d'
python3 tools/backlog.py check
```

<details>
<summary>Turn-state check before removal</summary>

```sh
python3 - <<'PY'
import json
import os
from pathlib import Path

current = os.environ.get("CODEX_THREAD_ID")
for proc in Path("/proc").glob("[0-9]*"):
    try:
        if (proc / "comm").read_text().strip() != "codex":
            continue
        for fd in (proc / "fd").iterdir():
            try:
                path = os.readlink(fd)
                if "/.codex/sessions/" not in path or not path.endswith(".jsonl"):
                    continue
                with open(path, "rb") as stream:
                    meta = json.loads(stream.readline())
                    if meta.get("payload", {}).get("id") == current:
                        continue
                    last = None
                    for line in stream:
                        if b'"event_msg"' not in line:
                            continue
                        event = json.loads(line)
                        kind = event.get("payload", {}).get("type")
                        if kind in {"task_started", "task_complete", "turn_aborted"}:
                            last = (event.get("timestamp"), kind)
                    print("Other open session, last turn lifecycle event:", last)
            except (FileNotFoundError, ProcessLookupError):
                continue
    except (FileNotFoundError, ProcessLookupError):
        continue
PY
```

</details>

Codex ran each native command once. Both succeeded. The add reported `~/.codex/plugins/cache/amc-local/amc/0.2.0` as the installed root.

```sh
codex plugin remove amc@amc-local --json
codex plugin add amc@amc-local --json
```

**3. Verify the installed copy.** Codex read the installed manifest, recomputed the package identity from the installed bytes, and requested the native listing, in that order. Both hashes matched the build. The listing returned the entry below.

```sh
python3 - <<'PY'
import json
from pathlib import Path

cache = Path.home() / ".codex/plugins/cache/amc-local/amc/0.2.0"
manifest = json.loads((cache / "amc-package.json").read_bytes())
print(manifest["hash"], len(manifest["files"]))
PY
PYTHONDONTWRITEBYTECODE=1 python3 ~/.codex/plugins/cache/amc-local/amc/0.2.0/scripts/amc_package.py --identity
codex plugin list --json
```

While the listing ran, Codex read the marketplace stanza and checked the release checkout again.

<details>
<summary>Final configuration and release checkout reads</summary>

```sh
python3 - <<'PY'
import re
from hashlib import sha256
from pathlib import Path

config = (Path.home() / ".codex/config.toml").read_bytes()
print(re.search(rb"(?ms)^\[marketplaces\.amc-local\]\n.*?(?=^\[|\Z)", config)[0].decode().strip())
print("config SHA-256", sha256(config).hexdigest())
PY
git -C ~/Projects/amc-release status --short
git -C ~/Projects/amc-release log -1 --format='%h %d'
```

</details>

## Installed state

The final `[marketplaces.amc-local]` stanza in `~/.codex/config.toml` reads

```toml
[marketplaces.amc-local]
source_type = "local"
source = "~/Projects/amc-release/codex"
```

The entire config had the same SHA-256 before and after reinstall, `aeba3939b7d74b1f61c52ddcfa6decb45f303409357eff5228a0844da02878b9`.

The `amc@amc-local` entry from `codex plugin list --json` reads

```json
{
  "pluginId": "amc@amc-local",
  "name": "amc",
  "marketplaceName": "amc-local",
  "version": "0.2.0",
  "installed": true,
  "enabled": true,
  "source": {
    "source": "local",
    "path": "~/Projects/amc-release/codex/.package/amc"
  },
  "marketplaceSource": {
    "sourceType": "local",
    "source": "~/Projects/amc-release/codex"
  },
  "installPolicy": "AVAILABLE",
  "authPolicy": "ON_INSTALL"
}
```

`git -C ~/Projects/amc-release status --short` produced no output. `git -C ~/Projects/amc-release log -1 --format='%h %d'` returned

```text
11c7ac85  (HEAD -> release, tag: release-2026-11-22, origin/release)
```

## Differences from release 1 and scope

Release 2 rebuilt an existing package on the renamed release branch. The package hash changed and the file count stayed at 97. Release 1 required a marketplace source edit. This time the source already matched. The native remove, add, and identity checks succeeded in both releases. [Release 1 reinstall record](../release-1/codex-handback-5.md#reinstall-record)

The release 2 instructions called for the backlog check only, so Codex skipped the four test suites. No package or installation fault surfaced. This handback is the only tracked change. Codex left the work checkout's package in place, ran nothing in project-p, invoked no project AMC command, and made no push. Release closeout belongs to Claude.
