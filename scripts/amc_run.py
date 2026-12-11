#!/usr/bin/env python3
"""Fresh native stage threads with visible progress and real decisions."""
import argparse
import hashlib
import json
import os
import re
import sys
import uuid
import amc_questions as questions
from pathlib import Path
from amc_core import check, project_status
from amc_paths import COMMON_ROOT
from amc_manage import ask, controller_lock, decision, execution_choice, initialize, save_commit
from amc_questions import Pending
from amc_rpc import AppServer
from amc_state import (PLUGIN_ROOT, approved_spec, atomic_json, common_dir, git, grant_valid, main_spec_hash,
                       require_migrated_settings, revoke, scope_complete, settings, spec_hash,
                       context as deliverable_context, deliverable_id, decision_roots)
from amc_usage import budget, codex_limits, codex_tokens, read_ledger, register, refresh_from_server
from amc_git import checkpoint as archive_checkpoint

ASK_TOOL = {'type':'function', 'name':'amc_ask_user',
            'description':'Ask the real user one AMC decision. Include all relevant summaries and options. No secrets. Never answer on their behalf.',
            'inputSchema':{'type':'object','properties':{'question':{'type':'string'},
                           'options':{'type':'array','items':{'type':'string'}},
                           'inputs':{'type':'array','items':{'type':'string'},
                                     'description':'Project-relative subject and relevant input files whose contents bind this decision; [] only when no additional subject exists.'},
                           'choices':{'type':'array','items':questions.CHOICE_SCHEMA}},
                           'required':['question'], 'oneOf':[{'required':['choices','inputs']},{'required':['options']}],
                           'additionalProperties':False}}
OUTCOME = {'type':'object','properties':{'status':{'type':'string','enum':['done','renew','paused','blocked']},
                                       'summary':{'type':'string'}},'required':['status','summary'],'additionalProperties':False}
USAGE_TOOL = {'type':'function','name':'amc_usage','description':'Refresh account limits and check the actual worker/reviewer batch before dispatch.',
              'inputSchema':{'type':'object','properties':{'provider':{'type':'string','enum':['codex','claude']},
                            'count':{'type':'integer','minimum':1}},'required':['provider','count'],'additionalProperties':False}}


def build_waves(status):
    phase = next((p for p in status['phases'] if p['n']==status['active_phase']), {})
    return {w['wave']:{b['slug']:b['status'] for b in w['briefs']} for w in phase.get('waves',[])}


def current_wave(status):
    return next((n for n,briefs in build_waves(status).items() if any(s!='merged' for s in briefs.values())), None)


def validate_renewal(root, before, after, checkpoint, original_spec):
    """A model's renew label is insufficient: require one completed, saved build wave."""
    wave = current_wave(before)
    old, new = build_waves(before), build_waves(after)
    if (before['stage'] != 'build' or after['stage'] != 'build' or wave is None
            or after['active_phase'] != before['active_phase']
            or before['branch'] != after['branch'] or after['branch'] != deliverable_context(root).branch(before['active_phase'])
            or set(old) != set(new) or any(set(old[n]) != set(new[n]) for n in old)
            or not all(s=='merged' for s in new[wave].values())
            or any(old[n] != new[n] for n in old if n != wave)
            or current_wave(after) is None or current_wave(after) <= wave):
        raise ValueError('Context renewal requires exactly one completed wave in the same build phase')
    if spec_hash(root) != original_spec:
        raise ValueError('Spec changed across wave renewal; save and resolve authority before continuing')
    handoff = deliverable_context(root).paths['handoff']
    git(root,'cat-file','-e','HEAD:' + handoff)
    if not git(root,'diff','--name-only',checkpoint,'HEAD','--',handoff):
        raise ValueError('Wave renewal requires a newly committed handoff')
    namespace, phase = after['branch'].rsplit('/', 1)
    brief_ref = f'branch refs/heads/{namespace}/brief/{phase}/'
    if any(line.startswith(brief_ref)
           for line in git(root,'worktree','list','--porcelain').splitlines()):
        raise ValueError('Wave renewal has an active brief worktree; finish and remove it first')


