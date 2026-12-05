EXCERPT common/scripts/amc_check.py at 247ce1db3220ac6eee28be35c328319e8653e6e8; full source sha256 f291cbfff2e6d0f164abb9d611b5a08f04f6430c6e0002a5f802f2f520d69ace. Complete work-ledger recording/metadata/rendering/findings definitions and transitive same-module dependencies. Canonical project admission/split scope and continued-session helpers are omitted only behind the complete visible cmd_review predicates: this work records outside /docs/supporting/reviews/, with work_review_scope rather than review_scope, and a fresh native session without review_session. Those paths were settled in L1-1. Inspect the supplied current work controller against those predicates; no code inside a quoted definition is cut.

ROOTS ["_Core", "cmd_review", "immutable_review_text", "open_after_lap", "read_open_findings", "render_lap", "set_host", "validate_meta", "validate_reply"]

COMPLETE CLOSURE ["CheckError", "HOST_MODULE", "HOST_ROOT", "OPEN_LINE", "Path", "REVIEWERS", "Source", "VERDICTS", "_Core", "_git", "_git_ok", "_git_run", "_hook", "_immutable_review_data", "_open_findings_text", "_parse_list", "cmd_review", "hashlib", "immutable_review_text", "importlib", "json", "open_after_lap", "parse_frontmatter", "parse_frontmatter_text", "re", "read_open_findings", "render_lap", "review_policy", "set_host", "subprocess", "validate_meta", "validate_reply"]

QUOTED LINES 51-53
import hashlib
import importlib.util
import json

QUOTED LINES 55-56
import re
import subprocess

QUOTED LINES 59-59
from pathlib import Path

QUOTED LINES 63-65
import amc_review_policy as review_policy
HOST_ROOT = None    # the edition's plugin root, from --host
HOST_MODULE = None  # its scripts/amc_host.py, when present

QUOTED LINES 88-88
VERDICTS = {"ready", "ready with edits", "not ready"}

QUOTED LINES 91-92
class CheckError(Exception):
    pass

QUOTED LINES 95-102
class _Core:
    """A live view of this module for the host module: its hooks see the current names."""

    def __getattr__(self, name):
        try:
            return globals()[name]
        except KeyError:
            raise AttributeError(name) from None

QUOTED LINES 105-122
def set_host(path):
    """Use the edition at PATH: its defaults.json over common/defaults.json, and the hooks in its
    scripts/amc_host.py when present (RULE-21). Loading the same root again keeps its module."""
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

QUOTED LINES 125-126
def _hook(name):
    return getattr(HOST_MODULE, name, None)

QUOTED LINES 129-134
def _git_run(repo, argv, text=True):
    """Every Git call of the common checks goes through the host's `git` hook when it has one."""
    hook = _hook("git")
    if hook:
        return hook(repo, list(argv), text=text)
    return subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=text)

QUOTED LINES 237-254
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

QUOTED LINES 257-259
def parse_frontmatter(path):
    """Strict subset: `key: value` and `key: [a, b]` lines between two `---` lines."""
    return parse_frontmatter_text(Path(path).read_text(), path)

QUOTED LINES 262-283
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

QUOTED LINES 341-345
def _git(repo, *argv):
    result = _git_run(repo, argv)
    if result.returncode != 0:
        raise CheckError(f"git {' '.join(argv)}: {result.stderr.strip()}")
    return [line for line in result.stdout.splitlines() if line]

QUOTED LINES 521-543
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

QUOTED LINES 546-546
OPEN_LINE = re.compile(r"(\d+)\. \*\*(L\d+-\d+)\*\* \*\*(BLOCKING|MINOR)\*\* — (.*)")

QUOTED LINES 549-555
def immutable_review_text(path):
    """Read the reviewer-owned bytes; owner appendices cannot redefine a review."""
    path = Path(path)
    data = path.read_bytes()
    sidecar = path.with_suffix('.meta.json')
    meta = json.loads(sidecar.read_text()) if sidecar.exists() else {}
    return _immutable_review_data(data, meta)

QUOTED LINES 558-571
def _immutable_review_data(data, meta):
    if 'selection' not in meta:
        return data.decode()
    length = meta.get('record_bytes')
    if (type(length) is not int or not 0 < length <= len(data)
            or meta.get('record_sha256') != hashlib.sha256(data[:length]).hexdigest()):
        raise CheckError('Completed review record changed after validation')
    appendix = data[length:].decode()
    allowed = ('## Outcome', '## User decision')
    if appendix and (not appendix.startswith(tuple('\n' + h + '\n' for h in allowed))
            or any(line.startswith('# ') or (line.startswith('## ') and line not in allowed)
                   for line in appendix.splitlines())):
        raise CheckError('Review appendix redefines a reviewer-owned section')
    return data[:length].decode()

QUOTED LINES 647-649
def read_open_findings(path):
    """The `## Open findings` of a lap file as [(id, severity, text)] in file order."""
    return _open_findings_text(immutable_review_text(path), path)

