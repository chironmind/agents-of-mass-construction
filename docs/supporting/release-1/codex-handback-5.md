---
type: supporting
summary: Release 1 step 6. Codex reinstalled the 97-file package from the tagged release and verified its installed bytes, marketplace, and enabled state.
---

# Release 1 · Codex session 5 handback

`amc@amc-local` version `0.2.0` is installed and enabled from `~/Projects/amc-release/codex` at release commit `f3059783`. The installed bytes match the package built from that checkout. A project picks up this copy by starting a fresh Codex session in its Git repository, as described in [Install locally](../../../codex/README.md#install-locally).

| Check | Files | SHA-256 |
| --- | ---: | --- |
| Release build | 97 | `136d96e82071923aac386ea82fe7360df61c0e681a121de4f19bcce21bb21c1f` |
| Installed `amc-package.json` | 97 | `136d96e82071923aac386ea82fe7360df61c0e681a121de4f19bcce21bb21c1f` |
| Installed `amc_package.py --identity` | | `136d96e82071923aac386ea82fe7360df61c0e681a121de4f19bcce21bb21c1f` |

## Reinstall record

Codex ran the commands below in order on 2026-11-21. The maintainer had no terminal commands to type. Each build, config write, removal, installation, and installed-identity check ran once.

1. **Build.** The release checkout was clean on `main` at `f3059783`, with no prior `codex/.package/`. The old cache contained 85 files with hash `15931923cab57e0908ac2c122b68317a3b3a2ac6fe33da8b800fdef2d5d55e4b`. Codex requested host permission to build in the release checkout and ran this from `~/Projects/amc-release`. The output root was `codex/.package/amc`.

   ```sh
   PYTHONDONTWRITEBYTECODE=1 python3 codex/scripts/amc_package.py
   ```

2. **Repoint the marketplace.** Codex inspected the installed CLI with `codex plugin marketplace --help`, `codex plugin marketplace add --help`, `codex plugin --help`, and `codex --version`. Version 0.167.2 offers upgrades for Git marketplaces. Its local-source diagnostic requires removing a same-name marketplace before adding a different source. Codex also checked `codex plugin remove --help` and `codex plugin add --help`. The sandboxed help commands succeeded with a read-only PATH-alias warning.

   Codex used the one-line config edit authorized by the session prompt. Before the write, a read-only check calculated the expected SHA-256 of the entire config with just the source changed. Codex requested host permission for the following command. It verified the expected bytes before writing and read the result back. For a future release, calculate the expected hash from that session's config.

~~~sh
python3 - <<'PY'
from pathlib import Path
import hashlib
import re
p = Path('~/.codex/config.toml')
with p.open('r+b') as config:
    original = config.read()
    section = re.search(rb'(?ms)^\[marketplaces\.amc-local\]\n.*?(?=^\[|\Z)', original)
    old = b'source = "~/Projects/amc/codex"'
    new = b'source = "~/Projects/amc-release/codex"'
    if section is None or section[0].splitlines().count(old) != 1:
        raise SystemExit('Unexpected marketplace source')
    updated = original[:section.start()] + section[0].replace(old, new, 1) + original[section.end():]
    expected = 'aeba3939b7d74b1f61c52ddcfa6decb45f303409357eff5228a0844da02878b9'
    if hashlib.sha256(updated).hexdigest() != expected:
        raise SystemExit('Configuration changed since preflight')
    config.seek(0)
    config.write(updated)
    config.truncate()
if p.read_bytes() != updated:
    raise SystemExit('Config readback differs')
print('Verified that only the amc-local source line changed.')
PY
~~~

3. **Remove and re-add.** The sandbox process list showed only this session. Codex requested two host reads, first for Codex process working directories and then for session paths and open plugin files. Both app servers had `~/Projects/amc` as their working directory. One exposed an AMC-repository session and the other had no open session file. Neither exposed a project-p session or an open AMC cache file. These checks cover what was visible at the time.

   Codex requested separate host permissions for the native remove and add, then ran each command once. The add reported the installed root as `~/.codex/plugins/cache/amc-local/amc/0.2.0`.

   ```sh
   codex plugin remove amc@amc-local --json
   codex plugin add amc@amc-local --json
   ```

4. **Verify.** Codex read the installed manifest and recomputed the identity from the installed bytes. A separate readback confirmed that the full config still matched the expected one-line edit after the native remove/add. Codex requested host permission for the native listing. The three package hashes are recorded above.

   ```sh
   python3 -c "import json; from pathlib import Path; m = json.loads(Path('~/.codex/plugins/cache/amc-local/amc/0.2.0/amc-package.json').read_bytes()); print(m['hash'], len(m['files']))"
   PYTHONDONTWRITEBYTECODE=1 python3 ~/.codex/plugins/cache/amc-local/amc/0.2.0/scripts/amc_package.py --identity
   codex plugin list --json
   ```

## Installed state

The final marketplace stanza in `~/.codex/config.toml` reads

```toml
[marketplaces.amc-local]
source_type = "local"
source = "~/Projects/amc-release/codex"
```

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

`git -C ~/Projects/amc-release status --short` produced no output after the build and reinstall. `git -C ~/Projects/amc-release log -1 --format='%h %d'` returned

```text
f3059783  (HEAD -> main, tag: release-2026-11-21, origin/main, origin/HEAD)
```

## Checks on dev

Codex requested host permission to create the disposable directory with `mktemp -d ~/Projects/amc-probes/release-1/codex-session-5.XXXXXXXX`, to run the four suites there, and to remove it afterward. Each suite ran from the AMC working checkout in a separate Python process with `TMPDIR=~/Projects/amc-probes/release-1/codex-session-5.BWLSMbWb` and `PYTHONDONTWRITEBYTECODE=1`.

| Command | Tests | Result |
| --- | ---: | --- |
| `python3 -m unittest discover -s common/tests` | 151 | OK |
| `python3 -m unittest discover -s claude/tests` | 104 | OK |
| `python3 -m unittest discover -s codex/tests` | 297 | OK |
| `python3 -m unittest discover -s tools` | 31 | OK |
| **Total** | **583** | **OK** |

`PYTHONDONTWRITEBYTECODE=1 python3 tools/backlog.py check` reported `57 entries, 0 errors`. After the tests, `rmdir` removed the empty fixture directory `synthetic-native-cwd` and its session-specific parent.

All four installation operations succeeded. The only repository change for this step is this handback, staged and signed using the host Git permission flow. The working checkout's package was left in place. The session invoked no project AMC command, ran nothing in project-p, and made no push. Checking the plugin in project-p awaits the maintainer's separate instruction. Step 7 belongs to Claude.

## Supporting commands for the reinstall

Codex ran these read-only checks alongside the numbered commands. The host process checks below were the two reads that required permission.

<details>
<summary>Preflight · Release, installed manifest, and visible Codex processes</summary>

Codex checked both working trees and the release ref. These commands ran before the build.

```sh
git status --short --branch
git -C ~/Projects/amc-release status --short --branch
git -C ~/Projects/amc-release log -1 --format='%H %d'
cat ~/Projects/amc-release/codex/scripts/amc_package.py
which codex
python3 - <<'PY'
from pathlib import Path
import tomllib,json
home=Path.home()
p=home/'.codex/config.toml'
if p.is_file():
 print(tomllib.loads(p.read_text()).get('marketplaces',{}).get('amc-local'))
cached=home/'.codex/plugins/cache/amc-local/amc/0.2.0/amc-package.json'
if cached.is_file():
 m=json.loads(cached.read_text())
 print('cached hash',m.get('hash'),'files',len(m['files']))
print('Release .package exists:', (home/'Projects/amc-release/codex/.package').exists())
PY
python3 - <<'PY'
from pathlib import Path
import os
for proc in Path('/proc').glob('[0-9]*'):
 try:
  name=(proc/'comm').read_text().strip()
  args=(proc/'cmdline').read_bytes().split(b'\0')
  if 'codex' in name.lower() or (name in {'node','bun'} and any(b'/codex' in s for s in args[:2])):
   print(proc.name, name, 'app-server' if b'app-server' in args else 'exec' if b'exec' in args else 'other', os.readlink(proc/'cwd'))
 except OSError: pass
PY
git log -3 --oneline --decorate
cat ~/Projects/amc-release/.gitignore
```

</details>

<details>
<summary>Step 2 · Native marketplace diagnostic and expected config hash</summary>

Alongside the CLI help and release Git reads, this pre-write check printed the old stanza and the expected config hash.

```sh
python3 - <<'PY'
from pathlib import Path
import re,hashlib
p=Path.home()/'.codex/config.toml'
s=p.read_bytes()
m=re.search(rb'(?m)^\[marketplaces\.amc-local\]\r?\n(?:(?!^\[).)*',s,re.S|re.M)
print(m[0].decode().strip() if m else 'absent')
old=b'~/Projects/amc/codex'
release=b'~/Projects/amc-release/codex'
if m and m[0].count(old)==1:
 out=s[:m.start()]+m[0].replace(old,release)+s[m.end():]
 print('Expected config SHA-256 with only source changed',hashlib.sha256(out).hexdigest())
PY
```

The local documentation search returned no matching example. No standalone Codex source checkout matched the project glob. The installed CLI binary contained the different-source diagnostic.

```sh
rg -n --max-count 5 'marketplace already|same marketplace|marketplace (remove|add) .*amc-local|marketplace.*already configured|last_updated' docs/supporting/vendor-split-codex codex/README.md --glob '*.md'
ls -d ~/Projects/*codex* ~/.nvm/versions/node/v24.14.0/lib/node_modules/@openai/codex
rg --files --hidden --no-ignore ~/.nvm/versions/node/v24.14.0/lib/node_modules/@openai/codex | rg '/codex$|/codex\.exe$' | head -8
python3 - <<'PY'
import mmap,re
from pathlib import Path
p=Path('~/.nvm/versions/node/v24.14.0/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex')
with p.open('rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as data:
 for pattern in [rb'marketplace [^\x00-\x1f]{0,30}already (?:exists|configured|registered)',rb'marketplace with (?:that|the same) name',rb'(?:different|another) source']:
  for m in list(re.finditer(pattern,data,re.I))[:12]:
   print(re.sub(rb'[^ -~]',b' ',data[max(0,m.start()-80):m.end()+110]).decode())
PY
```

</details>

<details>
<summary>Step 3 · Host session checks and config readback</summary>

```sh
python3 - <<'PY'
from pathlib import Path
import os
for proc in Path('/proc').glob('[0-9]*'):
    try:
        name = (proc/'comm').read_text().strip()
        args = (proc/'cmdline').read_bytes().split(b'\0')
        if 'codex' in name.lower() or (name in {'node', 'bun'} and any(b'/codex' in s for s in args[:2])):
            mode = 'app-server' if b'app-server' in args else 'exec' if b'exec' in args else 'other'
            print(proc.name, name, mode, os.readlink(proc/'cwd'))
    except OSError:
        pass
PY
```

The following read was between the two host checks. The raw config SHA-256 was `aeba3939b7d74b1f61c52ddcfa6decb45f303409357eff5228a0844da02878b9`.

```sh
python3 - <<'PY'
from pathlib import Path
import tomllib, hashlib,json
p=Path('~/.codex/config.toml')
b=p.read_bytes()
d=tomllib.loads(b.decode())
print('Before reinstall, config SHA-256',hashlib.sha256(b).hexdigest())
print('Before reinstall, parsed TOML SHA-256',hashlib.sha256(json.dumps(d, sort_keys=True,default=str).encode()).hexdigest())
print('Plugin settings:',d.get('plugins',{}).get('amc@amc-local'))
PY
python3 - <<'PY'
from pathlib import Path
import json
import os
for proc in Path('/proc').glob('[0-9]*'):
    try:
        if (proc/'comm').read_text().strip() != 'codex':
            continue
        projects, files = set(), set()
        for fd in (proc/'fd').iterdir():
            try:
                path = os.readlink(fd)
                if '/Projects/project-p/' in path or '/plugins/cache/amc-local/' in path:
                    files.add('project-p' if '/Projects/project-p/' in path else 'AMC plugin cache')
                if '/.codex/sessions/' in path and path.endswith('.jsonl'):
                    with open(path, 'rb') as stream:
                        meta = json.loads(stream.readline(1048576))
                    if meta.get('type') == 'session_meta':
                        projects.add(meta['payload'].get('cwd', 'unknown'))
            except (OSError, ValueError, KeyError):
                pass
        print(proc.name, 'open session projects', sorted(projects), 'open project or plugin files', sorted(files))
    except OSError:
        pass
PY
```

</details>

<details>
<summary>Step 4 · Final config readback before the native listing</summary>

```sh
python3 - <<'PY'
from pathlib import Path
import tomllib,hashlib,json,re
p=Path('~/.codex/config.toml')
s=p.read_bytes()
d=tomllib.loads(s.decode())
print(re.search(rb'(?ms)^\[marketplaces\.amc-local\]\n.*?(?=^\[|\Z)',s)[0].decode().strip())
print('Raw SHA-256',hashlib.sha256(s).hexdigest())
print('Parsed TOML SHA-256',hashlib.sha256(json.dumps(d,sort_keys=True,default=str).encode()).hexdigest())
PY
```

</details>
