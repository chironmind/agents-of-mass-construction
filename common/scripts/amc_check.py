#!/usr/bin/env python3
"""AMC's deterministic checks. Python standard library only.

  frontmatter FILE...                  required fields per document type
  caps [DOCS_DIR]                      line caps per document type
  diff BRIEF --base REF                a change stays within its brief's files
  snapshot --out FILE                  the content hash of every changed or untracked file
  stray --since FILE --allow PATH...   paths changed since the snapshot, outside the allowed ones
  review REPLY --prompt F --meta F --out F ...
                                       validate the reviewer's JSON reply and the lap's metadata (the
                                       reviewer's provider, model, effort and session), write the lap
                                       file
  temp --label NAME                    a new scratch folder under docs/supporting/temp/, which ignores
                                       itself in git
  decision --body-file F --label NAME  save a commit body's question, options and answer as a decision
                                       record in the deliverable's supporting/decisions/ (with no
                                       deliverable yet, or --project, the project's
                                       docs/supporting/project-decisions/), and print its path
  issues [--base main]                 each line added to docs/KNOWN-ISSUES.md since BASE is a six-part
                                       accepted issue linking a committed decision record that names
                                       its issue and place and holds the user's answer
  status [--activity TEXT] [--compact] the project's state as JSON, for its progress page;
                                       --compact: the current work only, for the orchestrator
  settings [--raw]                     the merged, validated settings as JSON;
                                       --raw: without the host's effective_settings hook, for writing amc.json
  approve DOC... --message MSG         set `status: approved` on draft specs, plans and briefs, then commit
                                      . Every DOC is validated before any is
                                       changed. The commit takes everything the caller has staged, not only
                                       the DOCs (e.g. a risk report staged first).
  mark PHASE SLUG STATE                record a brief's run state (building, gate, lap-K, fixing, merged)
                                       under the git common dir
  stage NAME [--phase N]               print where a stage starts, so the session transcript carries the marker
                                       (usage reads it to attribute the orchestrator's own turns)
  lock take --what TEXT | release | show
                                       the one-run-at-a-time lock in the git common dir

Run state lives in the git *common* dir, so the main checkout and every builder worktree share it.

`--host <plugin root>`, before the command, names the edition that runs it. Settings come
from common/defaults.json, then the host's defaults.json, then the project's amc.json, the settings
file; commands that read settings need it. The host's
scripts/amc_host.py, when present, adds hooks: COMMAND_PREFIX (`next`'s prefix), register(sub)
(its own commands, such as usage and budget), usage_status(root) (status's usage block),
effective_settings(root, settings) and git(repo, argv, text=...) (every Git call here).
A name register returns that is already a command here replaces that command's handler: the
host's handler wraps the common one and must call it, so a change here still applies (the
Codex host wraps `review` to check its reviewer's bundle, then calls cmd_review).
Exit 0 = pass, 1 = check failed, 2 = usage error.
"""
import argparse
import contextlib
import datetime
import fnmatch
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

COMMON_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COMMON_ROOT / 'scripts'))
import amc_context
HOST_ROOT = None    # the edition's plugin root, from --host
HOST_MODULE = None  # its scripts/amc_host.py, when present

# Brief fields. Q7 (docs/supporting/v1-build/plan.md): every document has type + summary.
REQUIRED = {
    "agents": [],  # a project's AGENTS.md, written from AMC's own template (E2, run 6)
    "reference": [],  # a project's README and source/reference documents (E2, run 6)
    "intake": [],
    "deliverables": [],
    "glossary": [],
    "spec": ["status", "phases", "checks", "merge"],
    "plan": ["phase", "status", "ui"],  # ui: whether the phase has a user interface
    "brief": ["phase", "wave", "model", "effort", "depends_on", "files", "test", "status"],
    "closeout": ["phase"],
    "review": ["lap", "verdict"],
    "risks": ["questions_for", "checked_with", "high", "medium", "low"],
    "proposals": [],
    "known-issues": [],
    "log": [],  # records the orchestrator writes to docs/supporting/ (handoff note, maintainer notes)
}
STATUS = {"spec": {"draft", "approved"}, "plan": {"draft", "approved"},
          "brief": {"draft", "approved", "merged"}}
LISTS = {"phases", "checks", "depends_on", "files", "doc_checks"}
NONEMPTY_LISTS = {"phases", "checks", "files"}
INTS = {"phase", "wave", "lap", "high", "medium", "low"}
VERDICTS = {"ready", "ready with edits", "not ready"}


class CheckError(Exception):
    pass


class NotCommitted(CheckError):
    """Raised only by `committed`: the working copy differs from HEAD."""


class _Core:
    """A live view of this module for the host module: its hooks see the current names."""

    def __getattr__(self, name):
        try:
            return globals()[name]
        except KeyError:
            raise AttributeError(name) from None


def set_host(path):
    """Use the edition at PATH: its defaults.json over common/defaults.json, and the hooks in its
    scripts/amc_host.py when present. Loading the same root again keeps its module."""
    global HOST_ROOT, HOST_MODULE
    root = Path(path).expanduser().resolve()
    if root == HOST_ROOT:
        return HOST_MODULE
    if not (root / "defaults.json").is_file():
        raise CheckError(f"--host {path}: no defaults.json there")
    module = None
    script = root / "scripts" / "amc_host.py"
    if script.is_file():
        spec = importlib.util.spec_from_file_location("amc_host", script)
        module = importlib.util.module_from_spec(spec)
        module.core = _Core()
        spec.loader.exec_module(module)
    HOST_ROOT, HOST_MODULE = root, module
    return module


def _hook(name):
    return getattr(HOST_MODULE, name, None)


def _git_run(repo, argv, text=True):
    """Every Git call of the common checks goes through the host's `git` hook when it has one."""
    hook = _hook("git")
    if hook:
        return hook(repo, list(argv), text=text)
    return subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=text)


def _merge(base, override):
    """Recursive for dicts; lists and scalars in `override` replace."""
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def _is_int(v, minimum):
    return isinstance(v, int) and not isinstance(v, bool) and v >= minimum


def _is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _closed_dict(value, allowed, where):
    if not isinstance(value, dict):
        raise CheckError(f"amc.json: `{where}` must be an object")
    for key in value:
        if key not in allowed:
            raise CheckError(f"amc.json: unknown key `{where}.{key}` (allowed: {sorted(allowed)})")


def _name_list(value, where):
    if not (isinstance(value, list) and value and all(isinstance(x, str) and x for x in value)):
        raise CheckError(f"amc.json: `{where}` must be a non-empty list of non-empty strings")


def validate_settings(s):
    """Closed list of settings keys and their values."""
    top = {"send_backs", "review_laps", "caps", "models", "efforts", "stops", "risk_check",
           "design", "usage", "roles", "progress_url", "claude_reviewer"}
    for key in s:
        if key not in top:
            raise CheckError(f"amc.json: unknown key `{key}` (allowed: {sorted(top)})")
    for key, minimum in (("send_backs", 0), ("review_laps", 1)):
        if not _is_int(s.get(key), minimum):
            raise CheckError(f"amc.json: `{key}` must be a whole number >= {minimum}")
    _closed_dict(s["caps"], {"spec", "plan", "brief", "closeout", "risks"}, "caps")
    for key, value in s["caps"].items():
        if not _is_int(value, 1):
            raise CheckError(f"amc.json: `caps.{key}` must be a whole number >= 1")
    _name_list(s["models"], "models")
    _name_list(s["efforts"], "efforts")
    stops = s["stops"]
    if not isinstance(stops, list) or any(x not in ("plan", "briefs", "wave", "merge") for x in stops):
        raise CheckError("amc.json: `stops` must be a list of plan, briefs, wave, merge")
    if len(set(stops)) != len(stops):
        raise CheckError("amc.json: `stops` has a duplicate")
    for key, allowed in (("risk_check", ("spec-and-plans", "spec", "off")), ("design", ("ask", "off"))):
        if s[key] not in allowed:
            raise CheckError(f"amc.json: `{key}` must be one of {list(allowed)}")
    usage = s["usage"]
    _closed_dict(usage, {"claude_five_hour_max", "claude_weekly_max", "codex_weekly_max",
                         "default_spawn_pct", "default_lap_pct", "save_reserve_pct"}, "usage")
    for key, value in usage.items():
        low_ok = key.endswith("_pct")
        if not _is_num(value) or not (0 <= value <= 100 if low_ok else 0 < value <= 100):
            raise CheckError(f"amc.json: `usage.{key}` must be a number in "
                             f"{'[0, 100]' if low_ok else '(0, 100]'}")
    _closed_dict(s["roles"], {"design_writer", "writer", "checker", "scout", "reviewer"}, "roles")
    for role, value in s["roles"].items():
        if not isinstance(value, dict) or set(value) != {"model", "effort"}:
            raise CheckError(f"amc.json: `roles.{role}` must have exactly `model` and `effort`")
        if value["model"] not in s["models"]:
            raise CheckError(f"amc.json: `roles.{role}.model` must be one of {s['models']}")
        if value["effort"] not in s["efforts"]:
            raise CheckError(f"amc.json: `roles.{role}.effort` must be one of {s['efforts']}")
    if "progress_url" in s and not (s["progress_url"] is None or isinstance(s["progress_url"], str)):
        raise CheckError("amc.json: `progress_url` must be text or null")
    if "claude_reviewer" in s and not (isinstance(s["claude_reviewer"], str)
                                       and s["claude_reviewer"] in ("fallback", "always")):
        raise CheckError("amc.json: `claude_reviewer` must be one of ['fallback', 'always']")


