"""Qualified reviewer continuity; private history, complete deltas."""
import difflib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import uuid

import amc_codex_review_policy as routing
import amc_review_records as records
from amc_evidence import inside, owner
from amc_state import atomic_json, common_dir, context, git, git_process, require_migrated_settings, settings


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def hashed(value):
    return sha(json.dumps(value, sort_keys=True, separators=(',', ':')))


def qualification(root, provider, binding):
    """No opt-in setting and no inference from a fresh-route qualification."""
    from amc_review_budget import binding_record
    try:
        actual = binding_record(root, provider, binding)
        path = inside(owner(root), 'docs/supporting/review-profiles/continuity-' + hashed(actual) + '.json')
        raw = path.read_bytes(); value = json.loads(raw)
        if (git(owner(root), 'show', 'HEAD:' + str(path.relative_to(owner(root))), check=False).encode()
                != raw.rstrip(b'\n') or value['binding'] != actual or value['state'] != 'qualified'
                or value['protocol'] != 1 or value['checks'] != REQUIRED_CHECKS):
            return None
        for name, digest in value['evidence'].items():
            if sha(inside(owner(root), name).read_bytes()) != digest: return None
        if not value['evidence']: return None
        return value
    except (OSError, ValueError, KeyError, TypeError):
        return None


REQUIRED_CHECKS = ['production-baseline', 'process-restart', 'complete-fix-delta',
                   'history-chain', 'effective-controls', 'cached-context-upper-bound',
                   'multiple-request-accounting', 'duplicate-result', 'canonical-record']
STRUCTURED_RETRY = '[structured-output-enforce] You MUST call the StructuredOutput tool to complete this request. Call this tool now.'


def context_admission(observation, history, binding, visible):
    if (observation.get('history_sha256') != history or observation.get('binding') != hashed(binding)
            or type(observation.get('upper_bound')) is not int or observation['upper_bound'] < 0
            or not observation.get('native_result_id')):
        raise ValueError('Continuation context observation is unknown or stale')
    p = binding['profile']
    total = observation['upper_bound'] + visible + p['output_reserve'] + p['host_reserve'] + p['safety_margin']
    if total > p['context_window']:
        raise ValueError('Retained reviewer context exhausted; prepare a complete replacement baseline')
    return {'retained_context': observation['upper_bound'], 'new_visible_bytes': visible,
            'total': total, 'window': p['context_window']}


def claude_history(directory, session):
    if not re.fullmatch(r'[0-9a-f-]{36}', session): raise ValueError('Invalid native session identity')
    # Claude's qualified native cwd-key convention. Never search unrelated histories.
    key = re.sub(r'[^a-zA-Z0-9-]', '-', str(Path(directory).resolve()))
    return Path.home() / '.claude/projects' / key / (session + '.jsonl')