class Controller:
    def __init__(self, root, server_factory=AppServer, input_fn=None, output=print):
        self.root = Path(root).resolve()
        self.directory = common_dir(root)
        self.path = self.directory / 'amc-controller.json'
        self.state = json.loads(self.path.read_text()) if self.path.exists() else {}
        self.server_factory, self.input_fn, self.output = server_factory, input_fn, output
        self.final = None
        self.answers = []
        self.dispatched = 0

    def save(self):
        atomic_json(self.path, self.state)

    def present(self, boundary, pending=None):
        # Optional presentation cannot alter a question receipt or workflow result.
        try:
            if settings(self.root)['presentation']['progress'] != 'sites': return
            if not hasattr(self.input_fn, 'presentation'): return
            from amc_sites import RelayState
            event = RelayState(self.root).request(boundary, pending)
            if event: self.input_fn.presentation(event)
        except Exception:
            if not self.state.get('presentation_unavailable'):
                self.output('Optional progress refresh unavailable; continue with native progress.')
                self.state['presentation_unavailable'] = True
                self.save()

    def question(self, question, options, durable=True, kind=None, context=None, inputs=None):
        kind = kind or ('stage' if durable else 'recovery')
        current_scope = questions.scope(self.root, kind, question, context, inputs)
        offered = questions.choices(options)
        old = self.state.get('pending') or {}
        same = (old.get('question') == question and old.get('kind', 'stage') == kind
                and old.get('context') == context
                and old.get('inputs') == inputs
                and questions.choices(old.get('choices', old.get('options', []))) == offered)
        if old and not same:
            if kind != 'recovery' or not self.state.get('recovery_required'):
                raise Pending('Another question is pending; preserve it and resume that decision first')
            self.state.setdefault('superseded_questions', []).append(old)
        if same and old and old.get('version') != 2:
            self.state.setdefault('expired_questions', []).append(old)
            self.state.update(pending=None, state='saved')
            self.state.pop('stage_pending', None)
            self.save()
            raise Pending('Legacy question has no deliverable binding; ask a fresh scoped question')
        if same and old.get('version') == 2 and old['scope'] != current_scope:
            self.state.setdefault('expired_questions', []).append(old)
            self.state.update(pending=None, state='saved')
            if kind == 'stage': self.state.pop('stage_pending', None)
            self.save()
            raise Pending(f'Question scope changed for {old["id"]}; refresh the question from current records before asking again')
        if same and kind != 'permission' and old.get('version') == 2:
            pending = old
        else:
            pending = questions.pending(question, options, current_scope, kind,
                        durable=durable, context=context, inputs=inputs,
                        legacy_options=all(isinstance(o, str) for o in options))
        if durable:
            prefix = 'wave' if kind == 'wave' else 'question'
            folder = ('docs/supporting/project-decisions' if current_scope['deliverable'] is None
                      or kind in ('setup','recovery','intake-idea','intake-change')
                      else deliverable_context(self.root).paths['decisions'])
            pending.setdefault('record', f'{folder}/{prefix}-{pending["id"]}.md')
        self.state.update(state='pending', pending=pending)
        self.save()
        self.present('question', pending)
        receipts = self.state.setdefault('question_receipts', {})
        if pending['id'] in receipts and kind != 'permission':
            receipt = receipts[pending['id']]
            if receipt.get('record'):
                from amc_evidence import inside
                path = inside(self.root, receipt['record'])
                if (not any(receipt['record'].startswith(p) for p in decision_roots(self.root)) or not path.is_file()
                        or hashlib.sha256(path.read_bytes()).hexdigest() != receipt['record_sha256']):
                    raise ValueError('Consumed decision record is missing or changed; no new action authorized')
            self.state.update(pending=None, state='saved'); self.save()
            return dict(receipt, replayed=True)
        envelope = pending.get('received')
        if envelope is None:
            if self.input_fn is not None:
                if hasattr(self.input_fn, 'set_pending_persist'):
                    self.input_fn.set_pending_persist(self.save)
                raw = (self.input_fn.question(pending) if hasattr(self.input_fn, 'question')
                       else self.input_fn(question, pending['options']))
            elif sys.stdin.isatty():
                pending['numbered'] = True; self.save()
                raw = ask(question, pending['choices'])
            else:
                self.output(question + '\nOptions: ' + ' | '.join(pending['options']))
                raise Pending('A real user answer is required. Run amc_run.py in your terminal to continue.')
            try:
                envelope = questions.answer(pending, raw)
            except (ValueError, TypeError) as error:
                try: json.dumps(raw); retained = raw
                except TypeError: retained = {'invalid_type': type(raw).__name__}
                pending.setdefault('unapplied_answers', []).append(retained)
                self.save()
                raise Pending(str(error) + '; decision remains pending') from error
            pending['received'] = envelope
            self.save()  # Exact response survives interruption before a decision file is published.
        try:
            valid = pending['scope'] == questions.scope(self.root, kind, question, context, inputs)
        except (OSError, ValueError):
            valid = False
        provenance = questions.provenance(pending, envelope, valid)
        relay_session = getattr(self.input_fn, 'session_id', None)
        if relay_session: provenance['relay_session'] = relay_session
        value = questions.selected_value(pending, envelope) if valid else None
        raw_answer = envelope['answer']
        if kind == 'wave':
            self.state['wave_gate']['received']={'question':question,'options':pending['choices'],'answer':raw_answer,
                                               'provenance':provenance,'record':pending['record']}
            self.state['wave_gate']['received_choice'] = value
            self.save()  # The real answer and destination survive a crash around file publication.
        record = decision(self.root, question, pending['choices'], raw_answer, provenance=provenance,
                          record=pending.get('record')) if durable else None
        reply = dict(envelope, record=record, provenance=provenance, choice=value,
                     scope_valid=valid, replayed=False)
        if record: reply['record_sha256'] = hashlib.sha256((self.root / record).read_bytes()).hexdigest()
        if not valid:
            reply.update(selected_option_id=None, selection_source='free-text')
        receipts[pending['id']] = reply
        self.state.update(state='saved' if kind=='wave' else 'running', pending=None)
        if record:
            if record not in self.answers: self.answers.append(record)
            if record not in self.state.setdefault('answers', []): self.state['answers'].append(record)
        if kind == 'wave':
            self.state['wave_gate']['response'] = {'answer':raw_answer, 'choice':value, 'record':record,
                'scope_valid': valid,
                'sha256':hashlib.sha256((self.root/record).read_bytes()).hexdigest()}
        self.save()
        return reply

    def request(self, method, params):
        try:
            return self._request(method, params)
        except (ValueError, KeyError, TypeError) as error:
            if method != 'item/tool/call': raise
            return {'success':False,'contentItems':[{'type':'inputText','text':str(error)}]}

    def _request(self, method, params):
        tool = params.get('tool') if method == 'item/tool/call' else None
        gated = tool == 'amc_ask_user' or method in (
            'item/tool/requestUserInput', 'item/commandExecution/requestApproval',
            'item/fileChange/requestApproval', 'item/permissions/requestApproval')
        if gated and self.state.get('stage') and 'deliverable' in self.state:
            self.check_stage_deliverable()
        if method == 'item/tool/call' and params.get('tool') == 'amc_usage':
            args=params['arguments']
            if isinstance(args,str): args=json.loads(args)
            from amc_core import load_settings
            refresh = refresh_from_server(self.root, getattr(self, 'server', None))
            result=budget(self.root,args['provider'],args['count'],load_settings(self.root)['usage'])
            readings = {k:v for k,v in read_ledger(self.root)['windows'].items() if k.startswith(args['provider']+'_')}
            return {'success':True,'contentItems':[{'type':'inputText','text':json.dumps({'decision':result,'windows':readings,'refresh':refresh})}]}
        if method == 'item/tool/call' and params.get('tool') == 'amc_ask_user':
            args = params['arguments']
            if isinstance(args,str): args=json.loads(args)
            if ('choices' in args) == ('options' in args):
                raise ValueError('Provide choices or legacy options, not both')
            if 'choices' in args and 'inputs' not in args:
                raise ValueError('Structured questions require explicit subject/input paths; use [] only for a decision with no additional subject')
            answer = self.question(args['question'], args.get('choices', args.get('options')), inputs=args.get('inputs'))
            return {'success':True,'contentItems':[{'type':'inputText','text':json.dumps(answer)}]}
        if method == 'item/tool/requestUserInput':
            answers = {}
            ids = [q.get('id') for q in params['questions']]
            if any(not isinstance(i, str) or not i for i in ids) or len(set(ids)) != len(ids):
                raise ValueError('Native question IDs must be nonempty and unique')
            for q in params['questions']:
                choices = [dict(id=f'option-{i}', label=o['label'], description=o['description'], aliases=[])
                           for i, o in enumerate(q.get('options') or [], 1)]
                reply = self.question(q['question'], choices, context={'native_question_id': q['id']})
                if not reply['scope_valid']:
                    raise Pending('Question scope changed; answer saved without authority. Ask from current records.')
                if choices and reply['selected_option_id'] is None:
                    self.state.setdefault('unapplied_native_answers', []).append({'native_id':q['id'],'reply':reply})
                    self.save()
                    raise Pending('Native choice was not authorized; response retained. Obtain a fresh correlated answer.')
                selected = next((c['label'] for c in reply['provenance']['choices']
                                 if c['id'] == reply['selected_option_id']), reply['answer'])
                answers[q['id']] = {'answers':[selected]}
            return {'answers':answers}
        if method in ('item/commandExecution/requestApproval', 'item/fileChange/requestApproval'):
            # Permissions are about this exact host request, never a blanket AMC grant.
            answer = self.question('Host permission request: ' + json.dumps(params, ensure_ascii=False),
                                   ['accept','decline','cancel'], durable=False, kind='permission',
                                   context={'method':method, 'params':params})['choice']
            return {'decision':answer if answer in ('accept','decline','cancel') else 'cancel'}
        if method == 'item/permissions/requestApproval':
            answer = self.question('Host permissions: ' + json.dumps(params, ensure_ascii=False),
                                   ['approve requested permissions for this turn','decline'], durable=False,
                                   kind='permission', context={'method':method, 'params':params})['choice']
            return {'permissions':params['permissions'] if answer == 'approve requested permissions for this turn' else {}, 'scope':'turn'}
        from amc_evidence import Execution
        evidence = Execution(self.root,'host-request','unsupported',public=False)
        atomic_json(evidence.path/'request.json', {'method':method,'params':params})
        evidence.update('blocked',diagnostic='Unsupported host request; no approval inferred')
        self.state['unsupported_request'] = str(evidence.path)
        self.save()
        raise ValueError(f'Unsupported server request {method}; no approval inferred. Evidence: {evidence.path}')

    def event(self, event):
        try:
            self._event(event)
        except (KeyError, ValueError, TypeError, OSError) as error:
            method = event.get('method','')
            item = event.get('params',{}).get('item',{})
            tracking = item.get('type') == 'subAgentActivity'
            if not tracking and method not in ('thread/tokenUsage/updated','account/rateLimits/updated'):
                raise
            if tracking: self.state['worker_tracking_failed'] = True
            if not self.state.get('telemetry_warning'):
                self.output('Telemetry unavailable: ' + str(error))
                self.state['telemetry_warning'] = True
            self.save()

    def stage_label(self):
        ctx = deliverable_context(self.root, required=False)
        return self.state['stage'] + (f' deliverable {ctx.id}' if ctx else '') + (f" phase {self.state['phase']}" if self.state.get('phase') else '')

    def _event(self, event):
        method, params = event.get('method'), event.get('params', {})
        if method == 'item/agentMessage/delta':
            self.output(params.get('delta',''), end='', flush=True)
        elif method == 'thread/tokenUsage/updated':
            codex_tokens(self.root, params['threadId'], params['tokenUsage']['total'])
        elif method == 'account/rateLimits/updated':
            codex_limits(self.root, params)
        elif method in ('item/started','item/completed'):
            item = params.get('item', {})
            kind = item.get('type')
            if kind == 'subAgentActivity':
                sid, activity = item['agentThreadId'], item['kind']
                workers = self.state.setdefault('workers', {})
                if activity == 'started':
                    workers[sid] = item.get('agentPath', 'unknown')
                    role = re.match(r'amc_(design_writer|writer|checker|scout|builder)_', item.get('agentPath','').split('/')[-1])
                    register(self.root, sid, 'codex', role[1] if role else 'unknown', self.stage_label(), item.get('model','unknown'),item.get('reasoningEffort'))
                elif activity in ('completed','interrupted'):
                    workers.pop(sid,None)
                self.save()
                self.output(f'\n[{activity}] {item.get("agentPath",sid)}')
            elif kind == 'agentMessage' and method == 'item/completed':
                text = item.get('text','')
                try:
                    candidate=json.loads(text)
                    if isinstance(candidate,dict) and set(candidate)=={'status','summary'}: self.final=candidate
                except json.JSONDecodeError:
                    pass
            elif method == 'item/started' and kind in ('commandExecution','fileChange'):
                self.output(f'\n[{kind}] {item.get("command", "project files")}')

    def recover(self):
        snapshot = archive_checkpoint(self.root, self.state.get('archive_baseline'), recover=True)
        self.state['archive_baseline'] = snapshot
        lock = self.directory / check.RUN_LOCK
        # Retire old questions before granting any dirty decision-record exemption.
        pending = self.state.get('pending')
        expired = []
        if pending and pending.get('kind') in ('policy', 'policy-recovery'):
            expired.append(pending)
            self.state['pending'] = pending = None
        parked = self.state.pop('policy_pending', None)
        if parked:
            expired.append(parked)
        if expired:
            self.state.setdefault('expired_questions', []).extend(expired)
            if not pending and self.state.get('state') == 'pending':
                self.state['state'] = 'saved'
            if not pending and self.state.get('thread') and lock.exists():
                self.state['recovery_required'] = True
        self.save()
        dirty = git(self.root,'status','--porcelain')
        gate=self.state.get('wave_gate') or {}
        if dirty and gate and not gate.get('complete'):
            from amc_core import _dirty
            own=set(gate.get('records',[])) | {r.get('record') for r in (gate.get('received') or {},gate.get('response') or {})}
            if set(_dirty(self.root)) <= own:dirty=''  # Validated/recovered by wave_gate, never swept into other work.
        if dirty and pending and pending.get('received') and pending.get('record'):
            from amc_core import _dirty
            if set(_dirty(self.root)) <= {pending['record']}:
                dirty = ''  # The replayed decision writer checks the exact existing contents.
        kind = pending.get('kind', 'stage' if pending.get('durable') else 'permission') if pending else None
        if kind == 'stage':
            self.state['stage_pending'] = pending
            self.state['pending'] = None
        if kind in ('setup','wave') and pending.get('version') == 2:
            # Recovery has its own questions. Preserve the owner's exact pending
            # envelope until the setup/wave consumer can resume it.
            self.state['resume_pending'] = pending
            self.state['pending'] = None
            self.save()
        if (self.state.get('recovery_required') or self.state.get('state') in ('running','interrupted') or self.state.get('workers')
                or (kind in ('stage','permission') and self.state.get('thread'))):
            self.state['recovery_required'] = True
            self.save()  # EOF at this question must not erase recovery or the original stage question.
            answer = self.question('The prior AMC controller did not finish. Verify its process and workers have stopped; preserve all work. Resume from saved records?', ['workers stopped; resume','stop'], durable=False)['choice']
            if answer != 'workers stopped; resume': raise Pending('Recovery not confirmed')
            self.state['workers']={}
            self.state['recovery_required'] = False
        if lock.exists():
            answer = self.question('An AMC stage lock remains: '+lock.read_text()+'. After verifying no stage is running, release it for this resume?', ['release verified stale lock','stop'], durable=False)['choice']
            if answer != 'release verified stale lock': raise Pending('Held run lock preserved')
            lock.unlink()
        saved_stage = self.state.get('stage_pending')
        if saved_stage:
            self.state['pending'] = saved_stage
            reply = self.question(saved_stage['question'], saved_stage.get('choices', saved_stage.get('options', [])),
                                  context=saved_stage.get('context'), inputs=saved_stage.get('inputs'))
            self.state.pop('stage_pending', None)
            if not reply['scope_valid']:
                raise Pending('Saved answer has changed scope; obtain a fresh stage question')
        elif not (self.state.get('pending', {}) or {}).get('version') == 2 or kind == 'permission':
            # Permission grants cannot be replayed into a new thread. The host will request again.
            self.state['pending']=None
        self.state.pop('control_pending', None)  # Legacy controls never grant a fresh request.
        if dirty:
            answer = self.question('Saved working-tree changes require a decision.\n'+dirty+'\nKeep them for this stage to inspect and resume?', ['keep and resume','stop'],durable=False)['choice']
            if answer != 'keep and resume': raise Pending('Dirty work preserved')
            self.state['kept_dirty']=True
        if self.state.get('resume_pending'):
            if self.state.get('pending'):
                raise Pending('A recovery question remains unresolved; saved control question is preserved')
            self.state.update(pending=self.state.pop('resume_pending'), state='pending')
        self.save()

    def wave_gate(self):
        """Controller owns this boundary decision, so a fresh model cannot skip/repeat it."""
        gate = self.state.get('wave_gate')
        if gate and gate.get('blocked'):
            if not self.refresh_wave_gate(gate): return 'stop'
        if not gate or gate.get('complete'): return 'continue'
        gate.setdefault('expected_head',git(self.root,'rev-parse','HEAD'))
        gate.setdefault('spec_hash',spec_hash(self.root))
        gate.setdefault('config',settings(self.root))
        gate.setdefault('records',[])
        self.save()
        response = gate.get('response')
        if response is None and gate.get('received'):
            received=gate['received']
            path=decision(self.root,**received)
            response=gate['response']={'answer':received['answer'],'record':path,
                                      'scope_valid':received.get('provenance', {}).get('scope_valid', True),
                                      'sha256':hashlib.sha256((self.root/path).read_bytes()).hexdigest()}
            if 'received_choice' in gate: response['choice'] = gate['received_choice']
            if path not in self.state.setdefault('answers',[]):self.state['answers'].append(path)
            self.state.update(state='saved',pending=None);self.save()
        if response and not (self.root/response['record']).exists():
            gate.setdefault('lost_responses',[]).append({'response':response,'received':gate.get('received')})
            gate.pop('received',None);gate.pop('response',None);response=None
            self.output('The prior wave answer survives in controller state, but its decision file is missing. Preserved it; asking again to create a valid record.')
            self.save()
        def meaning(value):
            if value is None: return None
            if 'choice' in value: return value['choice']
            legacy = {'id': 'legacy-wave', 'question': 'Legacy wave decision', 'options': ['continue', 'stop']}
            return questions.selected_label(legacy, questions.answer(legacy, value['answer']))
        while meaning(response) not in ('continue','stop'):
            next_work = f'wave {gate["next_wave"]}' if gate['next_wave'] else ('merge' if gate.get('continue_chain',True) else 'finish this build stage and save the merge handoff')
            self.question(f'Phase {gate["phase"]} wave {gate["wave"]} is committed. Continue to {next_work}, or stop here?',
                          ['continue','stop'], kind='wave', context={k:gate[k] for k in ('phase','wave','next_wave')})
            response = gate['response']
            if not self.save_wave_answer(gate,response): return 'stop'
        path = response['record']
        if not self.save_wave_answer(gate,response): return 'stop'
        contents = (self.root/path).read_bytes()
        # Commit the real answer before recording its receipt; never accept a model-authored substitute.
        if git(self.root,'show','HEAD:'+path) != contents.decode().strip():
            raise ValueError('Wave decision is not committed unchanged')
        gate.update(complete=True, sha256=hashlib.sha256(contents).hexdigest())
        self.state.update(state='saved',checkpoint=git(self.root,'rev-parse','HEAD'))
        self.save()
        return meaning(response)

    def refresh_wave_gate(self, gate):
        """Preserve an invalid answer, then require a fresh decision at a stable boundary."""
        from amc_core import _dirty
        from amc_evidence import inside
        response = gate.get('response')
        if not response or git(self.root,'branch','--show-current') != deliverable_context(self.root).branch(gate['phase']):
            self.output('Wave continuation remains unresolved; restore its phase boundary before asking again.')
            return False
        path = response['record']; target = inside(self.root,path)
        if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != response['sha256']:
            raise ValueError('Invalidated wave answer record is missing or changed; preserve and resolve it')
        try:
            lock = check._take_run_lock(self.root, 'refresh invalid wave decision', unlink_on_error=True)
        except FileExistsError:
            self.output('Wave continuation remains unresolved while a stage lock exists.'); return False
        try:
            transactions = ('MERGE_HEAD','CHERRY_PICK_HEAD','REVERT_HEAD','sequencer','rebase-apply','rebase-merge','index.lock')
            if (any((self.directory/name).exists() for name in transactions)
                    or set(_dirty(self.root)) - {path}
                    or set(git(self.root,'diff','--cached','--name-only').splitlines()) - {path}):
                self.output('Resolve changed project work before the fresh wave question.'); return False
            before = git(self.root,'rev-parse','HEAD')
            save_commit(self.root,[path],'build: preserve invalidated wave answer before asking again')
            if (set(git(self.root,'diff','--name-only',before,'HEAD').splitlines()) - {path}
                    or git(self.root,'status','--porcelain')
                    or git(self.root,'branch','--show-current') != deliverable_context(self.root).branch(gate['phase'])):
                self.output('Project changed during wave recovery; continuation remains unresolved.'); return False
            archive_checkpoint(self.root,self.state.get('archive_baseline'))
            gate.setdefault('invalidated_responses',[]).append({
                'reason':gate['blocked'],'response':response,'received':gate.get('received')})
            if path not in gate.setdefault('records',[]): gate['records'].append(path)
            for key in ('response','received','received_choice','committing','blocked','sha256'):
                gate.pop(key,None)
            gate.update(complete=False,expected_head=git(self.root,'rev-parse','HEAD'),
                        spec_hash=spec_hash(self.root),config=settings(self.root))
            pending = self.state.get('pending')
            if pending and pending.get('kind') == 'wave':
                self.state.setdefault('expired_questions',[]).append(pending)
                self.state['pending'] = None
            self.save()
            self.output('The prior wave answer was invalidated and preserved. A fresh scoped decision is required.')
            return True
        finally: lock.unlink()

    def save_wave_answer(self, gate, response):
        path = response['record']
        if hashlib.sha256((self.root/path).read_bytes()).hexdigest() != response['sha256']:
            raise ValueError('Saved wave answer changed; preserve it and resolve the decision record')
        if not response.get('scope_valid', True):
            gate.update(complete=False, blocked='Question scope changed while waiting; answer retained without authority')
            self.state.update(state='saved', checkpoint=git(self.root, 'rev-parse', 'HEAD'))
            self.save(); self.output(gate['blocked'])
            return False
        # Reacquire the stage lock for this short checkpoint write; controller lock is already held.
        try:
            lock = check._take_run_lock(self.root, 'controller wave decision', unlink_on_error=True)
        except FileExistsError: raise ValueError('A stage lock appeared while awaiting the wave decision') from None
        try:
            head=git(self.root,'rev-parse','HEAD')
            marker=gate.get('committing')
            if marker and head!=gate['expected_head']:
                parents=git(self.root,'rev-list','--parents','-n','1',head).split()[1:]
                changed_paths=set(git(self.root,'diff','--name-only',gate['expected_head'],head).splitlines())
                if (parents==[marker['head']] and changed_paths=={marker['record']}
                        and git(self.root,'log','-1','--format=%B')==marker['message']
                        and git(self.root,'show','HEAD:'+path)==(self.root/path).read_text().strip()):
                    gate['expected_head']=head  # Recover exactly our decision-only commit.
            if head != gate['expected_head']:
                try:
                    git(self.root, 'merge-base', '--is-ancestor', gate['expected_head'], head)
                    changed_paths = set(git(self.root, 'diff', '--name-only', gate['expected_head'], head).splitlines())
                    if changed_paths and all(any(p.startswith(prefix) for prefix in decision_roots(self.root)) and p.endswith('.md') for p in changed_paths):
                        gate['expected_head'] = head  # Unrelated records do not change the document scope.
                except ValueError:
                    pass
            from amc_core import _dirty
            transaction=any((self.directory/name).exists() for name in
                            ('MERGE_HEAD','CHERRY_PICK_HEAD','REVERT_HEAD','sequencer','rebase-apply','rebase-merge','index.lock'))
            changed=(head!=gate['expected_head'] or git(self.root,'branch','--show-current')!=deliverable_context(self.root).branch(gate['phase'])
                     or spec_hash(self.root)!=gate['spec_hash'] or settings(self.root)!=gate['config'] or transaction
                     or bool(set(_dirty(self.root))-{path})
                     or bool(set(git(self.root,'diff','--cached','--name-only').splitlines())-{path}))
            if changed:
                gate.update(complete=False,blocked='Project changed while the wave question was pending; decision kept without committing onto changed work')
                self.state.update(state='saved',checkpoint=head);self.save()
                self.output(gate['blocked']+'; paused for recovery.');return False
            if path not in gate['records']:gate['records'].append(path)
            message=f'build phase {gate["phase"]}: wave {gate["wave"]} decision {Path(path).stem}'
            gate['committing']={'head':gate['expected_head'],'record':path,'sha256':response['sha256'],'message':message}
            self.save()
            save_commit(self.root,[path],message)
            # Only our decision record may have changed since the checked head.
            changed_paths = set(git(self.root,'diff','--name-only',gate['expected_head'],'HEAD').splitlines())
            changed = changed or not changed_paths <= {path} or bool(git(self.root,'status','--porcelain'))
            archive_checkpoint(self.root,self.state.get('archive_baseline'))
            gate['expected_head']=git(self.root,'rev-parse','HEAD')
            gate.pop('committing',None)
        finally: lock.unlink()
        if changed:
            gate.update(complete=False,blocked='Project changed while the wave question was pending')
            self.state.update(state='saved',checkpoint=gate['expected_head']);self.save()
            self.output(gate['blocked']+'; saved the real answer and paused for recovery.')
            return False
        self.save()
        return True

    def chain_setup(self, status):
        """Select authority once, or renew it explicitly at a clean changed boundary."""
        if git(self.root, 'status', '--porcelain'):
            self.state['chain'] = {'mode':'guided', 'phase':status['active_phase'],
                                   'spec_hash':spec_hash(self.root), 'deferred':True}
            self.save()
            return True  # Resume kept work with normal stops; choose mode after its clean checkpoint.
        choice = execution_choice(self.root, lambda q,o: self.question(q,o,durable=False,kind='setup'))
        self.state['state'] = 'saved'
        if choice in ('stop','done'):
            self.state['chain'] = None
            self.save()
            return False
        config = settings(self.root)
        self.state['chain'] = {'mode':config['mode'], 'phase':status['active_phase'],
                               'spec_hash':spec_hash(self.root),
                               'grant_record':(config.get('grant') or {}).get('approval_record')}
        self.save()
        return True

    def chain_boundary(self, status):
        """Return run/done/paused; a changed authority is a real in-chat decision."""
        if status['stage'] not in ('plan','briefs','build','merge'):
            self.output('PBBM requires an approved specification. Next command: ' + str(status.get('next')))
            return 'paused'
        approved_spec(self.root)
        if spec_hash(self.root) != main_spec_hash(self.root):
            raise ValueError('PBBM requires the same approved spec committed on main; preserve and resolve the changed scope first')
        config = settings(self.root)
        if config['active_host'] != 'codex':
            raise ValueError('Active host changed; preserve this checkpoint for the selected host')
        chain = self.state.get('chain')
        if chain and chain.get('complete'): chain = None
        valid_grant = grant_valid(self.root, config, status['active_phase'])
        if chain and chain['mode']=='guided' and (valid_grant or
                (not self.dispatched and chain['phase'] != status['active_phase'])):
            chain = None
        if (chain and not self.dispatched and chain['mode']=='one-shot'
                and (chain.get('grant_record') != (config.get('grant') or {}).get('approval_record')
                     or scope_complete(self.root,config))):
            chain = None
        if not chain:
            self.state['chain'] = None
        if not chain and valid_grant:
            chain = {'mode':'one-shot','phase':status['active_phase'], 'spec_hash':spec_hash(self.root),
                     'grant_record':config['grant']['approval_record']}
            self.state['chain'] = chain
            self.save()
        if (chain and chain['mode']=='one-shot'
                and chain.get('grant_record') == (config.get('grant') or {}).get('approval_record')
                and scope_complete(self.root, config)):
            revoke(self.root)
            chain['complete'] = True
            self.save()
            return 'done'
        unchanged = (chain and chain['spec_hash'] == spec_hash(self.root) == main_spec_hash(self.root))
        if unchanged and chain['mode']=='guided' and config['mode']=='guided' and not chain.get('deferred'):
            if status['active_phase'] != chain['phase']:
                chain['complete'] = True
                self.save()
                return 'done'
            return 'run'
        if (unchanged and chain['mode']=='one-shot' and grant_valid(self.root,config,status['active_phase'])
                and chain.get('grant_record') == config['grant']['approval_record']):
            return 'run'
        if unchanged and chain.get('deferred') and git(self.root,'status','--porcelain'):
            return 'run'
        if chain or config['mode']=='one-shot':
            self.output('PBBM execution authority needs a current choice; prior mode/scope will not be extended silently.')
        return 'run' if self.chain_setup(status) else 'paused'

    def prompt(self, status, argument):
        ctx = deliverable_context(self.root)
        scope = {key: getattr(ctx, key) for key in ('id', 'title', 'slug', 'base', 'paths', 'run_root')}
        return (f'Run exactly one AMC stage: {status["stage"]}; phase {status["active_phase"]}. '
                f'Pinned deliverable and paths: {json.dumps(scope)}. '
                'Use these resolved paths for all intake/spec/phase/review/decision/design/handoff records and branch names. '
                f'Project root: {self.root}. Plugin root: {PLUGIN_ROOT}. Common root: {COMMON_ROOT}. '
                'Read reference/host-codex.md in the plugin and reference/session.md in Common root, then follow the common and stage procedures. '
                'A spec revision argument explicitly selects spec even when saved status is past spec. Record the revision request verbatim; review and obtain actual approval before returning done. '
                'You are explicitly instructed to delegate writer/checker/builder/scout work to native subagents with fresh context and the configured model/effort. '
                'Use task names amc_<role>_<slug>; give exact worktree paths. You orchestrate; do not write the product yourself. '
                'Use amc_ask_user for actual decisions. A one-shot grant waives routine stops only; spec approval, scope changes, blockers and host permissions remain real decisions. '
                'Commit decision records returned by the tool with the work they authorize. '
                'Follow the Review rules in the common CHARTER.md. Fix every finding unless the user records a decision to leave it open. '
                'Do not start the next stage, launch another controller or clear/fork/resume yourself. '
                'At every stage end, including a saved stop that returns paused, finish all workers, save a committed handoff and release the stage lock. Return only the required outcome JSON. '
                'done means this stage is complete; paused means a saved stop; blocked means unresolved work. '
                'For build, execute only the current wave in this thread. If another wave remains, save a wave handoff, '
                'finish workers, remove finished brief worktrees, release the lock and return renew. '
                'The controller validates this checkpoint and automatically starts the next fresh build thread; do not ask for reinvocation. '
                'The controller asks configured wave-stop questions after your clean checkpoint; do not duplicate that question. '
                'The final wave returns done and advances to merge. An explicit stop returns paused. '
                'An answered routine approval followed by stage completion is done, not paused. '
                'For a PBBM chain, the controller starts the next stage; do not ask the user to reinvoke PBBM. '
                f'Argument from user: {argument!r}. '
                f'Saved decision paths: {self.state.get("answers",[])}. '
                f'User chose to preserve dirty work: {self.state.get("kept_dirty",False)}. '
                'Read relevant summaries and the handoff; never redo committed gates/reviews.')

    def check_stage_deliverable(self):
        if self.state['deliverable'] != deliverable_id(self.root):
            raise ValueError('Stage belongs to a different deliverable; resume its checkout')

    def new_delivery(self, ident, recover=False):
        previous = self.state
        self.state = {'previous_controller': previous, 'deliverable': ident, 'pid': os.getpid()}
        if recover:
            self.state['recovery_required'] = True
        if 'archive_baseline' in previous:
            self.state['archive_baseline'] = previous['archive_baseline']
        self.answers.clear()
        self.save()

    def pin_context(self):
        ident = deliverable_id(self.root)
        old = self.state.get('deliverable')
        if self.state and old != ident:
            pending = self.state.get('pending') or {}
            # Intake asks for the idea before dispatch. Starting a stage clears pending.
            open_idea = (old is None or isinstance(old, str)) and pending.get('kind') == 'intake-idea'
            unsettled = any(self.state.get(key) for key in
                            ('workers', 'recovery_required', 'stage_pending', 'resume_pending', 'control_pending'))
            active = pending or self.state.get('state') in ('running', 'interrupted', 'pending')
            bare_first = (old is None and ident == 'd0001'
                          and self.state.get('state') in ('running', 'interrupted') and not pending
                          and not any(self.state.get(k) for k in ('stage', 'thread', 'revision', 'chain', 'wave_gate')))
            if unsettled or (active and not (open_idea or bare_first)):
                if old is not None and not isinstance(old, str):
                    raise ValueError(f'Finish the controller in {self.path} with the installation that saved it')
                origin = old or 'the project before its first intake'
                raise ValueError(f'Resume the checkout for {origin} and settle its saved controller in {self.path}')
            self.new_delivery(ident, recover=bare_first)
        else:
            self.state.update(deliverable=ident, pid=os.getpid())
            self.save()

    def unapplied(self, text, reason):
        """Keep refused/unapplied text as a record, never as a pending revision."""
        name = f'docs/supporting/project-decisions/unapplied-{uuid.uuid4().hex}.md'
        path = self.root/name; path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('---\ntype: log\nsummary: Preserved unapplied input.\nstate: recorded\n---\n\n'
                        f'Reason: {reason}\nDeliverable: {deliverable_id(self.root) or "none"}\n\n' + text + '\n')
        save_commit(self.root, [name], 'intake: preserve unapplied input')
        return name

    def route_input(self, argument, pbbm, explicit_intake=False):
        if argument and not pbbm:
            candidate = Path(argument).expanduser()
            if not candidate.is_absolute(): candidate = self.root/candidate
            try:
                if candidate.is_file(): argument = candidate.read_text()
            except OSError:
                pass  # Ordinary long prose is not a filename.
        ctx = deliverable_context(self.root, required=False)
        stage = project_status(self.root)['stage'] if ctx else 'intake'
        has_intake = ctx is not None and (self.root/ctx.paths['intake']).exists()
        has_spec = ctx is not None and (self.root/ctx.paths['spec']).exists()
        if pbbm and argument and (stage in ('intake', 'done') or not has_intake):
            if stage == 'intake' and has_intake:
                record = ctx.paths['intake']
                with (self.root/record).open('a') as handle:
                    handle.write('\n## Intake change\n\n' + argument + '\n')
                save_commit(self.root, [record], 'intake: preserve requested change before spec')
            else:
                if ctx is None:
                    reason = 'Start the first deliverable with $amc:intake'
                elif stage == 'done':
                    reason = 'Completed deliverable cannot be reopened'
                else:
                    reason = 'Finish intake first'
                record = self.unapplied(argument, reason)
            self.output(f'Request preserved in {record}. Continue with $amc:intake for the appropriate deliverable.')
            return 'paused', ''
        if pbbm and ctx is None:
            self.output('PBBM requires an approved specification. Next command: $amc:intake')
            return 'paused', ''
        if pbbm or (ctx is not None and not (argument or explicit_intake)):
            return None, argument
        idea_record = None
        if not argument:
            answer = self.question('What would you like this deliverable to achieve?', [], kind='intake-idea')
            idea_record = answer['record']
            save_commit(self.root, [idea_record], 'intake: record next deliverable request')
            if not answer['scope_valid']:
                self.state['state'] = 'saved'
                self.save()
                self.output(f'Idea retained in {idea_record}. The scope changed while awaiting the answer.')
                return 'paused', ''
            argument = answer['answer']
        if stage == 'done' or not (has_intake or has_spec):
            title, slug = 'Delivery', 'delivery'
            # Recovery and any project decision are settled before the shared commit.
            # A restart can therefore bind the committed ID even if this process exits next.
            self.state['state'] = 'saved'
            self.save()
            try:
                started = check.start_deliverable(self.root, title, slug, argument)
            except check.amc_context.ContextError as error:
                if idea_record:
                    raise ValueError(f'{error}. Idea saved in {idea_record}') from error
                raise
            self.new_delivery(started['id'])
            revoke(self.root)
            return None, argument  # Intake sees the supplied idea; later stages use saved records.
        fields = check.parse_frontmatter(self.root/ctx.paths['intake']) if has_intake else {}
        if fields.get('rough_idea_hash') == hashlib.sha256(argument.encode()).hexdigest():
            return None, ''
        choices = [{'id':ident, 'label':label, 'description':description, 'aliases':[]} for ident,label,description in (
            ('resume','Resume','Continue the current scope and retain this new idea unapplied.'),
            ('revise','Revise current scope','Apply this request to the unfinished deliverable through intake or spec revision.'),
            ('stop','Stop','Preserve the request and stop at this checkpoint.'))]
        response = self.question('This deliverable is unfinished. How should this new input be handled?\n\n' + argument,
                                 choices, kind='intake-change')
        save_commit(self.root, [response['record']], 'intake: record scope routing decision')
        if not response.get('scope_valid') or response['choice'] not in ('resume', 'revise', 'stop'):
            self.unapplied(argument, 'No unambiguous scope decision')
            self.state['state'] = 'saved'
            self.save()
            return 'paused', ''
        if response['choice'] != 'revise':
            self.unapplied(argument, 'Owner chose ' + response['choice'])
            if response['choice'] == 'stop':
                self.state['state'] = 'saved'
                self.save()
                return 'paused', ''
            return None, ''
        if fields.get('status') != 'done':
            with (self.root/ctx.paths['intake']).open('a') as handle: handle.write('\n## Intake change\n\n' + argument + '\n')
            save_commit(self.root, [ctx.paths['intake']], 'intake: record requested scope change')
        else:
            self.state['revision'] = {'request':argument, 'record':response['record'], 'complete':False,
                                     'before_spec_hash':spec_hash(self.root), 'request_commit':git(self.root, 'rev-parse', 'HEAD')}
            revoke(self.root); self.save()
        return None, ''

    def run(self, argument='', max_stages=100, pbbm=False, intake=False):
        self.dispatched = 0
        if not (self.root / 'amc.json').exists():
            initialize(self.root)  # Already under the controller lock; no nested CLI lock.
        elif not (self.root / 'amc-codex.json').exists():
            raise ValueError('This project uses the Claude edition; resume with Claude')
        from amc_evidence import require_layout
        try:
            require_layout(self.root)
        except ValueError:
            initialize(self.root)  # Versioned evidence setup at a clean saved boundary.
        if settings(self.root)['active_host']!='codex': raise ValueError('This project uses the Claude edition; resume with Claude')
        self.pin_context()
        self.recover()
        routed, argument = self.route_input(argument, pbbm, intake)
        if routed: return routed
        if pbbm and argument:
            pending = self.state.get('revision')
            if pending and not pending.get('complete') and pending['request'] != argument:
                raise ValueError('A different spec revision is pending; preserve and resolve it first')
            if not pending or pending.get('complete'):
                from amc_manage import clean, decision, save_commit
                clean(self.root)
                record = decision(self.root, 'Requested spec revision before the PBBM phase chain', [], argument)
                save_commit(self.root, [record], 'spec: record PBBM revision request')
                self.state['revision'] = {'request':argument, 'record':record, 'complete':False,
                                          'before_spec_hash':spec_hash(self.root),
                                          'request_commit':git(self.root,'rev-parse','HEAD')}
                self.state['chain'] = None
                revoke(self.root)
                self.save()
        if self.wave_gate()=='stop': return 'paused'
        for _ in range(max_stages):
            self.check_stage_deliverable()
            status=project_status(self.root)
            revision = self.state.get('revision')
            revising = bool(revision and not revision.get('complete'))
            if revising:
                status = dict(status, stage='spec', active_phase=None, next='$amc:spec')
            if status['stage']=='done':
                revoke(self.root)
                self.state.update(state='complete',workers={},pending=None,chain=None);self.save();return 'done'
            if pbbm and not revising:
                boundary = self.chain_boundary(status)
                if boundary != 'run':
                    self.state['state']='saved';self.save();return boundary
            config=settings(self.root)
            continuing=grant_valid(self.root,config,status['active_phase'])
            if not pbbm and status['stage'] not in ('intake','spec') and config['mode']=='one-shot' and not continuing:
                if scope_complete(self.root,config):
                    revoke(self.root)
                    self.state.update(state='saved',workers={},pending=None);self.save()
                    self.output('One-shot scope complete; choose guided mode or authorize the next scope.')
                    return 'paused'
                grant = config.get('grant') or {}
                if grant.get('spec_hash') not in (None, spec_hash(self.root)) or grant.get('spec_hash') not in (None, main_spec_hash(self.root)):
                    reason = 'spec changed since authorization'
                elif status['active_phase'] not in grant.get('phases', []):
                    reason = 'active phase outside the grant'
                else:
                    reason = 'consent receipt or approval record is unavailable or changed'
                self.state.update(state='saved',workers={},pending=None);self.save()
                self.output(f'One-shot paused: {reason}. Run amc_manage.py --root <project> guided to continue with normal stops.')
                return 'paused'
            self.final=None
            self.state.update(state='running',stage=status['stage'],phase=status['active_phase'],
                              before=git(self.root,'rev-parse','--verify','-q','HEAD',check=False) or None,
                              workers={},pending=None,worker_tracking_failed=False,telemetry_warning=False)
            self.save()
            original_spec = spec_hash(self.root)
            self.output(f'\nAMC {status["stage"]}, phase {status["active_phase"]}')
            try:
                with self.server_factory(self.root,event_handler=self.event,request_handler=self.request) as server:
                    self.server=server
                    server.initialize()
                    server.call('skills/extraRoots/set',{'extraRoots':[str(PLUGIN_ROOT/'skills')]})
                    refresh = refresh_from_server(self.root, server)
                    if refresh['state'] != 'ok':
                        self.output('Account usage unverified; unknown-window policy applies. Evidence: ' + str(refresh.get('evidence')))
                    started=server.call('thread/start',{'cwd':str(self.root),'model':config['orchestrator']['model'],
                              'config':{'model_reasoning_effort':config['orchestrator']['effort']},'dynamicTools':[ASK_TOOL, USAGE_TOOL]})
                    if started.get('model') != config['orchestrator']['model'] or started.get('reasoningEffort') != config['orchestrator']['effort']:
                        raise ValueError('Native model/effort differs from the requested orchestrator binding')
                    thread=started['thread']
                    self.dispatched += 1
                    self.state['thread']=thread['id'];self.save()
                    register(self.root,thread['id'],'codex','orchestrator',self.stage_label(),started['model'],started['reasoningEffort'])
                    turn=server.call('turn/start',{'threadId':thread['id'],'effort':config['orchestrator']['effort'],
                              'input':[{'type':'text','text':self.prompt(status,revision['request'] if revising else argument if status['stage']=='intake' else '')}],'outputSchema':OUTCOME})['turn']
                    result=server.wait_turn(turn['id'], timeout=None)
                    if result['status']!='completed': raise ValueError('Stage turn did not complete')
                if self.state.get('workers') or self.state.get('worker_tracking_failed'): raise ValueError('Stage ended without reliable completed worker reports')
                if not self.final or self.final['status'] not in ('done','renew','paused','blocked'): raise ValueError('Stage lacks a valid outcome')
                lock = self.directory / check.RUN_LOCK
                if git(self.root,'status','--porcelain') or lock.exists():
                    message = 'Stage did not save a clean checkpoint and release its run lock'
                    if self.final['status']=='blocked':
                        message += ': ' + self.final['summary']
                    raise ValueError(message)
                if self.final['status']=='blocked': raise ValueError(self.final['summary'])
                archive_checkpoint(self.root,self.state.get('archive_baseline'))
                after=project_status(self.root)
                if revising and self.final['status']=='done':
                    approved_spec(self.root)
                    if spec_hash(self.root) != main_spec_hash(self.root):
                        raise ValueError('Revised spec must be approved and committed on main before the chain')
                    if ('before_spec_hash' not in revision
                            or spec_hash(self.root) == revision['before_spec_hash']):
                        self.final = {'status':'paused', 'summary':
                            'Spec revision remains pending: no changed approved specification was saved. '
                            'The phase chain has not started; resolve the revision before continuing.'}
                    else:
                        revision['complete'] = True
                        revision['approved_hash'] = spec_hash(self.root)
                        self.state['chain'] = None  # Current scope gets its actual setup choice.
                if self.final['status']=='renew':
                    validate_renewal(self.root,status,after,self.state['before'],original_spec)
                if self.final['status']=='done' and (after['stage'],after['active_phase'])==(status['stage'],status['active_phase']):
                    raise ValueError('Stage claimed completion without advancing committed state')
                self.state.update(state='saved',checkpoint=git(self.root,'rev-parse','HEAD'),answers=[],kept_dirty=False)
                self.save()
                self.output(self.final['summary'])
                self.present('wave' if status['stage'] == 'build' else 'stage')
                from amc_core import load_settings
                if (status['stage']=='build' and current_wave(status) is not None
                        and self.final['status'] in ('renew','done') and 'wave' in load_settings(self.root)['stops']
                        and (current_wave(after) is not None or pbbm or continuing)):
                    self.state['wave_gate'] = {'phase':status['active_phase'], 'wave':current_wave(status),
                                              'next_wave':current_wave(after), 'complete':False,
                                              'continue_chain':pbbm or continuing}
                    self.save()
                    if self.wave_gate()=='stop': return 'paused'
                elif self.final['status']=='renew':
                    self.state['wave_basis']={'effective_stops':load_settings(self.root)['stops'],
                        'grant_record':(settings(self.root).get('grant') or {}).get('approval_record'),
                        'basis':'existing stage/scope authority; no configured wave stop',
                        'checkpoint':self.state['checkpoint']}
                    self.save()  # No answer field: this is not an invented owner response.
                if self.final['status']=='renew':
                    validate_renewal(self.root,status,project_status(self.root),self.state['before'],original_spec)
                    continue
                if self.final['status']=='paused' or (not pbbm and not continuing): return 'paused'
            except BaseException:
                if self.state.get('state')!='pending': self.state['state']='interrupted'
                self.save();raise
        raise ValueError('Stage count limit reached; saved work remains resumable')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',default='.');p.add_argument('--argument',default='')
    p.add_argument('--intake', action='store_true', help='explicit intake, including the next deliverable after completion')
    args=p.parse_args()
    try:
        require_migrated_settings(args.root)
        with controller_lock(args.root):
            result=Controller(args.root).run(args.argument, intake=args.intake)
            print('AMC '+result+'. Resume with this command in a terminal.');return 0
    except (Exception,KeyboardInterrupt) as error:
        print('AMC stopped: '+str(error),file=sys.stderr);return 1

if __name__=='__main__':raise SystemExit(main())
