EXCERPT common/scripts/amc_check.py at signeded754fd8; full source sha256 f291cbfff2e6d0f164abb9d611b5a08f04f6430c6e0002a5f802f2f520d69ace. Source is unchanged. Complete work-review, canonical-admission comparison and binding-validation definitions, with the transitive closure of every same-module definition they reference, all module imports/data, and the exact main() fragments used by the estimator. Unrelated CLI commands and project status/build handlers are outside this findings-and-fix scope. Original line numbers and bytes retained.
ROOTS ["Source", "_Core", "_hook", "_split_requirements", "cmd_review", "read_open_findings", "set_host", "validate_meta", "validate_reply"]
COMPLETE DEFINITION CLOSURE ["CheckError", "Source", "_Core", "_allowed", "_bound_review_record", "_git", "_git_ok", "_git_run", "_hook", "_immutable_review_data", "_is_int", "_open_findings_text", "_parse_list", "_review_bytes", "_review_decision", "_saved_review_json", "_saved_review_text", "_split_checked_fix", "_split_child_laps", "_split_declarations", "_split_file_bytes", "_split_requirements", "_split_review_hash", "_split_settlements", "_split_source_revision", "_split_status", "_subject_laps", "check_fields", "cmd_review", "immutable_review_text", "open_after_lap", "parse_frontmatter", "parse_frontmatter_text", "read_open_findings", "render_lap", "review_admission", "review_limit", "set_host", "validate_meta", "validate_reply", "validate_review_scope", "validate_review_session"]
QUOTED LINES 2-47
"""AMC's deterministic checks (RULE-21). Python standard library only.

  frontmatter FILE...                  required fields per document type (RULE-2, RULE-8, RULE-34)
  caps [DOCS_DIR]                      line caps per document type (RULE-19)
  diff BRIEF --base REF                a change stays within its brief's files (RULE-9)
  snapshot --out FILE                  the content hash of every changed or untracked file (RULE-2, RULE-11)
  stray --since FILE --allow PATH...   paths changed since the snapshot, outside the allowed ones (RULE-2)
  review REPLY --prompt F --meta F --out F ...
                                       validate the reviewer's JSON reply and the lap's metadata (the
                                       reviewer's provider, model, effort and session), write the lap
                                       file (RULE-12, RULE-18, RULE-31)
  temp --label NAME                    a new scratch folder under docs/supporting/temp/, which ignores
                                       itself in git (RULE-18)
  decision --body-file F --label NAME  save a commit body's question, options and answer as a decision
                                       record in docs/supporting/decisions/, and print its path (RULE-18)
  issues [--base main]                 each line added to docs/KNOWN-ISSUES.md since BASE is a six-part
                                       accepted issue linking a committed decision record that names
                                       its issue and place and holds the user's answer (RULE-36)
  status [--activity TEXT] [--compact] the project's state as JSON, for its progress page (RULE-28);
                                       --compact: the current work only, for the orchestrator (RULE-2)
  settings [--raw]                     the merged, validated settings as JSON (RULE-11, RULE-12, RULE-13, RULE-19, RULE-31);
                                       --raw: without the host's effective_settings hook, for writing amc.json
  approve DOC... --message MSG         set `status: approved` on draft specs, plans and briefs, then commit
                                       (RULE-13, RULE-15, RULE-21). Every DOC is validated before any is
                                       changed. The commit takes everything the caller has staged, not only
                                       the DOCs (e.g. a risk report staged first).
  mark PHASE SLUG STATE                record a brief's run state (building, gate, lap-K, fixing, merged)
                                       under the git common dir (RULE-33)
  stage NAME [--phase N]               print where a stage starts, so the session transcript carries the marker
                                       (usage reads it to attribute the orchestrator's own turns, RULE-32)
  lock take --what TEXT | release | show
                                       the one-run-at-a-time lock in the git common dir (RULE-33)

Run state lives in the git *common* dir, so the main checkout and every builder worktree share it.

`--host <plugin root>`, before the command, names the edition that runs it (RULE-21). Settings come
from common/defaults.json, then the host's defaults.json, then the project's amc.json, the settings
file (RULE-11, RULE-12, RULE-19); commands that read settings need it. The host's
scripts/amc_host.py, when present, adds hooks: COMMAND_PREFIX (`next`'s prefix), register(sub)
(its own commands, such as usage and budget), usage_status(root) (status's usage block),
effective_settings(root, settings) and git(repo, argv, text=...) (every Git call here).
A name register returns that is already a command here replaces that command's handler: the
host's handler wraps the common one and must call it, so a change here still applies (the
Codex host wraps `review` to check its reviewer's bundle, then calls cmd_review).
Exit 0 = pass, 1 = check failed, 2 = usage error.
"""

QUOTED LINES 48-48
import argparse

QUOTED LINES 49-49
import datetime

QUOTED LINES 50-50
import fnmatch

QUOTED LINES 51-51
import hashlib

QUOTED LINES 52-52
import importlib.util

QUOTED LINES 53-53
import json

QUOTED LINES 54-54
import os

QUOTED LINES 55-55
import re

QUOTED LINES 56-56
import subprocess

QUOTED LINES 57-57
import sys

QUOTED LINES 58-58
import tempfile

QUOTED LINES 59-59
from pathlib import Path

QUOTED LINES 61-61
COMMON_ROOT = Path(__file__).resolve().parent.parent

QUOTED LINES 62-62
sys.path.insert(0, str(COMMON_ROOT / 'scripts'))

QUOTED LINES 63-63
import amc_review_policy as review_policy

QUOTED LINES 64-64
HOST_ROOT = None    # the edition's plugin root, from --host

QUOTED LINES 65-65
HOST_MODULE = None  # its scripts/amc_host.py, when present