def claude_turn(raw, before, stream, prompt, reply, binding, cwd, previous_leaf=None):
    """Bind the result UUID to persisted prompt/assistant/tool-result IDs, without guessing."""
    if not raw.startswith(before): raise ValueError('Native history was rewritten')
    old = [json.loads(s) for s in before.splitlines()]
    rows = [json.loads(s) for s in raw[len(before):].splitlines()]
    events = [json.loads(s) for s in stream.splitlines() if s.strip()]
    init = [e for e in events if e.get('subtype') == 'init']
    results = [e for e in events if e.get('type') == 'result']
    if len(init) != 1 or len(results) != 1: raise ValueError('Incomplete native invocation')
    result = results[0]; session = result.get('session_id'); native = init[0]
    if any(not isinstance(v, str) or not re.fullmatch(r'[0-9a-f-]{36}', v) for v in (session, result.get('uuid'))):
        raise ValueError('Native session/result identities are malformed')
    if (not result.get('uuid') or native.get('session_id') != session or native.get('cwd') != str(cwd)
            or native.get('tools') != ['StructuredOutput'] or native.get('mcp_servers')
            or native.get('model') != binding['binding']['model']
            or native.get('claude_code_version') != binding['cli_version'].split()[0]
            or result.get('structured_output') != reply or result.get('is_error') is not False):
        raise ValueError('Native continuation identity or controls differ')
    window = (result.get('modelUsage', {}).get(binding['binding']['model']) or {}).get('contextWindow')
    if 'profile' in binding and (type(window) is not int or window < binding['profile']['context_window']):
        raise ValueError('Actual resumed context window is unqualified')
    known = {r['uuid'] for r in old if 'uuid' in r}; users = []; assistants = []; requests = {}
    indexed = {r['uuid']: r for r in old + rows if 'uuid' in r}
    def retry_parent(value):
        seen = set()
        while value in indexed and value not in seen and indexed[value].get('type') == 'attachment':
            seen.add(value); item = indexed[value]
            if item.get('attachment', {}).get('type') != 'prompt_snapshot': return None
            value = item.get('parentUuid')
        return value
    leaf = previous_leaf; tool_ids = set(); synthetic = 0; saved_leaf = None; controls = []
    for row in rows:
        kind = row.get('type'); message = row.get('message') or {}
        if kind not in ('session-owner', 'queue-operation', 'user', 'attachment', 'atis-latch',
                        'api-request-shape', 'api-request-blob', 'api-request', 'tools-used',
                        'assistant', 'last-prompt', 'mode', 'cost-state'):
            raise ValueError('Unsupported native history record')
        if row.get('sessionId', session) != session or row.get('isSidechain') or 'compact' in str(row.get('subtype', '')).lower():
            raise ValueError('Foreign or compacted native history')
        if 'uuid' in row:
            if row['uuid'] in known or row.get('parentUuid') not in known | {None}:
                raise ValueError('Native parent/message chain is inconsistent')
            if row.get('cwd', str(cwd)) != str(cwd): raise ValueError('Native cwd changed')
            known.add(row['uuid'])
        if kind == 'user':
            content = message.get('content')
            if isinstance(content, str):
                if (content == STRUCTURED_RETRY and row.get('isMeta') is True and assistants
                        and retry_parent(row.get('parentUuid')) == assistants[-1]['uuid'] and not tool_ids
                        and row.get('version') == binding['cli_version'].split()[0]):
                    controls.append(row['uuid'])
                else:
                    if content != prompt or users: raise ValueError('Unregistered user turn in reviewer history')
                    if previous_leaf and row.get('parentUuid') != leaf:
                        raise ValueError('Resumed prompt does not extend the registered history')
                    users.append(row)
            elif (not isinstance(content, list) or not content or any(
                    c.get('type') != 'tool_result' or c.get('tool_use_id') not in tool_ids for c in content)):
                raise ValueError('Unexpected native user/tool result')
            leaf = row.get('uuid')
        if kind == 'api-request': requests[row['id']] = row
        if kind == 'assistant':
            if message.get('model') == '<synthetic>':
                if (users or synthetic or row.get('parentUuid') != previous_leaf or
                        message.get('content') != [{'type': 'text', 'text': 'No response requested.'}]):
                    raise ValueError('Unexpected synthetic history change')
                synthetic += 1; leaf = row['uuid']; continue
            if (not users or message.get('model') != binding['binding']['model']
                    or row.get('perTurnEffort') != binding['binding']['effort']
                    or row.get('version') != binding['cli_version'].split()[0]
                    or row.get('requestRef') not in requests
                    or message.get('input_transformations') or message.get('context_management')):
                raise ValueError('Actual resumed model, effort or complete context is unverified')
            for part in message.get('content', []):
                if part.get('type') == 'tool_use':
                    if part.get('name') != 'StructuredOutput': raise ValueError('Unexpected reviewer tool')
                    tool_ids.add(part['id'])
            assistants.append(row)
        if kind == 'tools-used' and row.get('tools') != ['StructuredOutput']:
            raise ValueError('Unexpected native tool set')
        if kind == 'last-prompt': saved_leaf = row.get('leafUuid')
    if len(users) != 1 or not assistants: raise ValueError('Missing persisted native prompt or reply')
    final = assistants[-1]
    outputs = [c['input'] for c in final['message']['content'] if c.get('name') == 'StructuredOutput']
    if outputs != [reply] or leaf == users[0]['uuid']:
        raise ValueError('Native terminal structured reply is missing')
    parents = {r['uuid']: r.get('parentUuid') for r in old + rows if 'uuid' in r}
    cursor = saved_leaf; visited = set()
    while cursor != leaf and cursor in parents and cursor not in visited:
        visited.add(cursor); cursor = parents[cursor]
    if cursor != leaf: raise ValueError('Native saved leaf does not extend the terminal result')
    leaf = saved_leaf
    streamed = [e for e in events if e.get('type') == 'assistant']
    if not any(e.get('uuid') == final['uuid'] and e.get('message', {}).get('id') == final['message']['id'] for e in streamed):
        raise ValueError('Stream result does not bind the persisted terminal assistant')
    # Per-request persisted terminal usage, never intermediate streaming snapshots.
    by_message = {r['message']['id']: r['message']['usage'] for r in assistants}
    usage = result.get('usage', {})
    keys = ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens', 'output_tokens')
    if any(type(u.get(k)) is not int or u[k] < 0 for u in [usage, *by_message.values()] for k in keys):
        raise ValueError('Missing native invocation counters')
    if any(sum(u[k] for u in by_message.values()) != usage[k] for k in keys):
        raise ValueError('Native multi-request usage differs from its invocation aggregate')
    # Peak request input plus ALL invocation output is a deliberately conservative bound.
    upper = max(sum(u[k] for k in keys[:3]) for u in by_message.values()) + usage['output_tokens']
    return {'native_result_id': result['uuid'], 'user_id': users[0]['uuid'], 'assistant_id': final['uuid'],
            'leaf_id': leaf, 'session_id': session, 'history_sha256': sha(raw), 'history_bytes': len(raw),
            'prompt_sha256': sha(prompt), 'reply_sha256': hashed(reply), 'upper_bound': upper,
            'binding': hashed(binding), 'request_count': len(by_message), 'control_ids': controls, 'usage': usage}


def commit_id(root, revision):
    if (not isinstance(revision, str) or not re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', revision)
            or git(root, 'cat-file', '-t', revision, check=False) != 'commit'
            or git(root, 'rev-parse', '--verify', revision, check=False) != revision):
        raise ValueError('Review evidence needs an immutable commit ID')
    return revision


def deleted_input(root, head, item):
    """Identify a missing project boundary using the exact previous file bytes."""
    name = item['path']
    path = inside(root, name)
    if path.exists():
        raise ValueError('Replacement baseline needs every previously delivered context input')
    revision = commit_id(root, item.get('revision'))
    spec = revision + ':' + name
    old = git_process(root, ['cat-file', 'blob', spec])
    present = git_process(root, ['ls-tree', '-z', head, '--', ':(literal)' + name])
    ancestor = git_process(root, ['merge-base', '--is-ancestor', revision, head])
    if ancestor.returncode or old.returncode or sha(old.stdout) != item['hash'] or present.returncode or present.stdout:
        raise ValueError('Cannot verify committed deletion of prior input: ' + name)
    return str(path), dict(item, deleted_sha256=item['hash'], deleted_revision=revision)