def load_settings(root, raw=False):
    """The merged, validated settings; the host's effective_settings hook applies unless `raw`."""
    if HOST_ROOT is None:
        raise CheckError("settings need the host: run with --host <plugin root> before the command")
    settings = _merge(json.loads((COMMON_ROOT / "defaults.json").read_text()),
                      json.loads((HOST_ROOT / "defaults.json").read_text()))
    override = Path(root) / "amc.json"
    if override.exists():
        try:
            data = json.loads(override.read_text())
        except json.JSONDecodeError as e:
            raise CheckError(f"{override}: not valid JSON: {e}")
        if not isinstance(data, dict):
            raise CheckError(f"{override}: must be a JSON object")
        settings = _merge(settings, data)
    validate_settings(settings)
    hook = None if raw else _hook("effective_settings")
    if hook:
        settings = hook(Path(root), settings)
        validate_settings(settings)
    return settings


def _parse_list(text, where):
    inner = text[1:-1].strip()
    items, i = [], 0
    while i < len(inner):
        if inner[i] in " ,":
            i += 1
        elif inner[i] in "\"'":
            end = inner.find(inner[i], i + 1)
            if end < 0:
                raise CheckError(f"{where}: unclosed quote in list")
            items.append(inner[i + 1:end])
            i = end + 1
        else:
            end = inner.find(",", i)
            end = len(inner) if end < 0 else end
            items.append(inner[i:end].strip())
            i = end
    return items


def parse_frontmatter(path):
    """Strict subset: `key: value` and `key: [a, b]` lines between two `---` lines."""
    return parse_frontmatter_text(Path(path).read_text(), path)


def parse_frontmatter_text(text, path):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise CheckError(f"{path}: no frontmatter (first line must be ---)")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise CheckError(f"{path}: frontmatter is not closed with ---")
    fields = {}
    for n, line in enumerate(lines[1:end], start=2):
        if not line.strip():
            continue
        m = re.fullmatch(r"([a-z_]+):\s*(.*)", line)
        if not m:
            raise CheckError(f"{path}:{n}: not a `key: value` line: {line!r}")
        key, value = m.group(1), m.group(2).strip()
        if value.startswith("[") and value.endswith("]"):
            value = _parse_list(value, f"{path}:{n}")
        elif len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[key] = value
    return fields


def check_fields(path, fields, settings):
    problems = []
    doc_type = fields.get("type")
    if doc_type not in REQUIRED:
        return [f"{path}: type must be one of {sorted(REQUIRED)}, got {doc_type!r}"]
    for key in ["summary"] + REQUIRED[doc_type]:
        if key not in fields or (fields[key] in ("", []) and key in NONEMPTY_LISTS | {"summary", "test"}):
            problems.append(f"{path}: missing or empty `{key}`")
    for key, value in fields.items():
        if key in LISTS and not isinstance(value, list):
            problems.append(f"{path}: `{key}` must be a [list]")
        if key in INTS and not (isinstance(value, str) and value.isdigit()):
            problems.append(f"{path}: `{key}` must be a whole number")
    if doc_type in STATUS and "status" in fields and fields["status"] not in STATUS[doc_type]:
        problems.append(f"{path}: status must be one of {sorted(STATUS[doc_type])}")
    if doc_type == "spec" and "merge" in fields and fields["merge"] not in ("local", "pr"):
        problems.append(f"{path}: merge must be local or pr")
    if doc_type == "intake" and "status" in fields and fields["status"] not in ("open", "done"):
        problems.append(f"{path}: status must be open or done")
    if doc_type == "plan":
        if "ui" in fields and fields["ui"] not in ("yes", "no"):
            problems.append(f"{path}: ui must be yes or no")
    if doc_type == "brief":
        if "model" in fields and fields["model"] not in settings["models"]:
            problems.append(f"{path}: model must be one of {settings['models']}")
        if "effort" in fields and fields["effort"] not in settings["efforts"]:
            problems.append(f"{path}: effort must be one of {settings['efforts']}")
    if doc_type == "review" and "verdict" in fields and fields["verdict"] not in VERDICTS:
        problems.append(f"{path}: verdict must be one of {sorted(VERDICTS)}")
    return problems


def cmd_frontmatter(args):
    settings, problems = load_settings(args.root), []
    for path in args.files:
        try:
            problems += check_fields(path, parse_frontmatter(path), settings)
        except CheckError as e:
            problems.append(str(e))
    return problems


def cmd_caps(args):
    caps, problems = load_settings(args.root)["caps"], []
    for path in sorted(Path(args.docs_dir).rglob("*.md")):
        try:
            doc_type = parse_frontmatter(path).get("type")
        except CheckError:
            continue  # the frontmatter check reports this
        count = len(path.read_text().splitlines())
        if doc_type in caps and count > caps[doc_type]:
            problems.append(f"{path}: {count} lines, over the {doc_type} cap of {caps[doc_type]}")
    return problems


def _git(repo, *argv):
    result = _git_run(repo, argv)
    if result.returncode != 0:
        raise CheckError(f"git {' '.join(argv)}: {result.stderr.strip()}")
    return [line for line in result.stdout.splitlines() if line]


def cmd_diff(args):
    fields = parse_frontmatter(args.brief)
    allowed = fields.get("files")
    if not isinstance(allowed, list) or not allowed:
        return [f"{args.brief}: `files` must be a non-empty [list]"]
    problems = [f"uncommitted change: {line[3:]}"
                for line in _git(args.repo, "status", "--porcelain")]
    for changed in _git(args.repo, "diff", "--name-only", f"{args.base}...{args.head}"):
        if not _allowed(changed, allowed):
            problems.append(f"outside the brief's files: {changed}")
    return problems


def _allowed(path, patterns):
    """A brief's or task's file list: a `dir/` entry matches everything under it."""
    return any(path.startswith(pattern) if pattern.endswith("/") else fnmatch.fnmatchcase(path, pattern)
               for pattern in patterns)


def _dirty(root):
    """Every changed or untracked path in the checkout, with its content hash (None: deleted)."""
    result = _git_run(root, ["status", "--porcelain", "-z", "--untracked-files=all"], text=False)
    if result.returncode != 0:
        raise CheckError(f"git status: {result.stderr.decode().strip()}")
    entries = result.stdout.decode().split("\0")
    paths, i = [], 0
    while i < len(entries):
        entry = entries[i]
        i += 1
        if not entry:
            continue
        paths.append(entry[3:])
        if entry[0] in "RC" and i < len(entries):  # a rename or copy: its source path follows
            paths.append(entries[i])
            i += 1
    hashes = {}
    for path in paths:
        file = Path(root) / path
        hashes[path] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else None
    return hashes