QUOTED LINES 68-82
REQUIRED = {
    "agents": [],  # a project's AGENTS.md, written from AMC's own template (E2, run 6)
    "reference": [],  # a project's README and source/reference documents (E2, run 6)
    "intake": [],
    "glossary": [],
    "spec": ["status", "phases", "checks", "merge"],
    "plan": ["phase", "status", "ui"],  # ui: RULE-34
    "brief": ["phase", "wave", "model", "effort", "depends_on", "files", "test", "status"],
    "closeout": ["phase"],
    "review": ["lap", "verdict"],
    "risks": ["questions_for", "checked_with", "high", "medium", "low"],  # RULE-29, RULE-30
    "proposals": [],  # RULE-24
    "known-issues": [],  # RULE-36
    "log": [],  # records the orchestrator writes to docs/supporting/ (handoff note, maintainer notes)
}

QUOTED LINES 83-84
STATUS = {"spec": {"draft", "approved"}, "plan": {"draft", "approved"},
          "brief": {"draft", "approved", "merged"}}

QUOTED LINES 85-85
LISTS = {"phases", "checks", "depends_on", "files", "doc_checks"}

QUOTED LINES 86-86
NONEMPTY_LISTS = {"phases", "checks", "files"}

QUOTED LINES 87-87
INTS = {"phase", "wave", "lap", "high", "medium", "low"}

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

QUOTED LINES 148-149
def _is_int(v, minimum):
    return isinstance(v, int) and not isinstance(v, bool) and v >= minimum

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

QUOTED LINES 286-315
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
    if doc_type == "plan":  # RULE-34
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

QUOTED LINES 341-345
def _git(repo, *argv):
    result = _git_run(repo, argv)
    if result.returncode != 0:
        raise CheckError(f"git {' '.join(argv)}: {result.stderr.strip()}")
    return [line for line in result.stdout.splitlines() if line]

QUOTED LINES 361-364
def _allowed(path, patterns):
    """A brief's or task's file list: a `dir/` entry matches everything under it."""
    return any(path.startswith(pattern) if pattern.endswith("/") else fnmatch.fnmatchcase(path, pattern)
               for pattern in patterns)

QUOTED LINES 406-406
TEMP = Path("docs") / "supporting" / "temp"

QUOTED LINES 407-407
DECISIONS = Path("docs") / "supporting" / "decisions"

QUOTED LINES 408-408
KNOWN_ISSUES = "docs/KNOWN-ISSUES.md"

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

QUOTED LINES 574-603
def review_limit(folder, base, through=None):
    """Extra laps require a subject-specific receipt bound to the owner's recorded answer."""
    folder = Path(folder).resolve()
    subject = folder.as_posix().split('/docs/supporting/reviews/', 1)[-1]
    limit, receipts = base, []
    while through is None or limit < through:
        lap = limit + 1
        path = folder / f'extra-lap-{lap}.json'
        if not path.exists() and through is None:
            break
        try:
            raw = path.read_bytes(); decision = json.loads(raw)
            previous = (folder / f'lap-{lap - 1}.md').read_bytes()
            length = decision.get('decision_bytes')
            if (set(decision) != {'subject','lap','approved','question','answer','decision_bytes','decision_sha256'}
                    or decision['subject'] != subject or type(decision['lap']) is not int or decision['lap'] != lap
                    or decision['approved'] is not True or type(length) is not int or not 0 < length <= len(previous)
                    or decision['decision_sha256'] != hashlib.sha256(previous[:length]).hexdigest()
                    or not all(isinstance(decision[k], str) and decision[k].strip() for k in ('question','answer'))):
                raise ValueError('Invalid extra-lap decision')
            sections = previous[:length].decode().split('\n## User decision\n')[1:]
            if not any(all(decision[k] in section.split('\n## ', 1)[0] for k in ('question','answer')) for section in sections):
                raise ValueError('Extra lap lacks its verbatim owner decision')
        except (OSError, ValueError, TypeError) as error:
            raise CheckError('Invalid subject-specific extra-lap authority: ' + str(path)) from error
        receipts.append({'lap': lap, 'sha256': hashlib.sha256(raw).hexdigest()})
        limit = lap
    if type(through) is int and through < base:
        raise CheckError('Review limit is below its configured base')
    return limit, receipts

QUOTED LINES 606-644
def validate_review_scope(meta, path, lap):
    scope = meta['review_scope']
    if (not isinstance(scope, dict) or not {'subject','lap','limit'} <= set(scope)
            or set(scope) - {'subject','lap','limit','authorizations','split','source_revision'}
            or not isinstance(scope['subject'], str)
            or not re.fullmatch(r'[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*', scope['subject'])
            or not _is_int(scope['lap'], 1) or not _is_int(scope['limit'], 1)
            or scope['lap'] != lap or lap > scope['limit']):
        raise CheckError('Invalid shared review subject/lap budget')
    suffix = Path('docs/supporting/reviews') / scope['subject'] / f'lap-{lap}.md'
    if not Path(path).resolve().as_posix().endswith('/' + suffix.as_posix()):
        raise CheckError('Review output must stay in the shared subject ledger')
    if 'split' in scope:
        root = Path(path).resolve().as_posix()[:-len('/' + suffix.as_posix())]
        _, members = _split_declarations(Source(root))
        member = members.get(scope['subject'])
        if not member or not isinstance(scope['split'], dict):
            raise CheckError('Review metadata names an undeclared split child')
        source_revision = scope.get('source_revision')
        if (not isinstance(source_revision, str) or not re.fullmatch(r'[0-9a-f]{40,64}', source_revision)
                or not _git_ok(root, 'cat-file', '-e', source_revision + '^{commit}')):
            raise CheckError('Every split review type needs its admitted source revision')
        declaration = SPLIT_ROOT + member['parent'] + '.json'
        for revision in _git(root, 'log', '--format=%H', 'HEAD', '--', declaration):
            old, sha = _saved_review_json(Source(root, revision), declaration)
            child = next((c for c in old['children'] if c['subject'] == scope['subject']), None)
            if (child and scope == {'subject':scope['subject'], 'lap':lap,
                    'limit':child['starting_lap'] + child['allocation'] - 1,
                    'split':{'parent':member['parent'], 'sha256':sha}, 'source_revision':source_revision}
                    and child['starting_lap'] <= lap <= scope['limit']):
                return  # An extension preserves valid earlier reviewed scopes.
        raise CheckError('Review scope does not bind a committed split allocation')
    if 'selection' in meta:
        base = meta['policy_config'].get('review_laps')
        if not _is_int(base, 1):
            raise CheckError('Review policy lacks its base lap budget')
        limit, receipts = review_limit(Path(path).parent, base, scope['limit'])
        if limit != scope['limit'] or receipts != scope.get('authorizations', []):
            raise CheckError('Review extra-lap authority differs from its recorded scope')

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

