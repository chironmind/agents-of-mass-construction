"""Bounded stdio app-server client; no shell interpolation."""
import json
import queue
import os
import signal
import subprocess
import threading
import time


class ProtocolError(RuntimeError):
    pass


class AppServer:
    def __init__(self, cwd, event_handler=None, request_handler=None, stderr=None, command=None):
        # Run 5 hid account-refresh errors in DEVNULL.
        self.execution = None
        self.stderr_handle = None
        self.stderr_path = None
        if stderr is None:
            from amc_evidence import Execution
            self.execution = Execution(cwd, 'app-server', 'rpc', public=False)
            self.stderr_path = self.execution.path / 'stderr.log'
            self.stderr_handle = os.fdopen(os.open(self.stderr_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w')
            stderr = self.stderr_handle
        try:
            self.process = subprocess.Popen(command or ['codex', 'app-server', '--stdio'],
                                            cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                            stderr=stderr, text=True, bufsize=1,
                                            start_new_session=True)
            if self.execution:
                self.execution.update('started', child_pid=self.process.pid)
        except BaseException as error:
            if self.execution: self.execution.update('failed', diagnostic='App-server launch failed')
            if self.stderr_handle: self.stderr_handle.close()
            if self.stderr_path: error.evidence_path = str(self.stderr_path)
            raise
        self.queue = queue.Queue()
        self.responses = {}
        self.completed = {}
        self.sequence = 0
        self.event_handler = event_handler or (lambda event: None)
        self.request_handler = request_handler
        self.reader = threading.Thread(target=self._read, daemon=True)
        self.reader.start()

    def _read(self):
        with self.process.stdout:
            for line in self.process.stdout:
                try:
                    self.queue.put(json.loads(line))
                except json.JSONDecodeError:
                    self.queue.put(ProtocolError('Invalid app-server JSON'))
        self.queue.put(ProtocolError('App-server closed'))

    def send(self, value):
        self.process.stdin.write(json.dumps(value) + '\n')
        self.process.stdin.flush()

    def pump(self, timeout=60):
        try:
            event = self.queue.get(timeout=timeout)
        except queue.Empty:
            raise TimeoutError('No app-server event before timeout') from None
        if isinstance(event, Exception):
            raise event
        if 'id' in event and 'method' in event:
            if self.request_handler is None:
                self.send({'id': event['id'], 'error': {'code': -32601, 'message': 'Request unsupported'}})
            else:
                try:
                    result = self.request_handler(event['method'], event.get('params', {}))
                    self.send({'id': event['id'], 'result': result})
                except Exception as error:
                    self.send({'id': event['id'], 'error': {'code': -32000, 'message': str(error)}})
                    raise
        elif 'id' in event:
            self.responses[event['id']] = event
        else:
            if event.get('method') == 'turn/completed':
                turn = event['params']['turn']
                self.completed[turn['id']] = turn
            self.event_handler(event)
        return event

    def call(self, method, params, timeout=120):
        self.sequence += 1
        ident = self.sequence
        self.send({'id': ident, 'method': method, 'params': params})
        deadline = time.monotonic() + timeout
        while ident not in self.responses:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(f'{method}: request timed out')
            try:
                self.pump(timeout=min(remaining, 30))
            except TimeoutError:
                continue
        result = self.responses.pop(ident)
        if 'error' in result:
            raise ProtocolError(f'{method}: {result["error"].get("message", "request failed")}')
        return result['result']

    def initialize(self):
        result = self.call('initialize', {'clientInfo': {'name': 'amc', 'version': '0.2.0'},
                                         'capabilities': {'experimentalApi': True}})
        self.send({'method': 'initialized', 'params': {}})
        return result

    def wait_turn(self, turn_id, timeout=3600):
        deadline = time.monotonic() + timeout if timeout is not None else None
        while turn_id not in self.completed:
            remaining = deadline - time.monotonic() if deadline is not None else 30
            if remaining <= 0:
                raise TimeoutError('Stage turn exceeded its time limit')
            try:
                self.pump(timeout=min(remaining, 30))
            except TimeoutError:
                continue
        return self.completed.pop(turn_id)

    def close(self):
        if self.process.poll() is None:
            os.killpg(self.process.pid, signal.SIGTERM)
            try:
                self.process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(self.process.pid, signal.SIGKILL)
                self.process.wait()
        try:
            self.process.stdin.close()
        except OSError:
            # An earlier failed send may leave buffered bytes that fail again on close.
            pass
        finally:
            self.reader.join(timeout=2)
            if self.stderr_handle:
                self.stderr_handle.close()
            if self.execution:
                self.execution.update('closed', exit_code=self.process.returncode)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