def cmd_snapshot(args):
    Path(args.out).write_text(json.dumps(_dirty(args.root), sort_keys=True) + "\n")
    return []


def cmd_stray(args):
    try:
        before = json.loads(Path(args.since).read_text())
    except (OSError, ValueError) as e:
        raise CheckError(f"{args.since}: not a snapshot ({e})")
    now = _dirty(args.root)
    changed = sorted({path for path in now if before.get(path, "absent") != now[path]}
                     | {path for path in before if path not in now})
    return [f"outside the task's files: {path}" for path in changed if not _allowed(path, args.allow)]


TEMP = Path("docs") / "supporting" / "temp"
KNOWN_ISSUES = "docs/KNOWN-ISSUES.md"
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")  # a `--label`: one safe file-name part
DATE = r"\d{4}-\d{2}-\d{2}"


def _stamp():
    """The UTC time as a record or folder name part, as in `20261129T120000Z`."""
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def cmd_decision(args):
    """The decision record of one answer: the body file's `Question:`,
    `Options:` and `Answer:` (the commit-body format, "Commits"), word for word."""
    if not LABEL.fullmatch(args.label):
        raise CheckError(f"--label must be letters, digits, '.', '_' or '-', got {args.label!r}")
    try:
        body = Path(args.body_file).read_text()
    except OSError as e:
        raise CheckError(f"{args.body_file}: cannot read: {e.strerror}")
    m = re.fullmatch(r"Question: (.+?)\nOptions: (.*?)\nAnswer: (.*?)\n?", body, re.S)
    if not m or not m.group(1).strip() or not m.group(3).strip():
        raise CheckError(f"{args.body_file}: expected `Question: …`, `Options: …` and `Answer: …` lines")
    question, options, answer = (g.strip() for g in m.groups())
    context = deliverable_context(args.root)
    folder = Path(args.root).resolve() / (amc_context.PROJECT_DECISIONS
                                        if getattr(args, 'project', False) or context is None
                                        else context.paths['decisions'])
    folder.mkdir(parents=True, exist_ok=True)
    stamp = _stamp()
    text = (f"---\ntype: log\nsummary: {args.label}: the user's answer, word for word.\n---\n\n"
            f"**Asked:** {question}\n\n**Options:** {options}\n\n**Answer:** {answer}\n")
    for n in range(1, 1000):
        path = folder / f"{stamp}-{args.label}{'' if n == 1 else f'-{n}'}.md"
        try:
            with open(path, "x") as f:
                f.write(text)
        except FileExistsError:
            continue
        print(path.relative_to(Path(args.root).resolve()))
        return []
    raise CheckError(f"{folder}: no free record name for {args.label}")


def _issue_parts(text):
    """A six-part known-issue line, `date — issue — where — why not now — worth fixing when —
    decision: <path>`, as a dict (`decision` the path, backticks stripped); else None."""
    parts = text.split(" — ")
    if (len(parts) != 6 or not re.fullmatch(DATE, parts[0]) or not parts[-1].startswith("decision: ")
            or not all(x.strip() for x in parts)):
        return None
    fields = dict(zip(("date", "issue", "where", "why", "when"), (x.strip() for x in parts)))
    fields["decision"] = parts[-1][len("decision: "):].strip().strip("`")
    return fields


def issue_provenance(root, base="main"):
    """Each line added to the known issues list since `base` is a six-part accepted issue
    whose last part links a committed, unchanged decision record in docs/supporting/ that names
    the issue and where it is and holds the user's answer. Mechanical only: the checker still
    reads the answer and confirms it defers this issue (from the Codex edition, run 6)."""
    root = Path(root).resolve()
    path = root / KNOWN_ISSUES
    if not path.exists():
        return []
    previous = _git_run(root, ["show", f"{base}:{KNOWN_ISSUES}"])
    if previous.returncode:
        _git(root, "rev-parse", "--verify", base + "^{commit}")  # a bad base is not an empty list
    prior = set(previous.stdout.splitlines()) if previous.returncode == 0 else set()
    template = set((COMMON_ROOT / "templates" / "known-issues.md").read_text().splitlines())
    normalize = lambda text: re.sub(r"\s+", " ", text.replace("`", "").casefold()).strip()

    def mentions(value, content):
        return bool(value.strip()) and re.search(r"(?<!\w)" + re.escape(normalize(value)) + r"(?!\w)",
                                                 content) is not None
    lines = path.read_text().splitlines()
    header_end = lines.index("---", 1) if lines and lines[0] == "---" and "---" in lines[1:] else 0
    problems = []
    for n, line in enumerate(lines, 1):
        if not line.strip() or line in prior or line in template:
            continue
        if n <= header_end + 1 and re.fullmatch(r"summary: \S.*", line):
            continue
        if re.fullmatch(r"# .+ known issues", line):
            continue
        where = f"{KNOWN_ISSUES}:{n}"
        parts = _issue_parts(line[2:]) if line.startswith("- ") else None
        if parts is None:
            problems.append(f"{where}: new content must be a six-part accepted issue with a decision path")
            continue
        issue, location, record = parts["issue"], parts["where"], parts["decision"]
        target = (root / record).resolve()
        if not supporting_path(Source(root), record) or not target.is_relative_to(root) or not target.is_file():
            problems.append(f"{where}: decision must be an existing project supporting record")
            continue
        try:
            raw = committed(Source(root), record)
        except CheckError:
            problems.append(f"{where}: the decision record must be committed and unchanged")
            continue
        text = raw.decode()
        content = normalize(text)
        decision_roots = [amc_context.PROJECT_DECISIONS + '/']
        decision_roots += [c.paths['decisions'] + '/' for c in amc_context.contexts(Source(root))]
        if not any(record.startswith(prefix) for prefix in decision_roots):
            problems.append(f'{where}: owner answer must be in a project or deliverable decisions directory')
            continue
        if (not mentions(issue, content) or not mentions(location, content)
                or not ("**answer:**" in content or "## user decision" in content)):
            problems.append(f"{where}: the decision must name this issue and where it is, and hold the user's answer")
    return problems


def cmd_issues(args):
    return issue_provenance(args.root, args.base)


def cmd_temp(args):
    """A new scratch folder in the project: docs/supporting/temp/<label>-<UTC time>-<n>/.
    The temp folder ignores itself (its own .gitignore is `*`), so no tracked file changes and it
    holds in any project, set up before it existed or not; a project's own ignore rule also works."""
    if not LABEL.fullmatch(args.label):
        raise CheckError(f"--label must be letters, digits, '.', '_' or '-', got {args.label!r}")
    base = Path(args.root).resolve() / TEMP
    base.mkdir(parents=True, exist_ok=True)
    ignore = base / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n")
    stamp = _stamp()
    for n in range(1, 1000):
        folder = base / f"{args.label}-{stamp}-{n}"
        try:
            folder.mkdir()
        except FileExistsError:
            continue
        print(folder)
        return []
    raise CheckError(f"{base}: no free scratch folder name for {args.label}")


def validate_reply(reply):
    """Mirror of schemas/review.schema.json (all keys required, no extra keys)."""
    def exact_keys(obj, keys, where):
        if not isinstance(obj, dict) or set(obj) != set(keys):
            raise CheckError(f"{where}: expected exactly the keys {sorted(keys)}")
    exact_keys(reply, ["verdict", "resolved", "findings"], "reply")
    if reply["verdict"] not in VERDICTS:
        raise CheckError(f"reply: verdict must be one of {sorted(VERDICTS)}")
    if not isinstance(reply["resolved"], list) or not isinstance(reply["findings"], list):
        raise CheckError("reply: resolved and findings must be lists")
    for i, item in enumerate(reply["resolved"], 1):
        exact_keys(item, ["finding", "status", "evidence"], f"resolved[{i}]")
        if type(item["finding"]) is not int or item["status"] not in ("RESOLVED", "NOT RESOLVED") \
                or not isinstance(item["evidence"], str):
            raise CheckError(f"resolved[{i}]: bad finding number, status or evidence")
    for i, item in enumerate(reply["findings"], 1):
        exact_keys(item, ["severity", "file", "line", "problem", "fix"], f"findings[{i}]")
        if item["severity"] not in ("BLOCKING", "MINOR"):
            raise CheckError(f"findings[{i}]: severity must be BLOCKING or MINOR")
        if not (item["line"] is None or type(item["line"]) is int):
            raise CheckError(f"findings[{i}]: line must be a whole number or null")
        if not all(isinstance(item[k], str) and item[k] for k in ("file", "problem", "fix")):
            raise CheckError(f"findings[{i}]: file, problem and fix must be non-empty text")