QUOTED LINES 691-733
def validate_review_session(meta, previous=None, out=None):
    """Versioned host evidence; legacy standalone laps remain readable (RULE-3/12)."""
    block = meta.get('review_session')
    if block is None: return
    required = {'version', 'segment_id', 'repository_id', 'subject', 'mode', 'native_turns',
                'packet_sha256', 'reply_sha256', 'head', 'baseline_head', 'binding_sha256',
                'history_sha256', 'retained_context', 'previous_record_sha256',
                'previous_packet_sha256', 'previous_reply_sha256', 'checkpoint_sha256'}
    if not isinstance(block, dict) or set(block) != required or type(block['version']) is not int or block['version'] != 1:
        raise CheckError('meta: unsupported review session checkpoint')
    digests = ('repository_id', 'packet_sha256', 'reply_sha256', 'binding_sha256',
               'history_sha256', 'checkpoint_sha256')
    if any(not isinstance(block[k], str) or not re.fullmatch(r'[0-9a-f]{64}', block[k]) for k in digests):
        raise CheckError('meta: invalid review session evidence digest')
    turns = block['native_turns']
    if (not isinstance(turns, list) or not turns
            or any(not isinstance(t, str) or not re.fullmatch(r'[0-9a-f-]{36}', t) for t in turns)
            or len(set(turns)) != len(turns)
            or not isinstance(block['segment_id'], str) or not re.fullmatch(r'[0-9a-f-]{36}', block['segment_id'])
            or type(block['retained_context']) is not int or block['retained_context'] < 0
            or block['subject'] != (meta.get('review_scope') or {}).get('subject')
            or block['head'] != (meta.get('revisions') or {}).get('head')
            or block['mode'] not in ('baseline', 'continued')):
        raise CheckError('meta: invalid review session identity/scope')
    if previous is not None:
        path = Path(previous); prior = json.loads(path.with_suffix('.meta.json').read_text())
        old = prior.get('review_session')
        if block['mode'] == 'continued':
            if (not old or any(meta[k] != prior[k] for k in ('provider', 'session_id', 'model', 'effort'))
                    or any(block[k] != old[k] for k in ('segment_id', 'repository_id', 'subject', 'baseline_head', 'binding_sha256'))
                    or block['previous_record_sha256'] != hashlib.sha256(immutable_review_text(path).encode()).hexdigest()
                    or block['previous_packet_sha256'] != old['packet_sha256']
                    or block['previous_reply_sha256'] != old['reply_sha256']):
                raise CheckError('meta: continued review does not extend the previous validated lap')
        # Reject a reused result anywhere in this canonical subject, not just in the last lap.
        for candidate in path.parent.glob('lap-*.meta.json'):
            if out and candidate.resolve() == Path(out).with_suffix('.meta.json').resolve(): continue
            saved = json.loads(candidate.read_text())
            if saved.get('session_id') == meta['session_id']:
                if set(turns) & set((saved.get('review_session') or {}).get('native_turns', [])):
                    raise CheckError('meta: native review result was already recorded')
                if block['mode'] == 'baseline':
                    raise CheckError('meta: replacement baseline must start a fresh native session')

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

QUOTED LINES 923-923
REVIEW_ROOT = 'docs/supporting/reviews/'

QUOTED LINES 924-924
SPLIT_ROOT = REVIEW_ROOT + 'splits/'

QUOTED LINES 925-925
SUBJECT_NAME = re.compile(r'[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*')

QUOTED LINES 928-942
def _review_bytes(src, path):
    if not isinstance(path, str) or not path.startswith('docs/supporting/'):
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

QUOTED LINES 945-952
def _saved_review_json(src, path):
    raw = _review_bytes(src, path)
    if src.ref is None and raw != _review_bytes(Source(src.root, 'HEAD'), path):
        raise CheckError('Review declaration/evidence must be committed and unchanged: ' + path)
    try:
        return json.loads(raw), hashlib.sha256(raw).hexdigest()
    except (ValueError, UnicodeError) as error:
        raise CheckError('Invalid review JSON: ' + path) from error

QUOTED LINES 955-958
def _saved_review_text(src, path):
    sidecar = str(Path(path).with_suffix('.meta.json'))
    meta = json.loads(_review_bytes(src, sidecar)) if src.exists(sidecar) else {}
    return _immutable_review_data(_review_bytes(src, path), meta)

QUOTED LINES 961-973
def _split_review_hash(src, path):
    text = _saved_review_text(src, path)
    start = text.rfind('\n## Open findings\n')
    if start < 0:
        raise CheckError('Split review lacks its final Open findings section')
    appendix = re.search(r'\n## (?:Outcome|User decision)\n', text[start:])
    if appendix:
        end = start + appendix.start();extra = text[end:]
        if any(line.startswith('# ') or (line.startswith('## ') and line not in ('## Outcome', '## User decision'))
               for line in extra.splitlines()):
            raise CheckError('Child review appendix redefines reviewer-owned content')
        text = text[:end]
    return hashlib.sha256(text.encode()).hexdigest()

