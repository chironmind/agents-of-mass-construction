Unchanged host dependency context for this RULE-12 correction: complete selected definitions and direct function dependencies, transitive values/imports/classes. Deeper unchanged functions are attributed by name/range; their internals are outside the changed authority/packet/forecast work. Prior selector conclusions are reused, not requalified.
SELECTION claude/scripts/amc_host.py at ed754fd8ff09f0ee28dc4f2384189b701b911079; blob sha256 2d4c0455661b5158c1be5f8378015cecd830738824e25f1ceaa8916985cbe6c6; rules: selection.json. Verbatim complete definitions; original line numbers.
QUOTED LINES 22-22 (argparse: read by register)
import argparse
QUOTED LINES 23-23 (datetime: read by cmd_budget)
import datetime
QUOTED LINES 24-24 (json: read by cmd_budget)
import json
QUOTED LINES 25-25 (os: read by _usage_paths)
import os
QUOTED LINES 28-28 (Path: read by _usage_paths)
from pathlib import Path
QUOTED LINES 31-31 (CheckError: read by _epoch)
CheckError = core.CheckError  # noqa: F821
QUOTED LINES 32-32 (Reported: read by cmd_budget)
Reported = core.Reported  # noqa: F821
QUOTED LINES 33-33 (_is_num: read by read_windows)
_is_num = core._is_num  # noqa: F821
QUOTED LINES 34-34 (_require_common: read by cmd_budget)
_require_common = core._require_common  # noqa: F821
QUOTED LINES 35-35 (load_settings: read by cmd_budget)
load_settings = core.load_settings  # noqa: F821
QUOTED LINES 44-44 (BUDGET_ROLES: read by cmd_budget)
BUDGET_ROLES = ("design_writer", "writer", "checker", "scout", "builder")
QUOTED LINES 46-46 (SNAPSHOT_MAX_AGE: read by read_windows)
SNAPSHOT_MAX_AGE = 600  # seconds: a status-line snapshot older than this is not trusted
QUOTED LINES 51-58 (_usage_paths: declared)
def _usage_paths(args=None):
    """Where usage data lives. Tests point these at temp dirs (options, or AMC_* variables)."""
    def pick(name, env, default):
        value = getattr(args, name, None) if args is not None else None
        return Path(value or os.environ.get(env) or default).expanduser()
    return {"claude_projects": pick("claude_projects", "AMC_CLAUDE_PROJECTS", "~/.claude/projects"),
            "codex_sessions": pick("codex_sessions", "AMC_CODEX_SESSIONS", "~/.codex/sessions"),
            "claude_usage": pick("claude_usage", "AMC_CLAUDE_USAGE", "~/.claude/amc-usage.json")}
