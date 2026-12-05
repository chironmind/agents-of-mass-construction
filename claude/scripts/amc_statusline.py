#!/usr/bin/env python3
"""AMC's status-line command. Python standard library only.

Claude Code pipes session JSON to this script. It prints one line (`5h 23% · week 41% · ctx 8%`)
and saves the rate limits to ~/.claude/amc-usage.json, the account-wide snapshot the usage
gate reads and the progress page can show. `rate_limits` is absent before a session's
first API response and on plans without it; then the file is left alone. Windows are merged one by one:
a window missing or unreadable in the input keeps its last good reading (with its old `observed` time)
until its `resets_at` has passed. It never raises: a blank status line beats a crashed one.

`--install` adds it to ~/.claude/settings.json as `statusLine` when none is set, keeping every
other key, and prints `installed`, `present` (already this script) or `other` (another status
line, left alone). An unreadable settings file exits 1 and is left alone. Project setup runs it.
"""
import datetime
import json
import os
import shlex
import sys
from pathlib import Path


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def _epoch(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            try:
                t = datetime.datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
                return (t.astimezone() if t.tzinfo is None else t).timestamp()
            except ValueError:
                return None
    return None


def merge_windows(stored, incoming, now):
    """Per window: a good incoming reading (numeric used_percentage and a resets_at) replaces the
    stored one and is stamped `observed`; otherwise the stored one stays, with its old `observed`,
    until its own `resets_at` has passed."""
    merged = {}
    if isinstance(stored, dict):
        for key, w in stored.items():
            reset = _epoch(w.get("resets_at")) if isinstance(w, dict) else None
            if reset is not None and reset > now.timestamp():
                merged[key] = w
    for key, w in incoming.items():
        if isinstance(w, dict) and isinstance(w.get("used_percentage"), (int, float)) \
                and not isinstance(w.get("used_percentage"), bool) and _epoch(w.get("resets_at")) is not None:
            merged[key] = {**w, "observed": now.isoformat(timespec="seconds")}
    return merged


def save(rate_limits, context):
    now = datetime.datetime.now(datetime.timezone.utc)
    path = Path.home() / ".claude" / "amc-usage.json"
    try:
        old = json.loads(path.read_text()).get("rate_limits")
    except (OSError, ValueError, AttributeError):
        old = None
    write_atomic(path, json.dumps({"time": now.isoformat(timespec="seconds"),
                                   "rate_limits": merge_windows(old, rate_limits, now),
                                   "context_window": context}))


def install():
    path = Path.home() / ".claude" / "settings.json"
    try:
        settings = json.loads(path.read_text()) if path.exists() else {}
        if not isinstance(settings, dict):
            raise ValueError("not a JSON object")
    except (OSError, ValueError) as e:
        print(f"FAIL {path}: {e}", file=sys.stderr)
        return 1
    current = settings.get("statusLine")
    command = f"python3 {shlex.quote(str(Path(__file__).resolve()))}"
    if current is None:
        settings["statusLine"] = {"type": "command", "command": command, "refreshInterval": 60}
        write_atomic(path, json.dumps(settings, indent=2) + "\n")
        print("installed")
    elif isinstance(current, dict) and "amc_statusline.py" in str(current.get("command", "")):
        if current.get("command") == command:
            print("present")
        else:  # this script moved (the vendor split, 2026-11-06): point the status line at it
            settings["statusLine"] = {**current, "command": command}
            write_atomic(path, json.dumps(settings, indent=2) + "\n")
            print("updated")
    else:
        print("other")
    return 0


def pct(label, source, *keys):
    for key in keys:
        source = source.get(key) if isinstance(source, dict) else None
    ok = isinstance(source, (int, float)) and not isinstance(source, bool)
    return [f"{label} {round(source)}%"] if ok else []


def main():
    try:
        data = json.loads(sys.stdin.read())
        if not isinstance(data, dict):
            raise ValueError("not an object")
    except ValueError:
        print()
        return
    limits, context = data.get("rate_limits"), data.get("context_window")
    if isinstance(limits, dict):
        try:
            save(limits, context)
        except (OSError, TypeError, ValueError):
            pass
    parts = (pct("5h", limits, "five_hour", "used_percentage")
             + pct("week", limits, "seven_day", "used_percentage")
             + pct("ctx", context, "used_percentage"))
    print(" · ".join(parts))


if __name__ == "__main__":
    if sys.argv[1:] == ["--install"]:
        sys.exit(install())
    try:
        main()
    except Exception:
        print()
