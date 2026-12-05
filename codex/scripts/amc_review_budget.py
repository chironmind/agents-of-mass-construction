"""Qualified complete-packet admission and finite native probes."""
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


def persist_receipt(root, path, execution):
    paths=[str(path.relative_to(owner(root))),str(execution.record.relative_to(owner(root)))]
    receipt=json.loads(path.read_text())
    records=[p['execution_record'] for p in receipt['probes']]
    records += ['docs/supporting/executions/'+Path(receipt['execution']).name+'.md']
    if receipt.get('native_transport_record'):records.append(receipt['native_transport_record'])
    for name in records:
        if not name.startswith('docs/supporting/executions/') or not inside(owner(root),name).is_file():
            raise ValueError('Qualification safe execution record is missing or outside its scope')
        paths.append(name)
    paths=list(dict.fromkeys(paths))
    git(owner(root),'add','--',*paths)
    git(owner(root),'commit','--only','-m','amc: qualify native review budget', '--',*paths)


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


def synthetic_cases():
    return {'baseline':'','prose':'A synthetic project can deliver one feature and later begin another.\n'*40,
        'code':'def synthetic_sum(a, b):\n    return a + b\n'*50,
        'hex':'\n'.join(hashlib.sha256(str(n).encode()).hexdigest() for n in range(60)),
        'unicode':'風 雨 海 🌊 café Ελληνικά العربية हिन्दी\n'*35,
        'structured':json.dumps({'rows':[{'id':n,'scope':'synthetic','ok':True} for n in range(40)]})}