QUOTED LINES 976-986
def _split_child_laps(src, subject):
    rows = _subject_laps(src, subject);prefix = REVIEW_ROOT + subject + '/'
    history = {p for p in _git(src.root, 'log', '--format=', '--name-only', src.ref or 'HEAD', '--', prefix)
               if re.fullmatch(re.escape(prefix) + r'lap-[1-9][0-9]*\.md', p)}
    if history != {path for _,path in rows}:
        raise CheckError('Child review history is missing or uncommitted; consumed laps cannot be reset')
    for path in history:
        added = _git(src.root, 'log', '--diff-filter=A', '--format=%H', src.ref or 'HEAD', '--', path)
        if not added or _split_review_hash(src, path) != _split_review_hash(Source(src.root, added[-1]), path):
            raise CheckError('Completed child reviewer-owned content changed: ' + path)
    return rows

QUOTED LINES 989-997
def _bound_review_record(src, ref):
    if not isinstance(ref, dict) or set(ref) != {'path', 'sha256'}:
        raise CheckError('Review evidence needs its path and SHA-256')
    raw = _review_bytes(src, ref['path'])
    if hashlib.sha256(raw).hexdigest() != ref['sha256']:
        raise CheckError('Review evidence hash changed: ' + ref['path'])
    if src.ref is None and raw != _review_bytes(Source(src.root, 'HEAD'), ref['path']):
        raise CheckError('Review evidence is not committed: ' + ref['path'])
    return raw.decode()

QUOTED LINES 1000-1013
def _review_decision(src, decision, tag, payload):
    if (not isinstance(decision, dict) or set(decision) != {'record', 'question', 'answer'}
            or not all(isinstance(decision[k], str) and decision[k].strip() for k in ('question', 'answer'))):
        raise CheckError('Split/outcome needs an explicit owner decision')
    text = _bound_review_record(src, decision['record'])
    blocks = re.findall(r'```' + tag + r'\n(.*?)\n```', text, re.S)
    try:
        valid = len(blocks) == 1 and json.loads(blocks[0]) == payload
    except ValueError:
        valid = False
    exact = f"**Asked:** {decision['question']}\n**Answer:** {decision['answer']}\n\n```{tag}\n"
    if (not valid or text.count(exact) != 1
            or len(re.findall(r'^\*\*(?:Asked|Answer):\*\* ', text, re.M)) != 2):
        raise CheckError('Owner answer does not bind this exact review decision')

QUOTED LINES 1016-1026
def _subject_laps(src, subject):
    rows = []
    for path in src.list(REVIEW_ROOT + subject):
        match = re.fullmatch(re.escape(REVIEW_ROOT + subject) + r'/lap-([1-9][0-9]*)\.md', path)
        if match:
            number = int(match[1])
            fields = src.frontmatter(path) or {}
            if str(fields.get('lap')) != str(number) or fields.get('verdict') not in VERDICTS:
                raise CheckError('Review lap filename and metadata differ: ' + path)
            rows.append((number, path))
    return sorted(rows)

QUOTED LINES 1029-1104
def _split_declarations(src):
    """Committed, owner-bound partitions; amendments may extend allocations, not reset history."""
    parents, members = {}, {}
    paths = set(src.list(SPLIT_ROOT, '.json'))
    if _git_ok(src.root, 'rev-parse', '--verify', src.ref or 'HEAD'):
        history = {p for p in _git(src.root, 'log', '--format=', '--name-only', src.ref or 'HEAD', '--', SPLIT_ROOT)
                   if p.startswith(SPLIT_ROOT) and p.endswith('.json')}
        if history - paths:
            raise CheckError('Missing active split declaration; deleting it cannot restore unsplit admission')
    for path in sorted(paths):
        d, sha = _saved_review_json(src, path)
        keys = {'version', 'parent', 'type', 'completed_parent_laps', 'parent_limit',
                'history', 'children', 'decision', 'scope', 'acceptances'}
        if (not isinstance(d, dict) or set(d) != keys or type(d['version']) is not int or d['version'] != 1
                or not isinstance(d['parent'], str) or not SUBJECT_NAME.fullmatch(d['parent'])
                or d['parent'].split('/')[0] == 'splits' or path != SPLIT_ROOT + d['parent'] + '.json'
                or d['type'] not in ('change', 'document', 'brief set')
                or not _is_int(d['completed_parent_laps'], 0) or not _is_int(d['parent_limit'], 1)
                or not isinstance(d['children'], list) or len(d['children']) < 2):
            raise CheckError('Invalid review split declaration: ' + path)
        scope = d['scope']
        if (not isinstance(scope, dict) or set(scope) != {'base', 'source_ref'}
                or not isinstance(scope['base'], str) or not re.fullmatch(r'[0-9a-f]{40,64}', scope['base'])
                or (scope['source_ref'] is not None and (not isinstance(scope['source_ref'], str)
                    or not re.fullmatch(r'refs/heads/[A-Za-z0-9_/-]+', scope['source_ref'])))
                or not _git_ok(src.root, 'cat-file', '-e', scope['base'] + '^{commit}')):
            raise CheckError('Split needs its authoritative committed base and optional source branch')
        payload = {k:v for k,v in d.items() if k != 'decision'}
        _review_decision(src, d['decision'], 'amc-review-split', payload)
        laps = _subject_laps(src, d['parent'])
        if [n for n, _ in laps] != list(range(1, d['completed_parent_laps'] + 1)):
            raise CheckError('Split parent history changed or a direct parent lap was added')
        history = {name:hashlib.sha256(_review_bytes(src, name)).hexdigest() for _, name in laps}
        if d['history'] != history:
            raise CheckError('Split must preserve every parent lap and its exact history')
        carried = _open_findings_text(_saved_review_text(src, laps[-1][1]), laps[-1][1]) if laps else []
        if not isinstance(d['acceptances'], dict) or not set(d['acceptances']) <= {f[0] for f in carried}:
            raise CheckError('Invalid carried parent acceptances')
        for fid, decision in d['acceptances'].items():
            _review_decision(src, decision, 'amc-review-finding', {'subject':d['parent'], 'id':fid, 'action':'accept'})
        old_outcomes = REVIEW_ROOT + d['parent'] + '/settlements.json'
        if src.exists(old_outcomes):
            outcomes, _ = _saved_review_json(src, old_outcomes)
            accepted = {f['id']:f['decision'] for f in outcomes.get('findings', []) if f.get('status') == 'accepted'}
            if any(d['acceptances'].get(fid) != decision for fid,decision in accepted.items() if fid in {f[0] for f in carried}):
                raise CheckError('Split dropped an existing parent acceptance')
        owned, cross, total = [], 0, 0
        for c in d['children']:
            if (not isinstance(c, dict) or set(c) != {'subject', 'type', 'cross_part', 'starting_lap', 'allocation', 'owned_finding_ids'}
                    or not isinstance(c['subject'], str) or not SUBJECT_NAME.fullmatch(c['subject'])
                    or c['subject'].split('/')[0] == 'splits' or c['subject'] == d['parent']
                    or c['type'] != d['type'] or type(c['cross_part']) is not bool
                    or not _is_int(c['starting_lap'], 1) or c['starting_lap'] != d['completed_parent_laps'] + 1
                    or not _is_int(c['allocation'], 1) or not isinstance(c['owned_finding_ids'], list)
                    or any(not isinstance(fid, str) for fid in c['owned_finding_ids'])):
                raise CheckError('Invalid split child or effective starting lap')
            if c['subject'] in members:
                raise CheckError('Review child has more than one declaration/owner')
            members[c['subject']] = {'parent':d['parent'], 'child':c, 'sha256':sha}
            owned.extend(c['owned_finding_ids']);cross += c['cross_part'];total += c['allocation']
        if (cross != 1 or sorted(owned) != sorted(f[0] for f in carried)
                or len(set(owned)) != len(owned) or total > d['parent_limit'] - len(laps)):
            raise CheckError('Split needs one cross-part review, one owner per finding and bounded allocations')
        # Check all earlier declarations, so an intervening commit cannot hide a reset.
        versions = _git(src.root, 'log', '--format=%H', src.ref or 'HEAD', '--', path)
        for revision in versions[1:]:
            old, _ = _saved_review_json(Source(src.root, revision), path)
            topology = lambda x: ({k:v for k,v in x.items() if k not in ('decision', 'parent_limit', 'children')},
                                  [{k:v for k,v in c.items() if k != 'allocation'} for c in x['children']])
            if (topology(old) != topology(d) or d['parent_limit'] < old['parent_limit']
                    or any(n['allocation'] < o['allocation'] for o,n in zip(old['children'], d['children']))):
                raise CheckError('Split amendment cannot reset subjects, findings, history or allocations')
        parents[d['parent']] = d
    if set(parents) & set(members):
        raise CheckError('Nested review splits are unsupported; preserve the existing declared partition')
    return parents, members

