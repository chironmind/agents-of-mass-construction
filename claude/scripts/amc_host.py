#!/usr/bin/env python3
"""The Claude Code host's part of AMC's checks. Python standard library only.

Loaded by `common/scripts/amc_check.py --host <this plugin root>`, which sets `core` (a live view
of the common script) before this module runs. It supplies the host hooks the common script
looks for:

  COMMAND_PREFIX                        the commands' prefix in `status` (`next`): /amc:
  register(sub)                         this host's own subcommands:
    usage [--from T] [--to T] [--json]    Claude and Codex token use of one run, by stage, role,
                                          model and lap
    budget --role R --count N | --codex-laps N
                                          the usage gate: ok, unknown ..., fits k of n: ...
                                          (exit 0), or stop: ... (exit 1)
    codex-meta --session ID --out FILE    a Codex review lap's metadata for `review --meta`: the
                                          provider, session, and the model and effort Codex's
                                          session file records
    claude-meta --agent ID --out FILE     a Claude reviewer lap's metadata for `review --meta`: the
                                          provider, agent id, and the model and effort its subagent
                                          transcript records
  usage_status(root)                    the one usage window (Codex's weekly) for `status`

It has no `effective_settings` or `git` hook: the common defaults apply.
"""
import argparse
import datetime
import json
import os
import re
from pathlib import Path

# Set by amc_check.set_host before this module runs.
CheckError = core.CheckError  # noqa: F821
Reported = core.Reported  # noqa: F821
_is_num = core._is_num  # noqa: F821
_require_common = core._require_common  # noqa: F821
load_settings = core.load_settings  # noqa: F821
parse_frontmatter = core.parse_frontmatter  # noqa: F821

COMMAND_PREFIX = "/amc:"


# ---- usage and budget ----

# A launch's description starts with its stage, then ":" and its role, model and effort, or ends there
# (docs/supporting/launches-and-usage/plan.md, design 3); applied with match, so a label counts by its start.
STAGE_DESCRIPTION = re.compile(r"amc (intake|spec|plan|briefs|build|merge)( phase \d+)?(?=:|\Z)")
BUDGET_ROLES = ("design_writer", "writer", "checker", "scout", "builder", "reviewer")
# The gate's learning (docs/supporting/launches-and-usage/plan.md, design 4). project-a, 2026-11-07: one
# writer pair of +4 made a writer "4%" and refused 26 writers; this repo, 2026-11-14 to 19: a lap pair
# spanning 59 hours made a Codex lap "39.5%".
LEARN_AFTER = 10  # launches of a role (or laps) measured on a window before its own figure replaces the default
PAIR_MAX_SECONDS = 5 * 3600  # a pair whose next record comes later than this is not measured
WEEK_MINUTES = 10080
TOKEN_KINDS = ("input", "cache_write", "cache_read", "output")


def _usage_paths():
    """Where usage data lives. Tests point these at temp dirs with the AMC_CLAUDE_PROJECTS
    and AMC_CODEX_SESSIONS variables."""
    def pick(env, default):
        return Path(os.environ.get(env) or default).expanduser()
    return {"claude_projects": pick("AMC_CLAUDE_PROJECTS", "~/.claude/projects"),
            "codex_sessions": pick("AMC_CODEX_SESSIONS", "~/.codex/sessions")}


def _parse_time(text):
    """ISO 8601 to an aware datetime; a time without a zone is local time."""
    try:
        t = datetime.datetime.fromisoformat(str(text).strip().replace("Z", "+00:00"))
    except ValueError:
        raise CheckError(f"not an ISO 8601 time: {text!r}")
    return t.astimezone() if t.tzinfo is None else t


def _epoch(value):
    """Epoch seconds from a number, a numeric string or an ISO 8601 string; None for a bool or
    anything unreadable."""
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


def _iso(epoch):
    return datetime.datetime.fromtimestamp(epoch, datetime.timezone.utc).isoformat(timespec="seconds")


def _json_lines(path):
    try:
        with open(path, errors="replace") as f:
            for line in f:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if isinstance(d, dict):
                    yield d
    except OSError:
        return


def _line_time(d):
    try:
        return _parse_time(d["timestamp"])
    except (KeyError, CheckError, TypeError):
        return None


