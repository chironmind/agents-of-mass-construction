---
type: supporting
summary: Complete unchanged admission interfaces and their constants used by RC-code; qualification generation remains the settled P2 implementation.
---

SOURCE codex/scripts/amc_review_budget.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 27cee5a60f90f7e6eb386d283ae21eaaa85472673b19126259a52390fa2b4b83; lines 1-103; excerpt SHA256 bca7cc8385525d88a33b4e1ec39a1f137bdc7b858a6a9d17328da371941843e9

"""Qualified complete-packet admission and finite native probes (RULE-3, RULE-12, RULE-21, RULE-32)."""
import hashlib
import fcntl
import json
from pathlib import Path
import shlex
import subprocess
import sys

from amc_evidence import Execution, inside, owner, private_text
from amc_paths import COMMON_ROOT, PLUGIN_ROOT
from amc_state import atomic_json, common_dir, git, settings

KEYS = {'version','model','context_window','visible_input_budget','output_reserve','host_reserve','safety_margin','count_mode'}
TRANSPORT_RESERVE = 12000
CASES = ('baseline','prose','code','hex','unicode','structured')


def digest(raw):return hashlib.sha256(raw).hexdigest()

def validate(value):
    if not isinstance(value,dict) or set(value)!=KEYS:
        raise ValueError('review_budget must contain exactly the supported profile fields')
    if value['version']!=1 or type(value['version']) is not int or value['count_mode']!='utf8-bytes-v1':
        raise ValueError('Unsupported review_budget profile version/count mode')
    if not isinstance(value['model'],str) or not value['model'].strip():
        raise ValueError('review_budget.model must be nonempty')
    amounts=('context_window','visible_input_budget','output_reserve','host_reserve','safety_margin')
    if any(type(value[k]) is not int or value[k]<=0 for k in amounts):
        raise ValueError('review_budget amounts must be positive integers')
    if sum(value[k] for k in amounts[1:])>value['context_window']:
        raise ValueError('review_budget visible/output/host/safety total exceeds context window')


def profile(root, provider, binding):
    if provider=='claude':
        result=dict(settings(root)['review_budget']);validate(result)
        if result['model']!=binding['model']:
            raise ValueError('Review profile model differs from the selected reviewer; configure and requalify')
        return result
    if provider!='codex':raise ValueError('Unsupported review-budget provider')
    from amc_review_codex import CONTEXT, RESERVES, MAX_PACKET_BYTES
    return {'version':1,'model':binding['model'],'context_window':CONTEXT,
        'visible_input_budget':CONTEXT-sum(RESERVES.values()),'output_reserve':RESERVES['output'],
        'host_reserve':RESERVES['host'],'safety_margin':RESERVES['safety'],
        'count_mode':'native-staged-v1','aggregate_byte_ceiling':MAX_PACKET_BYTES}


def serialize(provider, prompt, schema):
    if provider=='codex':
        from amc_review_codex import encoded
        return encoded(prompt,schema)
    # Includes all visible text/schema and JSON escaping, conservatively beyond CLI stdin/argv bytes.
    return json.dumps({'prompt':prompt,'schema':schema},ensure_ascii=False).encode()


def cli_version(provider, executable=None):
    try:result=subprocess.run([executable or provider,'--version'],capture_output=True,text=True,timeout=15,check=True)
    except (OSError,subprocess.SubprocessError) as error:
        raise ValueError('Native CLI version unavailable; review profile remains unqualified') from error
    value=result.stdout.strip()
    if not value or len(value)>512:raise ValueError('Missing or invalid native CLI version')
    return value


def binding_record(root, provider, binding, executable=None):
    from amc_package import identity
    return {'provider':provider,'binding':binding,'profile':profile(root,provider,binding),
        'cli_version':cli_version(provider,executable),'package_hash':identity(),
        'counter_method_version':2,'schema_sha256':digest((COMMON_ROOT/'schemas/review.schema.json').read_bytes())}


def receipt_path(root, binding):
    key=digest(json.dumps(binding,sort_keys=True).encode())
    return inside(owner(root),'docs/supporting/review-profiles/'+binding['provider']+'-'+key+'.json')


