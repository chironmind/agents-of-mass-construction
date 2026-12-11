#!/usr/bin/env python3
"""Durable project-local working evidence; run 5 report sections 1-2."""
import argparse
import datetime
import json
import os
from pathlib import Path
import re
import tempfile
import uuid

from amc_state import atomic_json, common_dir, git, deliverable_id

IGNORE = '*\n!.gitignore\n!README.md\n'
README = '''---
type: log
summary: Private AMC working evidence; archive and verify before explicit end-of-run cleanup.
---

# AMC temporary working evidence

`amc/` contains prompts, snapshots, commit bodies, subprocess output and attempt manifests.
It is ignored by Git and remains here across interruption and fresh sessions. Concise
execution records under `docs/supporting/executions/` link to relevant attempts; commit
those records with the stage. Keep this README and .gitignore committed before work starts.

At the end of a run, copy the evidence to the private run archive, verify every file's
SHA-256, and record the archive path and manifest in committed supporting documentation.
Only then, with the user's cleanup authority and no active workers, remove the verified
temporary files. Never automatically remove failed/interrupted attempts. A fresh clone
needs the private archive restored to these paths for the complete raw record.

Raw logs can contain private input: do not commit them or load them indiscriminately into
model context. Reviewers execute in empty persistent directories outside Git, named in
their manifests; inputs and outputs are always stored here, not in those directories.
'''


def owner(root):
    """Main checkout, including when root is a linked brief worktree."""
    directory = common_dir(root)
    for line in git(root, 'worktree', 'list', '--porcelain').splitlines():
        if line.startswith('worktree '):
            candidate = Path(line[9:]).resolve()
            gd = Path(git(candidate, 'rev-parse', '--git-dir'))
            gd = (candidate / gd).resolve() if not gd.is_absolute() else gd.resolve()
            if gd == directory:
                return candidate
    raise ValueError('Cannot locate main checkout for durable evidence')


def inside(base, relative):
    base = Path(base).resolve()
    relative = Path(relative)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Evidence path must stay inside its owner directory')
    path = base
    for part in relative.parts:
        path /= part
        if path.is_symlink():
            raise ValueError('Evidence path must not traverse a symlink')
    if not path.resolve().is_relative_to(base):
        raise ValueError('Evidence path escapes its owner directory')
    return path


def initialize(root):
    home = owner(root)
    directory = inside(home, 'docs/supporting/temp')
    directory.mkdir(parents=True, exist_ok=True)
    changed = []
    for name, content in (('.gitignore', IGNORE), ('README.md', README)):
        path = inside(home, 'docs/supporting/temp/' + name)
        if path.exists() and path.read_text() != content:
            # Run 5's explicitly owner-directed relocation used the narrower self-ignore rule.
            if name != '.gitignore' or path.read_text() != '*\n':
                raise ValueError(f'Preserve existing evidence layout file and resolve it: {path}')
        if not path.exists() or path.read_text() != content:
            path.write_text(content)
            changed.append(str(path.relative_to(home)))
    return changed


def require_layout(root):
    home = owner(root)
    for name, text in (('.gitignore', IGNORE), ('README.md', README)):
        path = inside(home, 'docs/supporting/temp/' + name)
        if not path.is_file() or path.read_text() != text:
            raise ValueError('Initialize the evidence layout with amc_manage.py init before starting work')
    return home


def private_text(path, text):
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())


class Execution:
    def __init__(self, root, kind, label, public=True):
        self.owner = require_layout(root)
        if not re.fullmatch(r'[a-z][a-z0-9-]*', kind):
            raise ValueError('Invalid execution kind')
        slug = re.sub(r'[^a-zA-Z0-9_-]+', '-', label).strip('-')[:60] or kind
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S')
        self.id = f'{kind}-{slug}-{stamp}-{uuid.uuid4().hex[:12]}'
        base = inside(self.owner, 'docs/supporting/temp/amc')
        base.mkdir(mode=0o700, exist_ok=True)
        os.chmod(base, 0o700)
        self.path = inside(base, self.id)
        self.path.mkdir(mode=0o700)
        self.record = inside(self.owner, f'docs/supporting/executions/{self.id}.md') if public else None
        self.data = {'id': self.id, 'kind': kind, 'label': label, 'state': 'prepared',
                     'deliverable': deliverable_id(root),
                     'root': str(Path(root).resolve()), 'owner': str(self.owner),
                     'started_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                     'pid': os.getpid(), 'steps': []}
        self.update('prepared')

    def update(self, state, **fields):
        self.data.update(fields, state=state)
        atomic_json(self.path / 'manifest.json', self.data)
        if self.record:
            self.record.parent.mkdir(parents=True, exist_ok=True)
            relative = str(self.path.relative_to(self.owner))
            content = ('---\ntype: log\nsummary: AMC ' + self.data['kind'] + ' execution ' + state +
                       '.\nstatus: ' + state + '\n---\n\n' +
                       f'Attempt: `{self.id}`\n\nEvidence: `{relative}/manifest.json`\n\n' +
                       (f'Deliverable: `{self.data["deliverable"]}`\n\n' if self.data.get('deliverable') else '') +
                       'Resume: inspect the manifest and saved streams. A started attempt is not a completed review; '
                       'verify its recorded processes have stopped before retrying. Retain this attempt and allocate a new one.\n')
            if self.data.get('diagnostic'):
                content += '\nDiagnostic: ' + self.data['diagnostic'] + '\n'
            # Atomic public records, with safe fixed categories rather than provider text.
            fd, temporary = tempfile.mkstemp(prefix='.'+self.record.name+'-', dir=self.record.parent)
            try:
                with os.fdopen(fd,'w') as handle:
                    handle.write(content);handle.flush();os.fsync(handle.fileno())
                os.replace(temporary, self.record)
            finally:
                if os.path.exists(temporary):os.unlink(temporary)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='.')
    p.add_argument('--kind', default='scratch')
    p.add_argument('--label', required=True)
    args = p.parse_args()
    run = Execution(args.root, args.kind, args.label, public=False)
    print(run.path)


if __name__ == '__main__':
    main()
