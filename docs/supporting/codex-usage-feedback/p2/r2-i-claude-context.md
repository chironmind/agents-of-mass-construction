# Unchanged Claude host boundary for proposed R2-I

R2-A includes the entire Claude host source as context. R2-I repeats its full host
registration, declared hook boundary and usage-admission function, the interfaces
relevant to common review integration. The unrelated transcript/token-report parsers
are unchanged and already covered by the component proof; this is not a Claude-owned
code adaptation. Retain full component review identities/hashes and all three suite
results. If integration touches another host interface, include its complete functions
and remeasure before dispatch; do not silently omit required dependency context.
Full source SHA-256: 2d4c0455661b5158c1be5f8378015cecd830738824e25f1ceaa8916985cbe6c6

SOURCE claude/scripts/amc_host.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 1-50
1: #!/usr/bin/env python3
2: """The Claude Code host's part of AMC's checks (RULE-21, RULE-32). Python standard library only.
3: 
4: Loaded by `common/scripts/amc_check.py --host <this plugin root>`, which sets `core` (a live view
5: of the common script) before this module runs. It supplies the host hooks the common script
6: looks for:
7: 
8:   COMMAND_PREFIX                        the commands' prefix in `status` (`next`): /amc:
9:   register(sub)                         this host's own subcommands:
10:     usage [--from T] [--to T] [--json]    Claude and Codex token use of one run, by stage, role,
11:                                           model and lap (RULE-32)
12:     budget --role R --count N | --codex-laps N
13:                                           the usage gate: ok, unknown ..., or stop: ... (exit 1)
14:                                           (RULE-32)
15:     codex-meta --session ID --out FILE    a Codex review lap's metadata for `review --meta`: the
16:                                           provider, session, and the model and effort Codex's
17:                                           session file records (RULE-3, RULE-31)
18:   usage_status(root)                    the usage block of `status` (RULE-28, RULE-32)
19: 
20: It has no `effective_settings` or `git` hook: the common defaults apply.
21: """
22: import argparse
23: import datetime
24: import json
25: import os
26: import re
27: import subprocess
28: from pathlib import Path
29: 
30: # Set by amc_check.set_host before this module runs.
31: CheckError = core.CheckError  # noqa: F821
32: Reported = core.Reported  # noqa: F821
33: _is_num = core._is_num  # noqa: F821
34: _require_common = core._require_common  # noqa: F821
35: load_settings = core.load_settings  # noqa: F821
36: parse_frontmatter = core.parse_frontmatter  # noqa: F821
37: 
38: COMMAND_PREFIX = "/amc:"
39: 
40: 
41: # ---- usage and budget (RULE-32) ----
42: 
43: STAGE_DESCRIPTION = re.compile(r"amc (intake|spec|plan|briefs|build|merge)( phase \d+)?")
44: BUDGET_ROLES = ("design_writer", "writer", "checker", "scout", "builder")
45: WINDOWS = ("claude_five_hour", "claude_weekly", "codex_weekly")
46: SNAPSHOT_MAX_AGE = 600  # seconds: a status-line snapshot older than this is not trusted
47: WEEK_MINUTES = 10080
48: TOKEN_KINDS = ("input", "cache_write", "cache_read", "output")
49: 
50: 

SOURCE claude/scripts/amc_host.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 462-509
462: def cmd_budget(args):
463:     codex = args.codex_laps is not None
464:     if codex == (args.role is not None or args.count is not None):
465:         raise CheckError("budget takes either --role R --count N or --codex-laps N")
466:     if codex:
467:         kind, role, count = "codex", "codex", args.codex_laps
468:     else:
469:         if args.role not in BUDGET_ROLES or args.count is None:
470:             raise CheckError(f"--role must be one of {list(BUDGET_ROLES)} and needs --count")
471:         kind, role, count = "claude", args.role, args.count
472:     if count < 1:
473:         raise CheckError("the count must be at least 1")
474:     root = Path(args.root).resolve()
475:     usage = load_settings(root)["usage"]
476:     now = _parse_time(args.now) if args.now else datetime.datetime.now(datetime.timezone.utc)
477:     readings = read_windows(_usage_paths(args), now)
478:     checked = ("codex_weekly",) if codex else ("claude_five_hour", "claude_weekly")
479:     maxima = {"claude_five_hour": usage["claude_five_hour_max"], "claude_weekly": usage["claude_weekly_max"],
480:               "codex_weekly": usage["codex_weekly_max"]}
481:     default = usage["default_lap_pct"] if codex else usage["default_spawn_pct"]
482:     common = _require_common(root)
483:     log = common / "amc-usage-log.jsonl"
484:     records = _read_log(log)
485:     reserve = usage["save_reserve_pct"]
486:     failed, unknown = None, []
487:     for window in checked:
488:         reading, why = readings[window]
489:         if reading is None:
490:             unknown.append(f"{window} ({why})")
491:             continue
492:         est = _estimate(records, kind, role, window, default)
493:         if reading["pct"] + est * count + reserve >= maxima[window] and failed is None:
494:             failed = (window, reading, est)
495:     record = {"time": now.isoformat(timespec="seconds"), "kind": kind, "role": role, "count": count,
496:               "admitted": failed is None,
497:               "readings": {w: {"pct": r["pct"], "resets_at": _iso(r["resets_at"])}
498:                            for w, (r, _) in readings.items() if r is not None}}
499:     with open(log, "a") as f:
500:         f.write(json.dumps(record) + "\n")
501:     if failed:
502:         window, reading, est = failed
503:         print(f"stop: {window} {reading['pct']:g}% resets {_iso(reading['resets_at'])} "
504:               f"(needs {est * count:g}% + reserve {reserve:g}%, max {maxima[window]:g}%)")
505:         raise Reported
506:     print("ok" if not unknown else "unknown: " + "; ".join(unknown))
507:     return []
508: 
509: 

SOURCE claude/scripts/amc_host.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 555-577
555: def register(sub):
556:     """This host's subcommands, added to the common script's parser; returns name -> function."""
557:     p = sub.add_parser("usage")
558:     p.add_argument("--root", default=".")
559:     p.add_argument("--from", dest="from_", help="ISO 8601; default: main's root commit")
560:     p.add_argument("--to", help="ISO 8601; default: now")
561:     p.add_argument("--json", action="store_true")
562:     p.add_argument("--claude-projects", help=argparse.SUPPRESS)
563:     p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
564:     p = sub.add_parser("budget")
565:     p.add_argument("--root", default=".")
566:     p.add_argument("--role")
567:     p.add_argument("--count", type=int)
568:     p.add_argument("--codex-laps", type=int)
569:     p.add_argument("--claude-projects", help=argparse.SUPPRESS)
570:     p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
571:     p.add_argument("--claude-usage", help=argparse.SUPPRESS)
572:     p.add_argument("--now", help=argparse.SUPPRESS)
573:     p = sub.add_parser("codex-meta")
574:     p.add_argument("--session", required=True, help="the lap's Codex thread id")
575:     p.add_argument("--out", required=True)
576:     p.add_argument("--codex-sessions", help=argparse.SUPPRESS)
577:     return {"usage": cmd_usage, "budget": cmd_budget, "codex-meta": cmd_codex_meta}
