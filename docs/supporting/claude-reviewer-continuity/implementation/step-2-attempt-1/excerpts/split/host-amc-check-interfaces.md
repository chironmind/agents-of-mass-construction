EXCERPT common/scripts/amc_check.py at ef7094d7e19096a617dedae0861316272d0d2713; full source sha256 f291cbfff2e6d0f164abb9d611b5a08f04f6430c6e0002a5f802f2f520d69ace. Verbatim; original line numbers. The complete section 12 item 4 set is in RC2-code/transport.
QUOTED LINES 237-254 (_parse_list)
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
QUOTED LINES 257-259 (parse_frontmatter)
def parse_frontmatter(path):
    """Strict subset: `key: value` and `key: [a, b]` lines between two `---` lines."""
    return parse_frontmatter_text(Path(path).read_text(), path)
QUOTED LINES 262-283 (parse_frontmatter_text)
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
QUOTED LINES 736-765 (validate_meta)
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
QUOTED LINES 1739-1847 (main)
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
                   help="the lap's metadata JSON: provider, model, effort, session_id (RULE-31)")
    p.add_argument("--reviewer", choices=REVIEWERS, help="checked against the metadata's provider")
    p.add_argument("--reviewer-session", help="checked against the metadata's session_id")
    p.add_argument("--codex-session", help="the same check, as earlier releases spelled it")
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
    p.add_argument("--compact", action="store_true", help="the current stage, wave and record paths only")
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
