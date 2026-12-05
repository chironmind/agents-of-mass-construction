#!/usr/bin/env python3
"""Local presentation snapshots and native relay receipts; no network client."""
import argparse
import contextlib
import fcntl
import hashlib
import html
from html.parser import HTMLParser
import posixpath
import json
from pathlib import Path
import re
import uuid
from urllib.parse import unquote

from amc_core import check, load_settings
from amc_paths import PLUGIN_ROOT
from amc_state import atomic_json, common_dir, context, git, settings

MAX_PROJECTION = 64000
HASH = re.compile(r'[0-9a-f]{64}')
# This release has no owner-authorized private Sites trial. Tool discovery or a
# synthetic unit fixture cannot enable publication. Qualification is a release gate.
HOSTED_QUALIFIED = False


def validate(config):
    presentation = config['presentation']
    if (not isinstance(presentation, dict) or set(presentation) != {'progress','design'}
            or presentation['progress'] not in ('native','sites') or presentation['design'] not in ('local','sites')):
        raise ValueError('presentation needs progress native|sites and design local|sites')
    bindings = config['site_bindings']
    if (not isinstance(bindings, dict) or set(bindings) != {'progress','designs'}
            or not isinstance(bindings['designs'], dict)):
        raise ValueError('site_bindings needs progress and deliverable-keyed designs')
    for ident, binding in [('progress', bindings['progress']), *bindings['designs'].items()]:
        if ident != 'progress' and not check.amc_context.ID.fullmatch(ident):
            raise ValueError('Design Site binding needs a deliverable ID')
        if binding is not None: validate_binding(binding)
    if 'sites' in presentation.values() and not HOSTED_QUALIFIED:
        raise ValueError('Sites hosting is unqualified in this release; use native progress and local design/export')


def validate_binding(value):
    keys = {'site_id','version_id','url','source_hash','source_revision','updated_at'}
    if (not isinstance(value, dict) or set(value) != keys
            or any(not isinstance(v, str) or not v for v in value.values())
            or not HASH.fullmatch(value['source_hash'])
            or not re.fullmatch(r'[0-9a-f]{40,64}', value['source_revision'])
            or not re.fullmatch(r'https://[^\s/@:]+(?:/[^\s?#]*)?', value['url'])
            or not re.fullmatch(r'[0-9T:.+Z-]+', value['updated_at'])):
        raise ValueError('Invalid Site binding; retain only IDs, public URL, hashes, revision and time')


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def safe_text(value):
    """Conservative display redaction, after the caller has removed secrets."""
    text = str(value)
    text = re.sub(r'(?i)\b(?:password|token|secret|api[_-]?key)\s*[:=]\s*\S+', '[REDACTED]', text)
    text = re.sub(r'\b(?:sk-|ghp_|gho_)[A-Za-z0-9_-]+', '[REDACTED]', text)
    absolute = r"(?:https?://|~/|[A-Za-z]:[\\/]|\\\\|/)"
    for opening, closing in (('"', '"'), ("'", "'"), ('`', '`'), ('“', '”'), ('‘', '’')):
        text = re.sub(re.escape(opening) + absolute + '[^\n' + re.escape(closing) + ']*'
                      + re.escape(closing), '[PATH]', text)
    start = r'(?:https?://|~/|[A-Za-z]:[\\/]|\\\\|(?<![\w./])/|\b(?:docs|archive|dump)/)'
    text = re.sub(start + r'\S+(?:[ \t]+[^\s]*[\\/][^\s]+)*', '[PATH]', text)
    return text[:1000]


def question_projection(root, source, pending):
    if not pending: return None
    generic = {'status':'host decision pending'}
    import amc_questions as questions
    try:
        questions.validate_pending(pending)
        if pending.get('version') != 2 or pending.get('kind') not in ('stage','approval','wave'):
            return generic
        scope = pending['scope']
        if (scope != questions.scope(root, pending['kind'], pending['question'], pending.get('context'), pending.get('inputs'))
                or scope['requested_action']['kind'] != pending['kind']):
            return generic
        # A saved pending object is insufficient: its inputs must be committed.
        for name, digest in scope['documents'].items():
            actual = hashlib.sha256(source.read_bytes(name)).hexdigest() if source.exists(name) else None
            if actual != digest: return generic
        return {'status':'decision pending', 'kind':pending['kind'], 'question':safe_text(pending['question']),
                'options':[{'label':safe_text(c['label']), 'description':safe_text(c['description'])}
                           for c in pending['choices']]}
    except (ValueError, KeyError, TypeError, check.CheckError):
        return generic


