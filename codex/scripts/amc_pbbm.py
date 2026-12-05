#!/usr/bin/env python3
"""In-chat PBBM transport: fresh stage threads and real, correlated decisions."""
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import termios
import hashlib
import amc_questions as questions

from amc_evidence import Execution, IGNORE, owner, require_layout
from amc_manage import controller_lock, initialize
from amc_run import Controller, Pending
from amc_state import atomic_json, git
from amc_usage import ledger, native_id


class Progress(io.TextIOBase):
    def __init__(self, relay):
        self.relay = relay

    def write(self, text):
        self.relay.progress(text, end='')
        return len(text)

    def flush(self):
        self.relay.flush_progress()


class Relay:
    """JSON-lines transport only; no inferred/default answers or permission reuse."""
    def __init__(self, execution, stdin=None, stdout=None, session_id=None):
        self.execution = execution
        self.stdin, self.stdout = stdin or sys.stdin, stdout or sys.stdout
        self.session_id = session_id
        self.pending_persist = lambda: None
        self.receipts_path = execution.path / 'answer-receipts.json'
        self.receipts = json.loads(self.receipts_path.read_text()) if self.receipts_path.exists() else {}
        self.buffer = ''
        self.terminal = None
        self.log = (execution.path / 'events.jsonl').open('x', buffering=1)
        if self.stdin.isatty():
            fd = self.stdin.fileno()
            self.terminal = termios.tcgetattr(fd)
            configured = list(self.terminal)
            configured[6] = list(self.terminal[6])
            configured[3] &= ~(termios.ECHO | termios.ICANON)
            configured[6][termios.VMIN], configured[6][termios.VTIME] = 1, 0
            termios.tcsetattr(fd, termios.TCSANOW, configured)

    def emit(self, event_type, **fields):
        value = dict(type=event_type, **fields)
        line = json.dumps(value, ensure_ascii=False) + '\n'
        self.log.write(line)
        self.log.flush()
        if event_type in ('question', 'answer', 'completed'):
            os.fsync(self.log.fileno())
        self.stdout.write(line)
        self.stdout.flush()

    def progress(self, *parts, sep=' ', end='\n', flush=False):
        self.buffer += sep.join(str(p) for p in parts) + end
        while '\n' in self.buffer or len(self.buffer) >= 1024:
            if '\n' in self.buffer[:1024]:
                line, self.buffer = self.buffer.split('\n', 1)
            else:
                line, self.buffer = self.buffer[:1024], self.buffer[1024:]
            if line: self.emit('progress', text=line)
        if flush and len(self.buffer) >= 1024: self.flush_progress()

    def flush_progress(self):
        if self.buffer:
            value, self.buffer = self.buffer, ''
            self.emit('progress', text=value)

    def set_pending_persist(self, callback):
        self.pending_persist = callback

    def presentation(self, event):
        self.emit('presentation', **{k:v for k,v in event.items() if k != 'type'})

    def question(self, pending):
        questions.validate_pending(pending)
        self.flush_progress()
        identity = hashlib.sha256(json.dumps({k:v for k,v in pending.items()
                    if k not in ('numbered', 'received', 'question_reference')}, sort_keys=True).encode()).hexdigest()
        pending_path = self.execution.path / 'pending.json'
        active = json.loads(pending_path.read_text()) if pending_path.exists() else None
        if active and active['id'] != pending['id']:
            raise Pending('Another relay question is pending; do not ask concurrently')
        prior = self.receipts.get(pending['id'])
        if prior:
            if pending.get('kind') == 'permission' or prior['question_hash'] != identity:
                raise Pending('Consumed question cannot authorize this request; obtain a fresh question')
            self.emit('answer', **prior['answer'], relay_session=self.session_id, replayed=True)
            return prior['answer'] if pending.get('version') == 2 else prior['answer']['answer']
        atomic_json(self.execution.path / 'pending.json', pending)
        while True:
            self.emit('question', **pending)
            line = self.stdin.readline(1024 * 1024 + 1)
            if not line:
                raise Pending('Chat transport closed; the pending decision and checkpoint are saved')
            if len(line) > 1024 * 1024:
                raise Pending('Chat answer exceeds transport limit; no decision inferred')
            try:
                answer = json.loads(line)
            except ValueError:
                self.emit('rejected', id=pending['id'], reason='Invalid answer JSON; no decision inferred')
                continue
            if isinstance(answer, dict) and set(answer) == {'presentation_result'}:
                from amc_sites import RelayState
                try:
                    result = RelayState(self.execution.owner).result(answer['presentation_result'])
                    self.emit('presentation_result', **result)
                except ValueError:
                    self.emit('presentation_result', authority='none', status='rejected')
                continue
            if (isinstance(answer, dict) and set(answer) == {'id', 'presentation'}
                    and answer['id'] == pending['id'] and answer['presentation'] == 'numbered'
                    and pending.get('version') == 2):
                pending['numbered'] = True
                pending.pop('question_reference', None)  # A fresh displayed fallback replaces native correlation.
                self.pending_persist()
                atomic_json(self.execution.path / 'pending.json', pending)
                self.emit('presentation', id=pending['id'], numbered=True)
                continue
            if (isinstance(answer, dict) and set(answer) == {'id', 'presentation', 'question_reference'}
                    and answer['id'] == pending['id'] and answer['presentation'] == 'native'
                    and isinstance(answer['question_reference'], str) and answer['question_reference']):
                if pending.get('question_reference') not in (None, answer['question_reference']):
                    self.emit('rejected', id=pending['id'], reason='Ask reference changed; no decision inferred')
                    continue
                pending['question_reference'] = answer['question_reference']
                pending['numbered'] = False
                self.pending_persist()
                atomic_json(pending_path, pending)
                self.emit('presentation', id=pending['id'], question_reference=pending['question_reference'])
                continue
            if isinstance(answer, dict) and set(answer) == {'question_reference', 'response'}:
                if not pending.get('question_reference') or answer['question_reference'] != pending['question_reference']:
                    self.emit('rejected', id=pending['id'], reason='Unmatched ask reference; no decision inferred', response=answer)
                    continue
                answer = answer['response']
            elif pending.get('question_reference'):
                self.emit('rejected', id=pending['id'], reason='Bound ask reference required; no decision inferred', response=answer)
                continue
            try:
                if not isinstance(answer, dict): raise ValueError('Answer must be an envelope')
                envelope = questions.answer(pending, answer)
            except (ValueError, TypeError) as error:
                self.emit('rejected', id=pending['id'], reason=str(error) + '; no decision inferred', response=answer)
                continue
            break
        if pending.get('version') == 2:
            pending['received'] = envelope
            self.pending_persist()  # Persist the real response before acknowledging its consumption.
        self.receipts[pending['id']] = {'question_hash':identity, 'answer':envelope}
        atomic_json(self.receipts_path, self.receipts)
        self.emit('answer', **envelope, relay_session=self.session_id)
        atomic_json(self.execution.path / 'pending.json', None)
        return envelope if pending.get('version') == 2 else envelope['answer']

    def close(self):
        self.flush_progress()
        if self.terminal is not None:
            termios.tcsetattr(self.stdin.fileno(), termios.TCSANOW, self.terminal)
        self.log.close()


