#!/usr/bin/env python3
"""Record native visual attempts and import versioned assets without overwrites."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import re
import tempfile

from amc_evidence import Execution, inside, require_layout
from amc_state import context


def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def begin(root, label, request, prompt, tool, surface, role, references=()):
    context(root)
    run = Execution(root,'visual',label,public=False)
    run.record = inside(Path(root),f'docs/supporting/executions/{run.id}.md')
    refs = []
    for n,p in enumerate(references):
        source=Path(p).resolve()
        folder=run.path/'references';folder.mkdir(exist_ok=True)
        saved=folder/(str(n)+source.suffix)
        shutil.copyfile(source,saved)
        refs.append({'source':str(source),'path':str(saved.relative_to(run.owner)),
                     'sha256':digest(saved)})
    # These files are already scrubbed of secrets by the caller before capture.
    for name, source in (('request.md',request),('prompt.md',prompt)):
        shutil.copyfile(source,run.path/name)
    run.update('prepared',tool=tool,surface=surface,role=role,references=refs,
               request_sha256=digest(run.path/'request.md'),prompt_sha256=digest(run.path/'prompt.md'),
               image_usage='unknown unless supplied by native host counters')
    return run.path


def reopen(root, attempt):
    ctx = context(root)
    home = require_layout(root)
    attempt = Path(attempt).absolute()
    try: relative = attempt.relative_to(home)
    except ValueError: raise ValueError('Visual attempt must be inside project evidence') from None
    path = inside(home,relative)
    if path.parent != home/'docs/supporting/temp/amc': raise ValueError('Unexpected visual attempt location')
    data = json.loads((path/'manifest.json').read_text())
    if (data['kind']!='visual' or data['id']!=path.name or data['owner']!=str(home)
            or data['root']!=str(Path(root).resolve())):
        raise ValueError('Visual attempt identity mismatch')
    if data.get('deliverable') != ctx.id:
        raise ValueError('Visual attempt belongs to another or unscoped deliverable')
    run = object.__new__(Execution)
    run.owner,run.path,run.id,run.data = home,path,data['id'],data
    run.record = inside(Path(root),f'docs/supporting/executions/{run.id}.md')
    return run


def image_format(data):
    if data.startswith(b'\x89PNG\r\n\x1a\n'): return '.png'
    if data.startswith(b'\xff\xd8\xff'): return '.jpg'
    if data.startswith(b'RIFF') and data[8:12]==b'WEBP': return '.webp'
    raise ValueError('Expected a PNG, JPEG or WebP image; inspect the native output before importing')


def publish(target, data):
    """No partial final files and no overwrites, including a retry after interruption."""
    target.parent.mkdir(parents=True,exist_ok=True)
    prefix='.amc-'+target.name+'.'
    # Only this attempt's unfinished publication files; never another candidate's.
    for stale in target.parent.iterdir():
        if stale.name.startswith(prefix):stale.unlink()
    if target.exists():
        if target.read_bytes()==data: return
        raise ValueError('Existing output differs; preserve it: '+str(target))
    fd,temporary=tempfile.mkstemp(prefix=prefix,dir=target.parent)
    try:
        with os.fdopen(fd,'wb') as handle:
            handle.write(data);handle.flush();os.fsync(handle.fileno())
        os.link(temporary,target)  # Atomic publication; fails if someone created target.
        descriptor=os.open(target.parent,os.O_RDONLY)
        try:os.fsync(descriptor)
        finally:os.close(descriptor)
    finally:
        if os.path.exists(temporary):os.unlink(temporary)


def verbatim(text):
    fence='`'*max(3,1+max((len(v) for v in re.findall(r'`+',text)),default=0))
    return fence+'text\n'+text+('' if text.endswith('\n') else '\n')+fence+'\n'


def capture(source, target):
    if not (target.exists() and os.path.samefile(source,target)):
        shutil.copyfile(source,target)


def finish(root, attempt, asset, inspection, response=None):
    run = reopen(root,attempt)
    if run.data['state'] not in ('prepared','copying'): raise ValueError('Attempt already finished; preserve it and start a new attempt')
    data = Path(asset).read_bytes(); extension = image_format(data)
    sha = hashlib.sha256(data).hexdigest()
    # Candidates have unique names. Adoption into a product path is a separate scoped change.
    relative = f'{context(root).paths["design"]}/assets/{run.id}{extension}'
    target = inside(Path(root),relative)
    inspection_text = Path(inspection).read_text()
    if not inspection_text.strip(): raise ValueError('Record an actual native visual inspection before importing')
    if target.exists() and not (run.data['state']=='copying' and run.data.get('asset_sha256')==sha and digest(target)==sha):
        raise ValueError('Asset destination already exists; no overwrite allowed')
    capture(inspection,run.path/'inspection.md')
    if response:capture(response,run.path/'response.json')
    metadata={};metadata_note='Only exposed metadata is reported; empty metadata means unverified model/usage.'
    if (run.path/'response.json').exists():
        try:
            metadata=json.loads((run.path/'response.json').read_text())
            if not isinstance(metadata,dict):raise ValueError('metadata is not an object')
        except (ValueError,UnicodeError):
            metadata={};metadata_note='Native response metadata was not a JSON object; exact raw bytes are retained without substitution. Model/usage are unverified.'
    summary={k:metadata[k] for k in ('model','usage','request_id','response_id') if k in metadata}
    run.update('copying',asset=relative,asset_sha256=sha,source=str(Path(asset).resolve()),
               inspection_sha256=digest(run.path/'inspection.md'))
    publish(target,data)
    record = inside(Path(root),f'{context(root).base}/supporting/visuals/{run.id}.md')
    record.parent.mkdir(parents=True,exist_ok=True)
    public = ('---\ntype: log\nsummary: Native visual candidate with saved prompt, inspection and asset identity.\n'
              'status: candidate\n---\n\n# Visual candidate\n\n'
              f'Asset: `{relative}`\n\nSHA-256: `{sha}`\n\n'
              f'Attempt: `docs/supporting/temp/amc/{run.id}/manifest.json`\n\n'
              f'Effective prompt SHA-256: `{run.data["prompt_sha256"]}`\n\n'
              f'Inspection SHA-256: `{run.data["inspection_sha256"]}`\n\n'
              'This import is a candidate, not owner\n'
              'acceptance. Record selection authority, native visual-check results and the Claude\n'
              'written-record review here before adoption. Text-only Claude has not inspected the\n'
              'binary. Image-specific usage is unknown unless native counters were provided.\n')
    public+='\n## Native execution\n\n'+verbatim(json.dumps({k:run.data.get(k) for k in ('tool','surface','role','started_at')},indent=2))
    public+='\n## Request (sanitized before capture)\n\n'+verbatim((run.path/'request.md').read_text())
    public+='\n## Effective prompt\n\n'+verbatim((run.path/'prompt.md').read_text())
    public+='\n## References\n\n'+verbatim(json.dumps([{k:r[k] for k in ('path','sha256')} for r in run.data['references']],indent=2))
    public+='\n## Native visual inspection\n\n'+verbatim(inspection_text)
    public+='\n## Native response metadata\n\n'+verbatim(json.dumps(summary,indent=2))
    public+='\n'+metadata_note+' Raw response bytes remain with the private attempt.\n'
    publish(record,public.encode())
    run.update('generated',visual_record=str(record.relative_to(Path(root).resolve())))
    return {'asset':relative,'sha256':sha,'record':str(record.relative_to(Path(root).resolve())),'state':'candidate'}


def fail(root,attempt,error):
    run = reopen(root,attempt)
    if run.data['state'] not in ('prepared','copying'): raise ValueError('Attempt already finished')
    if run.data.get('asset') and inside(Path(root),run.data['asset']).exists():
        raise ValueError('An asset was already published; resume finish and preserve its visual record')
    capture(error,run.path/'error.log')
    run.update('failed',diagnostic='Native visual attempt failed; exact diagnostic preserved in error.log')
    return {'state':'failed','evidence':str(run.path/'error.log')}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',default='.')
    sub=p.add_subparsers(dest='command',required=True)
    b=sub.add_parser('begin')
    for name in ('label','request','prompt','tool','surface','role'):b.add_argument('--'+name,required=True)
    b.add_argument('--reference',action='append',default=[])
    f=sub.add_parser('finish')
    for name in ('attempt','asset','inspection'):f.add_argument('--'+name,required=True)
    f.add_argument('--response')
    e=sub.add_parser('fail');e.add_argument('--attempt',required=True);e.add_argument('--error',required=True)
    d=sub.add_parser('save-design')
    for name in ('source','decision','inspection'): d.add_argument('--'+name,required=True)
    d.add_argument('--file',action='append',required=True);d.add_argument('--site',help='native Site binding JSON, when applicable')
    args=p.parse_args()
    if args.command=='begin':
        result={'attempt':str(begin(args.root,args.label,args.request,args.prompt,args.tool,args.surface,args.role,args.reference))}
    elif args.command=='finish':result=finish(args.root,args.attempt,args.asset,args.inspection,args.response)
    elif args.command=='save-design':
        from amc_sites import save_design
        result=save_design(args.root,args.source,args.file,args.decision,args.inspection,
                           json.loads(Path(args.site).read_text()) if args.site else None)
    else:result=fail(args.root,args.attempt,args.error)
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
