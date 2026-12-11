"""Codex review provenance, session continuity and canonical ledger fields."""
import hashlib
import json
import re
from pathlib import Path

import amc_codex_review_policy as policy
from amc_core import CheckError, check as core


IDENTITY_FIELDS = ('provider', 'model', 'effort', 'session_id')


def immutable_review_text(path):
    """Return the reviewer-owned text after checking its hash and any owner appendix."""
    path = Path(path)
    data = path.read_bytes()
    sidecar = path.with_suffix('.meta.json')
    meta = json.loads(sidecar.read_text()) if sidecar.exists() or sidecar.is_symlink() else {}
    if 'selection' not in meta:
        return data.decode()
    length = meta.get('record_bytes')
    if (type(length) is not int or not 0 < length <= len(data)
            or meta.get('record_sha256') != hashlib.sha256(data[:length]).hexdigest()):
        raise CheckError('Completed review record changed after validation')
    appendix = data[length:].decode()
    if appendix and (not re.match(r'\n' + core.APPENDIX + r'\n', appendix)
            or any(line.startswith('# ') or (line.startswith('## ') and not re.fullmatch(core.APPENDIX, line))
                   for line in appendix.splitlines())):
        raise CheckError('Review appendix redefines a reviewer-owned section')
    return data[:length].decode()


def read_open_findings(path):
    immutable_review_text(path)
    return core.read_open_findings(path)


def validate_review_scope(meta, path, lap):
    scope = meta['review_scope']
    if (not isinstance(scope, dict) or not {'subject', 'lap', 'limit'} <= set(scope)
            or set(scope) - {'subject', 'lap', 'limit', 'deliverable'}
            or not isinstance(scope['subject'], str)
            or not re.fullmatch(r'[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*', scope['subject'])
            or type(scope['lap']) is not int or scope['lap'] < 1
            or type(scope['limit']) is not int or scope['limit'] < 1 or scope['lap'] != lap):
        raise CheckError('Invalid shared review subject/lap budget')
    resolved = Path(path).resolve()
    root, context = core.review_location(resolved)
    ledger = root.resolve() / context.paths['reviews']
    if resolved != ledger / scope['subject'] / f'lap-{lap}.md':
        raise CheckError('Review output must stay in the shared subject ledger')
    if not context.slug or scope.get('deliverable') != context.id:
        raise CheckError('Review scope must bind its deliverable')


def validate_review_session(meta, previous=None, out=None):
    """Validate a native checkpoint and, when recording a lap, its predecessor."""
    block = meta.get('review_session')
    if block is None:
        return
    required = {'version', 'segment_id', 'repository_id', 'subject', 'mode', 'native_turns',
                'packet_sha256', 'reply_sha256', 'head', 'baseline_head', 'binding_sha256',
                'history_sha256', 'retained_context', 'previous_record_sha256',
                'previous_packet_sha256', 'previous_reply_sha256', 'checkpoint_sha256'}
    if (not isinstance(block, dict) or set(block) != required
            or type(block['version']) is not int or block['version'] != 1):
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
            or not isinstance(meta.get('review_scope'), dict) or block['subject'] != meta['review_scope'].get('subject')
            or block['head'] != (meta.get('revisions') or {}).get('head')
            or block['mode'] not in ('baseline', 'continued')):
        raise CheckError('meta: invalid review session identity/scope')
    if previous is None:
        if out is not None and block['mode'] == 'continued':
            raise CheckError('Continued review requires the previous canonical lap')
        return

    path = Path(previous)
    sidecar = path.with_suffix('.meta.json')
    if not sidecar.exists() and not sidecar.is_symlink():
        fields = core.parse_frontmatter(path)
        if (block['mode'] != 'baseline'
                or any(block[k] is not None for k in ('previous_record_sha256', 'previous_packet_sha256', 'previous_reply_sha256'))
                or any(k in fields for k in ('bundle_hash', 'review_subject', 'review_route'))):
            raise CheckError('meta: missing prior metadata requires a fresh legacy baseline')
        prior = {}
    else:
        prior = json.loads(sidecar.read_text())
    if block['mode'] == 'continued':
        old = prior.get('review_session')
        if (not old or any(meta[k] != prior.get(k) for k in IDENTITY_FIELDS)
                or any(block[k] != old.get(k) for k in ('segment_id', 'repository_id', 'subject', 'baseline_head', 'binding_sha256'))
                or block['previous_record_sha256'] != hashlib.sha256(immutable_review_text(path).encode()).hexdigest()
                or block['previous_packet_sha256'] != old.get('packet_sha256')
                or block['previous_reply_sha256'] != old.get('reply_sha256')):
            raise CheckError('meta: continued review does not extend the previous validated lap')
    for candidate in path.parent.glob('lap-*.meta.json'):
        if out and candidate.resolve() == Path(out).with_suffix('.meta.json').resolve():
            continue
        saved = json.loads(candidate.read_text())
        if saved.get('session_id') == meta['session_id']:
            if set(turns) & set((saved.get('review_session') or {}).get('native_turns', [])):
                raise CheckError('meta: native review result was already recorded')
            if block['mode'] == 'baseline':
                raise CheckError('meta: replacement baseline must start a fresh native session')