def projection(root, pending=None):
    """Only committed documents; no status dict, model payload or arbitrary file passthrough."""
    revision = git(root, 'rev-parse', 'HEAD')
    src = check.Source(root, revision)
    main_revision = git(root,'rev-parse','main')
    main = check.Source(root,main_revision)
    ctx = context(root, revision, required=False)
    spec = (src.frontmatter(ctx.paths['spec']) or {}) if ctx else {}
    intake = (src.frontmatter(ctx.paths['intake']) or {}) if ctx else {}
    phases = []
    names = spec.get('phases', [])
    for number, _ in enumerate(names if isinstance(names, list) else [], 1):
        base = ctx.phase(number)
        plan = src.frontmatter(base + '/plan.md') or {}
        waves = {}
        for name in src.list(base):
            match = re.fullmatch(re.escape(base) + r'/wave-([0-9]+)/[^/]+\.md', name)
            if match:
                fields = src.frontmatter(name) or {}
                wave = waves.setdefault(int(match[1]), {'total':0,'merged':0})
                wave['total'] += 1; wave['merged'] += fields.get('status') == 'merged'
        phases.append({'phase':number, 'complete':main.exists(base + '/closeout.md'),
                       'planned':plan.get('status') == 'approved',
                       'waves':[dict(wave=k, **v) for k, v in sorted(waves.items())]})
    reviews = []
    ledger = check._reviews(src, ctx.paths['reviews']) if ctx else {}
    for subject, item in ledger.items():
        reviews.append({'subject':safe_text(subject), 'laps':item.get('laps',0),
                        'verdict':item.get('verdict')})
    risk = (src.frontmatter(ctx.paths['risks']) or {}) if ctx else {}
    def count(name):
        return len(re.findall(r'^[-*] ', src.read(name), re.M)) if src.exists(name) else 0
    stage = ('intake' if intake.get('status') != 'done' else 'spec' if spec.get('status') != 'approved'
             else 'done' if phases and all(p['complete'] for p in phases) else 'plan')
    for phase in phases:
        if phase['complete']: continue
        if stage == 'plan' and phase['planned']:
            stage = ('briefs' if not phase['waves'] else 'merge' if all(w['merged'] == w['total'] for w in phase['waves']) else 'build')
        break
    history = []
    for prior in check.amc_context.contexts(src) if ctx else ():
        if not prior.slug:
            continue
        prior_spec = main.frontmatter(prior.paths['spec']) or {}
        previous = prior_spec.get('phases', [])
        complete = (prior_spec.get('status') == 'approved' and isinstance(previous, list) and bool(previous)
                    and all(main.exists(prior.phase(n) + '/closeout.md') for n in range(1,len(previous)+1)))
        history.append({'id':prior.id, 'active':prior.id == ctx.id, 'complete':bool(complete)})
    value = {'version':1, 'source_revision':revision, 'main_revision':main_revision,
             'snapshot_time':git(root,'show','-s','--format=%cI',revision),
             'deliverable':ctx.id if ctx else None, 'history':history, 'stage':stage, 'phases':phases, 'reviews':reviews,
             'risks':{k:int(risk[k]) if str(risk.get(k,'')).isdigit() else None for k in ('high','medium','low')},
             'usage':{'status':'not included in committed snapshot'},
             'proposals':{'count':count('docs/PROPOSALS.md')},
             'known_issues':{'count':count('docs/KNOWN-ISSUES.md')},
             'pending':question_projection(root, src, pending)}
    if len(encoded(value)) > MAX_PROJECTION:
        raise ValueError('Presentation snapshot exceeds the bounded projection limit; keep native progress')
    return value


