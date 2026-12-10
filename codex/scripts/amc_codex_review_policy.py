"""Deterministic provider selection; native calls belong to host adapters."""
import hashlib
import json

SETTING = 'review_fallback'
CHOICE = 'codex_reviewer'
_UNSET = object()
ABSENT = 'configured-executable-absent'


def policy_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def select(preferred, policy, preferred_usage, fallback_usage, quota_refusal=False,
           codex_reviewer=_UNSET, cannot_run=_UNSET):
    if preferred not in ('claude', 'codex') or policy not in ('usage-only', 'never'):
        raise ValueError('Invalid review provider or fallback policy')
    if type(quota_refusal) is not bool:
        raise ValueError('Quota refusal must be an explicit boolean')
    modern = codex_reviewer is not _UNSET or cannot_run is not _UNSET
    if modern:
        if codex_reviewer not in ('fallback', 'always') or cannot_run not in (None, ABSENT):
            raise ValueError('Invalid or incomplete reviewer choice evidence')
        if codex_reviewer == 'always':
            if preferred != 'codex':
                raise ValueError('Direct Codex choice requires the Codex preference')
            if preferred_usage is not None or quota_refusal or cannot_run is not None:
                raise ValueError('Direct Codex choice cannot contain Claude admission or failure evidence')
        elif preferred != 'claude':
            raise ValueError('Codex fallback requires the Claude preference')
        elif preferred_usage is None or (cannot_run and (quota_refusal or
                (isinstance(preferred_usage, str) and preferred_usage.startswith('stop:')))):
            raise ValueError('Contradictory Claude admission or absence evidence')
    admissions = (fallback_usage,) if modern and codex_reviewer == 'always' else (preferred_usage, fallback_usage)
    for value in admissions:
        if not isinstance(value, str) or not (value == 'ok' or value.startswith(('stop:', 'unknown '))):
            raise ValueError('Missing or invalid native usage admission')
    if modern and codex_reviewer == 'always':
        if fallback_usage.startswith('stop:'):
            return {'provider': None, 'route': 'stopped', 'reason': 'setting: always; ' + fallback_usage}
        return {'provider': 'codex', 'route': 'configured', 'reason': 'setting: always'}
    absent = modern and cannot_run == ABSENT
    unavailable = quota_refusal or preferred_usage.startswith('stop:') or absent
    fallback = 'codex' if preferred == 'claude' else 'claude'
    if not unavailable:
        return {'provider': preferred, 'route': 'preferred', 'reason': preferred_usage}
    reason = ('Claude cannot run: configured executable absent' if absent else
              'native quota refusal' if quota_refusal else preferred_usage)
    if policy == 'never':
        return {'provider': None, 'route': 'stopped', 'reason': 'fallback disabled; ' + reason}
    if fallback_usage.startswith('stop:'):
        return {'provider': None, 'route': 'stopped', 'reason': reason + '; ' + fallback_usage}
    return {'provider': fallback, 'route': 'fallback', 'reason': reason}


def receipt(preferred, policy, preferred_usage, fallback_usage, quota_refusal=False,
            codex_reviewer=_UNSET, cannot_run=_UNSET):
    basis = {'preferred': preferred, 'policy': policy, 'preferred_usage': preferred_usage,
             'fallback_usage': fallback_usage, 'quota_refusal': quota_refusal}
    if codex_reviewer is not _UNSET: basis[CHOICE] = codex_reviewer
    if cannot_run is not _UNSET: basis['cannot_run'] = cannot_run
    return {**select(**basis), 'basis': basis, 'policy_hash': policy_hash(basis)}


def validate_receipt(value, actual):
    if not isinstance(value, dict) or set(value) != {'provider','route','reason','basis','policy_hash'}:
        raise ValueError('Missing review selection receipt')
    if value != receipt(**value['basis']) or value['provider'] != actual:
        raise ValueError('Review provider differs from its admitted policy')