def claude_slug(root):
    return re.sub(r"[^A-Za-z0-9-]", "-", str(Path(root).resolve()))


# A call of this script in one Bash command: its path (quoted or not), optionally followed by
# `--host <path>` (from the vendor split on), or a shell variable that holds it in the same command
# (`C="python3 …/amc_check.py"; $C stage build --phase 1`, run 3). Only commands that name
# amc_check.py are read, so a variable from elsewhere never matches.
CHECK_CALL = (r"(?:amc_check\.py[\"']?(?:\s+--host(?:\s+|=)(?:\"[^\"]*\"|'[^']*'|[^\s;&|]+))?"
              r"|\$\{?[A-Za-z_]\w*\}?)\s+")
STAGE_CALL = re.compile(CHECK_CALL + r"stage (intake|spec|plan|briefs|build|merge)(?: --phase (\d+))?\b")
LOCK_TAKE = re.compile(CHECK_CALL + r"lock take\b")
def _session_stage(d, current):
    """The stage a main transcript is in after line `d`: moved by a Bash call of `amc_check.py
    stage ...` and reset by `amc_check.py lock take`; `lock release` leaves it (finishing turns)."""
    m = d.get("message")
    content = m.get("content") if d.get("type") == "assistant" and isinstance(m, dict) else None
    if not isinstance(content, list):
        return current
    for block in content:
        if not (isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Bash"
                and isinstance(block.get("input"), dict)):
            continue
        command = block["input"].get("command")
        if not isinstance(command, str) or "amc_check.py" not in command:
            continue
        events = [(x.start(), "session") for x in LOCK_TAKE.finditer(command)]
        for x in STAGE_CALL.finditer(command):
            name, phase = x.group(1), x.group(2)
            events.append((x.start(), name if phase is None or name in ("intake", "spec")
                           else f"{name} phase {phase}"))
        for _, stage in sorted(events):
            current = stage
    return current


def claude_transcripts(projects, root):
    """The project's Claude transcripts in usage's file order (each main one, then its subagents),
    as dicts: path, session (the main file's stem), agent (id or None), role, and stage (a
    subagent's, from its description and parent chain; "session" for a main transcript)."""
    folder = Path(projects) / claude_slug(root)
    files = []  # (path, session, agent id or None)
    for main in sorted(folder.glob("*.jsonl")):
        files.append((main, main.stem, None))
        for sub in sorted((folder / main.stem / "subagents").glob("agent-*.jsonl")):
            files.append((sub, main.stem, sub.stem[len("agent-"):]))
    metas = {}
    for path, _, agent in files:
        if agent:
            try:
                meta = json.loads(path.with_name(f"agent-{agent}.meta.json").read_text())
            except (OSError, ValueError):
                meta = {}
            metas[(path.parent, agent)] = meta if isinstance(meta, dict) else {}

    def stage_of(folder_, agent):
        seen = set()
        while agent and agent not in seen:
            seen.add(agent)
            meta = metas.get((folder_, agent), {})
            m = STAGE_DESCRIPTION.match(str(meta.get("description", "")))
            if m:
                return m.group(0)[len("amc "):]
            agent = meta.get("parentAgentId")
        return "session"

    found = []
    for path, session, agent in files:
        if agent:
            agent_type = str(metas[(path.parent, agent)].get("agentType") or "?")
            role = agent_type[len("amc:amc-"):] if agent_type.startswith("amc:amc-") else agent_type
            stage = stage_of(path.parent, agent)
        else:
            role, stage = "session", "session"
        found.append({"path": path, "session": session, "agent": agent, "role": role, "stage": stage})
    return found