def render(data):
    esc = lambda value: html.escape(str(value))
    delivery = esc(data['deliverable']) + ' · ' if data['deliverable'] else ''
    output = f'<p class="eyebrow">{delivery}{esc(data["stage"].capitalize())}</p>'
    output += '<section><h2>Phases</h2><ol>'
    for phase in data['phases']:
        state = 'Complete' if phase['complete'] else 'Planned' if phase['planned'] else 'Awaiting plan'
        output += f'<li><strong>Phase {phase["phase"]}</strong> — {state}'
        for wave in phase['waves']:
            output += f'<p>Wave {wave["wave"]}: {wave["merged"]} of {wave["total"]} briefs complete</p>'
        output += '</li>'
    output += '</ol></section><section><h2>Reviews and open work</h2>'
    if not data['reviews']: output += '<p>No committed reviews for this deliverable.</p>'
    for review in data['reviews']:
        output += f'<p>{esc(review["subject"])}: {esc(review["verdict"])} ({review["laps"]} laps)</p>'
    output += '<p>Risks: ' + ', '.join(esc(k) + ' ' + esc(v if v is not None else 'unreported') for k,v in data['risks'].items()) + '</p>'
    output += f'<p>{data["proposals"]["count"]} proposal entries · {data["known_issues"]["count"]} known issue entries</p></section>'
    if data['pending']:
        pending = data['pending']
        output += '<section><h2>Decision pending</h2><p>' + esc(pending.get('question',pending['status'])) + '</p>'
        for choice in pending.get('options',[]): output += '<p><strong>' + esc(choice['label']) + '</strong> ' + esc(choice['description']) + '</p>'
        output += '<p>Reply in the owning chat.</p></section>'
    output += '<section><h2>Delivery history</h2><ul>'
    for row in data['history']:
        output += '<li>' + esc(row['id']) + (' · active' if row['active'] else '') + (' · complete' if row['complete'] else '') + '</li>'
    return output + '</ul></section><footer>Snapshot ' + esc(data['snapshot_time']) + ' · revision ' + esc(data['source_revision'][:12]) + '</footer>'


def export(root, pending=None):
    """Deterministic static package in ignored scratch, suitable for inspection/export."""
    from amc_evidence import require_layout, inside
    home = require_layout(root)
    data = projection(root, pending)
    digest = hashlib.sha256(encoded(data)).hexdigest()
    from amc_assets import publish
    template = (PLUGIN_ROOT/'templates/progress.html').read_text()
    page = template.replace('<!-- AMC_SNAPSHOT -->', render(data)).encode()
    export_hash = hashlib.sha256(bytes.fromhex(digest) + page).hexdigest()
    destination = inside(home, 'docs/supporting/temp/amc-sites/progress/' + export_hash)
    publish(destination/'index.html', page)
    publish(destination/'snapshot.json', encoded(data) + b'\n')
    return {'path':str(destination), 'source_revision':data['source_revision'], 'source_hash':digest, 'projection':data}