QUOTED LINES 70-84 (_epoch: direct reference of read_windows)
def _epoch(value):
    """Epoch seconds from epoch seconds or an ISO string; None when unreadable."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            try:
                return _parse_time(value).timestamp()
            except CheckError:
                return None
    return None
QUOTED LINES 287-294 (latest_codex_weekly: direct reference of read_windows)
def latest_codex_weekly(sessions, scan=20):
    """The newest weekly rate limit in any Codex session, account-wide: {pct, resets_at} or None."""
    best = None
    for path in reversed(_codex_files(sessions)[-scan:]):
        s = _read_codex(path)
        if s["limit"] and s["limit_time"] and (best is None or s["limit_time"] > best[0]):
            best = (s["limit_time"], s["limit"])
    return best[1] if best else None
QUOTED LINES 390-395 (cmd_usage: direct reference of register)
def cmd_usage(args):
    frm = _parse_time(args.from_) if args.from_ else None
    to = _parse_time(args.to) if args.to else None
    report = usage_report(Path(args.root).resolve(), _usage_paths(args), frm, to)
    print(json.dumps(report, indent=1) if args.json else format_usage(report))
    return []
QUOTED LINES 398-436 (read_windows: declared)
def read_windows(paths, now):
    """{window: ({pct, resets_at (epoch)}, None) or (None, why)} for the three windows."""
    result = {}
    snap, why = None, "no status-line snapshot"
    try:
        snap = json.loads(Path(paths["claude_usage"]).read_text())
        if not isinstance(snap, dict):
            snap, why = None, "snapshot is not an object"
    except (OSError, ValueError):
        snap = None
    taken = _epoch(snap.get("time")) if snap is not None else None
    limits = snap.get("rate_limits") if isinstance(snap, dict) else None
    for name, key in (("claude_five_hour", "five_hour"), ("claude_weekly", "seven_day")):
        w = limits.get(key) if isinstance(limits, dict) else None
        pct = w.get("used_percentage") if isinstance(w, dict) else None
        reset = _epoch(w.get("resets_at")) if isinstance(w, dict) else None
        # each window ages on its own `observed`; old snapshots only have the snapshot's `time`
        seen = _epoch(w.get("observed")) if isinstance(w, dict) else None
        seen = taken if seen is None else seen
        if snap is None:
            result[name] = (None, why)
        elif not _is_num(pct) or reset is None:
            result[name] = (None, "window absent from the snapshot")
        elif seen is None:
            result[name] = (None, "window has no observation time")
        elif now.timestamp() - seen >= SNAPSHOT_MAX_AGE:
            result[name] = (None, "window reading is stale")
        elif reset <= now.timestamp():
            result[name] = (None, "snapshot expired: the window has reset")
        else:
            result[name] = ({"pct": pct, "resets_at": reset}, None)
    cw = latest_codex_weekly(paths["codex_sessions"])
    if cw is None:
        result["codex_weekly"] = (None, "no Codex rate limits")
    elif cw["resets_at"] <= now.timestamp():
        result["codex_weekly"] = (None, "Codex snapshot expired: the window has reset")
    else:
        result["codex_weekly"] = (cw, None)
    return result
QUOTED LINES 462-507 (cmd_budget: direct reference of register)
def cmd_budget(args):
    codex = args.codex_laps is not None
    if codex == (args.role is not None or args.count is not None):
        raise CheckError("budget takes either --role R --count N or --codex-laps N")
    if codex:
        kind, role, count = "codex", "codex", args.codex_laps
    else:
        if args.role not in BUDGET_ROLES or args.count is None:
            raise CheckError(f"--role must be one of {list(BUDGET_ROLES)} and needs --count")
        kind, role, count = "claude", args.role, args.count
    if count < 1:
        raise CheckError("the count must be at least 1")
    root = Path(args.root).resolve()
    usage = load_settings(root)["usage"]
    now = _parse_time(args.now) if args.now else datetime.datetime.now(datetime.timezone.utc)
    readings = read_windows(_usage_paths(args), now)
    checked = ("codex_weekly",) if codex else ("claude_five_hour", "claude_weekly")
    maxima = {"claude_five_hour": usage["claude_five_hour_max"], "claude_weekly": usage["claude_weekly_max"],
              "codex_weekly": usage["codex_weekly_max"]}
    default = usage["default_lap_pct"] if codex else usage["default_spawn_pct"]
    common = _require_common(root)
    log = common / "amc-usage-log.jsonl"
    records = _read_log(log)
    reserve = usage["save_reserve_pct"]
    failed, unknown = None, []
    for window in checked:
        reading, why = readings[window]
        if reading is None:
            unknown.append(f"{window} ({why})")
            continue
        est = _estimate(records, kind, role, window, default)
        if reading["pct"] + est * count + reserve >= maxima[window] and failed is None:
            failed = (window, reading, est)
    record = {"time": now.isoformat(timespec="seconds"), "kind": kind, "role": role, "count": count,
              "admitted": failed is None,
              "readings": {w: {"pct": r["pct"], "resets_at": _iso(r["resets_at"])}
                           for w, (r, _) in readings.items() if r is not None}}
    with open(log, "a") as f:
        f.write(json.dumps(record) + "\n")
    if failed:
        window, reading, est = failed
        print(f"stop: {window} {reading['pct']:g}% resets {_iso(reading['resets_at'])} "
              f"(needs {est * count:g}% + reserve {reserve:g}%, max {maxima[window]:g}%)")
        raise Reported
    print("ok" if not unknown else "unknown: " + "; ".join(unknown))
    return []
QUOTED LINES 548-552 (cmd_codex_meta: direct reference of register)
def cmd_codex_meta(args):
    meta = codex_lap_meta(_usage_paths(args)["codex_sessions"], args.session)
    Path(args.out).write_text(json.dumps(meta, indent=1) + "\n")
    print(args.out)
    return []
QUOTED LINES 555-577 (register: declared)
def register(sub):
    """This host's subcommands, added to the common script's parser; returns name -> function."""
    p = sub.add_parser("usage")
    p.add_argument("--root", default=".")
    p.add_argument("--from", dest="from_", help="ISO 8601; default: main's root commit")
    p.add_argument("--to", help="ISO 8601; default: now")
    p.add_argument("--json", action="store_true")
    p.add_argument("--claude-projects", help=argparse.SUPPRESS)
    p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
    p = sub.add_parser("budget")
    p.add_argument("--root", default=".")
    p.add_argument("--role")
    p.add_argument("--count", type=int)
    p.add_argument("--codex-laps", type=int)
    p.add_argument("--claude-projects", help=argparse.SUPPRESS)
    p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
    p.add_argument("--claude-usage", help=argparse.SUPPRESS)
    p.add_argument("--now", help=argparse.SUPPRESS)
    p = sub.add_parser("codex-meta")
    p.add_argument("--session", required=True, help="the lap's Codex thread id")
    p.add_argument("--out", required=True)
    p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
    return {"usage": cmd_usage, "budget": cmd_budget, "codex-meta": cmd_codex_meta}
NOT SELECTED, function bodies beyond direct references, quoted complete in the defining child: _codex_files lines 252-253; _estimate lines 443-459; _iso lines 87-88; _parse_time lines 61-67; _read_codex lines 232-249; _read_log lines 439-440; codex_lap_meta lines 523-545; format_usage lines 356-387; usage_report lines 319-353