def prepare(root):
    if root != owner(root):
        raise ValueError('Start PBBM from the main checkout, not a brief worktree')
    if (git(root, 'branch', '--show-current') != 'main'
            and git(root, 'show', 'main:docs/supporting/temp/.gitignore', check=False) != IGNORE.strip()):
        raise ValueError('Initialize the evidence ignore rule on main before a phase-chain upgrade; no stage started')
    if not (root / 'amc.json').exists():
        initialize(root)
    elif not (root / 'amc-codex.json').exists():
        raise ValueError('This project uses the Claude edition; resume with Claude')
    try: require_layout(root)
    except ValueError: initialize(root)
    if git(root, 'show', 'main:docs/supporting/temp/.gitignore', check=False) != IGNORE.strip():
        raise ValueError('The evidence ignore rule must be committed on main before PBBM logging')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.')
    parser.add_argument('--revision', default='', help='Exact user spec-change request; approval precedes the phase chain')
    parser.add_argument('--chat', action='store_true', required=True)
    args = parser.parse_args()
    root = Path(args.root).resolve()
    relay = execution = None
    startup = io.StringIO()
    try:
        with controller_lock(root):
            with contextlib.redirect_stdout(startup), contextlib.redirect_stderr(startup):
                prepare(root)
            execution = Execution(root, 'pbbm', 'chat', public=False)
            session = os.environ.get('CODEX_THREAD_ID') or os.environ.get('CODEX_SESSION_ID')
            session = session if native_id(session) else None
            relay = Relay(execution, session_id=session)
            execution.update('started', relay_session=session,
                             host_session_file=str(execution.path / 'host-session.json'))
            relay.emit('started', pid=os.getpid(), evidence=str(execution.path),
                       host_session_file=str(execution.path / 'host-session.json'), relay_session=session)
            relay.progress(startup.getvalue(), end='')
            stream = Progress(relay)
            with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
                if session:
                    with ledger(root) as data:
                        data['sessions'].setdefault(session, {'provider':'codex','role':'relay',
                            'stage':'pbbm','model':'unknown','cwd':str(root)})
                controller = Controller(root, input_fn=relay, output=relay.progress)
                controller.state['relay_evidence'] = str(execution.path)
                controller.save()
                result = controller.run(argument=args.revision, pbbm=True)
            execution.update(result)
            relay.flush_progress()
            relay.emit('completed', status=result, evidence=str(execution.path))
            return 0
    except (Exception, KeyboardInterrupt) as error:
        if execution: execution.update('interrupted', diagnostic=type(error).__name__)
        if relay:
            relay.flush_progress()
            relay.emit('completed', status='interrupted', error=str(error), evidence=str(execution.path))
        else:
            # Even startup errors are framed; do not fabricate a started controller.
            print(json.dumps({'type':'completed','status':'blocked','error':str(error),
                              'startup_output':startup.getvalue()}), flush=True)
        return 1
    finally:
        if relay: relay.close()


if __name__ == '__main__':
    raise SystemExit(main())