QUOTED LINES 652-667
def _open_findings_text(text, path):
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line == "## Open findings"]
    if not starts:
        raise CheckError(f"{path}: no `## Open findings` section")
    found = []
    for line in lines[starts[-1] + 1:]:
        if line.startswith("#"):
            break  # a later section, such as `## User decision` (RULE-12)
        if not line.strip() or line == "None.":
            continue
        m = OPEN_LINE.fullmatch(line)
        if not m or int(m.group(1)) != len(found) + 1:
            raise CheckError(f"{path}: cannot read open finding line: {line}")
        found.append((m.group(2), m.group(3), m.group(4)))
    return found

QUOTED LINES 670-685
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

QUOTED LINES 688-688
REVIEWERS = ("codex", "claude")

QUOTED LINES 736-765
def validate_meta(meta):
    """A lap's metadata, as the host's review lap writes it: the reviewer that actually ran
    (RULE-3) and its model and effort as the host reports them (RULE-31)."""
    if not isinstance(meta, dict):
        raise CheckError("meta: must be a JSON object")
    if meta.get("provider") not in REVIEWERS:
        raise CheckError(f"meta: provider must be one of {list(REVIEWERS)}")
    for key in ("model", "effort", "session_id"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            raise CheckError(f"meta: `{key}` must be non-empty text")
    revisions = meta.get("revisions")
    if revisions is not None and not (isinstance(revisions, dict) and set(revisions) <= {"base", "head"}):
        raise CheckError("meta: `revisions` must be an object with base and head")
    if 'selection' in meta:
        try:
            review_policy.validate_receipt(meta['selection'], meta['provider'])
        except (ValueError, TypeError, KeyError) as error:
            raise CheckError('meta: invalid review selection receipt') from error
        binding = meta.get('requested_binding')
        if binding != {'model': meta['model'], 'effort': meta['effort']}:
            raise CheckError('meta: actual reviewer does not match its requested binding')
        if not isinstance(meta.get('forbidden_sessions'), list) or meta['session_id'] in meta['forbidden_sessions']:
            raise CheckError('meta: reviewer independence is not established')
        config = meta.get('policy_config')
        if (not isinstance(config, dict) or meta.get('policy_config_hash') != review_policy.policy_hash(config)
                or config.get('review_fallback') != meta['selection']['basis']['policy']
                or config.get('reviewer' if meta['selection']['route']=='preferred' else 'reviewer_fallback') != binding
                or not isinstance(meta.get('usage_snapshot'), dict)):
            raise CheckError('meta: review policy configuration or usage evidence is missing/inconsistent')
    validate_review_session(meta)

QUOTED LINES 768-806
def render_lap(reply, prompt, summary, lap, phase, open_findings, meta=None, reviewed=None):
    """The lap file. `meta` is None only for a lap file written before lap metadata existed."""
    reviewer = meta["provider"] if meta else "codex"
    head = ["---", "type: review", f"summary: {summary}"]
    head += [f"phase: {phase}"] if phase else []
    head += [f"lap: {lap}", f"verdict: {reply['verdict']}"]
    if meta:
        head += [f"reviewer: {reviewer}", f"{reviewer}_session: {meta['session_id']}",
                 f"reviewer_model: {meta['model']}", f"reviewer_effort: {meta['effort']}"]
        head += [f"bundle_hash: {meta['bundle_hash']}"] if meta.get("bundle_hash") else []
        revisions = meta.get("revisions") or {}
        head += [f"reviewed_base: {revisions['base']}"] if revisions.get("base") else []
        head += [f"reviewed_head: {revisions['head']}"] if revisions.get("head") else []
        if meta.get('review_scope'):
            head += [f"review_subject: {meta['review_scope']['subject']}",
                     f"review_lap_limit: {meta['review_scope']['limit']}"]
            if meta['review_scope'].get('source_revision'):
                head += [f"review_source: {meta['review_scope']['source_revision']}"]
        if meta.get('selection'):
            head += [f"preferred_reviewer: {meta['selection']['basis']['preferred']}",
                     f"review_route: {meta['selection']['route']}"]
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

QUOTED LINES 809-884
def cmd_review(args):
    split = None
    output = Path(args.out).resolve().as_posix()
    if '/docs/supporting/reviews/' in output:
        root, tail = output.rsplit('/docs/supporting/reviews/', 1)
        subject = str(Path(tail).parent)
        admission = review_admission(root, subject, args.lap)
        split = admission.get('split')
    try:
        reply = json.loads(Path(args.reply).read_text())
    except json.JSONDecodeError as e:
        return [f"{args.reply}: not valid JSON: {e}"]
    validate_reply(reply)
    if args.lap > 1 and not args.previous:
        return ["--previous is required when --lap is greater than 1"]
    if args.lap == 1 and args.previous:
        return ["--previous must not be given for lap 1"]
    try:
        meta = json.loads(Path(args.meta).read_text())
    except (OSError, json.JSONDecodeError) as e:
        return [f"{args.meta}: not a lap's metadata: {e}"]
    validate_meta(meta)
    if meta.get('review_session', {}).get('mode') == 'continued' and not args.previous:
        return ['Continued review requires the previous canonical lap']
    if meta.get('review_session'):
        validate_review_session(meta, args.previous, args.out)
    if split:
        scope = meta.get('review_scope') or {};expected = dict(admission['review_scope'])
        expected['source_revision'] = scope.get('source_revision')
        if scope != expected:
            return ['Review metadata must bind its approved split admission']
        declaration = _split_declarations(Source(root))[0][split['parent']]
        _split_source_revision(Source(root), declaration, scope.get('source_revision'))
        if (meta.get('revisions') or {}).get('head') not in (None, scope['source_revision']):
            return ['Native reviewed head differs from the admitted source revision']
    if 'review_scope' in meta:
        scope = meta['review_scope']
        validate_review_scope(meta, args.out, args.lap)
        if args.previous and not split:
            previous = Path(args.previous)
            fields = parse_frontmatter(previous)
            if (previous.resolve().parent != Path(args.out).resolve().parent
                    or previous.name != f'lap-{args.lap - 1}.md'
                    or str(fields.get('lap')) != str(args.lap - 1)
                    or fields.get('review_subject', scope['subject']) != scope['subject']):
                return ['Previous lap must be the immediately preceding lap of this subject']
    if args.reviewer and args.reviewer != meta["provider"]:
        return [f"--reviewer {args.reviewer} does not match the metadata's provider {meta['provider']}"]
    session = args.reviewer_session or args.codex_session
    if session and session != meta["session_id"]:
        return [f"the session {session} does not match the metadata's {meta['session_id']}"]
    if args.reviewed and (meta.get("revisions") or {}).get("head") not in (None, args.reviewed):
        return [f"--reviewed {args.reviewed} does not match the metadata's reviewed head"]
    carried = read_open_findings(args.previous) if args.previous else []
    if split:
        expected = admission['previous']
        if (str(Path(args.previous).resolve()) if args.previous else None) != expected:
            return ['Split review must carry its immediately preceding child or parent lap']
        if admission['completed_child_laps'] == 0:
            carried = [f for f in carried if f[0] in split['child']['owned_finding_ids']]
    still_open = open_after_lap(reply, args.lap, carried)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    text = render_lap(reply, Path(args.prompt).read_text(), args.summary, args.lap,
                      args.phase, still_open, meta, args.reviewed)
    if split:
        try:
            with open(args.out, 'x') as handle:
                handle.write(text)
        except FileExistsError:
            return ['Split review lap already exists; do not overwrite its history']
    else:
        Path(args.out).write_text(text)
    count = lambda sev: sum(f[1] == sev for f in still_open)
    print(f"open_blocking={count('BLOCKING')} open_minor={count('MINOR')} "
          f"verdict={reply['verdict']} written={args.out}")
    return []

QUOTED LINES 887-916
class Source:
    """Project files from the working tree (ref None) or from a git ref."""

    def __init__(self, root, ref=None):
        self.root, self.ref = Path(root), ref

    def exists(self, path):
        if self.ref is None:
            return (self.root / path).is_file()
        return _git_ok(self.root, "cat-file", "-e", f"{self.ref}:{path}")

    def read(self, path):
        if self.ref is None:
            return (self.root / path).read_text()
        return "\n".join(_git(self.root, "show", f"{self.ref}:{path}")) + "\n"

    def list(self, prefix, suffix=".md"):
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

QUOTED LINES 919-920
def _git_ok(root, *argv):
    return _git_run(root, argv).returncode == 0

ATTRIBUTED UNCHANGED CONDITIONAL HELPERS (outside work path, not replacements for their bodies)
{
  "_split_declarations": {
    "ranges": [
      [
        1029,
        1104
      ]
    ],
    "sha256": "aff97f0de5d8b1048ab9d694fe579e9654e0fecb037dd2310476fad39cf4b21c"
  },
  "_split_source_revision": {
    "ranges": [
      [
        1194,
        1202
      ]
    ],
    "sha256": "5d88e7ead7aaf55bd69983ddb3d1cf25aa389b4bd9eae9018ef9d53340518b4c"
  },
  "review_admission": {
    "ranges": [
      [
        1324,
        1343
      ]
    ],
    "sha256": "73fa6b29fac004b825a5ce713a53aa9d3fe4aaac945c678c8f3607ce2c759a35"
  },
  "validate_review_scope": {
    "ranges": [
      [
        606,
        644
      ]
    ],
    "sha256": "d55431d0847ebf9dae411dfa44e99b46c55518897282c7c72edff156e45f90ed"
  },
  "validate_review_session": {
    "ranges": [
      [
        691,
        733
      ]
    ],
    "sha256": "45c1925808646cc97588767c962c03eb4cbbd5e10851c0891473279f6c8593d0"
  }
}
