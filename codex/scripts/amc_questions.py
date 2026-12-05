"""One faithful decision contract for Codex transports.

Selection provenance is a relay assertion, never host permission authentication.
No semantic consent inference: conditions and conflicting selections remain free text.
"""
import copy
import hashlib
import json
import os
from pathlib import Path
import uuid

SOURCES = {'native-id', 'label-match', 'number-match', 'alias-match', 'free-text'}
CHOICE_SCHEMA = {
    'type': 'object', 'properties': {
        'id': {'type': 'string'}, 'label': {'type': 'string'},
        'description': {'type': 'string'}, 'aliases': {'type': 'array', 'items': {'type': 'string'}}},
    'required': ['id', 'label', 'description', 'aliases'], 'additionalProperties': False}


class Pending(RuntimeError):
    """A saved question needs an owner response before work can proceed."""


def normalized(value):
    if not isinstance(value, str):
        raise ValueError('An answer or choice must be text')
    return ' '.join(value.split()).casefold()


def choices(options):
    """Legacy strings keep their exact labels; only new callers declare aliases."""
    if not isinstance(options, list):
        raise ValueError('Choices must be an array')
    result, tokens = [], {}
    for position, item in enumerate(options, 1):
        if isinstance(item, str):
            item = {'id': f'option-{position}', 'label': item, 'description': '', 'aliases': []}
        if not isinstance(item, dict) or set(item) != {'id', 'label', 'description', 'aliases'}:
            raise ValueError('Each choice needs id, label, description and aliases')
        item = copy.deepcopy(item)
        if (not all(isinstance(item[k], str) for k in ('id', 'label', 'description'))
                or not normalized(item['id']) or not normalized(item['label'])
                or not isinstance(item['aliases'], list)):
            raise ValueError('Invalid choice fields')
        aliases = [normalized(a) for a in item['aliases']]
        if any(not a for a in aliases) or len(set(aliases)) != len(aliases):
            raise ValueError('Empty or duplicate choice aliases')
        if any(normalized(c['id']) == normalized(item['id']) for c in result):
            raise ValueError('Duplicate choice ID')
        for token in [normalized(item['id']), normalized(item['label']), *aliases]:
            if token in tokens and tokens[token] != item['id']:
                raise ValueError('Ambiguous choice ID, label or alias')
            tokens[token] = item['id']
        result.append(item)
    # Numbers are reserved for the corresponding displayed menu position.
    for number, item in enumerate(result, 1):
        if str(number) in tokens and tokens[str(number)] != item['id']:
            raise ValueError('Choice conflicts with a numbered menu position')
    return result


def execution_choices(local=True, stop=True):
    result = []
    if local:
        result.append({'id': 'approve-one-shot', 'label': 'Approve one shot',
                       'description': 'Run the stated phases and local merges without routine stops.',
                       'aliases': ['one-shot', 'one shot']})
    result.append({'id': 'keep-guided', 'label': 'Keep guided',
                   'description': 'Continue the current phase with configured approvals.',
                   'aliases': ['guided', 'configured approvals']})
    if stop:
        result.append({'id': 'stop', 'label': 'Stop',
                       'description': 'Leave the work saved without starting a stage.', 'aliases': []})
    return result


def scope(root, kind, question, context=None, inputs=None):
    """Bind the resolved deliverable; record-only commits do not alter authority."""
    root = Path(root).resolve()
    from amc_state import context as deliverable_context, decision_roots
    deliverable = deliverable_context(root, required=False)
    names = {'amc.json', 'amc-codex.json', 'docs/GLOSSARY.md'}
    if deliverable:
        names.update((deliverable.paths['spec'], deliverable.paths['intake']))
        base = root / deliverable.base
        names.update(str(p.relative_to(root)) for p in base.glob('phase-*/*.md'))
        names.update(str(p.relative_to(root)) for p in base.glob('phase-*/wave-*/*.md'))
    if inputs is None:
        # Native/legacy transports cannot name inputs. Bind the whole active project,
        # including ignored/untracked subjects, but never Git or transport/decision logs.
        from amc_state import git_process, settings
        excluded = (*sorted(decision_roots(root)), 'docs/supporting/executions/', 'docs/supporting/temp/')
        if settings(root)['exclude_archives']: excluded += ('archive/',)
        args = ['ls-files', '--cached', '--others', '-z',
                *('--exclude=/' + prefix for prefix in excluded), '--', '.',
                *(':(top,exclude)' + prefix.rstrip('/') for prefix in excluded)]
        result = git_process(root, args)
        if result.returncode:
            raise ValueError('Cannot bind question project scope: ' + result.stderr.decode(errors='replace'))
        for raw in result.stdout.split(b'\0'):
            if not raw: continue
            name = os.fsdecode(raw)
            if name.startswith(excluded): continue
            if (root / name).is_dir():
                raise ValueError('Opaque project directory requires explicit question input files: ' + name)
            names.add(name)
    else:
        if not isinstance(inputs, list):
            raise ValueError('Question inputs must be explicit project-relative file paths')
        for name in inputs:
            if (not isinstance(name, str) or not name or Path(name).is_absolute()
                    or '..' in Path(name).parts or (root / name).is_dir()):
                raise ValueError('Question input must name a project-relative file')
            names.add(str(Path(name)))
    sidecar = root / 'amc-codex.json'
    if not sidecar.resolve().is_relative_to(root):
        raise ValueError('Host settings path is outside the project')
    if sidecar.is_file():
        config = json.loads(sidecar.read_text())
        if not isinstance(config, dict) or not isinstance(config.get('grant') or {}, dict):
            raise ValueError('Host settings cannot bind a question scope')
        record = (config.get('grant') or {}).get('approval_record')
        if record:
            if not isinstance(record, str) or not any(record.startswith(p) for p in decision_roots(root)):
                raise ValueError('Grant record is outside the decision scope')
            if not (root / record).resolve().is_relative_to(root):
                raise ValueError('Grant record escapes the decision scope')
            names.add(record)
    documents = {}
    for name in sorted(names):
        path = root / name
        if not path.resolve().is_relative_to(root):
            raise ValueError('Question scope contains a path outside the project')
        documents[name] = None
        if path.is_file():
            digest = hashlib.sha256()
            with path.open('rb') as handle:
                for block in iter(lambda: handle.read(1024 * 1024), b''):
                    digest.update(block)
            documents[name] = digest.hexdigest()
    return {'deliverable': deliverable.id if deliverable else None,
            'spec_hash': documents[deliverable.paths['spec']] if deliverable else None, 'documents': documents,
            'requested_action': {'kind': kind, 'question': question, 'context': copy.deepcopy(context)}}