def read_claude_messages(projects, root):
    """Every assistant message of the project's sessions and their subagents, deduplicated by
    message id, as dicts: time, stage, role, model, and the four token counts."""
    messages, seen_ids = [], set()
    for tr in claude_transcripts(projects, root):
        agent, role, stage = tr["agent"], tr["role"], tr["stage"]
        current = "session"  # main transcripts: moved by the stage and lock markers in Bash calls
        for d in _json_lines(tr["path"]):
            m = d.get("message")
            if not agent:
                current = _session_stage(d, current)
                stage = current
            if d.get("type") != "assistant" or not isinstance(m, dict) or not isinstance(m.get("usage"), dict):
                continue
            if m.get("model") == "<synthetic>":
                continue
            key = m.get("id") or d.get("uuid")
            t = _line_time(d)
            if key is None or key in seen_ids or t is None:
                continue
            seen_ids.add(key)
            u = m["usage"]
            messages.append({"time": t, "stage": stage, "role": role, "model": m.get("model") or "?",
                             "input": u.get("input_tokens") or 0,
                             "cache_write": u.get("cache_creation_input_tokens") or 0,
                             "cache_read": u.get("cache_read_input_tokens") or 0,
                             "output": u.get("output_tokens") or 0})
    return messages


def _weekly_limit(rate_limits):
    if isinstance(rate_limits, dict):
        for key in ("primary", "secondary"):
            w = rate_limits.get(key)
            if isinstance(w, dict) and w.get("window_minutes") == WEEK_MINUTES \
                    and isinstance(w.get("used_percent"), (int, float)) and _epoch(w.get("resets_at")):
                return {"pct": w["used_percent"], "resets_at": _epoch(w["resets_at"])}
    return None


def _read_codex(path):
    """One Codex session file: id, cwd, start, token totals and its last weekly rate limit."""
    s = {"id": None, "cwd": None, "start": None, "total": None, "limit": None, "limit_time": None}
    for d in _json_lines(path):
        p = d.get("payload") if isinstance(d.get("payload"), dict) else {}
        if d.get("type") == "session_meta" and s["start"] is None:
            s["id"], s["cwd"], s["start"] = p.get("id"), p.get("cwd"), _line_time(d)
        elif p.get("type") == "token_count":
            info = p.get("info")
            if isinstance(info, dict) and isinstance(info.get("total_token_usage"), dict):
                s["total"] = info["total_token_usage"]
            limit = _weekly_limit(p.get("rate_limits"))
            if limit:
                s["limit"], s["limit_time"] = limit, _line_time(d)
    if not s["id"]:
        m = re.search(r"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$", Path(path).stem)
        s["id"] = m.group(1) if m else Path(path).stem
    return s


def _codex_files(sessions):
    return sorted(Path(sessions).rglob("rollout-*.jsonl"))


def _codex_first_meta(path):
    for d in _json_lines(path):
        if d.get("type") == "session_meta":
            p = d.get("payload") if isinstance(d.get("payload"), dict) else {}
            return p.get("cwd"), _line_time(d)
    return None, None


def select_codex_sessions(sessions, root, frm, to):
    """The file paths of this project's Codex sessions (cwd under the root) that started inside the window."""
    root = Path(root).resolve()
    found = []
    for path in _codex_files(sessions):
        cwd, start = _codex_first_meta(path)
        if not cwd or start is None:
            continue
        try:
            Path(cwd).resolve().relative_to(root)
        except ValueError:
            continue
        if (frm and start < frm) or (to and start > to):
            continue
        found.append(path)
    return found


def read_codex_sessions(sessions, root, frm, to):
    """This project's Codex sessions (cwd under the root) that started inside the window."""
    return [_read_codex(path) for path in select_codex_sessions(sessions, root, frm, to)]


def latest_codex_weekly(sessions, scan=20):
    """The newest weekly rate limit in any Codex session, account-wide: {pct, resets_at} or None."""
    best = None
    for path in reversed(_codex_files(sessions)[-scan:]):
        s = _read_codex(path)
        if s["limit"] and s["limit_time"] and (best is None or s["limit_time"] > best[0]):
            best = (s["limit_time"], s["limit"])
    return best[1] if best else None


def _lap_sessions(root):
    """{codex session id: (subject, lap)} from the lap files of every deliverable's ledger."""
    try:
        ledgers = [Path(root) / c.paths["reviews"]
                   for c in core.amc_context.contexts(core.Source(root))]  # noqa: F821
    except (CheckError, ValueError):  # an unreadable deliverable index must not break usage
        ledgers = []
    found = {}
    for base in ledgers:
        for path in sorted(base.rglob("lap-*.md")) if base.is_dir() else []:
            m = re.fullmatch(core.LAP_FILE, path.name)  # noqa: F821
            try:
                fields = parse_frontmatter(path)
            except (CheckError, OSError, UnicodeDecodeError):
                continue
            if m and fields.get("codex_session"):
                found[fields["codex_session"]] = (path.parent.relative_to(base).as_posix(), int(m.group(1)))
    return found


