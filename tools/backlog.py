#!/usr/bin/env python3
"""The backlog check for AMC's own work (docs/BACKLOG.md). Standard library only.

    python3 tools/backlog.py check               validate every entry; exit 1 on any error
    python3 tools/backlog.py list [--all]        entries by priority (Now, Next, Later, Known gap)

The entry format is in AGENTS.md -> "## Backlog".
"""
import argparse
import re
import sys
from pathlib import Path

BACKLOG = 'docs/BACKLOG.md'
KNOWN_ISSUES = 'docs/KNOWN-ISSUES.md'
PRIORITIES = ('Now', 'Next', 'Later', 'Known gap')
STATUSES = ('open', 'paused', 'planned', 'approved', 'built', 'done', 'closed')
AREAS = ('common', 'claude', 'codex', 'shared', 'repo', 'charter')
FIELDS = ('Priority', 'Status', 'Date', 'Source', 'Area', 'Plan')
SUBSECTIONS = ('Your words', 'What is known', 'What is still missing')
WITH_PLAN = ('planned', 'approved', 'built', 'done')
ENTRY = re.compile(r'^## (B(\d+)) · (.+)$')


# ---------------------------------------------------------------- parsing

def without_fences(text):
    out, fence = [], False
    for line in text.split('\n'):
        if line.startswith('```'):
            fence = not fence
            out.append('')
        else:
            out.append('' if fence else line)
    return out


def holds_entries(text):
    return any(ENTRY.match(line) for line in without_fences(text))


class Entry:
    def __init__(self, bid, title, lines):
        self.id, self.num, self.title = bid, int(bid[1:]), title
        self.fields, self.sections = {}, {}
        section = None
        for line in lines:
            m = re.match(r'^### (.+)$', line)
            if m:
                section = m.group(1).strip()
                self.sections[section] = []
                continue
            if section is None:
                f = re.match(r'^- ([A-Za-z ]+): (.*)$', line)
                if f and f.group(1) in FIELDS:
                    self.fields[f.group(1)] = f.group(2).strip()
            else:
                self.sections[section].append(line)

    def get(self, name):
        return self.fields.get(name, '')

    def text(self, name):
        return '\n'.join(self.sections.get(name, []))

    def items(self, name):
        """The section's `- ` items, each with its indented continuation lines."""
        items = []
        for line in self.sections.get(name, []):
            if line.startswith('- '):
                items.append([line[2:]])
            elif items and line.startswith('  '):
                items[-1].append(line)
        return items

    def words(self):
        """(date, path, label, quote) per item; quote is None for `none recorded`."""
        out = []
        for item in self.items('Your words'):
            head = [p.strip() for p in item[0].split(' · ')]
            quote = ' '.join(re.sub(r'^\s*>\s?', '', l) for l in item[1:] if l.strip().startswith('>'))
            if head[0] == 'none recorded':
                out.append((None, None, ' · '.join(head[1:]), None))
            else:
                out.append((head[0], head[1] if len(head) > 1 else '', ' · '.join(head[2:]), quote))
        return out


def parse(text):
    lines = without_fences(text)
    entries, current = [], None
    for line in lines:
        m = ENTRY.match(line)
        if m:
            current = [m.group(1), m.group(3).strip(), []]
            entries.append(current)
        elif line.startswith('# ') or line.startswith('## '):
            current = None
        elif current:
            current[2].append(line)
    return [Entry(*e) for e in entries]


def load(root):
    path = Path(root) / BACKLOG
    if not path.exists():
        raise FileNotFoundError(f'{BACKLOG} not found under {root}')
    return parse(path.read_text())


# ---------------------------------------------------------------- check

def _collapse(s):
    return ' '.join(s.split())


def _inside(root, rel):
    if not rel or Path(rel).is_absolute():
        return None
    p = (Path(root) / rel).resolve()
    try:
        p.relative_to(Path(root).resolve())
    except ValueError:
        return None
    return p


def check(root, entries):
    errors, last = [], 0
    issues_path = Path(root) / KNOWN_ISSUES
    issues = issues_path.read_text() if issues_path.exists() else ''
    for e in entries:
        err = lambda msg, e=e: errors.append(f'{e.id}: {msg}')  # noqa: E731
        if e.num <= last:
            err('ids must increase and never repeat')
        last = max(last, e.num)
        for f in FIELDS:
            if f not in e.fields:
                err(f'{f} missing')
        p, s = e.get('Priority'), e.get('Status')
        if p not in PRIORITIES:
            err(f'priority {p!r}')
        if s not in STATUSES:
            err(f'status {s!r}')
        if e.get('Area') not in AREAS:
            err(f'area {e.get("Area")!r}')
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', e.get('Date')):
            err(f'date {e.get("Date")!r} is not YYYY-MM-DD')
        for part in e.get('Source').split('; '):
            src = part.split(' (')[0].strip()
            if not src or not ((Path(root) / src).exists() or Path(src).is_absolute() and Path(src).exists()):
                err(f'source {src!r} not found')
        plan = e.get('Plan')
        if s in WITH_PLAN and plan in ('', 'none'):
            err('plan required at this status')
        if plan not in ('', 'none') and not (Path(root) / plan).exists():
            err(f'plan {plan!r} not found')
        for name in SUBSECTIONS:
            if not e.text(name).strip():
                err(f'"{name}" is empty')
        _check_words(root, e, err)
        if p == 'Known gap' and not re.search(rf'\b{e.id}:', issues):
            err(f'no {KNOWN_ISSUES} line naming {e.id}:')
    return errors


def _check_words(root, e, err):
    words = e.words()
    if not words:
        err('"Your words" has no item')
    for date, path, label, quote in words:
        if date is None:
            continue
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', date):
            err(f'words date {date!r}')
        if not quote:
            err(f'words item {date} · {path} has no quote')
            continue
        cited = _inside(root, path)
        if cited is None:
            err(f'quote must cite a repo path, not {path!r}')
            continue
        if not cited.exists():
            err(f'quote cites {path}, which does not exist')
            continue
        text = cited.read_text()
        if holds_entries(text):
            err(f'quote cites {path}, which holds backlog entries')
        elif _collapse(quote) not in _collapse(text):
            err(f'quote not word for word in {path}: {quote[:60]!r}')


# ---------------------------------------------------------------- list

def cmd_list(root, entries, show_all):
    width = max((len(e.title) for e in entries), default=0)
    for p in PRIORITIES:
        chosen = [e for e in entries if e.get('Priority') == p and (show_all or e.get('Status') not in ('done', 'closed'))]
        if not chosen:
            continue
        print(p)
        for e in chosen:
            plan = e.get('Plan') or 'none'
            print(f'  {e.id:<4} {e.get("Status"):<9} {e.title:<{width}}  (plan: {plan})')
    return 0


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--root', default=str(Path(__file__).resolve().parent.parent), help='the repo root')
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('check')
    p = sub.add_parser('list')
    p.add_argument('--all', action='store_true')
    args = ap.parse_args(argv)
    root = args.root
    try:
        entries = load(root)
    except FileNotFoundError as x:
        print(x)
        return 2
    if args.cmd == 'check':
        errors = check(root, entries)
        for line in errors:
            print(line)
        print(f'{len(entries)} entries, {len(errors)} errors')
        return 1 if errors else 0
    return cmd_list(root, entries, args.all)


if __name__ == '__main__':
    sys.exit(main())