def pending(question, options, scope_value, kind='stage', ident=None, **fields):
    if not isinstance(question, str) or not question.strip():
        raise ValueError('A question must be nonempty text')
    if not isinstance(scope_value, dict):
        raise ValueError('Question scope must be an object')
    result = dict(fields, version=2, id=ident or str(uuid.uuid4()), kind=kind,
                  question=question, choices=choices(options), scope=copy.deepcopy(scope_value))
    result['options'] = [c['label'] for c in result['choices']]
    result.setdefault('numbered', False)
    validate_pending(result)
    return result


def validate_pending(value):
    if (not isinstance(value, dict) or not isinstance(value.get('id'), str)
            or not value['id'] or not isinstance(value.get('question'), str)):
        raise ValueError('Invalid pending question identity')
    if type(value.get('version', 1)) is not int or value.get('version', 1) not in (1, 2):
        raise ValueError('Unsupported question version')
    if value.get('version') == 2 and not isinstance(value.get('scope'), dict):
        raise ValueError('Version 2 question requires scope')
    selected = choices(value['choices'] if value.get('version') == 2 else value.get('options', []))
    if type(value.get('numbered', False)) is not bool:
        raise ValueError('Invalid menu provenance')
    return selected


def answer(question, raw, *, numbered=None):
    """Validate an envelope or exact raw text; never discard qualifiers."""
    offered = validate_pending(question)
    declared = None
    if isinstance(raw, dict):
        if set(raw) == {'id', 'answer'}:
            if raw['id'] != question['id']:
                raise ValueError('Answer belongs to another question')
        elif set(raw) == {'version', 'id', 'answer', 'selected_option_id', 'selection_source'}:
            if (type(raw['version']) is not int or raw['version'] != 2 or raw['id'] != question['id']
                    or not isinstance(raw['selection_source'], str) or raw['selection_source'] not in SOURCES):
                raise ValueError('Invalid answer version, identity or provenance')
            declared = raw
            if raw['selected_option_id'] is not None and raw['selected_option_id'] not in [c['id'] for c in offered]:
                raise ValueError('Unknown selected option ID')
        else:
            raise ValueError('Invalid answer envelope')
        text = raw['answer']
    else:
        text = raw
    if not isinstance(text, str) or not text.strip():
        raise ValueError('No answer supplied')
    token = normalized(text)
    selected, source = None, 'free-text'
    for position, item in enumerate(offered, 1):
        if token == normalized(item['label']):
            selected, source = item['id'], 'label-match'
        elif question.get('version') == 2 and (token == normalized(item['id']) or token in [normalized(a) for a in item['aliases']]):
            selected, source = item['id'], 'alias-match'
        elif question.get('version') == 2 and (question.get('numbered', False) if numbered is None else numbered) and token == str(position):
            selected, source = item['id'], 'number-match'
        if selected is not None:
            break
    if declared:
        # A supplied ID never overrides conditional/conflicting raw words.
        if declared['selected_option_id'] != selected:
            selected, source = None, 'free-text'
        elif selected is not None and declared['selection_source'] == 'native-id':
            source = 'native-id'
        elif declared['selection_source'] != source:
            raise ValueError('Selection provenance does not match the displayed question and raw answer')
    return {'version': 2, 'id': question['id'], 'answer': text,
            'selected_option_id': selected, 'selection_source': source}


def selected_label(question, envelope):
    return next((c['label'] for c in validate_pending(question)
                 if c['id'] == envelope['selected_option_id']), None)


def selected_value(question, envelope):
    """Internal controls use explicit IDs; legacy string callers use their stored label."""
    label = selected_label(question, envelope)
    return label if question.get('legacy_options') else envelope['selected_option_id']


def provenance(question, envelope, valid=True):
    return {'question_id': question['id'], 'kind': question.get('kind', 'stage'),
            'version': 2, 'choices': copy.deepcopy(validate_pending(question)),
            'scope': copy.deepcopy(question.get('scope')), 'scope_valid': valid,
            'selected_option_id': envelope['selected_option_id'] if valid else None,
            'selection_source': envelope['selection_source'] if valid else 'free-text',
            'question_reference': question.get('question_reference'),
            'legacy_question_id': (question.get('legacy_pending') or {}).get('id'),
            'numbered_menu_shown': question.get('numbered', False),
            'context': copy.deepcopy(question.get('context'))}