def _main_root_time(root):
    result = core._git_run(root, ["log", "main", "--max-parents=0", "--format=%ct"])  # noqa: F821
    times = [int(x) for x in result.stdout.split() if x.isdigit()] if result.returncode == 0 else []
    return datetime.datetime.fromtimestamp(min(times), datetime.timezone.utc) if times else None


def usage_report(root, paths, frm=None, to=None, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    frm = frm if frm is not None else _main_root_time(root)
    to = to if to is not None else now
    groups = {}
    for m in read_claude_messages(paths["claude_projects"], root):
        if (frm and m["time"] < frm) or m["time"] > to:
            continue
        g = groups.setdefault((m["stage"], m["role"], m["model"]),
                              {"stage": m["stage"], "role": m["role"], "model": m["model"], "calls": 0,
                               **{k: 0 for k in TOKEN_KINDS}})
        g["calls"] += 1
        for k in TOKEN_KINDS:
            g[k] += m[k]
    rows = [groups[k] for k in sorted(groups)]
    for r in rows:
        r["total"] = sum(r[k] for k in TOKEN_KINDS)
    laps_by_session = _lap_sessions(root)
    laps, unattributed = [], []
    for s in read_codex_sessions(paths["codex_sessions"], root, frm, to):
        t = s["total"] or {}
        entry = {"session": s["id"], "start": s["start"].isoformat(timespec="seconds"),
                 "input": t.get("input_tokens", 0), "cached": t.get("cached_input_tokens", 0),
                 "output": t.get("output_tokens", 0), "total": t.get("total_tokens", 0)}
        lap = laps_by_session.get(s["id"])
        if lap:
            entry["subject"], entry["lap"] = lap
            laps.append(entry)
        else:
            unattributed.append(entry)
    laps.sort(key=lambda e: (e["subject"], e["lap"]))
    weekly = latest_codex_weekly(paths["codex_sessions"])
    return {"window": {"from": frm.isoformat(timespec="seconds") if frm else None,
                       "to": to.isoformat(timespec="seconds")},
            "claude": rows, "codex": {"laps": laps, "unattributed": unattributed},
            "codex_weekly": None if not weekly else {"pct": weekly["pct"], "resets_at": _iso(weekly["resets_at"])}}


def format_usage(report):
    w = report["window"]
    out = [f"window: {w['from'] or 'the beginning'} to {w['to']}", ""]
    cols = ("calls",) + TOKEN_KINDS + ("total",)
    head = f"{'stage':<16}{'role':<10}{'model':<24}" + "".join(f"{c:>14}" for c in cols)
    out.append(head)
    line = lambda a, b, c, r: a.ljust(16) + b.ljust(10) + c.ljust(24) + "".join(f"{r[k]:>14,}" for k in cols)
    for r in report["claude"]:
        out.append(line(r["stage"], r["role"], r["model"], r))
    sums = {}
    for r in report["claude"]:
        s = sums.setdefault(r["role"], dict.fromkeys(cols, 0))
        for k in cols:
            s[k] += r[k]
    out.append("")
    for role in sorted(sums):
        out.append(line("total", role, "", sums[role]))
    out.append(line("TOTAL", "", "", {k: sum(s[k] for s in sums.values()) for k in cols}))
    out += ["", "codex laps (subject, lap, session, input, cached, output, total):"]
    for e in report["codex"]["laps"]:
        out.append(f"  {e['subject']}  lap-{e['lap']}  {e['session']}  {e['input']:,}  {e['cached']:,}  "
                   f"{e['output']:,}  {e['total']:,}")
    if not report["codex"]["laps"]:
        out.append("  none")
    out.append("codex unattributed (session, start, total):")
    for e in report["codex"]["unattributed"]:
        out.append(f"  {e['session']}  {e['start']}  {e['total']:,}")
    if not report["codex"]["unattributed"]:
        out.append("  none")
    cw = report["codex_weekly"]
    out += ["", "codex weekly: " + (f"{cw['pct']:g}% resets {cw['resets_at']}" if cw else "unknown")]
    return "\n".join(out)


def cmd_usage(args):
    frm = _parse_time(args.from_) if args.from_ else None
    to = _parse_time(args.to) if args.to else None
    report = usage_report(Path(args.root).resolve(), _usage_paths(), frm, to)
    print(json.dumps(report, indent=1) if args.json else format_usage(report))
    return []


def read_windows(paths, now):
    """{"codex_weekly": ({pct, resets_at (epoch)}, None) or (None, why)}: Claude's windows are never read."""
    result = {}
    cw = latest_codex_weekly(paths["codex_sessions"])
    if cw is None:
        result["codex_weekly"] = (None, "no Codex rate limits")
    elif cw["resets_at"] <= now.timestamp():
        result["codex_weekly"] = (None, "Codex snapshot expired: the window has reset")
    else:
        result["codex_weekly"] = (cw, None)
    return result


def _read_log(path):
    return [d for d in _json_lines(path) if isinstance(d.get("readings"), dict)] if path.exists() else []


def _estimate(records, kind, role, window, default):
    """Ratio of sums: all the % change over this kind and role's earlier admitted batches, divided
    by all their spawns or laps; the default until LEARN_AFTER of them are measured. A pair crossing
    a reset, going down, longer than PAIR_MAX_SECONDS, or with a time that cannot be read is ignored."""
    change = spawns = 0
    for r, nxt in zip(records, records[1:]):
        if r.get("kind") != kind or r.get("role") != role or not r.get("admitted"):
            continue
        a, b = r["readings"].get(window), nxt["readings"].get(window)
        if not (isinstance(a, dict) and isinstance(b, dict)):
            continue
        if not (_is_num(a.get("pct")) and _is_num(b.get("pct")) and _is_num(r.get("count"))):
            continue
        if _epoch(a.get("resets_at")) != _epoch(b.get("resets_at")) or b["pct"] < a["pct"]:
            continue
        start, end = _epoch(r.get("time")), _epoch(nxt.get("time"))
        if start is None or end is None or end - start > PAIR_MAX_SECONDS:
            continue
        change += b["pct"] - a["pct"]
        spawns += r["count"]
    return change / spawns if spawns >= LEARN_AFTER else default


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
    readings = read_windows(_usage_paths(), now)
    checked = ("codex_weekly",) if codex else ()
    maxima = {"codex_weekly": usage["codex_weekly_max"]}
    default = usage["default_lap_pct"]
    common = _require_common(root)
    log = common / "amc-usage-log.jsonl"
    records = _read_log(log)
    reserve = usage["save_reserve_pct"]
    held = None  # held: (k, window, reading, est) for the window that admits the fewest
    unknown = [] if codex else ["claude_five_hour (not read)", "claude_weekly (not read)"]
    for window in checked:
        reading, why = readings[window]
        if reading is None:
            unknown.append(f"{window} ({why})")
            continue
        est = _estimate(records, kind, role, window, default)
        k = count  # the largest k <= count that fits this window
        while k > 0 and reading["pct"] + est * k + reserve >= maxima[window]:
            k -= 1
        if held is None or k < held[0]:
            held = (k, window, reading, est)
    fits = count if held is None else held[0]
    part = 0 < fits < count
    record = {"time": now.isoformat(timespec="seconds"), "kind": kind, "role": role,
              "count": fits if part else count, **({"asked": count} if part else {}),
              "admitted": fits > 0,
              "readings": {w: {"pct": r["pct"], "resets_at": _iso(r["resets_at"])}
                           for w, (r, _) in readings.items() if r is not None}}
    with open(log, "a") as f:
        f.write(json.dumps(record) + "\n")
    unknown_text = "unknown: " + "; ".join(unknown) if unknown else ""
    if fits == 0 or part:
        _, window, reading, est = held
        where = f"{window} {reading['pct']:g}% resets {_iso(reading['resets_at'])}"
        if fits == 0:
            print(f"stop: {where} (needs {est * count:g}% + reserve {reserve:g}%, max {maxima[window]:g}%)")
            raise Reported
        print(f"fits {fits} of {count}: {where} (needs {est:g}% each + reserve {reserve:g}%, "
              f"max {maxima[window]:g}%)")
        return []
    print(unknown_text or "ok")
    return []


def usage_status(root, paths=None):
    paths = paths or _usage_paths()
    now = datetime.datetime.now(datetime.timezone.utc)
    windows = {w: (None if r is None else {"pct": r["pct"], "resets_at": _iso(r["resets_at"])})
               for w, (r, _) in read_windows(paths, now).items()}
    return {"windows": windows}


def codex_lap_meta(sessions, session_id):
    """The model and effort a Codex lap actually ran with, from its session file: the first
    `turn_context` records them (checked 2026-11-06, Codex CLI 0.166.0). Never guessed."""
    if not re.fullmatch(r"[0-9a-f-]{8,}", session_id or ""):
        raise CheckError(f"--session must be a Codex thread id, got {session_id!r}")
    files = sorted(Path(sessions).rglob(f"rollout-*-{session_id}.jsonl"))
    if not files:
        raise CheckError(f"no Codex session file for {session_id} under {sessions}")
    meta = {"provider": "codex", "session_id": session_id}
    for d in _json_lines(files[-1]):
        payload = d.get("payload") if isinstance(d.get("payload"), dict) else {}
        if d.get("type") == "turn_context":
            for key in ("model", "effort"):
                if isinstance(payload.get(key), str) and payload[key]:
                    meta.setdefault(key, payload[key])
        if "model" in meta and "effort" in meta:
            break
    missing = [k for k in ("model", "effort") if k not in meta]
    if missing:
        raise CheckError(f"{files[-1]}: the session file records no {' or '.join(missing)}")
    return meta


def cmd_codex_meta(args):
    meta = codex_lap_meta(_usage_paths()["codex_sessions"], args.session)
    Path(args.out).write_text(json.dumps(meta, indent=1) + "\n")
    print(args.out)
    return []


def claude_lap_meta(projects, root, agent_id):
    """The model and effort a Claude reviewer lap ran with, from its subagent transcript: the first
    `assistant` record carries `effort` and `message.model`. A later record never fills a gap."""
    if not re.fullmatch(r"[0-9A-Za-z]{8,}", agent_id or ""):
        raise CheckError(f"--agent must be a Claude subagent id, got {agent_id!r}")
    files = sorted((Path(projects) / claude_slug(root)).glob(f"*/subagents/agent-{agent_id}.jsonl"))
    if not files:
        raise CheckError(f"no Claude subagent transcript for {agent_id} under {projects}")
    meta = {"provider": "claude", "session_id": agent_id}
    for d in _json_lines(files[-1]):
        if d.get("type") != "assistant":
            continue
        message = d.get("message") if isinstance(d.get("message"), dict) else {}
        for key, value in (("model", message.get("model")), ("effort", d.get("effort"))):
            if isinstance(value, str) and value:
                meta[key] = value
        break
    missing = [k for k in ("model", "effort") if k not in meta]
    if missing:
        raise CheckError(f"{files[-1]}: the transcript records no {' or '.join(missing)}")
    return meta


def cmd_claude_meta(args):
    meta = claude_lap_meta(_usage_paths()["claude_projects"], args.root, args.agent)
    Path(args.out).write_text(json.dumps(meta, indent=1) + "\n")
    print(args.out)
    return []


def register(sub):
    """This host's subcommands, added to the common script's parser; returns name -> function."""
    p = sub.add_parser("usage")
    p.add_argument("--root", default=".")
    p.add_argument("--from", dest="from_", help="ISO 8601; default: main's root commit")
    p.add_argument("--to", help="ISO 8601; default: now")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("budget")
    p.add_argument("--root", default=".")
    p.add_argument("--role")
    p.add_argument("--count", type=int)
    p.add_argument("--codex-laps", type=int)
    p.add_argument("--now", help=argparse.SUPPRESS)
    p = sub.add_parser("codex-meta")
    p.add_argument("--session", required=True, help="the lap's Codex thread id")
    p.add_argument("--out", required=True)
    p = sub.add_parser("claude-meta")
    p.add_argument("--agent", required=True, help="the lap's Claude subagent id")
    p.add_argument("--out", required=True)
    p.add_argument("--root", default=".")
    return {"usage": cmd_usage, "budget": cmd_budget, "codex-meta": cmd_codex_meta,
            "claude-meta": cmd_claude_meta}