def live_review(manifest):
    for step in manifest.get('steps', []):
        if step.get('phase') == 'review' and type(step.get('pid')) is int:
            try:
                os.kill(step['pid'], 0)
                return True
            except ProcessLookupError:
                pass
    return False


class Session:
    """Caller owns the existing project dispatch lock. Immutable checkpoints accompany laps."""
    def __init__(self, root, scope, binding, receipt, forbidden, replacement_only=False, allow_pending=False):
        self.root = Path(root).resolve(); self.home = owner(root); self.scope = scope
        self.binding = binding; self.receipt = receipt; self.forbidden = forbidden
        self.repo = sha(str(common_dir(root)))
        # Preserve the key of existing ordinary sessions (the former split slot was null).
        self.key = hashed([self.repo, scope['subject'], None, scope.get('deliverable')])
        self.base = inside(self.home, 'docs/supporting/temp/amc/review-sessions')
        self.base.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.index = self.base / (self.key + '.json')
        self.data = json.loads(self.index.read_text()) if self.index.exists() else None
        self.previous = None; self.continued = False; self.reason = 'new subject baseline'
        if self.data:
            if (self.data['repo'] != self.repo or self.data['subject'] != scope['subject']
                    or self.data.get('deliverable') != scope.get('deliverable')):
                raise ValueError('Reviewer session belongs to another repository or subject')
            if self.data['state'] not in ('lap-recorded', 'closed', 'standalone-recorded') and not allow_pending:
                raise ValueError('Reviewer session needs recovery; inspect its saved attempt before dispatch')
            self.previous = self.data
            if not replacement_only and not self.data.get('replace_required') and self.data['binding'] == binding and self.data['session_id'] not in forbidden:
                try:
                    history = Path(self.data['history']).read_bytes()
                    if sha(history) != self.data['observation']['history_sha256']:
                        raise ValueError('Native history differs from its last registered turn')
                    self._directory(Path(self.data['cwd']))
                    if self.data['lap'] + 1 != scope['lap']: raise ValueError('Session lap chain differs')
                    self.continued = True
                except (OSError, ValueError):
                    self.reason = 'native history or isolation unavailable; complete replacement baseline'
            else: self.reason = 'binding/provider changed; complete replacement baseline'
        if not self.continued: self.replace(self.reason)

    def replace(self, reason):
        self.continued = False; self.reason = reason
        if self.previous:
            self.previous['replace_required'] = True
            atomic_json(self.index, self.previous)
        self.data = {'version': 1, 'segment_id': str(uuid.uuid4()), 'repo': self.repo,
                     'subject': self.scope['subject'], 'deliverable':self.scope.get('deliverable'),
                     'state': 'new', 'binding': self.binding, 'turns': []}

    @staticmethod
    def _directory(path):
        if not path.is_dir() or list(path.iterdir()) or any((p / '.git').exists() for p in (path, *path.parents)):
            raise ValueError('Persistent reviewer cwd is not empty and outside Git')

    def save(self, state, **values):
        self.data.update(values, state=state)
        atomic_json(self.index, self.data)
        atomic_json(self.base / (self.data['segment_id'] + '.json'), self.data)

    def packet(self, paths, prepared, prompt, diff_paths, failed_preferred=None):
        if self.continued and self.data['diff_paths'] != (diff_paths or []):
            self.replace('authorized scope changed; complete replacement baseline')
        previous = None; required_inputs = []
        if self.scope['lap'] > 1:
            from amc_core import check
            from amc_review import prior_lap
            check.review_admission(self.home, self.scope['subject'], self.scope['lap'])
            previous = inside(self.home,
                f"{context(self.root).paths['reviews']}/{self.scope['subject']}/lap-{self.scope['lap']-1}.md")
            previous_meta, required_inputs = prior_lap(previous, check)
            if previous_meta is None:
                self.replace('foreign review; complete fresh baseline')
            elif self.continued and sha(records.immutable_review_text(previous)) != self.previous['record_sha256']:
                self.replace('immutable previous lap changed; complete replacement baseline')
        bundle, revisions, inputs = prepared
        head = git(self.root, 'rev-parse', '--verify', 'HEAD')
        allowed = set()
        if self.previous and self.previous.get('pending'):
            attempt = Path(self.previous['pending']['attempt']).name
            allowed.add('docs/supporting/executions/' + attempt + '.md')
        if failed_preferred is not None:
            from types import SimpleNamespace
            from amc_review import native_quota_refusal
            attempt = Path(failed_preferred)
            expected = inside(self.home, 'docs/supporting/temp/amc/' + attempt.name)
            saved = json.loads((expected / 'manifest.json').read_text())
            if (attempt != expected or saved.get('id') != attempt.name or saved.get('kind') != 'review'
                    or saved.get('root') != str(self.root) or saved.get('state') != 'failed'
                    or saved.get('review_scope') != self.scope
                    or not native_quota_refusal(SimpleNamespace(attempt_dir=str(attempt)))):
                raise ValueError('Failed preferred attempt does not match this fallback')
            allowed.add('docs/supporting/executions/' + attempt.name + '.md')
        dirty = git_process(self.root, ['status', '--porcelain', '-z', '--untracked-files=all'], text=True).stdout.split('\0')
        if any(row and row[3:] not in allowed for row in dirty): raise ValueError('Continuity requires committed evidence')
        manifest = {}; changes = []
        old = dict((self.previous or {}).get('manifest', {}))
        from amc_review import input_path
        current = {str(input_path(self.root,p)): dict(i) for p, i in zip(paths, inputs)}
        covered = {(i['source'], i['path']) for i in (*current.values(), *old.values())}
        for item in required_inputs:
            if item['source'] == 'project' and ('project', item['path']) not in covered:
                path, deleted = deleted_input(self.root, head, item)
                old[path] = deleted
        for path in sorted(set(old) | set(current)):
            prior = old.get(path); item = current.get(path) or {k: v for k, v in prior.items() if k != 'body'}
            # Every delivered boundary is re-read, even when omitted from the next requested paths.
            file = Path(path)
            if file.is_symlink(): raise ValueError('Evidence path changed into a symlink')
            body = file.read_text() if file.exists() else None
            revision = 'package:' + self.binding['package_hash']
            if item['source'] == 'project':
                revision = git(file.parent, 'rev-parse', '--verify', 'HEAD') if file.parent.is_dir() else head
            item = dict(item, hash=sha(body) if body is not None else None, revision=revision,
                        body=body, range='complete-file')
            if self.continued and prior and prior['hash'] != (sha(prior['body']) if prior['body'] is not None else None):
                raise ValueError('Retained evidence before-image is missing or changed')
            manifest[path] = item
            if prior != item:
                changes.append({'source': item['source'], 'path': item['path'], 'before': prior and prior['hash'],
                                'after': item['hash'], 'range': item['range'],
                                'before_revision': prior and prior['revision'], 'current_revision': head})
            if not self.continued and path not in current:
                bundle += '\nREPLACEMENT BOUNDARY ' + item['source'] + ':' + item['path'] + '\n'
                if body is not None:
                    bundle += body
                elif item.get('deleted_revision'):
                    bundle += f"DELETED (sha256 {item['deleted_sha256']}, revision {item['deleted_revision']}, committed HEAD {head})\n"
                else:
                    bundle += 'DELETED since previous baseline\n'
            if self.continued and (not prior or prior['hash'] != item['hash']):
                before = prior['body'] if prior else None
                changes.append({'complete_change': ''.join(difflib.unified_diff(
                    (before or '').splitlines(keepends=True), (body or '').splitlines(keepends=True),
                    fromfile=item['source'] + ':' + item['path'], tofile=item['source'] + ':' + item['path'], n=3)),
                    'new_body': body})
        if self.continued:
            prompt += ('\n\nYou are continuing this review in the same session. Use the previous canonical lap '
                       'and its open findings below, the retained evidence, and the complete changes supplied '
                       'for this lap. Follow the stated review scope. Report any missing necessary context.')
            bundle = 'COMPLETE EVIDENCE DELTA\n' + json.dumps(changes, ensure_ascii=False)
            if diff_paths:
                bundle += '\nCOMPLETE SUBJECT DIFF\n' + git(self.root, 'diff', '--no-ext-diff', '--no-textconv',
                    commit_id(self.root, self.data['head']), head, '--', *diff_paths)
        if previous:
            coverage = {(i['source'], i['path']) for i in manifest.values()}
            required = {(i['source'], i['path']) for i in required_inputs}
            if required - coverage:
                raise ValueError('Replacement baseline needs every previously delivered context input')
            bundle += '\nPREVIOUS LAP AND ALL CARRIED FINDINGS\n' + previous.read_text()
        scope = 'complete subject, including retained baseline and all deltas' if self.scope['lap'] <= 2 else 'earlier findings and complete fix diff only'
        bundle += '\nREVIEW SCOPE: ' + scope + '\nDELIVERY: ' + ('continued' if self.continued else self.reason)
        self.candidate = {'manifest': manifest, 'head': head, 'diff_paths': diff_paths or [],
                          'baseline_head': self.data.get('baseline_head', head),
                          'foreign_predecessor': bool(previous and previous_meta is None)}
        delivered = [{k: v for k, v in item.items() if k not in ('body', 'canonical', 'visible_bytes')}
                     for item in manifest.values() if item['hash'] is not None]
        return (bundle, revisions or {'head': head}, delivered), prompt

    def directory(self, execution):
        from amc_review import reviewer_cwd
        if not self.continued:
            directory, env = reviewer_cwd(execution)
            self.data.update(cwd=str(directory), runtime=env['TMPDIR'])
        else:
            directory = Path(self.data['cwd']); self._directory(directory)
            env = {k: v for k, v in os.environ.items() if k not in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_INDEX_FILE')}
            env.update(PWD=str(directory), TMPDIR=self.data['runtime'], GIT_CEILING_DIRECTORIES=str(directory.parent))
            execution.update('prepared', reviewer_cwd=str(directory))
        return directory, env

    def prepare(self, execution, full, wire_bytes):
        self.before = Path(self.data['history']).read_bytes() if self.continued else b''
        if self.continued:
            try: self.admission = context_admission(self.data['observation'], sha(self.before), self.binding, wire_bytes)
            except ValueError:
                self.save('lap-recorded', replace_required=True)
                raise
        else: self.admission = None
        self.save('turn-prepared', pending={'attempt': str(execution.path), 'packet_sha256': sha(full),
                  'lap': self.scope['lap'], 'previous_turn': self.data.get('observation', {}).get('native_result_id')})
        atomic_json(execution.path / 'continuity-prepared.json', {
            'data': self.data, 'previous': self.previous, 'candidate': self.candidate,
            'continued': self.continued, 'scope': self.scope, 'forbidden': self.forbidden})

    def complete(self, execution, stream, full, reply, meta):
        self._directory(Path(self.data['cwd']))
        session = meta['session_id']
        if session in self.forbidden or (self.continued and session != self.data['session_id']):
            raise ValueError('Reviewer session identity is not independent or changed')
        path = claude_history(self.data['cwd'], session); raw = path.read_bytes()
        observation = claude_turn(raw, self.before, stream, full, reply, self.binding, Path(self.data['cwd']),
                                 self.data.get('observation', {}).get('leaf_id'))
        if observation['native_result_id'] in self.data['turns']: raise ValueError('Native result already registered')
        prior = None if self.candidate.get('foreign_predecessor') else self.previous
        public = {'version': 1, 'segment_id': self.data['segment_id'], 'repository_id': self.repo,
                  'subject': self.scope['subject'], 'mode': 'continued' if self.continued else 'baseline',
                  'native_turns': [observation['native_result_id']], 'packet_sha256': sha(full),
                  'reply_sha256': hashed(reply), 'head': self.candidate['head'],
                  'baseline_head': self.candidate['baseline_head'], 'binding_sha256': hashed(self.binding),
                  'history_sha256': observation['history_sha256'], 'retained_context': observation['upper_bound'],
                  'previous_record_sha256': prior and prior.get('record_sha256'),
                  'previous_packet_sha256': prior and prior.get('packet_sha256'),
                  'previous_reply_sha256': prior and prior.get('reply_sha256')}
        self.save('reply-validated', **self.candidate, observation=observation, session_id=session,
                  history=str(path), lap=self.scope['lap'], packet_sha256=sha(full), reply_sha256=hashed(reply),
                  turns=self.data['turns'] + [observation['native_result_id']])
        checkpoint = self.base / (observation['native_result_id'] + '.json')
        if checkpoint.exists():
            if json.loads(checkpoint.read_text()) != self.data: raise ValueError('Conflicting native checkpoint')
        else: atomic_json(checkpoint, self.data)
        public['checkpoint_sha256'] = sha(checkpoint.read_bytes())
        meta['review_session'] = public
        meta['native_result_id'] = observation['native_result_id']
        execution.update('started', review_session=public, retained_context_admission=self.admission)


def recorded(root, meta, path):
    from amc_core import check
    block = meta.get('review_session')
    base = inside(owner(root), 'docs/supporting/temp/amc/review-sessions')
    if not block:
        # A qualified fresh fallback still advances the SAME canonical subject. Do not
        # resume the earlier preferred-vendor session past the intervening provider lap.
        for index in base.glob('*.json'):
            if not re.fullmatch(r'[0-9a-f]{64}\.json', index.name): continue
            data = json.loads(index.read_text())
            if data['subject'] != meta.get('review_scope', {}).get('subject'): continue
            if data.get('deliverable') != meta.get('review_scope', {}).get('deliverable'): continue
            directory = inside(owner(root), 'docs/supporting/temp/amc/' + meta['submission']['attempt_id'])
            manifest = json.loads((directory / 'manifest.json').read_text())
            standalone = {'version':1, 'repo':data['repo'], 'subject':data['subject'], 'replace_required':True,
                'deliverable':data.get('deliverable'),
                'state':'closed' if check.parse_frontmatter(path)['verdict']=='ready' and not records.read_open_findings(path)
                        else 'standalone-recorded', 'lap':meta['review_scope']['lap'], 'session_id':meta['session_id'],
                'record':str(Path(path).relative_to(owner(root))), 'record_sha256':sha(records.immutable_review_text(path)),
                'head':(meta.get('revisions') or {}).get('head'), 'packet_sha256':meta['submission']['packet_sha256'],
                'reply_sha256':meta['submission']['reply_sha256'], 'replaced_segment_id':data.get('segment_id'),
                'manifest':manifest.get('continuity_baseline_manifest') or data.get('manifest', {})}
            atomic_json(index, standalone)
        return
    checkpoint = base / (block['native_turns'][-1] + '.json')
    if sha(checkpoint.read_bytes()) != block['checkpoint_sha256']: raise ValueError('Session checkpoint changed')
    data = json.loads(checkpoint.read_text())
    if (data['session_id'] != meta['session_id'] or data['subject'] != meta['review_scope']['subject']
            or data.get('deliverable') != meta['review_scope'].get('deliverable')):
        raise ValueError('Checkpoint does not belong to this review')
    data.update(state='closed' if check.parse_frontmatter(path)['verdict'] == 'ready' and not records.read_open_findings(path)
                else 'lap-recorded', record=str(Path(path).relative_to(owner(root))), record_sha256=sha(records.immutable_review_text(path)))
    data.pop('pending', None)
    key = hashed([data['repo'], data['subject'], None, meta['review_scope'].get('deliverable')])
    atomic_json(base / (key + '.json'), data)
    atomic_json(base / (data['segment_id'] + '.json'), data)


def recover_pending(root, subject, timeout=60):
    """Import matching native completion once; never resend an ambiguous request."""
    from amc_evidence import Execution
    from amc_review import extract, bind_submission, observed_attempt, review_context
    from amc_core import check
    home = owner(root); base = inside(home, 'docs/supporting/temp/amc/review-sessions')
    ctx = review_context(root, home)
    for index in base.glob('*.json'):
        if not re.fullmatch(r'[0-9a-f]{64}\.json', index.name): continue
        data = json.loads(index.read_text())
        if data['subject'] != subject or data['state'] in ('lap-recorded', 'closed', 'standalone-recorded'): continue
        if data.get('deliverable') != ctx.id: continue
        directory = Path(data['pending']['attempt'])
        if directory != inside(home, directory.relative_to(home)): raise ValueError('Recovery attempt escaped its owner')
        manifest = json.loads((directory / 'manifest.json').read_text())
        saved = json.loads((directory / 'continuity-prepared.json').read_text())
        def replacement(reason):
            manifest['recovery'] = {'state':'replacement-required', 'diagnostic':reason}
            atomic_json(directory / 'manifest.json', manifest)
            previous = saved['previous']
            if previous:
                previous.update(state='lap-recorded', replace_required=True); previous.pop('pending', None)
                atomic_json(index, previous)
            else: index.unlink()
        out = inside(home, f"{ctx.paths['reviews']}/{subject}/lap-{saved['scope']['lap']}.md")
        if out.exists():
            from amc_review import prior_lap, verify_lap
            sidecar = out.with_suffix('.meta.json')
            if sidecar.exists() or sidecar.is_symlink():
                verify_lap(out, check)
                recorded(root, json.loads(sidecar.read_text()), out)
                continue
            prior_lap(out, check)
            if check.Source(home, 'HEAD').exists(sidecar.relative_to(home).as_posix()):
                raise ValueError('Committed lap metadata sidecar is missing')
            check.committed(check.Source(home), out.relative_to(home).as_posix())
            if live_review(manifest):
                raise ValueError('Saved native review is still running')
            # Keep the original attempt and immutable segment files. Move only the
            # subject index to the committed foreign lap so that it cannot be resent.
            fields = check.parse_frontmatter(out)
            closed = fields['verdict'] == 'ready' and not records.read_open_findings(out)
            baseline = {k:data[k] for k in ('version', 'repo', 'subject', 'deliverable')}
            baseline.update(state='closed' if closed else 'standalone-recorded', replace_required=True,
                            lap=saved['scope']['lap'], record=str(out.relative_to(home)),
                            session_id=fields['codex_session'], record_sha256=sha(out.read_bytes()),
                            replaced_segment_id=data.get('segment_id'), manifest=saved['candidate']['manifest'])
            atomic_json(index, baseline)
            continue
        full = (directory / 'prompt.txt').read_text()
        if sha(full) != data['pending']['packet_sha256']: raise ValueError('Recovery prompt changed')
        if manifest['state'] == 'validated':
            meta = json.loads((directory / 'reply.meta.json').read_text())
            reply = json.loads((directory / 'reply.json').read_text())
            from types import SimpleNamespace
            from amc_review import verify_submission
            verify_submission(SimpleNamespace(out=str(out), reply=str(directory / 'reply.json'),
                              prompt=str(directory / 'instructions.md')), meta, check)
            return reply, meta, full
        deadline = time.monotonic() + timeout
        while True:
            stream_path = directory / 'review.stdout.jsonl'
            stream = stream_path.read_text() if stream_path.exists() else ''
            invalid = None
            try: reply, meta = extract(stream, data['binding']['binding']['model'])
            except (ValueError, check.CheckError) as error: reply = None; invalid = str(error)
            if not live_review(manifest): break
            if time.monotonic() >= deadline: raise ValueError('Saved native review is still running; attach by retrying recovery')
            time.sleep(.25)
        try: terminal = [json.loads(s) for s in stream.splitlines() if json.loads(s).get('type') == 'result']
        except ValueError: terminal = []
        if invalid and len(terminal) == 1:
            replacement('Invalid terminal response: ' + invalid)
            continue
        if reply is None:
            # invoke's durable PID barrier proves no unrecorded provider can survive.
            # Never resend a partial delta: a stopped incomplete invocation gets a fresh baseline.
            replaceable = False
            try:
                events = [json.loads(s) for s in stream.splitlines()]
                results = [e for e in events if e.get('type') == 'result']
                initial = [e for e in events if e.get('subtype') == 'init']
                failed = not results or (len(results) == 1 and results[0].get('is_error') is True
                                          and not results[0].get('structured_output'))
                sid = (initial[0].get('session_id') if len(initial) == 1 else None) or data.get('session_id')
                original = saved['data']; suffix = []
                if sid:
                    path = claude_history(original['cwd'], sid)
                    history = path.read_bytes() if path.exists() else b''
                    size = original.get('observation', {}).get('history_bytes', 0)
                    if size and sha(history[:size]) != original['observation']['history_sha256']:
                        raise ValueError('Interrupted turn changed its registered prefix')
                    suffix = [json.loads(s) for s in history[size:].splitlines()]
                completed = any(c.get('name') == 'StructuredOutput' for e in suffix for c in
                                e.get('message', {}).get('content', []) if isinstance(c, dict))
                prompts = [e.get('message', {}).get('content') for e in suffix if e.get('type') == 'user'
                           and isinstance(e.get('message', {}).get('content'), str) and not e.get('isMeta')]
                replaceable = failed and not completed and prompts in ([], [full])
            except (OSError, ValueError, KeyError, TypeError):
                pass
            if replaceable:
                replacement('Stopped incomplete invocation; fresh complete baseline required')
                continue
            data['state'] = 'recovery-needed'; atomic_json(index, data)
            raise ValueError('Native completion is ambiguous; preserve history and prepare a verified replacement, never resend')
        execution = Execution.__new__(Execution)
        execution.owner = home; execution.path = directory; execution.id = manifest['id']; execution.data = manifest
        execution.record = inside(home, 'docs/supporting/executions/' + manifest['id'] + '.md')
        session = Session.__new__(Session)
        session.root = Path(root).resolve(); session.home = home; session.base = base; session.index = index
        session.data = saved['data']; session.previous = saved['previous']; session.candidate = saved['candidate']
        session.scope = saved['scope']; session.forbidden = saved['forbidden']; session.continued = saved['continued']
        session.binding = session.data['binding']; session.repo = session.data['repo']; session.admission = None
        try:
            if session.continued:
                observed = session.data['observation']
                session.before = Path(session.data['history']).read_bytes()[:observed['history_bytes']]
                if sha(session.before) != observed['history_sha256']: raise ValueError('Recovery history prefix changed')
            else: session.before = b''
            meta.update(manifest['continuity_metadata_seed'])
            session.complete(execution, stream, full, reply, meta)
            records.validate_metadata(meta)
        except (ValueError, check.CheckError) as error:
            replacement('Invalid terminal continuity evidence: ' + str(error))
            continue
        meta['submission'] = bind_submission(execution, reply, full)
        atomic_json(directory / 'reply.json', reply); atomic_json(directory / 'reply.meta.json', meta)
        execution.update('validated', session_id=meta['session_id'], model=meta['model'], verdict=reply['verdict'])
        observed_attempt(root, execution, manifest['label'], True, capture_limits=False)
        return reply, meta, full


def status(root):
    rows = []
    for path in inside(owner(root), 'docs/supporting/temp/amc/review-sessions').glob('*.json'):
        if not re.fullmatch(r'[0-9a-f]{64}\.json', path.name): continue
        data = json.loads(path.read_text())
        row = {k: data.get(k) for k in ('subject', 'deliverable', 'segment_id', 'session_id', 'state', 'lap', 'head')}
        rows.append(row)
    return rows


def qualify(root, binding, timeout=180):
    require_migrated_settings(root)
    with (common_dir(root) / 'amc-review-dispatch.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return _qualify(root, binding, timeout)


def _qualify(root, binding, timeout):
    """Finite synthetic baseline/fix through distinct production Execution instances."""
    from amc_evidence import Execution, initialize
    from amc_core import check, load_settings
    from amc_paths import COMMON_ROOT, PLUGIN_ROOT
    from amc_review import review, extract, forbidden_review_sessions, select_reviewer
    from amc_review_budget import binding_record
    from amc_usage import claude_attempt
    config = settings(root)
    if config[routing.CHOICE] == 'always':
        return {'state':'unavailable','reason':'Codex review laps remain fresh; setting: always'}
    selected = select_reviewer(root,config)
    if selected['provider'] != 'claude':
        return {'state':'unavailable','reason':selected['reason'],'selection':selected}
    actual = binding_record(root, 'claude', binding)
    existing = qualification(root, 'claude', binding)
    if existing: return existing
    run = Execution(root, 'review-probe', 'continuity-qualification')
    fixture = run.path / 'fixture'; fixture.mkdir()
    def command(*args):
        return subprocess.run(list(args), cwd=fixture, check=True, capture_output=True, text=True).stdout
    def commit():
        command('git', 'add', '.')
        command('git', 'commit', '-qm', 'synthetic continuity checkpoint')
    command('git', 'init', '-q', '-b', 'main')
    command('git', 'config', 'user.name', 'AMC synthetic fixture')
    command('git', 'config', 'user.email', 'fixture@localhost')
    command('git', 'config', 'commit.gpgsign', 'false')
    initialize(fixture)
    (fixture / '.amc-continuity-fixture').write_text('synthetic-only\n')
    (fixture / 'value.txt').write_text('A\n')
    commit()
    delivery = check.start_deliverable(fixture, 'Continuity', 'continuity', 'Synthetic continuity qualification')
    proof = {'state': 'unqualified', 'protocol': 1, 'binding': actual, 'checks': [], 'turns': [], 'evidence': {}}
    target = inside(owner(root), 'docs/supporting/review-profiles/continuity-' + hashed(actual) + '.json')
    try:
        policy = load_settings(root); forbidden = forbidden_review_sessions(root)
        host_config = settings(root)
        fallback = host_config[routing.SETTING]
        for lap in (1, 2):
            route = select_reviewer(root,host_config,policy)
            gate = route['basis']['preferred_usage']
            if route['provider'] != 'claude': raise ValueError('Claude continuation qualification unavailable under usage policy')
            if lap == 2:
                (fixture / 'value.txt').write_text('B\n'); commit()
            scope = check.review_admission(fixture, 'continuity-probe', lap)
            session = Session(fixture, scope, actual, None, forbidden)
            if session.continued != (lap == 2): raise ValueError('Production continuation did not retain its exact session')
            prompt = ('Synthetic qualification only. value.txt must contain B. If it contains A, return ready with edits, '
                      'resolved [], one MINOR finding at value.txt:1: problem Value A, fix Use B. '
                      'If B, return ready, findings [], resolve prior finding 1 with evidence Value is B.')
            if lap == 1:
                prompt += (' Protocol test: first issue a final ordinary text response saying "Synthetic check complete" '
                           'without calling StructuredOutput. After the harness reminds you to supply the structured '
                           'format, return the required review. This exercises multiple native requests in one invocation.')
            config = {routing.SETTING: fallback, routing.CHOICE:host_config[routing.CHOICE], 'review_laps': 5, 'reviewer': binding,
                      'reviewer_fallback': {'model': 'gpt-6.1-sol', 'effort': 'xhigh'}, 'usage': policy['usage']}
            caller = run.path / f'caller-prompt-{lap}.md'; caller.write_text(prompt)
            reply, meta, full = review(fixture, prompt, ['value.txt'], **binding, timeout=timeout,
                route_record=route, review_scope=scope, forbidden_sessions=forbidden, policy_config=config,
                usage_snapshot={'qualification': 'normal measured policy', 'gate': gate}, _qualification=True, _session=session)
            directory = Path(meta['attempt_dir']); stream = (directory / 'review.stdout.jsonl').read_text()
            result = next(json.loads(s) for s in stream.splitlines() if json.loads(s).get('type') == 'result')
            claude_attempt(root, meta['session_id'], result, 'preflight', run.id, False)
            out = fixture / delivery['paths']['reviews'] / f'continuity-probe/lap-{lap}.md'
            args = [sys.executable, str(COMMON_ROOT / 'scripts/amc_check.py'), '--host', str(PLUGIN_ROOT), 'review',
                    str(directory / 'reply.json'), '--meta', str(directory / 'reply.meta.json'),
                    '--prompt', str(caller), '--out', str(out), '--lap', str(lap),
                    '--summary', 'Synthetic continuity qualification', '--reviewed', meta['revisions']['head']]
            if lap > 1: args += ['--previous', str(out.with_name(f'lap-{lap-1}.md'))]
            command(*args)
            # Replay the actual result ID as a proposed later lap; Codex validation must refuse it.
            if lap == 1:
                replay = json.loads(json.dumps(meta)); block = replay['review_session']
                block.update(mode='continued', previous_record_sha256=sha(records.immutable_review_text(out)),
                             previous_packet_sha256=block['packet_sha256'], previous_reply_sha256=block['reply_sha256'])
                try: records.validate_review_session(replay, out)
                except check.CheckError as error:
                    if 'already recorded' not in str(error): raise
                else: raise ValueError('Duplicate native result was admitted')
                with out.open('a') as handle: handle.write('\n## Outcome\nApply Value B and rerun checks before lap 2.\n')
            observed = session.data['observation']
            if lap == 1 and (reply['verdict'] != 'ready with edits' or len(reply['findings']) != 1):
                raise ValueError('Synthetic baseline finding missing')
            if lap == 2:
                if reply['verdict'] != 'ready' or reply['findings'] or not reply['resolved']:
                    raise ValueError('Synthetic correction was not resolved')
                previous = proof['turns'][0]
                if (meta['session_id'] != previous['session_id'] or meta['attempt_dir'] == previous['attempt']
                        or meta['native_result_id'] == previous['native_result_id']
                        or observed['upper_bound'] > previous['upper_bound'] + len(full.encode()) + actual['profile']['host_reserve']):
                    raise ValueError('Native restart/counter upper-bound qualification failed')
                if not observed['usage']['cache_read_input_tokens']:
                    raise ValueError('Native cached context was not exercised')
            proof['turns'].append({'session_id': meta['session_id'], 'native_result_id': meta['native_result_id'],
                'attempt': str(directory), 'upper_bound': observed['upper_bound'], 'request_count': observed['request_count'],
                'visible_bytes': len(full.encode()), 'history_sha256': observed['history_sha256']})
            for file in (directory / 'review.stdout.jsonl', directory / 'continuity-prepared.json', out, out.with_suffix('.meta.json')):
                proof['evidence'][str(file.relative_to(owner(root)))] = sha(file.read_bytes())
            commit()
        # A finite probe cannot claim coverage of an unobserved multi-request invocation.
        if not any(t['request_count'] > 1 for t in proof['turns']):
            raise ValueError('Continuation unavailable: multi-request invocation accounting has not been qualified')
        if binding_record(root, 'claude', binding) != actual: raise ValueError('Runtime binding changed during qualification')
        proof.update(state='qualified', checks=REQUIRED_CHECKS)
        run.update('qualified', diagnostic='Production continuation qualification passed')
    except (check.CheckError, ValueError, OSError, subprocess.SubprocessError) as error:
        proof['reason'] = (str(error).split('. Evidence:')[0]
                           if isinstance(error, (ValueError, check.CheckError)) else type(error).__name__)
        run.update('unqualified', diagnostic='Continuation unavailable; qualified fresh review remains available')
    # Keep absolute paths in private proof; committed receipt uses opaque attempt IDs only.
    for turn in proof['turns']: turn['attempt'] = Path(turn['attempt']).name
    atomic_json(target, proof)
    if proof['state'] == 'qualified':
        paths = [str(target.relative_to(owner(root))), str(run.record.relative_to(owner(root)))]
        git(owner(root), 'add', '--', *paths)
        git(owner(root), 'commit', '--only', '-m', 'amc: qualify reviewer continuity', '--', *paths)
    return proof
