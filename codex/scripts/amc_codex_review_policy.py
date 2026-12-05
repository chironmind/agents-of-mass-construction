"""Deterministic provider selection; native calls belong to host adapters."""
import hashlib
import json

SETTING = 'review_fallback'


def policy_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def select(preferred, policy, preferred_usage, fallback_usage, quota_refusal=False):
    if preferred not in ('claude', 'codex') or policy not in ('usage-only', 'never'):
        raise ValueError('Invalid review provider or fallback policy')
    if type(quota_refusal) is not bool:
        raise ValueError('Quota refusal must be an explicit boolean')
    for value in (preferred_usage, fallback_usage):
        if not isinstance(value, str) or not (value == 'ok' or value.startswith(('stop:', 'unknown '))):
            raise ValueError('Missing or invalid native usage admission')
    unavailable = quota_refusal or preferred_usage.startswith('stop:')
    fallback = 'codex' if preferred == 'claude' else 'claude'
    if not unavailable:
        return {'provider': preferred, 'route': 'preferred', 'reason': preferred_usage}
    reason = 'native quota refusal' if quota_refusal else preferred_usage
    if policy == 'never':
        return {'provider': None, 'route': 'stopped', 'reason': 'fallback disabled; ' + reason}
    if fallback_usage.startswith('stop:'):
        return {'provider': None, 'route': 'stopped', 'reason': reason + '; ' + fallback_usage}
    return {'provider': fallback, 'route': 'fallback', 'reason': reason}


def receipt(preferred, policy, preferred_usage, fallback_usage, quota_refusal=False):
    basis = {'preferred': preferred, 'policy': policy, 'preferred_usage': preferred_usage,
             'fallback_usage': fallback_usage, 'quota_refusal': quota_refusal}
    return {**select(**basis), 'basis': basis, 'policy_hash': policy_hash(basis)}


def validate_receipt(value, actual):
    if not isinstance(value, dict) or set(value) != {'provider','route','reason','basis','policy_hash'}:
        raise ValueError('Missing review selection receipt')
    if value != receipt(**value['basis']) or value['provider'] != actual:
        raise ValueError('Review provider differs from its admitted policy')