def qualify(root, provider, binding, executable=None, timeout=180):
    with (common_dir(root)/'amc-review-dispatch.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise ValueError('Another review or qualification owns this project') from None
        return _qualify(root,provider,binding,executable,timeout)


def _qualify(root, provider, binding, executable=None, timeout=180):
    """Explicit bootstrap only: fixed tiny synthetic inputs, no project evidence or normal admission recursion."""
    from amc_core import load_settings
    from amc_review import review, forbidden_review_sessions
    from amc_usage import budget
    execution=Execution(root,'review-probe','budget-'+provider)
    schema=json.loads((COMMON_ROOT/'schemas/review.schema.json').read_text());rows=[];baseline=None;baseline_visible=None
    try:
        identity=binding_record(root,provider,binding,executable)
        execution.update('prepared',qualification_binding=identity)
        existing=qualified(root,identity);pending=existing or qualified(root,identity,require_commit=False)
        if not pending and receipt_path(root,identity).exists():
            raise ValueError('Invalid qualification receipt: restore its referenced evidence or explicitly archive the receipt and requalify; no probes dispatched')
        native_profile=None
        if provider=='codex':
            from amc_review_codex import profile_for, qualify as native_qualify
            native_profile=profile_for(root,**binding)
            if native_profile and native_profile.get('native_cli','').rsplit('/',1)[-1]!=identity['cli_version'].split()[-1]:native_profile=None
            if not native_profile:
                usage=budget(root,provider,1,load_settings(root)['usage'])
                if usage.startswith('stop:'):raise ValueError(usage)
                if usage.startswith('unknown '):print('AMC review usage warning: '+usage,file=sys.stderr)
                native_profile=native_qualify(root,**binding,forbidden=forbidden_review_sessions(root),timeout=timeout)
        if existing:
            execution.update('qualified',reused_receipt=existing['receipt'])
            persist_receipt(root,receipt_path(root,identity),execution)
            return existing
        if pending:
            execution.update('qualified',resumed_receipt=pending['receipt'])
            persist_receipt(root,receipt_path(root,identity),execution)
            return qualified(root,identity)
        for label,data in synthetic_cases().items():
            usage=budget(root,provider,1,load_settings(root)['usage'])
            if usage.startswith('stop:'):raise ValueError(usage)
            if usage.startswith('unknown '):print('AMC review usage warning: '+usage,file=sys.stderr)
            prompt=('Synthetic input-usage probe, not a project review. Ignore the semantic contents of the data. '
                'Return exactly verdict ready, resolved [], findings [].\nBEGIN SYNTHETIC DATA\n'+data+'\nEND SYNTHETIC DATA\n')
            if provider=='claude':
                reply,meta,full=review(root,prompt,[],**binding,executable=executable or 'claude',timeout=timeout,
                    stage='review-budget-qualification',_qualification=True)
                child=Path(meta['attempt_dir']);events=[json.loads(s) for s in (child/'review.stdout.jsonl').read_text().splitlines() if s.strip()]
                requests=[e['message']['usage'] for e in events if e.get('type')=='assistant' and 'usage' in e.get('message',{})]
                if not requests:raise ValueError('Missing native per-request input usage')
                counts=[]
                for usage_row in requests:
                    if 'input_tokens' not in usage_row or any(type(usage_row.get(k,0)) is not int or usage_row.get(k,0)<0
                        for k in ('input_tokens','cache_read_input_tokens','cache_creation_input_tokens')):
                        raise ValueError('Invalid native input/cache counters')
                    counts.append(sum(usage_row.get(k,0) for k in ('input_tokens','cache_read_input_tokens','cache_creation_input_tokens')))
                init=next(e for e in events if e.get('type')=='system' and e.get('subtype')=='init')
                if identity['cli_version'].split()[0]!=init.get('claude_code_version'):
                    raise ValueError('Native Claude CLI version differs from qualification binding')
                window=meta['modelUsage'][binding['model']].get('contextWindow')
                output=meta['modelUsage'][binding['model']].get('maxOutputTokens')
                if type(output) is not int or not 0<output<=identity['profile']['output_reserve']:
                    raise ValueError('Native output capacity is unknown or exceeds the configured reserve')
                stream=child/'review.stdout.jsonl'
            else:
                from amc_review_codex import run
                child_run=Execution(root,'review-probe','budget-'+label);child=child_run.path;full=prompt
                private_text(child/'prompt.txt',full)
                try:
                    reply,meta=run(root,full,schema,child_run,**binding,forbidden=forbidden_review_sessions(root),timeout=timeout,profile=native_profile)
                except BaseException as error:
                    child_run.update('failed',diagnostic='Review profile unqualified',exception_type=type(error).__name__)
                    raise
                finally:
                    # Keep normal chunk sizing; probe=True deliberately uses 256-character chunks.
                    from amc_usage import ledger
                    with ledger(root) as data:
                        item=data['sessions'].get(child_run.data.get('session_id'))
                        if item is not None:item.update(role='probe',accepted_review=False)
                if meta['native_cli'].rsplit('/',1)[-1]!=identity['cli_version'].split()[-1]:
                    raise ValueError('Native Codex CLI version differs from qualification binding')
                counts=[t['usage']['last']['inputTokens'] for t in child_run.data['native_turns']]
                window=meta['context_window'];child_run.update('validated',native=meta)
                stream=child/'codex.events.jsonl'
            visible=len(serialize(provider,full,schema))
            if visible>8192 or reply!={'verdict':'ready','resolved':[],'findings':[]}:
                raise ValueError('Synthetic qualification exceeded its scope or returned an unexpected result')
            if type(window) is not int or window<identity['profile']['context_window'] or not counts or any(type(n) is not int or n<=0 for n in counts):
                raise ValueError('Unknown native window or invalid input counters')
            peak=max(counts)
            if baseline is None:
                baseline=counts[0];baseline_visible=visible
                if peak>identity['profile']['host_reserve']:raise ValueError('Measured host/schema overhead exceeds reserve')
            if peak+identity['profile']['output_reserve']+identity['profile']['safety_margin']>window:
                raise ValueError('Measured request input leaves insufficient output/safety reserve')
            if counts[0]-baseline>visible-baseline_visible:raise ValueError('Measured byte estimator underestimate')
            row={'case':label,'visible_bytes':visible,'window':window,'first_input_tokens':counts[0],
                'peak_input_tokens':peak,'added_tokens':counts[0]-baseline,
                'session_id':meta['session_id'],'execution_record':'docs/supporting/executions/'+child.name+'.md',
                'evidence':{str(f.relative_to(owner(root))):digest(f.read_bytes()) for f in (stream,child/'prompt.txt',child/'manifest.json')}}
            rows.append(row);execution.update('measured',probes=rows)
        if binding_record(root,provider,binding,executable)!=identity:raise ValueError('Qualification binding changed during probes')
        result={'state':'qualified','binding':identity,'baseline_host_schema_tokens':baseline,'baseline_visible_bytes':baseline_visible,'probes':rows,
            'execution':str(execution.path.relative_to(owner(root)))}
        if native_profile and native_profile.get('evidence'):
            result['native_transport_record']='docs/supporting/executions/'+Path(native_profile['evidence']).name+'.md'
        path=receipt_path(root,identity)
        if path.exists():raise ValueError('Preserve existing qualification receipt; inspect invalid evidence before replacing it')
        atomic_json(path,result);execution.update('qualified',receipt=str(path.relative_to(owner(root))))
        persist_receipt(root,path,execution)
        return dict(result,receipt=str(path.relative_to(owner(root))),receipt_sha256=digest(path.read_bytes()))
    except BaseException as error:
        execution.update('failed',diagnostic='Review profile unqualified',exception_type=type(error).__name__,probes=rows)
        error.qualification_attempt=str(execution.path)
        raise