class RelayState:
    """One local owner, ordered requests and durable uncertain receipts; never calls Sites."""
    def __init__(self, root):
        self.root = Path(root)
        self.directory = common_dir(root)
        self.path = self.directory/'amc-sites-relay.json'

    @contextlib.contextmanager
    def locked(self):
        with (self.directory/'amc-sites-relay.lock').open('a') as mutex:
            try: fcntl.flock(mutex, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError: raise ValueError('Another presentation relay owns the update') from None
            yield

    def read(self):
        return json.loads(self.path.read_text()) if self.path.exists() else {'version':1,'sequence':0,'pending':None,'last':None}

    def request(self, boundary, pending=None):
        if boundary not in ('stage','wave','question'): raise ValueError('Not a committed presentation boundary')
        with self.locked():
            data = self.read()
            if data['pending']: return data['pending']  # Resume, never duplicate uncertain creation.
            saved = export(self.root, pending)
            if data['last'] and data['last']['source_hash'] == saved['source_hash']: return None
            event = {'type':'presentation', 'version':1, 'id':uuid.uuid4().hex, 'sequence':data['sequence'] + 1,
                     'boundary':boundary, 'source_revision':saved['source_revision'], 'source_hash':saved['source_hash'],
                     'projection':saved['projection'], 'mode':'local-export', 'authority':'none'}
            data.update(sequence=event['sequence'], pending=event)
            atomic_json(self.path,data)
            return event

    def result(self, result):
        with self.locked():
            data = self.read(); event = data['pending']
            if (not isinstance(result, dict) or set(result) != {'id','source_revision','source_hash','status','binding'}
                    or not event or any(result[k] != event[k] for k in ('id','source_revision','source_hash'))
                    or result['status'] not in ('exported','failed','unavailable','uncertain','published')):
                raise ValueError('Unmatched presentation result; no workflow decision inferred')
            if result['binding'] is not None: validate_binding(result['binding'])
            if result['status'] == 'published':
                raise ValueError('Hosted publication is not qualified in this release')
            data.setdefault('receipts', []).append(result)
            if result['status'] != 'uncertain':
                data['pending'] = None
            if result['status'] == 'exported': data['last'] = event
            atomic_json(self.path,data)
            return {'authority':'none','status':result['status']}


NETWORK = re.compile(r"""https?://|["'(=]\s*//|\b(?:fetch|WebSocket)\s*\(""", re.I)
CSS_REFERENCE = re.compile(r"""(?:url\(\s*|@import\s*(?=["']))(?:"([^"]+)"|'([^']+)'|([^'"\s)]+))""", re.I)


class PortableDesign(HTMLParser):
    def __init__(self, name, files):
        super().__init__()
        self.name, self.files = name, files
        self.content_tag = None

    def refuse_network(self):
        raise ValueError('Portable design cannot depend on a network resource: ' + self.name)

    def reference(self, value):
        value = value.strip()
        if value.lower().startswith('data:'):
            media_type = value[5:].split(',', 1)[0].split(';', 1)[0].lower()
            if media_type in ('image/svg+xml', 'text/html', 'application/xhtml+xml', 'text/css'):
                self.refuse_network()
            self.scan(unquote(value))
            return
        if value.startswith(('/', '\\')) or re.match(r'^[a-z][a-z0-9+.-]*:', value, re.I):
            self.refuse_network()
        name = unquote(value.split('#', 1)[0].split('?', 1)[0])
        if name and posixpath.normpath(posixpath.join(posixpath.dirname(self.name), name)) not in self.files:
            raise ValueError('Missing portable design asset: ' + value)

    def scan(self, text):
        if NETWORK.search(text):
            self.refuse_network()

    def css(self, text):
        self.scan(text)
        if re.search(r"""(?:image-set\s*\(\s*|,\s*)["']""", text, re.I) and 'image-set' in text.lower():
            raise ValueError('Use explicit url() references in a portable design: ' + self.name)
        for match in CSS_REFERENCE.finditer(text):
            self.reference(next(value for value in match.groups() if value is not None))

    def handle_starttag(self, tag, attrs):
        if tag in ('style', 'script'):
            self.content_tag = tag
        for attr, value in attrs:
            if not value:
                continue
            value = value.strip()
            # Namespace and RDF identifiers and accessible text do not load resources.
            if attr.startswith('xmlns:') or attr in ('xmlns', 'rdf:resource', 'title', 'alt', 'aria-label'):
                continue
            if tag in ('a', 'area') and attr in ('href', 'xlink:href') and re.match(r'https?://', value, re.I):
                continue
            if ((tag == 'base' and attr == 'href') or (tag == 'meta' and attr == 'http-equiv'
                    and value.lower() == 'refresh') or attr == 'srcdoc'):
                self.refuse_network()
            if attr in ('src', 'href', 'xlink:href', 'poster') or (tag == 'object' and attr == 'data'):
                if tag in ('iframe', 'frame', 'object', 'embed') and value.lower().startswith('data:'):
                    self.refuse_network()
                self.reference(value)
            elif attr in ('srcset', 'imagesrcset'):
                # A comma inside a URL belongs to the URL. A trailing comma ends
                # a descriptor-free candidate, including a data URL.
                candidates = value.lstrip(' ,\t\n\r\f')
                while candidates:
                    url, *remainder = candidates.split(maxsplit=1)
                    rest = remainder[0] if remainder else ''
                    self.reference(url.rstrip(','))
                    candidates = (rest if url.endswith(',') else rest.partition(',')[2]).lstrip(' ,\t\n\r\f')
            else:
                if value.startswith('//'):
                    self.refuse_network()
                self.css(value)

    def handle_endtag(self, tag):
        if tag == self.content_tag:
            self.content_tag = None

    def handle_data(self, text):
        if self.content_tag == 'style':
            self.css(text)
        elif self.content_tag == 'script':
            self.scan(text)

    def handle_pi(self, data):
        self.scan(data)
        if data.lower().startswith('xml-stylesheet'):
            href = re.search(r'''\shref\s*=\s*(["'])(.*?)\1''', data, re.I | re.S)
            if not href:
                raise ValueError('Portable stylesheet instruction needs an explicit href: ' + self.name)
            self.reference(href[2])

    def handle_decl(self, decl):
        self.scan(decl)


def save_design(root, source, files, decision, inspection, site=None):
    """An immutable portable selection; remote source retrieval belongs to the owning chat."""
    from amc_assets import publish
    from amc_evidence import inside
    ctx = context(root)
    if load_settings(root)['design'] != 'ask':
        raise ValueError('Design is off in project settings; keep the option to skip')
    src = check.Source(root,'HEAD')
    if (not any(decision.startswith(p) for p in (ctx.paths['decisions']+'/', 'docs/supporting/project-decisions/'))
            or not src.exists(decision) or src.read_bytes(decision) != inside(Path(root),decision).read_bytes()):
        raise ValueError('Design selection requires a committed scoped decision')
    text = src.read(decision)
    blocks = re.findall(r'```amc-design-selection\n(.*?)\n```', text, re.S)
    if len(blocks) != 1 or not re.search(r'^\*\*Asked:\*\* \S',text,re.M) or not re.search(r'^\*\*Answer:\*\* \S',text,re.M):
        raise ValueError('Design selection needs the actual question/answer and selection block')
    inspection_text = Path(inspection).read_text()
    if not inspection_text.strip(): raise ValueError('Save an actual inspection record before selection')
    if site is not None: validate_binding(site)
    source = Path(source).resolve()
    if not isinstance(files,list) or not files or len(set(files)) != len(files):
        raise ValueError('Design needs an explicit portable source and asset allowlist')
    payload = {}
    for name in files:
        path = inside(source,name)
        if not path.is_file(): raise ValueError('Design source is not exportable: ' + name)
        payload[name] = path.read_bytes()
    if not any(Path(name).suffix in ('.html','.htm','.svg') for name in payload):
        raise ValueError('Portable design needs a local entry document, not just a hosted URL')
    for name, raw in payload.items():
        suffix = Path(name).suffix.lower()
        parser = PortableDesign(name, payload)
        if suffix in ('.html', '.htm', '.svg'):
            parser.feed(raw.decode())
            parser.close()
        elif suffix == '.css':
            parser.css(raw.decode())
        elif suffix in ('.js', '.mjs'):
            parser.scan(raw.decode())
    hashes = {name:hashlib.sha256(raw).hexdigest() for name,raw in sorted(payload.items())}
    digest = hashlib.sha256(encoded(hashes)).hexdigest()
    expected = {'deliverable':ctx.id,'source_hash':digest,'action':'select'}
    if site is not None:
        if site['source_hash'] != digest: raise ValueError('Site receipt does not match the exported source')
        expected['site'] = {k:site[k] for k in ('site_id','version_id')}
    if json.loads(blocks[0]) != expected: raise ValueError('Design decision does not bind this exact exported source')
    destination = ctx.paths['design'] + '/snapshots/' + digest
    metadata = {'version':1,'deliverable':ctx.id,'source_hash':digest,'files':hashes,'site':site,
                'decision':decision,'decision_hash':hashlib.sha256(src.read_bytes(decision)).hexdigest(),
                'inspection_hash':hashlib.sha256(inspection_text.encode()).hexdigest()}
    for name,raw in payload.items(): publish(inside(Path(root),destination+'/source/'+name),raw)
    publish(inside(Path(root),destination+'/inspection.md'),inspection_text.encode())
    publish(inside(Path(root),destination+'/snapshot.json'),encoded(metadata)+b'\n')
    return {'path':destination,'source_hash':digest,'state':'selected','hosting':'not qualified'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',default='.')
    parser.add_argument('command',choices=['export','relay-status'])
    args = parser.parse_args()
    if args.command == 'export':
        controller = common_dir(args.root) / 'amc-controller.json'
        saved = json.loads(controller.read_text()) if controller.exists() else {}
        result = export(args.root, saved.get('pending'))
    else:
        result = RelayState(args.root).read()
    print(json.dumps(result,indent=2))


if __name__ == '__main__': main()