QUOTED LINES 1107-1114
def _split_file_bytes(src, name):
    if not isinstance(name, str) or Path(name).is_absolute() or '..' in Path(name).parts:
        raise CheckError('Invalid checked scope path')
    if not (src.root/name).resolve().is_relative_to(src.root.resolve()):
        raise CheckError('Checked scope escapes its project')
    if not src.exists(name):
        return None
    return (src.root/name).read_bytes() if src.ref is None else _git_run(src.root, ['show', f'{src.ref}:{name}'], text=False).stdout

QUOTED LINES 1117-1191
def _split_requirements(src, declaration, extra_ref=None):
    """Derive checks and the entire affected scope from the original parent, not a receipt's subset."""
    scope = declaration['scope'];current = Source(src.root, scope['source_ref']) if scope['source_ref'] else src
    sources = [Source(src.root, scope['base']), current]
    if extra_ref:sources.append(Source(src.root, extra_ref))
    parent, kind = declaration['parent'], declaration['type']
    phase = re.fullmatch(r'phase-([1-9][0-9]*)/(.+)', parent)
    commands, paths, patterns, documents = set(), {'docs/spec.md'}, set(), set()
    for source in sources:
        if not source.exists('docs/spec.md'):
            raise CheckError('Missing authoritative spec; required checks are unknown')
        try:
            spec = parse_frontmatter_text(source.read('docs/spec.md'), 'docs/spec.md')
        except CheckError as error:
            raise CheckError('Malformed authoritative spec: ' + str(error)) from error
        if spec.get('type') != 'spec' or check_fields('docs/spec.md', spec, {}):
            raise CheckError('Invalid authoritative spec fields; required checks are unknown')
        checks = spec.get('checks' if kind == 'change' else 'doc_checks', [])
        if (not isinstance(checks, list) or (kind == 'change' and not checks)
                or any(not isinstance(c, str) or not c.strip() for c in checks)):
            raise CheckError('Invalid authoritative project checks')
        commands.update(checks)
        if kind == 'change':
            if not phase or not re.fullmatch(r'wave-[1-9][0-9]*/[A-Za-z0-9_-]+', phase[2]):
                raise CheckError('Change split requires its canonical phase/wave/brief parent')
            brief = 'docs/' + parent + '.md';fields = source.frontmatter(brief) or {}
            files, test = fields.get('files'), fields.get('test')
            if not isinstance(files, list) or not files or not isinstance(test, str) or not test.strip():
                raise CheckError('Change split is missing its authoritative brief/test/scope')
            if any(not isinstance(n, str) or Path(n).is_absolute() or '..' in Path(n).parts for n in files):
                raise CheckError('Invalid authoritative brief scope')
            patterns.update(files);paths.add(brief)
            commands.update([test, f"<check> diff {brief} --base {scope['base']}"])
        else:
            if kind == 'brief set' and phase and phase[2] == 'briefs':
                documents.update(n for n in source.list('docs/phase-' + phase[1])
                                 if re.fullmatch(r'docs/phase-' + phase[1] + r'/wave-[1-9][0-9]*/[^/]+\.md', n))
            elif kind == 'document' and parent in ('spec', 'spec/risks'):
                documents.add('docs/spec.md' if parent == 'spec' else 'docs/risks.md')
            elif kind == 'document' and phase and phase[2] in ('plan', 'risks', 'closeout', 'spec-change'):
                documents.add('docs/supporting/phase-' + phase[1] + '-spec-change.md'
                              if phase[2] == 'spec-change' else 'docs/' + parent + '.md')
            else:
                raise CheckError('Document split requires an authoritative canonical parent scope')
            if parent == 'spec' and source.exists('docs/GLOSSARY.md'):
                documents.add('docs/GLOSSARY.md')
            if phase and phase[2] == 'plan':
                proposal = 'docs/supporting/phase-' + phase[1] + '-spec-change.md'
                if source.exists(proposal):documents.add(proposal)
            paths.update(documents)
        if source.exists('docs/GLOSSARY.md'):paths.add('docs/GLOSSARY.md')
    if phase:paths.add('docs/phase-' + phase[1] + '/plan.md')
    if kind != 'change':
        if not documents:raise CheckError('Document/brief-set split has no reviewed documents')
        commands.update('<check> frontmatter ' + name for name in documents)
        commands.add('<check> caps docs')
    if patterns:
        names = set()
        for source in sources:
            names.update(_git(src.root, 'ls-tree', '-r', '--name-only', source.ref or 'HEAD'))
        if current.ref is None:
            entries = _git_run(src.root, ['status', '--porcelain', '-z', '--untracked-files=all'], text=False).stdout.decode().split('\0')
            i = 0
            while i < len(entries):
                entry = entries[i];i += 1
                if not entry:continue
                names.add(entry[3:])
                if entry[0] in 'RC' and i < len(entries):names.add(entries[i]);i += 1
        paths.update(n for n in names if _allowed(n, patterns))
        paths.update(n for n in patterns if not n.endswith('/') and not any(c in n for c in '*?['))
    # Keep explicit missing/deleted subject files; optional plan context is present when applicable.
    optional = {'docs/phase-' + phase[1] + '/plan.md'} if phase else set()
    if kind != 'change':optional -= documents
    paths -= {n for n in optional if not any(source.exists(n) for source in sources)}
    return current, paths, commands