def validate_metadata(meta):
    """Check host evidence before asking common to validate the four shared identity fields."""
    if not isinstance(meta, dict):
        raise CheckError('meta: must be a JSON object')
    identity = {key: meta.get(key) for key in IDENTITY_FIELDS}
    revisions = meta.get('revisions')
    if revisions is not None and not (isinstance(revisions, dict) and set(revisions) <= {'base', 'head'}):
        raise CheckError('meta: `revisions` must be an object with base and head')
    if 'selection' in meta:
        try:
            policy.validate_receipt(meta['selection'], identity['provider'])
        except (ValueError, TypeError, KeyError) as error:
            raise CheckError('meta: invalid review selection receipt') from error
        binding = meta.get('requested_binding')
        if binding != {'model': identity['model'], 'effort': identity['effort']}:
            raise CheckError('meta: actual reviewer does not match its requested binding')
        if not isinstance(meta.get('forbidden_sessions'), list) or identity['session_id'] in meta['forbidden_sessions']:
            raise CheckError('meta: reviewer independence is not established')
        config = meta.get('policy_config')
        selection = meta['selection']
        basis = selection['basis']
        if (not isinstance(config, dict) or (policy.CHOICE in basis) != (policy.CHOICE in config)
                or basis.get(policy.CHOICE) != config.get(policy.CHOICE)):
            raise CheckError('meta: review choice configuration differs from selection receipt')
        role = 'reviewer' if selection['route'] == 'preferred' else 'reviewer_fallback'
        if (not isinstance(config, dict) or meta.get('policy_config_hash') != policy.policy_hash(config)
                or config.get(policy.SETTING) != selection['basis']['policy'] or config.get(role) != binding
                or not isinstance(meta.get('usage_snapshot'), dict)):
            raise CheckError('meta: review policy configuration or usage evidence is missing/inconsistent')
    validate_review_session(meta)
    core.validate_meta(identity)


def frontmatter_fields(meta):
    """Codex-owned fields used to write and verify both new and historical laps."""
    fields = {'bundle_hash': meta['bundle_hash']}
    fields.update({'reviewed_' + key: value for key, value in (meta.get('revisions') or {}).items() if value})
    if meta.get('review_scope'):
        fields['review_subject'] = meta['review_scope']['subject']
        fields['review_lap_limit'] = str(meta['review_scope']['limit'])
    if meta.get('selection'):
        fields['preferred_reviewer'] = meta['selection']['basis']['preferred']
        fields['review_route'] = meta['selection']['route']
    return fields