def qualified(root, binding, require_commit=True):
    path=receipt_path(root,binding)
    try:
        raw=path.read_bytes();relative=str(path.relative_to(owner(root)))
        if require_commit and git(owner(root),'show','HEAD:'+relative,check=False).encode()!=raw.rstrip(b'\n'):
            return None
        value=json.loads(raw)
        if not isinstance(value,dict) or value.get('state')!='qualified' or value.get('binding')!=binding or [p['case'] for p in value['probes']]!=list(CASES):
            return None
        for item in value['probes']:
            if (type(item['window']) is not int or item['window']<binding['profile']['context_window']
                    or type(item['visible_bytes']) is not int or not 0<item['visible_bytes']<=8192
                    or type(item['peak_input_tokens']) is not int or item['peak_input_tokens']<=0
                    or type(item['first_input_tokens']) is not int or not 0<item['first_input_tokens']<=item['peak_input_tokens']
                    or not isinstance(item['evidence'],dict) or not item['evidence']):return None
            for name,sha in item['evidence'].items():
                if digest(inside(owner(root),name).read_bytes())!=sha:return None
        return dict(value,receipt=relative,receipt_sha256=digest(raw))
    except (OSError,ValueError,KeyError,TypeError):return None


def qualification_command(root):
    return shlex.join(['python3',str(PLUGIN_ROOT/'scripts/amc_preflight.py'),'--review-budget','--root',str(owner(root))])


class BudgetError(ValueError):pass

SOURCE codex/scripts/amc_review_budget.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 27cee5a60f90f7e6eb386d283ae21eaaa85472673b19126259a52390fa2b4b83; lines 121-159; excerpt SHA256 4aff63e3c1ebc009981084be8fed01073bb64480c489a5e908e8a527680e983d

def admit(root, provider, binding, full, schema, inputs, execution, executable=None, sections=None):
    wire=serialize(provider,full,schema)
    private_text(execution.path/'serialized-packet.json',wire.decode())
    try:candidate=profile(root,provider,binding)
    except ValueError as error:
        execution.update('unqualified',diagnostic='Review profile unqualified',profile_detail='unsupported provider/model/profile',
            qualification_resume_command=qualification_command(root),packet_sha256=digest(wire))
        raise BudgetError('Review profile unqualified: unsupported provider/model/profile; configure then resume with '+qualification_command(root)) from error
    native=provider=='codex';total=len(wire)+(TRANSPORT_RESERVE if native else 0)
    limit=candidate['aggregate_byte_ceiling'] if native else candidate['visible_input_budget']
    contributors=[dict(i) for i in inputs]
    schema_bytes=len(json.dumps(schema,ensure_ascii=False).encode())
    sections=sections or {'instructions/schema':max(0,len(full.encode())-sum(i.get('visible_bytes',0) for i in inputs))+schema_bytes}
    contributors.extend({'source':k,'visible_bytes':v} for k,v in sections.items())
    contributors.append({'source':'JSON serialization overhead','visible_bytes':max(0,len(wire)-len(full.encode())-schema_bytes)})
    report={'provider':provider,'method':candidate['count_mode'],'method_version':1,'profile':candidate,
        'serialized_visible_bytes':len(wire),'transport_allowance':TRANSPORT_RESERVE if native else 0,
        'admission_total':total,'budget':limit,'required_reduction':max(0,total-limit),
        'packet_sha256':digest(wire),'largest_contributors':sorted(contributors,key=lambda i:i.get('visible_bytes',0),reverse=True)[:8],
        'qualification_resume_command':qualification_command(root),
        'limitation':'Byte estimates are conservative, not exact token counts. Native staged counters and exact aggregate guards remain authoritative.'}
    execution.update('prepared',review_budget=report)
    if total>limit:
        execution.update('refused',diagnostic='Review packet exceeds qualified budget',overflow_packet=report['packet_sha256'])
        raise BudgetError(f'Review packet exceeds budget: {total} > {limit}; reduce {total-limit} bytes through approved preparation/split; subject and lap unchanged')
    for path in (owner(root)/'docs/supporting/temp/amc').glob('review-*/manifest.json'):
        if path.parent==execution.path:continue
        previous=json.loads(path.read_text())
        if previous.get('overflow_packet')==report['packet_sha256']:
            execution.update('refused',diagnostic='Unchanged overflow packet requires new preparation')
            raise BudgetError('Unchanged overflow packet; prepare new complete evidence before retry')
    try:identity=binding_record(root,provider,binding,executable);receipt=qualified(root,identity)
    except (OSError,ValueError,subprocess.SubprocessError):receipt=None
    if receipt is None:
        execution.update('unqualified',diagnostic='Review profile unqualified')
        raise BudgetError('Review profile unqualified; resume with '+report['qualification_resume_command'])
    report.update(qualification={'path':receipt['receipt'],'sha256':receipt['receipt_sha256']},binding=identity)
    execution.update('prepared',review_budget=report)
    return report
