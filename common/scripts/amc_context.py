"""Deliverable identities and fixed paths, using caller-supplied sources.

No host imports or settings reads: a source supplies exists/read (and optionally
read_bytes), so the CLI, imported checker and installed bundle share this resolver.
"""
from dataclasses import dataclass
import json
from pathlib import Path
import re

INDEX = 'docs/deliverables.md'
PROJECT_DECISIONS = 'docs/supporting/project-decisions'
ID = re.compile(r'd[0-9]{4,}')
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')


class ContextError(ValueError):
    pass


def safe_path(root, name):
    if not isinstance(name, str) or not name or Path(name).is_absolute() or '..' in Path(name).parts:
        raise ContextError('Expected a repository-relative deliverable path')
    root = Path(root).resolve()
    target = root / name
    if not target.resolve().is_relative_to(root):
        raise ContextError('Deliverable path escapes the repository: ' + name)
    return target


def parse_index(text):
    header = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', text, re.S)
    if not header:
        raise ContextError('Deliverable index needs type: deliverables and a summary')
    blocks = re.findall(r'^```amc-deliverables\r?\n(.*?)\r?\n```\s*$', text, re.S | re.M)
    if not blocks:
        raise ContextError('Deliverable index needs exactly one amc-deliverables block')
    try:
        return json.loads(blocks[0])
    except ValueError as error:
        raise ContextError('Invalid deliverable index JSON: ' + str(error)) from error


def render_index(value):
    text = ('---\ntype: deliverables\nsummary: Stable deliverable identities; completion is derived from main.\n---\n\n'
            '# Deliverables\n\n```amc-deliverables\n' + json.dumps(value, ensure_ascii=False, indent=2) + '\n```\n')
    return text


@dataclass(frozen=True)
class Context:
    id: str
    title: str
    slug: str

    @property
    def base(self):
        return f'docs/deliverables/{self.id}-{self.slug}'

    @property
    def paths(self):
        names = {'spec':'spec.md', 'risks':'risks.md', 'design':'design',
                 'intake':'supporting/intake.md', 'decisions':'supporting/decisions',
                 'gates':'supporting/gates', 'reviews':'supporting/reviews',
                 'issue_candidates':'supporting/issue-candidates.md', 'handoff':'supporting/handoff.md'}
        return {key:self.base + '/' + name for key, name in names.items()}

    def phase(self, number):
        if type(number) is not int or number < 1:
            raise ContextError('Phase must be a positive integer')
        return f'{self.base}/phase-{number}'

    def branch(self, number):
        self.phase(number)
        return f'amc/{self.id}/phase-{number}'

    @property
    def run_root(self):
        return 'amc-runs/' + self.id

    def as_dict(self):
        return {'id':self.id, 'title':self.title, 'slug':self.slug, 'base':self.base,
                'paths':self.paths, 'run_root':self.run_root}


def index(source):
    if not source.exists(INDEX):
        return None
    return parse_index(source.read(INDEX))


def contexts(source):
    value = index(source)
    if value is None:
        return []
    return [Context(entry['id'], entry['title'], entry['slug']) for entry in value['entries']]


def resolve(source, deliverable=None):
    all_contexts = contexts(source)
    if deliverable is None:
        return all_contexts[-1] if all_contexts else None
    for context in all_contexts:
        if context.id == deliverable:
            return context
    raise ContextError('Unknown deliverable: ' + str(deliverable))


def context_for_path(source, path):
    """Resolve historical decision/review provenance by its recorded path, not active ID."""
    for context in reversed(contexts(source)):
        if path.startswith(context.base + '/'):
            return context
    raise ContextError('Path does not belong to a known deliverable: ' + path)