QUOTED LINES 1194-1202
def _split_source_revision(src, declaration, revision=None):
    if revision is not None and (not isinstance(revision, str) or not re.fullmatch(r'[0-9a-f]{40,64}', revision)
            or not _git_ok(src.root, 'cat-file', '-e', revision + '^{commit}')):
        raise CheckError('Invalid admitted review source revision')
    current, paths, _ = _split_requirements(src, declaration, revision)
    revision = revision or _git(src.root, 'rev-parse', '--verify', current.ref or 'HEAD')[0]
    if any(_split_file_bytes(current, n) != _split_file_bytes(Source(src.root, revision), n) for n in paths):
        raise CheckError('Review source changed or is uncommitted; prepare a new admitted snapshot')
    return revision

QUOTED LINES 1205-1228
def _split_checked_fix(src, declaration, item):
    try:
        checks = json.loads(_bound_review_record(src, item['checks']))
    except ValueError as error:
        raise CheckError('Invalid checked-fix JSON') from error
    commit = item['fix_commit']
    if not isinstance(commit, str) or not re.fullmatch(r'[0-9a-f]{40,64}', commit):
        raise CheckError('Invalid checked fix commit')
    current, paths, required = _split_requirements(src, declaration, commit)
    if (not isinstance(checks, dict)
            or commit not in _git(src.root, 'log', '--format=%H', current.ref or 'HEAD')
            or checks.get('checked_commit') != commit or checks.get('result') != 'pass'
            or not isinstance(checks.get('commands'), list) or not checks['commands']
            or any(not isinstance(c, dict) or not isinstance(c.get('command'), str) or not c['command'].strip()
                   or type(c.get('exit_code')) is not int or c['exit_code'] != 0 for c in checks['commands'])
            or not isinstance(checks.get('files'), dict) or set(checks['files']) != paths):
        raise CheckError('Checked fix lacks passing checks and the complete authoritative affected scope')
    if not required <= {c['command'] for c in checks['commands']}:
        raise CheckError('Checked fix omitted required project/brief/document checks')
    for name, sha in checks['files'].items():
        for source in (current, Source(src.root, commit)):
            raw = _split_file_bytes(source, name)
            if (hashlib.sha256(raw).hexdigest() if raw is not None else None) != sha:
                raise CheckError('Checked fix evidence is stale')

QUOTED LINES 1231-1285
def _split_settlements(src, declaration, child, last, findings, exhausted):
    subject = child['subject']
    path = REVIEW_ROOT + subject + '/settlements.json'
    outcomes, revisions = {}, set()
    if src.exists(path):
        data, _ = _saved_review_json(src, path)
        if (not isinstance(data, dict) or set(data) not in ({'subject', 'findings'}, {'subject', 'findings', 'revisions'})
                or data['subject'] != subject or not isinstance(data['findings'], list)
                or not isinstance(data.get('revisions', []), list)):
            raise CheckError('Invalid split finding settlements')
        for item in data['findings']:
            if not isinstance(item, dict) or not isinstance(item.get('id'), str) or item['id'] in outcomes:
                raise CheckError('Duplicate or invalid finding settlement')
            outcomes[item['id']] = item
        for item in data.get('revisions', []):
            if (not isinstance(item, dict) or item.get('id') in outcomes
                    or not isinstance(item.get('id'), str) or not item['id'].startswith('checker-')
                    or item.get('status') != 'fixed'):
                raise CheckError('Invalid checker-note revision receipt')
            hashes = {_split_review_hash(src, path) for _,path in _subject_laps(src, subject)}
            if item.get('review_sha256') not in hashes:
                raise CheckError('Checker-note fix is not bound to this child review history')
            if item['review_sha256'] != _split_review_hash(src, last):
                fields = src.frontmatter(last) or {};reviewed = fields.get('review_source') or fields.get('reviewed_head') or fields.get('reviewed')
                if (isinstance(reviewed, str) and re.fullmatch(r'[0-9a-f]{40,64}', reviewed)
                        and item.get('fix_commit') in _git(src.root, 'log', '--format=%H', reviewed)):
                    continue  # A subsequent review actually covered this revision.
            outcomes[item['id']] = item;revisions.add(item['id'])
            findings = [*findings, (item['id'], 'MINOR', 'Checker-note-only revision')]
    pending, disclosures, accepted, due = [], [], [], False
    for fid, severity, text in findings:
        item = outcomes.get(fid)
        if fid in child['owned_finding_ids'] and fid in declaration['acceptances']:
            accepted.append(fid);continue  # Original parent decision was validated under its original subject.
        if item and item.get('status') == 'accepted':
            if set(item) != {'id', 'status', 'decision'}:
                raise CheckError('Invalid accepted finding receipt')
            _review_decision(src, item['decision'], 'amc-review-finding',
                             {'subject':subject, 'id':fid, 'action':'accept'})
            accepted.append(fid);continue
        if item and item.get('status') == 'fixed':
            if set(item) != {'id', 'status', 'review_sha256', 'fix_commit', 'checks', 'decision'}:
                raise CheckError('Invalid checked fix receipt')
            # A later NOT RESOLVED reply invalidates an older checked-fix assertion.
            if item['review_sha256'] == _split_review_hash(src, last) or fid in revisions:
                _split_checked_fix(src, declaration, item);commit = item['fix_commit']
                if severity == 'BLOCKING' and exhausted:
                    _review_decision(src, item['decision'], 'amc-review-finding',
                                     {'subject':subject, 'id':fid, 'action':'apply-fix', 'fix_commit':commit})
                disclosures.append({'id':fid, 'fix_commit':commit, 'checks':item['checks'],
                                    'coverage':'not re-reviewed: lap limit reached' if exhausted else 'not re-reviewed: follow-up due'})
                if exhausted:continue
                due = True
        pending.append({'id':fid, 'severity':severity, 'text':text})
    return pending, disclosures, accepted, due