OPEN_LINE = re.compile(r"(\d+)\. \*\*(L\d+-\d+)\*\* \*\*(BLOCKING|MINOR)\*\* — (.*)")


# A heading the owner's side may append after the reviewer's part of a lap, alone or
# followed by text in brackets, as in `## User decision (2026-11-09)`. Every reader of an
# appendix uses this one pattern.
APPENDIX = r'## (?P<kind>Outcome|User decision)(?: \([^\n]+\))?'


def read_open_findings(path):
    """The `## Open findings` of a lap file as [(id, severity, text)] in file order."""
    return _open_findings_text(Path(path).read_text(), path)


def _lap_parts(text, strict=False):
    """None when a lap has no `## Open findings` heading, else (findings, appendix): the lines after
    its last one up to the first line starting `#`, and the text from that line on (a later
    section, such as `## User decision`; "" when none). The heading is a line equal to
    `## Open findings`; `strict`, the text `\n## Open findings\n` (a newline on both sides), its
    lines then cut at `\n` only."""
    if strict:
        start = text.rfind("\n## Open findings\n")
        if start < 0:
            return None
        text = text[start + len("\n## Open findings\n"):]
        lines, kept = text.split("\n"), re.split(r"(?<=\n)", text)
    else:
        starts = [i for i, line in enumerate(text.splitlines()) if line == "## Open findings"]
        if not starts:
            return None
        text = "".join(text.splitlines(keepends=True)[starts[-1] + 1:])
        lines, kept = text.splitlines(), text.splitlines(keepends=True)
    end = next((i for i, line in enumerate(lines) if line.startswith("#")), len(lines))
    return lines[:end], "".join(kept[end:])


def _open_findings_text(text, path):
    parts = _lap_parts(text)
    if parts is None:
        raise CheckError(f"{path}: no `## Open findings` section")
    found = []
    for line in parts[0]:
        if not line.strip() or line == "None.":
            continue
        m = OPEN_LINE.fullmatch(line)
        if not m or int(m.group(1)) != len(found) + 1:
            raise CheckError(f"{path}: cannot read open finding line: {line}")
        found.append((m.group(2), m.group(3), m.group(4)))
    return found


def open_after_lap(reply, lap, carried):
    """Carried findings not RESOLVED (PREV order), then this reply's new findings."""
    resolved = {}
    for r in reply["resolved"]:
        n = r["finding"]
        if not 1 <= n <= len(carried):
            raise CheckError(f"resolved: finding {n} is not among the {len(carried)} open findings")
        if n in resolved:
            raise CheckError(f"resolved: finding {n} appears twice")
        resolved[n] = r["status"]
    still = [c for n, c in enumerate(carried, 1) if resolved.get(n) != "RESOLVED"]
    for i, f in enumerate(reply["findings"], 1):
        where = f["file"] if f["line"] is None else f"{f['file']}:{f['line']}"
        text = f"`{where}` — {f['problem']} **Fix:** {f['fix']}"
        still.append((f"L{lap}-{i}", f["severity"], " ".join(text.split())))
    return still


REVIEWERS = ("codex", "claude")


def validate_meta(meta):
    """A lap's metadata, as the host's review lap writes it: the reviewer that actually ran
    and its model and effort as the host reports them."""
    if not isinstance(meta, dict):
        raise CheckError("meta: must be a JSON object")
    if meta.get("provider") not in REVIEWERS:
        raise CheckError(f"meta: provider must be one of {list(REVIEWERS)}")
    for key in ("model", "effort", "session_id"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            raise CheckError(f"meta: `{key}` must be non-empty text")


def render_lap(reply, prompt, summary, lap, phase, open_findings, meta, reviewed=None):
    """The lap file, with the reviewer's provider, session, model and effort from `meta`."""
    reviewer = meta["provider"]
    head = ["---", "type: review", f"summary: {summary}"]
    head += [f"phase: {phase}"] if phase else []
    head += [f"lap: {lap}", f"verdict: {reply['verdict']}"]
    head += [f"reviewer: {reviewer}", f"{reviewer}_session: {meta['session_id']}",
             f"reviewer_model: {meta['model']}", f"reviewer_effort: {meta['effort']}"]
    head += [f"reviewed: {reviewed}"] if reviewed else []
    head += ["---", "", f"# {reviewer.title()} lap {lap}", "", "## Prompt", "", prompt.strip(), "", "## Reply", ""]
    body = []
    if reply["resolved"]:
        body += ["### Earlier findings", ""]
        body += [f"{r['finding']}. **{r['status']}** — {r['evidence']}" for r in reply["resolved"]]
        body += [""]
    body += ["### Findings", ""]
    for i, f in enumerate(reply["findings"], 1):
        where = f["file"] if f["line"] is None else f"{f['file']}:{f['line']}"
        body.append(f"{i}. **{f['severity']}** — `{where}` — {f['problem']} **Fix:** {f['fix']}")
    if not reply["findings"]:
        body.append("None.")
    body += ["", f"**Verdict:** {reply['verdict']}", "", "## Open findings", ""]
    body += [f"{i}. **{fid}** **{sev}** — {text}" for i, (fid, sev, text) in enumerate(open_findings, 1)]
    if not open_findings:
        body.append("None.")
    return "\n".join(head + body) + "\n"


def cmd_review(args):
    output = Path(args.out).resolve().as_posix()
    root, context = review_location(output)
    subject = str(Path(output).parent.relative_to(root / context.paths['reviews']))
    if Path(output).name != f'lap-{args.lap}.md':  # never write lap k's reply over another lap's file
        raise CheckError(f'Review output must stay in the shared subject ledger: --out names '
                         f'{Path(output).name}, not lap-{args.lap}.md')
    review_admission(root, subject, args.lap, context.id)
    try:
        reply = json.loads(Path(args.reply).read_text())
    except json.JSONDecodeError as e:
        return [f"{args.reply}: not valid JSON: {e}"]
    validate_reply(reply)
    if args.lap > 1 and not args.previous:
        return ["--previous is required when --lap is greater than 1"]
    if args.lap == 1 and args.previous:
        return ["--previous must not be given for lap 1"]
    if args.previous:
        previous = Path(args.previous)
        fields = parse_frontmatter(previous)
        if (previous.resolve().parent != Path(args.out).resolve().parent
                or previous.name != f'lap-{args.lap - 1}.md'
                or str(fields.get('lap')) != str(args.lap - 1)):
            return ['Previous lap must be the immediately preceding lap of this subject']
    try:
        meta = json.loads(Path(args.meta).read_text())
    except (OSError, json.JSONDecodeError) as e:
        return [f"{args.meta}: not a lap's metadata: {e}"]
    validate_meta(meta)
    carried = read_open_findings(args.previous) if args.previous else []
    still_open = open_after_lap(reply, args.lap, carried)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    text = render_lap(reply, Path(args.prompt).read_text(), args.summary, args.lap,
                      args.phase, still_open, meta, args.reviewed)
    Path(args.out).write_text(text)
    count = lambda sev: sum(f[1] == sev for f in still_open)
    print(f"open_blocking={count('BLOCKING')} open_minor={count('MINOR')} "
          f"verdict={reply['verdict']} written={args.out}")
    return []


class Source:
    """Project files from the working tree (ref None) or from a git ref."""

    def __init__(self, root, ref=None, deliverable=None):
        self.root, self.ref = Path(root), ref
        self.deliverable = deliverable

    @property
    def context(self):
        try:
            return amc_context.resolve(self, self.deliverable)
        except (ValueError, OSError) as error:
            raise CheckError(str(error)) from error

    def _path(self, path):
        try:
            target = amc_context.safe_path(self.root, path)
        except ValueError as error:
            raise CheckError(str(error)) from error
        return target

    def exists(self, path):
        target = self._path(path)
        if self.ref is None:
            return target.is_file()
        return _git_ok(self.root, "cat-file", "-e", f"{self.ref}:{path}")

    def read_bytes(self, path):
        target = self._path(path)
        if self.ref is None:
            return target.read_bytes()
        result = _git_run(self.root, ['show', f'{self.ref}:{path}'], text=False)
        if result.returncode:
            raise CheckError('Missing committed source: ' + path)
        return result.stdout

    def read(self, path):
        return self.read_bytes(path).decode()

    def list(self, prefix, suffix=".md"):
        self._path(prefix)
        if self.ref is None:
            base = self.root / prefix
            return sorted(str(p.relative_to(self.root)) for p in base.rglob("*" + suffix)) if base.is_dir() else []
        return sorted(f for f in _git(self.root, "ls-tree", "-r", "--name-only", self.ref, "--", prefix)
                      if f.endswith(suffix))

    def frontmatter(self, path):
        if not self.exists(path):
            return None
        try:
            return parse_frontmatter_text(self.read(path), path)
        except CheckError:
            return {}


def _git_ok(root, *argv):
    return _git_run(root, argv).returncode == 0


def deliverable_context(root, ref=None, deliverable=None):
    return Source(root, ref, deliverable).context


def active_context(root):
    """The active deliverable's Context; a project without one has no deliverable yet."""
    context = deliverable_context(root)
    if context is None:
        raise CheckError('No deliverable yet: intake starts one')
    return context


def deliverable_complete(root, context):
    main = Source(root, 'main')
    spec = main.frontmatter(context.paths['spec'])
    phases = spec.get('phases') if spec else None
    return bool(spec and spec.get('type') == 'spec' and spec.get('status') == 'approved'
                and isinstance(phases, list) and phases and all(isinstance(p, str) and p.strip() for p in phases)
                and all(main.exists(context.phase(n) + '/closeout.md') for n in range(1, len(phases) + 1)))


def deliverable_states(root):
    try:
        contexts = amc_context.contexts(Source(root))
    except ValueError as error:
        raise CheckError(str(error)) from error
    return [dict(c.as_dict(), complete=deliverable_complete(root, c), active=c == contexts[-1]) for c in contexts]


def cmd_context(args):
    context = deliverable_context(args.root)
    print(json.dumps(None if context is None else context.as_dict(), indent=2))
    return []


RUN_LOCK = "amc-run.lock"  # the project's run lock, in the git common dir


def _take_run_lock(root, what, context=None, unlink_on_error=False):
    """Create the run lock holding `{"time", "what"[, "deliverable"]}` and return its path. A held
    lock raises FileExistsError; a failed write re-raises its error, the new file unlinked first
    only when `unlink_on_error`."""
    path = _require_common(root) / RUN_LOCK
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        record = {"time": _now(), "what": what, **({"deliverable": context.id} if context is not None else {})}
        with os.fdopen(fd, "w") as handle:
            handle.write(json.dumps(record) + "\n")
    except BaseException:
        if unlink_on_error:
            path.unlink()
        raise
    return path


@contextlib.contextmanager
def _run_lock(root):
    """Hold the project's run lock (`RUN_LOCK` in the common dir) for the block."""
    try:
        lock = _take_run_lock(root, 'deliverable start', unlink_on_error=True)
    except FileExistsError:
        raise amc_context.ContextError('Project run lock is held; resume or recover its owner first') from None
    try:
        yield
    finally:
        lock.unlink()


def start_deliverable(root, title, slug, idea):
    """Start a deliverable as one commit of its four files; ContextError names a refused start."""
    if not isinstance(idea, str) or not idea.strip():
        raise amc_context.ContextError('An explicit new rough idea is required')
    if not isinstance(title, str) or not title.strip() or '\n' in title:
        raise amc_context.ContextError('A nonempty one-line title is required')
    if not isinstance(slug, str) or len(slug) > 64 or not amc_context.SLUG.fullmatch(slug):
        raise amc_context.ContextError('A slug of lowercase words joined by hyphens, at most 64 characters, is required')
    root = Path(root).resolve()
    with _run_lock(root):
        try:
            if _git(root, 'branch', '--show-current') != ['main']:
                raise amc_context.ContextError('Start a deliverable on clean main; preserve the current branch')
            if _git(root, 'status', '--porcelain'):
                raise amc_context.ContextError('Start requires clean main; preserve and commit existing work first')
            for name in ('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'rebase-merge', 'rebase-apply', 'sequencer'):
                if (root / _git(root, 'rev-parse', '--git-path', name)[0]).exists():
                    raise amc_context.ContextError('Finish the Git operation before starting a deliverable: ' + name)
        except CheckError as error:
            raise amc_context.ContextError(str(error)) from error
        source = Source(root, 'HEAD')
        current = source.context
        value = amc_context.index(source)
        if value and not deliverable_complete(root, current):
            raise amc_context.ContextError('The current deliverable is unfinished; resume it or revise its scope')
        entries = value['entries'] if value else []
        ident = f'd{max((int(e["id"][1:]) for e in entries), default=0) + 1:04d}'
        entry = {'id': ident, 'title': title, 'slug': slug}
        index_text = amc_context.render_index({'version': 1, 'active': ident, 'entries': entries + [entry]})
        context = amc_context.Context(ident, title, slug)
        paths = context.paths
        writes = {
            amc_context.INDEX: index_text,
            paths['intake']: (
                f'---\ntype: intake\nsummary: Intake for {ident}.\nstatus: open\n'
                f'rough_idea_hash: {hashlib.sha256(idea.encode()).hexdigest()}\n---\n\n# Intake record\n\n'
                '## Rough idea\n\n' + idea + ('\n' if not idea.endswith('\n') else '')),
            'docs/supporting/handoff.md': (
                '---\ntype: log\nsummary: Active deliverable entry pointer.\n---\n\n'
                f'Active deliverable: `{ident}`. Intake: `{paths["intake"]}`.\n'
                f'Current handoff: `{paths["handoff"]}`. Spec: `{paths["spec"]}`.\n'),
            paths['handoff']: (
                f'---\ntype: log\nsummary: {ident} intake is open.\n---\n\n'
                f'Deliverable: `{ident}`. Continue intake from `{paths["intake"]}`.\n'),
        }
        for name, text in writes.items():
            target = amc_context.safe_path(root, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(text.encode())
        try:
            _git(root, 'add', '--', *writes)
            _git(root, 'commit', '--only', '-m', f'intake: start deliverable {ident}', '--', *writes)
        except CheckError as error:
            raise amc_context.ContextError(str(error)) from error
        return context.as_dict()


def cmd_deliverable_start(args):
    try:
        result = start_deliverable(args.root, args.title, args.slug, Path(args.idea_file).read_bytes().decode())
    except (ValueError, OSError) as error:
        raise CheckError(str(error)) from error
    print(json.dumps(result, indent=2))
    return []


SUBJECT_NAME = re.compile(r'[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*')


LAP_FILE = r"lap-([1-9][0-9]*)\.md"  # a lap file's name; its group is the lap number


def review_root(src):
    return src.context.paths['reviews'] + '/'


def review_location(path):
    match = re.fullmatch(r'(.*)/(docs/deliverables/[^/]+/supporting/reviews)/(.+)/' + LAP_FILE,
                         Path(path).resolve().as_posix())
    if not match:
        raise CheckError('Review output must stay in the shared subject ledger')
    root = Path(match[1])
    try:
        context = amc_context.context_for_path(Source(root), match[2] + '/' + match[3])
    except ValueError as error:
        raise CheckError(str(error)) from error
    if context.paths['reviews'] != match[2]:
        raise CheckError('Review output is not a canonical deliverable review root')
    return root, context


def supporting_path(src, path):
    if not isinstance(path, str):
        return False
    if path.startswith('docs/supporting/'):
        return True
    return any(path.startswith(c.base + '/supporting/') for c in amc_context.contexts(src))


def _review_bytes(src, path):
    if not supporting_path(src, path):
        raise CheckError('Review evidence must be project supporting data')
    target = (src.root / path).resolve()
    if not target.is_relative_to(src.root.resolve()) or '..' in Path(path).parts:
        raise CheckError('Review evidence escapes its project')
    if src.ref is None:
        try:
            return target.read_bytes()
        except OSError as error:
            raise CheckError('Missing review evidence: ' + path) from error
    result = _git_run(src.root, ['show', f'{src.ref}:{path}'], text=False)
    if result.returncode:
        raise CheckError('Missing committed review evidence: ' + path)
    return result.stdout


def committed(src, path):
    """The bytes of a review or supporting record. From the working copy (`src.ref` None) they
    must equal HEAD's, else `NotCommitted`; from a ref they are returned as read."""
    raw = _review_bytes(src, path)
    if src.ref is None and raw != _review_bytes(Source(src.root, 'HEAD'), path):
        raise NotCommitted('Not committed and unchanged: ' + path)
    return raw


def _lap_paths(src, prefix, subject=None):
    """Sorted (subject, number, path) of the lap files listed under `prefix` (a project path),
    or, when `subject` is given, of that subject's own laps (then `prefix` is None)."""
    root = review_root(src)
    rows = []
    for path in src.list(prefix if subject is None else root + subject):
        match = re.fullmatch(re.escape(root) + "(.+)/" + LAP_FILE, path)
        if match and (subject is None or match[1] == subject):
            rows.append((match[1], int(match[2]), path))
    return sorted(rows)


def _subject_laps(src, subject):
    rows = []
    for _, number, path in _lap_paths(src, None, subject):
        fields = src.frontmatter(path) or {}
        if str(fields.get('lap')) != str(number) or fields.get('verdict') not in VERDICTS:
            raise CheckError('Review lap filename and metadata differ: ' + path)
        rows.append((number, path))
    return rows


def _owner_answer(text):
    """Whether a lap file holds the owner's recorded answer: a `## User decision` section,
    dated or not, after the lap's final `## Open findings`, with text under it. A decision
    pasted into the lap's prompt comes before that point and does not count."""
    lap = _lap_parts(text, strict=True)
    if lap is None:
        return False
    parts = re.split(r'^(## .*)$', lap[1], flags=re.M)
    for heading, body in zip(parts[1::2], parts[2::2]):
        match = re.fullmatch(APPENDIX, heading)
        if match and match['kind'] == 'User decision' and body.strip():
            return True
    return False


def review_admission(root, subject, lap, deliverable=None):
    """Both hosts call this before dispatch; cmd_review calls it again before recording.
    Lap k is admitted when it is one more than the subject's
    highest committed lap and, past the project's `review_laps`, committed lap k-1 holds the
    owner's recorded answer. So a committed lap is never recorded a second time. `deliverable`
    names the ledger's deliverable; None is the active one, and a project without one has
    no deliverable yet."""
    if not isinstance(subject, str) or not SUBJECT_NAME.fullmatch(subject) or not _is_int(lap, 1):
        raise CheckError('Invalid review subject/effective lap')
    context = active_context(root) if deliverable is None else deliverable_context(root, None, deliverable)
    committed = Source(root, 'HEAD', context.id)
    laps = _subject_laps(committed, subject)
    highest = laps[-1][0] if laps else 0
    if lap != highest + 1:
        raise CheckError(f'Lap {lap} is not the next lap of {subject}: its highest committed lap is {highest}')
    limit = load_settings(root)['review_laps']
    if lap > limit and not _owner_answer(committed.read(laps[-1][1])):
        raise CheckError(f'Lap {lap} is past the limit of {limit} and lap {highest} holds no recorded answer: '
                         'write the owner\'s answer under `## User decision` there and commit it')
    return {'subject': subject, 'lap': lap, 'limit': limit, 'deliverable': context.id}


def cmd_review_admit(args):
    print(json.dumps(review_admission(args.root, args.subject, args.lap)))
    return []


def _reviews(src, prefix):
    """Lap count and last verdict per review subject under the deliverable's supporting/reviews/."""
    subjects = {}
    for subject, number, path in _lap_paths(src, prefix):
        subjects.setdefault(subject, []).append((number, path))
    result = {}
    for subject, laps in sorted(subjects.items()):
        last = max(laps)[1]
        result[subject] = {"laps": len(laps), "verdict": (src.frontmatter(last) or {}).get("verdict")}
    return result


def _risks(fields):
    if not fields:
        return None
    return {k: int(fields[k]) if str(fields.get(k, "")).isdigit() else None
            for k in ("high", "medium", "low")}


def _common_dir(root):
    """The git common dir (shared by the main checkout and its worktrees), or None."""
    result = _git_run(root, ["rev-parse", "--git-common-dir"])
    if result.returncode != 0 or not result.stdout.strip():
        return None
    path = Path(result.stdout.strip())
    return (path if path.is_absolute() else Path(root) / path).resolve()


def _run_state(common, n, slug, context=None):
    if common is None:
        return None
    try:
        data = json.loads((common / (context.run_root if context else 'amc-runs') / f"phase-{n}" / f"{slug}.json").read_text())
        state = data.get("state")
        return state if isinstance(state, str) else None
    except (OSError, ValueError, AttributeError):
        return None


def _phase(root, n, name, current, context=None):
    context = context or deliverable_context(root)
    branch = context.branch(n)
    complete = _git_ok(root, "cat-file", "-e", f"main:{context.phase(n)}/closeout.md")
    has_branch = _git_ok(root, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}")
    phase = {"n": n, "name": name, "complete": complete, "branch": has_branch,
             "plan": None, "risks": None, "closeout": False, "reviews": {}, "waves": []}
    if current == branch:
        src = Source(root, deliverable=context.id)
    elif has_branch:
        src = Source(root, branch, context.id)
    elif complete:
        src = Source(root, "main", context.id)
    else:
        return phase
    base = context.phase(n)
    plan = src.frontmatter(f"{base}/plan.md")
    phase["plan"] = None if plan is None else {"status": plan.get("status"), "summary": plan.get("summary")}
    phase["risks"] = _risks(src.frontmatter(f"{base}/risks.md"))
    phase["closeout"] = src.exists(f"{base}/closeout.md")
    reviews = _reviews(src, f"{context.paths['reviews']}/phase-{n}")
    phase["reviews"] = {s: r for s, r in reviews.items() if "/wave-" not in s}
    waves = {}
    common = _common_dir(root)
    for path in src.list(base):
        m = re.fullmatch(rf"{base}/wave-(\d+)/(.+)\.md", path)
        if not m:
            continue
        fields = src.frontmatter(path) or {}
        heading = re.search(r"^# (.+)$", src.read(path), re.M)
        lap = reviews.get(f"phase-{n}/wave-{m.group(1)}/{m.group(2)}", {})
        waves.setdefault(int(m.group(1)), []).append({
            "slug": m.group(2), "title": heading.group(1) if heading else m.group(2),
            "status": fields.get("status"), "model": fields.get("model"),
            "effort": fields.get("effort"), "laps": lap.get("laps", 0),
            "verdict": lap.get("verdict"),
            "run": _run_state(common, n, m.group(2), context)})
    phase["waves"] = [{"wave": w, "briefs": waves[w]} for w in sorted(waves)]
    return phase


def _prefix():
    """The host's command prefix, as in `amc:intake`."""
    return getattr(HOST_MODULE, "COMMAND_PREFIX", "amc:")


def _stage(status):
    """Mirror of the skills' own entry checks: which stage comes next, and its command."""
    prefix = _prefix()
    intake = status["intake"]
    if not intake["committed"] or intake.get("status") not in (None, "done"):
        return "intake", prefix + "intake", None
    spec = status["spec"]
    if not spec or spec.get("status") != "approved":
        return "spec", prefix + "spec", None
    for phase in status["phases"]:
        if phase["complete"]:
            continue
        briefs = [b for wave in phase["waves"] for b in wave["briefs"]]
        if not phase["plan"] or phase["plan"].get("status") != "approved":
            return "plan", prefix + "plan", phase["n"]
        if not briefs or any(b["status"] == "draft" for b in briefs):
            return "briefs", prefix + "briefs", phase["n"]
        if any(b["status"] != "merged" for b in briefs):
            return "build", prefix + "build", phase["n"]
        return "merge", prefix + "merge", phase["n"]
    return "done", None, None


def _strip_frontmatter(text):
    lines = text.splitlines()
    if lines and lines[0] == "---" and "---" in lines[1:]:
        lines = lines[lines.index("---", 1) + 1:]
    return "\n".join(lines).lstrip("\n")


def _list_items(root, name):
    """The `- ` items of the list file `name` (a path relative to `root`), each joined with its
    indented continuation lines, frontmatter skipped; [] when the file is missing or unreadable."""
    path = Path(root) / name
    try:
        if not path.is_file():
            return []
        body = _strip_frontmatter(path.read_text())
    except Exception:  # a malformed or unreadable file must never break status
        return []
    items = []
    for line in body.splitlines():
        if line.startswith("- "):
            items.append(line[2:].strip())
        elif items and line[:1] in (" ", "\t") and line.strip():
            items[-1] = (items[-1] + " " + line.strip()).strip()
    return items


def _proposals(root):
    items = []
    for text in _list_items(root, "docs/PROPOSALS.md"):
        parts = text.split(" — ", 2)
        if len(parts) == 3 and re.fullmatch(DATE, parts[0]):
            items.append({"date": parts[0], "idea": parts[1].strip(), "why": parts[2].strip()})
        else:
            items.append({"date": None, "idea": text, "why": ""})
    return items


def _known_issues(root):
    """docs/KNOWN-ISSUES.md: `- date — issue — where — why not now — worth fixing when —
    decision: <path>`; any other line shows whole, as its `issue`."""
    return [_issue_parts(text) or {"date": None, "issue": text, "where": "", "why": "", "when": "",
                                   "decision": ""}
            for text in _list_items(root, KNOWN_ISSUES)]


def _awaiting(root, question, docs):
    if question is None:
        if docs:
            raise CheckError("--awaiting needs --question")
        return None
    out = []
    for d in docs:
        path = Path(root) / d
        try:
            text = path.read_text()
        except OSError as e:
            raise CheckError(f"{d}: cannot read: {e.strerror}")
        out.append({"path": d, "markdown": _strip_frontmatter(text)})
    return {"question": question, "documents": out}


def project_status(root, activity="", usage=True):
    root = Path(root).resolve()
    work = Source(root)
    context = work.context
    current = "\n".join(_git(root, "branch", "--show-current")) if _git_ok(root, "rev-parse", "--git-dir") else ""
    head = _git_run(root, ["rev-parse", "--verify", "HEAD"])
    intake, spec, committed, intake_status, names = "", None, False, None, []
    if context is not None:  # with no deliverable yet, intake is the next stage
        intake_path = context.paths['intake']
        intake = work.read(intake_path) if work.exists(intake_path) else ""
        spec = work.frontmatter(context.paths['spec'])
        committed = _git_ok(root, "cat-file", "-e", f"HEAD:{intake_path}")
        intake_status = (Source(root, "HEAD").frontmatter(intake_path) or {}).get("status") if committed else None
        names = spec.get("phases") if spec and isinstance(spec.get("phases"), list) else []
    status = {
        "project": root.name,
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "activity": activity,
        "branch": current,
        "revision": head.stdout.strip() if head.returncode == 0 else None,  # HEAD; status also reads working-tree files.
        "intake": {"started": bool(intake), "questions": len(re.findall(r"^## Q\d+", intake, re.M)),
                   "committed": committed, "status": intake_status},
        "spec": None if spec is None else {"status": spec.get("status"), "summary": spec.get("summary")},
        "risks": None if context is None else _risks(work.frontmatter(context.paths['risks'])),
        "reviews": {} if context is None else _reviews(work, context.paths['reviews'] + '/spec'),
        "phases": [_phase(root, n, name, current, context) for n, name in enumerate(names, 1)],
        "deliverable": None if context is None else context.as_dict(), "deliverables": deliverable_states(root),
    }
    status["stage"], status["next"], status["active_phase"] = _stage(status)
    status['next_deliverable'] = _prefix() + 'intake' if status['stage'] == 'done' else None
    status["awaiting"] = None
    status["proposals"] = _proposals(root)
    status["known_issues"] = _known_issues(root)
    hook = _hook("usage_status") if usage else None
    try:
        status["usage"] = hook(root) if hook else None
    except Exception:  # reading usage must never break status
        status["usage"] = None
    return status


def compact_status(status, root):
    """A context-sized index of the current work (from the Codex edition, D20);
    the full status stays available for the progress page and audits."""
    phase = next((p for p in status["phases"] if p["n"] == status["active_phase"]), None)
    waves = phase["waves"] if phase else []
    active = next((w for w in waves if any(b["status"] != "merged" for b in w["briefs"])), None)
    briefs = [b for w in waves for b in w["briefs"]]
    out = {k: status[k] for k in ("project", "generated_at", "branch", "stage", "next", "active_phase", "spec")}
    deliverable = status["deliverable"]
    out.update({"deliverable": None if deliverable is None else {k: deliverable[k] for k in ("id", "title")},
                "deliverables": [{k: d[k] for k in ("id", "title", "complete")} for d in status["deliverables"]],
                "next_deliverable": status["next_deliverable"]})
    out.update({"current_wave": active, "briefs_merged": sum(b["status"] == "merged" for b in briefs),
                "briefs_total": len(briefs), "known_issues": "docs/KNOWN-ISSUES.md",
                "awaiting": status.get("awaiting")})
    if deliverable is not None and (Path(root) / deliverable["paths"]["handoff"]).is_file():
        out["handoff"] = deliverable["paths"]["handoff"]
    return out


def cmd_status(args):
    awaiting = _awaiting(args.root, args.question, args.awaiting)
    status = project_status(args.root, args.activity, usage=not args.compact)
    status["awaiting"] = awaiting
    if args.compact:
        status = compact_status(status, args.root)
    text = json.dumps(status, indent=1)
    if args.out:
        Path(args.out).write_text(text + "\n")
    else:
        print(text)
    return []


def cmd_settings(args):
    print(json.dumps(load_settings(args.root, raw=args.raw), indent=1))
    return []


class Reported(Exception):
    """The command already printed its own failure line; main() just exits 1."""


def cmd_approve(args):
    root = Path(args.root)
    context = active_context(root)
    paths = [(Path(d) if Path(d).is_absolute() else root / d).resolve() for d in args.docs]
    active_base = (root / context.base).resolve()
    companions = {root.resolve() / 'docs' / name
                  for name in ('GLOSSARY.md', 'PROPOSALS.md', 'KNOWN-ISSUES.md')}
    if any(not p.is_relative_to(active_base) and p not in companions for p in paths):
        raise CheckError('Approval paths must belong to the active deliverable')
    if (root / context.paths['spec']).resolve() in paths and deliverable_complete(root, context):
        raise CheckError('Completed deliverables cannot be reopened; request next-deliverable intake')
    texts = []
    for path in paths:
        try:
            with open(path, newline="") as f:
                text = f.read()
        except OSError as e:
            raise CheckError(f"{path}: cannot read: {e.strerror}")
        fields = parse_frontmatter_text(text, path)
        if fields.get("type") not in STATUS:
            texts.append(None)  # no status to approve: staged and committed unchanged
            continue
        if not path.is_relative_to(active_base):
            raise CheckError('Status-bearing approval paths must belong to the active deliverable')
        if fields.get("status") != "draft":
            state = "already approved" if fields.get("status") == "approved" else \
                f"status is {fields.get('status')!r}, not draft"
            raise CheckError(f"{path}: {state}")
        texts.append(text)
    if all(t is None for t in texts):
        raise CheckError(f"nothing to approve: none of the documents has a type with a status "
                         f"(expected one of {sorted(STATUS)})")
    body = args.body
    if args.body_file:
        try:
            body = Path(args.body_file).read_text()
        except OSError as e:
            raise CheckError(f"{args.body_file}: cannot read: {e.strerror}")
    for path, text in zip(paths, texts):
        if text is None:
            continue
        lines = text.splitlines(keepends=True)
        end = next(i for i in range(1, len(lines)) if lines[i].rstrip("\r\n") == "---")
        i = next(i for i in range(1, end) if re.match(r"status:", lines[i]))
        ending = lines[i][len(lines[i].rstrip("\r\n")):]
        lines[i] = "status: approved" + ending
        with open(path, "w", newline="") as f:
            f.write("".join(lines))
    _git(root, "add", "--", *[str(p) for p in paths])
    message = ["-m", args.message] + (["-m", body.strip()] if body and body.strip() else [])
    _git(root, "commit", "-q", *message)
    sha = _git(root, "rev-parse", "--short", "HEAD")[0]
    subject = _git(root, "log", "-1", "--format=%s")[0]
    print(f"ok {sha} {subject}")
    return []


RUN_STATE = re.compile(r"building|gate|lap-[1-9]\d*|fixing|merged")


def _now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def _require_common(root):
    common = _common_dir(root)
    if common is None:
        raise CheckError(f"{root}: not inside a git repository")
    return common


def cmd_mark(args):
    if not RUN_STATE.fullmatch(args.state):
        raise CheckError(f"state must be building, gate, lap-K (K >= 1), fixing or merged, got {args.state!r}")
    if args.phase < 1 or not re.fullmatch(r"[A-Za-z0-9._-]+", args.slug) or args.slug.startswith("."):
        raise CheckError(f"bad phase or slug: {args.phase} {args.slug!r}")
    context = active_context(args.root)
    folder = _require_common(args.root) / context.run_root / f"phase-{args.phase}"
    folder.mkdir(parents=True, exist_ok=True)
    data = {"phase": args.phase, "slug": args.slug, "state": args.state, "time": _now(),
            "deliverable": context.id}
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=f".{args.slug}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(json.dumps(data) + "\n")
        os.replace(tmp, folder / f"{args.slug}.json")
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise
    print("ok")
    return []


STAGE_NAMES = ("intake", "spec", "plan", "briefs", "build", "merge")


def cmd_stage(args):
    if args.name not in STAGE_NAMES:
        raise CheckError(f"stage must be one of {list(STAGE_NAMES)}, got {args.name!r}")
    needs_phase = args.name not in ("intake", "spec")
    if needs_phase and args.phase is None:
        raise CheckError(f"stage {args.name} needs --phase N")
    if not needs_phase and args.phase is not None:
        raise CheckError(f"stage {args.name} takes no --phase")
    if args.phase is not None and args.phase < 1:
        raise CheckError("--phase must be a whole number >= 1")
    print(f"stage {args.name}" + (f" phase {args.phase}" if needs_phase else ""))
    return []


def cmd_lock(args):
    path = _require_common(args.root) / RUN_LOCK
    if args.action == "take":
        if not args.what:
            raise CheckError("lock take needs --what TEXT")
        context = deliverable_context(args.root)
        try:
            _take_run_lock(args.root, args.what, context)
        except FileExistsError:
            print(f"held {path.read_text().strip()}")
            raise Reported
        print("ok")
    elif args.action == "release":
        path.unlink(missing_ok=True)
        print("ok")
    else:
        print(path.read_text().strip() if path.exists() else "free")
    return []


def main(argv=None):
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--host")
    known, _ = pre.parse_known_args(argv)
    if known.host:
        try:
            set_host(known.host)
        except CheckError as e:
            print(f"FAIL {e}")
            return 1
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--host", help="the edition's plugin root (before the command)")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser('context')
    p.add_argument('--root', default='.')
    p = sub.add_parser('deliverable-start')
    p.add_argument('--root', default='.')
    p.add_argument('--title', required=True)
    p.add_argument('--slug', required=True)
    p.add_argument('--idea-file', required=True)
    p = sub.add_parser("frontmatter")
    p.add_argument("files", nargs="+")
    p.add_argument("--root", default=".", help="project root holding amc.json")
    p = sub.add_parser("caps")
    p.add_argument("docs_dir", nargs="?", default="docs")
    p.add_argument("--root", default=".")
    p = sub.add_parser("diff")
    p.add_argument("brief")
    p.add_argument("--base", required=True)
    p.add_argument("--head", default="HEAD")
    p.add_argument("--repo", default=".")
    p = sub.add_parser("snapshot")
    p.add_argument("--out", required=True)
    p.add_argument("--root", default=".")
    p = sub.add_parser("stray")
    p.add_argument("--since", required=True, help="a file `snapshot` wrote")
    p.add_argument("--allow", nargs="*", default=[], metavar="PATH",
                   help="paths the task may change; a `dir/` entry covers everything under it")
    p.add_argument("--root", default=".")
    p = sub.add_parser("review")
    p.add_argument("reply")
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--lap", required=True, type=int)
    p.add_argument("--phase", type=int)
    p.add_argument("--previous", help="the previous lap file (required from lap 2)")
    p.add_argument("--meta", required=True,
                   help="the lap's metadata JSON: provider, model, effort, session_id")
    p.add_argument("--reviewed", help="the commit reviewed")
    p = sub.add_parser('review-admit')
    p.add_argument('--subject', required=True)
    p.add_argument('--lap', required=True, type=int)
    p.add_argument('--root', default='.')
    p = sub.add_parser("status")
    p.add_argument("--root", default=".")
    p.add_argument("--activity", default="", help="what is happening now, in a few words")
    p.add_argument("--question", help="the question the user is being asked; shown with --awaiting documents")
    p.add_argument("--awaiting", action="append", default=[], metavar="PATH",
                   help="a document the question is about (repeatable; needs --question)")
    p.add_argument("--out", help="write the JSON here instead of printing it")
    p.add_argument("--compact", action="store_true", help="the current stage, wave, deliverable ids and titles, and handoff path only")
    p = sub.add_parser("settings")
    p.add_argument("--root", default=".")
    p.add_argument("--raw", action="store_true",
                   help="the defaults and amc.json only, without the host's effective_settings hook")
    p = sub.add_parser("approve")
    p.add_argument("docs", nargs="+", metavar="DOC")
    p.add_argument("--message", required=True)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--body", help="text for the commit body, after the subject")
    g.add_argument("--body-file", help="a file whose text is the commit body")
    p.add_argument("--root", default=".")
    p = sub.add_parser("stage")
    p.add_argument('--root', default='.')
    p.add_argument("name")
    p.add_argument("--phase", type=int)
    p = sub.add_parser("mark")
    p.add_argument("phase", type=int)
    p.add_argument("slug")
    p.add_argument("state")
    p.add_argument("--root", default=".")
    p = sub.add_parser("temp")
    p.add_argument("--label", required=True)
    p.add_argument("--root", default=".")
    p = sub.add_parser("decision")
    p.add_argument('--project', action='store_true', help='record project-wide setup, transition or recovery intent')
    p.add_argument("--body-file", required=True)
    p.add_argument("--label", required=True)
    p.add_argument("--root", default=".")
    p = sub.add_parser("issues")
    p.add_argument("--base", default="main")
    p.add_argument("--root", default=".")
    p = sub.add_parser("lock")
    p.add_argument("action", choices=["take", "release", "show"])
    p.add_argument("--what")
    p.add_argument("--root", default=".")
    host_commands = _hook("register")(sub) if _hook("register") else {}
    args = parser.parse_args(argv)
    commands = {"frontmatter": cmd_frontmatter, "caps": cmd_caps, "diff": cmd_diff,
                "review": cmd_review, "review-admit": cmd_review_admit,
                "status": cmd_status, "settings": cmd_settings,
                "approve": cmd_approve, "stage": cmd_stage, "mark": cmd_mark, "lock": cmd_lock,
                "snapshot": cmd_snapshot, "stray": cmd_stray, "temp": cmd_temp,
                "decision": cmd_decision, "issues": cmd_issues,
                "context": cmd_context,
                "deliverable-start": cmd_deliverable_start,
                **host_commands}
    try:
        problems = commands[args.command](args)
    except (CheckError, amc_context.ContextError) as e:
        problems = [str(e)]
    except Reported:
        return 1
    for problem in problems:
        print(f"FAIL {problem}")
    if not problems and args.command in ("frontmatter", "caps", "diff", "snapshot", "stray", "issues"):
        print("ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