QUOTED LINES 1288-1321
def _split_status(src, parents, members):
    result = {}
    for parent, d in parents.items():
        rows = {c['subject']:_split_child_laps(src, c['subject']) for c in d['children']}
        shared = d['parent_limit'] - d['completed_parent_laps'] - sum(map(len, rows.values()))
        if shared < 0:
            raise CheckError('Split parent shared budget exceeded')
        children = {}
        for c in d['children']:
            subject = c['subject'];laps = rows[subject];remaining = c['allocation'] - len(laps)
            if remaining < 0 or [n for n,_ in laps] != list(range(c['starting_lap'], c['starting_lap'] + len(laps))):
                raise CheckError('Split child exceeded its allocation or reset/skipped effective laps')
            findings = _open_findings_text(_saved_review_text(src, laps[-1][1]), laps[-1][1]) if laps else []
            pending, disclosed, accepted, due = _split_settlements(src, d, c, laps[-1][1], findings,
                                                                 remaining == 0 or shared == 0) if laps else ([], [], [], False)
            verdict = (src.frontmatter(laps[-1][1]) or {}).get('verdict') if laps else None
            gate = bool(laps) and not pending and not due and (verdict == 'ready' or bool(disclosed or accepted))
            children[subject] = {'laps':laps[-1][0] if laps else None, 'last_effective_lap':laps[-1][0] if laps else None,
                'completed_child_laps':len(laps), 'allocation':c['allocation'], 'child_remaining':remaining,
                'shared_parent_remaining':shared, 'verdict':verdict,
                'review_sha256':_split_review_hash(src, laps[-1][1]) if laps else None,
                'gate_complete':gate, 'follow_up_due':due, 'open_findings':pending,
                'accepted_findings':accepted, 'not_re_reviewed':disclosed, 'cross_part':c['cross_part']}
        gate = all(c['gate_complete'] for c in children.values())
        minor_only = all((c['gate_complete'] or c['open_findings']) and not c['follow_up_due'] and
                         all(f['severity']=='MINOR' for f in c['open_findings']) for c in children.values())
        old = _subject_laps(src, parent)
        history = {'laps':len(old), 'verdict':(src.frontmatter(old[-1][1]) or {}).get('verdict') if old else None}
        result[parent] = {**history, 'status':'split', 'history':history, 'shared_parent_remaining':shared,
                          'children':children, 'gate_complete':gate,
                          'aggregate_verdict':'ready' if gate else ('ready with edits' if minor_only else 'not ready'),
                          'not_re_reviewed':[dict(item, subject=s) for s,c in children.items() for item in c['not_re_reviewed']]}
        result.update(children)
    return result

QUOTED LINES 1324-1343
def review_admission(root, subject, lap):
    """Both hosts call this before dispatch; cmd_review calls it again before recording."""
    if not isinstance(subject, str) or not SUBJECT_NAME.fullmatch(subject) or not _is_int(lap, 1):
        raise CheckError('Invalid review subject/effective lap')
    src = Source(root);parents, members = _split_declarations(src)
    if subject in parents:
        raise CheckError('Split parent cannot dispatch or record another direct review lap')
    if subject not in members:
        return {'subject':subject, 'lap':lap}
    split = members[subject];c = split['child'];status = _split_status(src, parents, members)[subject]
    if (lap != c['starting_lap'] + status['completed_child_laps']
            or status['child_remaining'] <= 0 or status['shared_parent_remaining'] <= 0):
        raise CheckError('Split review is outside its next effective lap or remaining allocation')
    previous_subject = subject if status['completed_child_laps'] else split['parent']
    previous = str((Path(root)/REVIEW_ROOT/previous_subject/f'lap-{lap-1}.md').resolve()) if lap > 1 else None
    source_revision = _split_source_revision(src, parents[split['parent']])
    return {**status, 'subject':subject, 'lap':lap, 'split':split, 'previous':previous,
            'review_scope':{'subject':subject, 'lap':lap, 'limit':c['starting_lap']+c['allocation']-1,
                            'split':{'parent':split['parent'], 'sha256':split['sha256']},
                            'source_revision':source_revision}}

QUOTED LINES 1667-1667
RUN_STATE = re.compile(r"building|gate|lap-[1-9]\d*|fixing|merged")

QUOTED LINES 1701-1701
STAGE_NAMES = ("intake", "spec", "plan", "briefs", "build", "merge")

QUOTED LINES 1771-1784
    p = sub.add_parser("review")
    p.add_argument("reply")
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--lap", required=True, type=int)
    p.add_argument("--phase", type=int)
    p.add_argument("--previous", help="the previous lap file (required from lap 2)")
    p.add_argument("--meta", required=True,
                   help="the lap's metadata JSON: provider, model, effort, session_id (RULE-31)")
    p.add_argument("--reviewer", choices=REVIEWERS, help="checked against the metadata's provider")
    p.add_argument("--reviewer-session", help="checked against the metadata's session_id")
    p.add_argument("--codex-session", help="the same check, as earlier releases spelled it")
    p.add_argument("--reviewed", help="the commit reviewed")

QUOTED LINES 1830-1847
    host_commands = _hook("register")(sub) if _hook("register") else {}
    args = parser.parse_args(argv)
    commands = {"frontmatter": cmd_frontmatter, "caps": cmd_caps, "diff": cmd_diff,
                "review": cmd_review, "review-admit": cmd_review_admit, "status": cmd_status, "settings": cmd_settings,
                "approve": cmd_approve, "stage": cmd_stage, "mark": cmd_mark, "lock": cmd_lock,
                "snapshot": cmd_snapshot, "stray": cmd_stray, "temp": cmd_temp,
                "decision": cmd_decision, "issues": cmd_issues, **host_commands}
    try:
        problems = commands[args.command](args)
    except CheckError as e:
        problems = [str(e)]
    except Reported:
        return 1
    for problem in problems:
        print(f"FAIL {problem}")
    if not problems and args.command in ("frontmatter", "caps", "diff", "snapshot", "stray", "issues"):
        print("ok")
    return 1 if problems else 0

OMITTED UNCHANGED RANGES
[
  {
    "first": 1,
    "last": 1,
    "bytes": 23,
    "sha256": "d682cbdb4c8b07518bf486c58990fc391783aa20a916bfb27ad211eb1d5c3642"
  },
  {
    "first": 60,
    "last": 60,
    "bytes": 1,
    "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"
  },
  {
    "first": 66,
    "last": 67,
    "bytes": 99,
    "sha256": "522d149a9de0370d7c7a90c80ddb18ab866edd965d666fa119bf0ecd53d35fcb"
  },
  {
    "first": 89,
    "last": 90,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 93,
    "last": 94,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 103,
    "last": 104,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 123,
    "last": 124,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 127,
    "last": 128,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 135,
    "last": 147,
    "bytes": 359,
    "sha256": "3c135c55f30af5a96807a21fae57f4b08a93c0d35ebf4479267ed6a833a1690f"
  },
  {
    "first": 150,
    "last": 236,
    "bytes": 4459,
    "sha256": "d194af14a9a5925337bb0d2f96dc71d3c9dfb2176e962ce464e6766046f13d4b"
  },
  {
    "first": 255,
    "last": 256,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 260,
    "last": 261,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 284,
    "last": 285,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 316,
    "last": 340,
    "bytes": 815,
    "sha256": "35b7fd1e7f34829c760f088546eef0e24fd9c82e3caf824cd71d86dddcc1555f"
  },
  {
    "first": 346,
    "last": 360,
    "bytes": 564,
    "sha256": "457e0aaa079e17be0879c1519935a4c786ed4c86b7b61c1814fa95083db0234b"
  },
  {
    "first": 365,
    "last": 405,
    "bytes": 1480,
    "sha256": "c3ace9ea0e75f89bc6112bf5527aafd375232bd33d7b3ac33e08e5234678e330"
  },
  {
    "first": 409,
    "last": 520,
    "bytes": 5786,
    "sha256": "0fdf19a8a0535529df84a0e73b137dd87cba58282a99e9f5848d6fc90c9d1641"
  },
  {
    "first": 544,
    "last": 545,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 547,
    "last": 548,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 556,
    "last": 557,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 572,
    "last": 573,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 604,
    "last": 605,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 645,
    "last": 646,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 650,
    "last": 651,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 668,
    "last": 669,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 686,
    "last": 687,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 689,
    "last": 690,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 734,
    "last": 735,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 766,
    "last": 767,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 807,
    "last": 808,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 885,
    "last": 886,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 917,
    "last": 918,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 921,
    "last": 922,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 926,
    "last": 927,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 943,
    "last": 944,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 953,
    "last": 954,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 959,
    "last": 960,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 974,
    "last": 975,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 987,
    "last": 988,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 998,
    "last": 999,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1014,
    "last": 1015,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1027,
    "last": 1028,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1105,
    "last": 1106,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1115,
    "last": 1116,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1192,
    "last": 1193,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1203,
    "last": 1204,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1229,
    "last": 1230,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1286,
    "last": 1287,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1322,
    "last": 1323,
    "bytes": 2,
    "sha256": "75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"
  },
  {
    "first": 1344,
    "last": 1666,
    "bytes": 13961,
    "sha256": "58fbeb76ce5b3cdeaa759e0b2da7449fd559adde2f0f44fc782c35735792dc51"
  },
  {
    "first": 1668,
    "last": 1700,
    "bytes": 1177,
    "sha256": "eb04c0157a447f95a3fa2c1b741d476a628c544de52bfefd4bfceb0f091de9f5"
  },
  {
    "first": 1702,
    "last": 1770,
    "bytes": 2776,
    "sha256": "c0b113c93c9d6550afdfa19b1d175763937f5a97ce2651eef10c77bfdef90078"
  },
  {
    "first": 1785,
    "last": 1829,
    "bytes": 2260,
    "sha256": "c1ccfdbac3e01d8647f89dcc506ebb8ff385bb437a0c5d250b47510400d091b8"
  },
  {
    "first": 1848,
    "last": 1851,
    "bytes": 50,
    "sha256": "111a36fd5e81f0ca7cc32ce5fac22e29ca7bfcb9266bd53aec97a4ce4a37f9d9"
  }
]
