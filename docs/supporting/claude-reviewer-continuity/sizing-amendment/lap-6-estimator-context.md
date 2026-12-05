EXCERPT docs/supporting/claude-reviewer-continuity/implementation/step-2-attempt-1/measure_rc2_code.py at faf6d49f049903dbf0e45a5b50eda32b5cf1c170; full source sha256 72f5daeaa645ade813a3cc47ecce4260ed40b79df8733023149d8d8f76f41e3b. Complete transitive same-module definition closure of EVERY s2 attribute referenced by current measure_lap6.py, including imports, values and functions. Unchanged original unsplit/split command entrypoints not reached by the corrected estimator are omitted. No selected definition is cut.

QUOTED LINES 10-10
import argparse, ast, hashlib, importlib.util, json, re, shutil, subprocess, sys

QUOTED LINES 11-11
from pathlib import Path

QUOTED LINES 13-13
HERE = Path(__file__).resolve().parent

QUOTED LINES 14-14
ROOT = HERE.parents[4]

QUOTED LINES 15-15
OWN = 'docs/supporting/claude-reviewer-continuity/'

QUOTED LINES 16-16
WORKREL = 'docs/supporting/codex-usage-feedback/'

QUOTED LINES 17-17
STEP = OWN + 'implementation/step-2-attempt-1/'

QUOTED LINES 19-19
PLAN = OWN + 'astra-model-amendment/lap-7/candidate.md'

QUOTED LINES 23-23
ASSEMBLER = OWN + 'native-entry-amendment/packet_lossless_amendment.py'

QUOTED LINES 24-24
ADAPTER = 'codex/scripts/amc_review_codex.py'

QUOTED LINES 25-25
GUARD = OWN + 'native-entry-amendment/request_bytes.py'

QUOTED LINES 26-26
CEILING, RESERVE = 600000, 12000

QUOTED LINES 27-27
LONG_ID = 999999                                   # longest-safe JSON-RPC id

QUOTED LINES 28-28
LONG_THREAD = 'ffffffff-ffff-ffff-ffff-ffffffffffff'  # UUID length, as observed

QUOTED LINES 29-29
ASTRA = {'model': 'gpt-6-astra', 'effort': 'xhigh'}

QUOTED LINES 32-33
def git(*a, text=True):
    return subprocess.check_output(['git', *a], cwd=ROOT, text=text)

QUOTED LINES 36-36
PIN = 'ef7094d7e19096a617dedae0861316272d0d2713'   # this invocation's starting HEAD

QUOTED LINES 39-43
def head_bytes(path):
    data = git('show', PIN + ':' + path, text=False)
    if (ROOT / path).read_bytes() != data or git('show', 'HEAD:' + path, text=False) != data:
        raise ValueError('Bytes differ from the pinned starting HEAD: ' + path)
    return data

QUOTED LINES 46-47
def sha(b):
    return hashlib.sha256(b).hexdigest()

QUOTED LINES 59-63
def literal(src, name):
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise KeyError(name)

QUOTED LINES 66-68
def lines(path, a, b):
    text = head_bytes(path).decode().splitlines(keepends=True)
    return ''.join(text[a - 1:b])

QUOTED LINES 77-77
PARENT = WORKREL + 'reviewer-continuity/plan.md'

QUOTED LINES 85-85
O1 = OWN + 'rc2-protocol-observation.json'

QUOTED LINES 86-86
O2 = OWN + 'rc2-protocol-observation-2.json'

QUOTED LINES 88-88
CHECK = 'common/scripts/amc_check.py'

QUOTED LINES 89-89
SCHEMA = 'common/schemas/review.schema.json'

QUOTED LINES 99-101
MODIFIED = ['claude/CHARTER.md', 'claude/reference/host-claude.md', 'claude/scripts/amc_host.py',
            'claude/tests/test_usage.py', 'claude/tests/test_host_layer.py', 'claude/GLOSSARY.md',
            'claude/AGENTS.md']

QUOTED LINES 102-104
GROWTH = {'claude/reference/host-claude.md': 8000, 'claude/scripts/amc_host.py': 7000,
          'claude/tests/test_usage.py': 6000, 'claude/tests/test_host_layer.py': 4000,
          'claude/GLOSSARY.md': 2000, 'claude/AGENTS.md': 3000}

QUOTED LINES 105-106
NEW = {'claude/scripts/amc_codex_rpc.py': 10000, 'claude/scripts/amc_codex_review.py': 60000,
       'claude/tests/test_codex_review.py': 78000}

QUOTED LINES 107-107
RECEIPT = (OWN + 'rc2-native-qualification.json', 25000)

QUOTED LINES 110-110
HUNK_ALLOWANCE = 15000

QUOTED LINES 114-135
def removed_regions():
    tree = ast.parse(head_bytes('claude/scripts/amc_host.py').decode())
    spans = {n.name: (n.lineno, n.end_lineno) for n in tree.body if isinstance(n, ast.FunctionDef)}
    host = head_bytes('claude/scripts/amc_host.py').decode().splitlines(keepends=True)
    start = next(i for i, l in enumerate(host, 1) if l.strip() == 'p = sub.add_parser("codex-meta")')
    ret = next(i for i, l in enumerate(host, 1) if l.strip().startswith('return {"usage": cmd_usage'))
    hc = head_bytes('claude/reference/host-claude.md').decode().splitlines(keepends=True)
    a = next(i for i, l in enumerate(hc, 1) if l.startswith('## Review lap'))
    b = next(i for i, l in enumerate(hc, 1) if i > a and l.startswith('## ')) - 1
    tu = ast.parse(head_bytes('claude/tests/test_usage.py').decode())
    cm = next(n for n in tu.body if isinstance(n, ast.ClassDef) and n.name == 'CodexMeta')
    regions = [('claude/scripts/amc_host.py', n, *spans[n]) for n in
               ('codex_lap_meta', 'cmd_codex_meta', '_usage_paths', 'select_codex_sessions', 'usage_report')]
    regions += [('claude/scripts/amc_host.py', 'register codex-meta lines', start, ret),
                ('claude/reference/host-claude.md', '"Review lap"', a, b),
                ('claude/tests/test_usage.py', 'CodexMeta', cm.lineno, cm.end_lineno),
                ('claude/CHARTER.md', 'line 10 of the addendum', 10, 10)]
    out = []
    for path, name, x, y in regions:
        body = lines(path, x, y).encode()
        out.append({'path': path, 'region': name, 'lines': f'{x}-{y}', 'bytes': len(body), 'sha256': sha(body)})
    return out

QUOTED LINES 138-162
def apply_diff(old, diff):
    """Mechanically apply the single-file approved wording diff; context must match exactly."""
    src, out, i = old.splitlines(keepends=True), [], 0
    body = diff.splitlines(keepends=True)
    k = 0
    while k < len(body):
        m = re.match(r'@@ -(\d+)(?:,(\d+))? \+\d+(?:,\d+)? @@', body[k])
        if not m:
            k += 1; continue
        start = int(m[1]) - 1
        out += src[i:start]; i = start; k += 1
        while k < len(body) and not body[k].startswith('@@'):
            l = body[k]
            if l.startswith('\\'):
                k += 1; continue
            if l[:1] in (' ', '-'):
                if src[i] != l[1:]:
                    raise ValueError('Approved diff context does not match the pinned addendum')
                if l[0] == ' ':
                    out.append(src[i])
                i += 1
            elif l[:1] == '+':
                out.append(l[1:])
            k += 1
    return ''.join(out + src[i:])

QUOTED LINES 223-236
def cycled(seed, size, prefix=''):
    data, out = seed.encode(), bytearray(prefix.encode())
    while len(out) < size:
        out += data
    out = bytes(out[:size])
    while True:
        try:
            text = out.decode()
            break
        except UnicodeDecodeError:
            out = out[:-1]
    text += '#' * (size - len(text.encode()))
    assert len(text.encode()) == size
    return text

QUOTED LINES 239-257
def receipt_placeholder(size, tag):
    rows, n = [], 0
    def canon(v): return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    while True:
        h = lambda k: sha(f'{tag}{n}{k}'.encode())
        rows.append({'attempt_id': h('a')[:32], 'thread_id': h('t')[:36], 'turn_ids': [h('u')[:36], h('v')[:36]],
                     'last': {'inputTokens': 9178 + n, 'outputTokens': 40 + n, 'totalTokens': 9218 + 2 * n},
                     'window': 475000, 'rollout_sha256': {'seal': h('s'), 'accepted': h('c'), 'exit': h('x')},
                     'declared_tools_sha256': h('d'), 'result': 'pass', 'private_sha256': h('p')})
        n += 1
        body = {'placeholder': f'ALLOWANCE {size} bytes, not a measurement', 'cases': rows}
        if len(canon(body).encode()) > size:
            rows.pop()
            body = {'placeholder': f'ALLOWANCE {size} bytes, not a measurement', 'cases': rows}
            pad = size - len(canon({**body, 'pad': ''}).encode())
            body['pad'] = 'f' * pad
            text = canon(body)
            assert len(text.encode()) == size
            return text

QUOTED LINES 310-392
def framing(mirror, names, instructions):
    spec = importlib.util.spec_from_file_location('packet_lossless_amendment_step2', ROOT / ASSEMBLER)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    mod.ROOT = mirror
    put = mirror / STEP / Path(instructions).name
    put.parent.mkdir(parents=True, exist_ok=True); put.write_bytes((ROOT / instructions).read_bytes())
    prompt, schema, rows, info = mod.assemble(put, names)
    adapter = head_bytes(ADAPTER).decode()
    role, chunk_cap = literal(adapter, 'ROLE'), literal(adapter, 'CHUNK_BYTES')
    reserves, window = literal(adapter, 'RESERVES'), literal(adapter, 'CONTEXT')
    schema = json.loads(schema)
    def encoded(text, sch):
        return json.dumps({'developerInstructions': role, 'input': [{'type': 'text', 'text': text}],
                           'outputSchema': sch}, ensure_ascii=False).encode()
    def ack(n):
        return {'type': 'object', 'additionalProperties': False, 'required': ['received'],
                'properties': {'received': {'type': 'integer', 'enum': [n]}}}
    def wire(text, sch):  # request_bytes.serialized: json.dumps defaults (ASCII escapes) + newline
        return len((json.dumps({'id': LONG_ID, 'method': 'turn/start', 'params': {
            'threadId': LONG_THREAD, 'input': [{'type': 'text', 'text': text}], 'outputSchema': sch,
            'effort': ASTRA['effort'], 'model': ASTRA['model'], 'environments': []}}) + '\n').encode())
    S = len(encoded(prompt, schema))
    # Maximal chunks (projection lower bound, plan 6.4): next_chunk with P = 0 throughout.
    chunks, offset, n = [], 0, 0
    while offset < len(prompt):
        n += 1
        prefix = f'EVIDENCE CHUNK {n}; offset {offset}; ACK ONLY.\n'
        lo, hi = 0, min(len(prompt) - offset, chunk_cap)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if len(encoded(prefix + prompt[offset:offset + mid], ack(n))) <= min(chunk_cap, window - sum(reserves.values())):
                lo = mid
            else:
                hi = mid - 1
        body = prompt[offset:offset + lo]
        chunks.append({'n': n, 'chars': lo, 'encoded_bytes': len(encoded(prefix + body, ack(n))),
                       'wire_bytes': wire(prefix + body, ack(n)),
                       'ascii_escape_extra': wire(prefix + body, ack(n)) - len(json.dumps({'x': prefix + body}, ensure_ascii=False).encode())})
        offset += lo
    final = ('FINAL REVIEW: all evidence chunks are supplied in order. Review the complete '
             'concatenated evidence under its opening scope instructions. Acknowledgements '
             'were transport receipts. Return the strict review schema; no tools.')
    R = wire(final, schema)
    thread_start = len((json.dumps({'id': LONG_ID, 'method': 'thread/start', 'params': {
        'cwd': '/home/' + 'x' * 32 + '/.local/share/amc/claude-edition-reviewer-cwd/' + 'f' * 64,
        'model': ASTRA['model'], 'modelProvider': 'openai', 'allowProviderModelFallback': False,
        'config': {'model_reasoning_effort': ASTRA['effort'], 'mcp_servers': {}}, 'sandbox': 'read-only',
        'approvalPolicy': 'never', 'developerInstructions': role, 'dynamicTools': [],
        'selectedCapabilityRoots': [], 'environments': []}}) + '\n').encode())
    thread_start = max(thread_start, 967)   # lap-7's actual thread/start bytes, if larger
    preflight = 440                        # O2's measured preflight request B
    projection = thread_start + preflight + sum(c['wire_bytes'] for c in chunks) + R + RESERVE
    prompt_bytes = len(prompt.encode())
    sections = {r['path']: r['section_bytes'] for r in rows}
    starts, pos = [], 0
    for r in rows:
        i = prompt.index(' ' + r['path'] + '\n', pos)
        i = prompt.rindex('\n\n', 0, i) + 2
        starts.append(i); pos = i + 1
    for k, r in enumerate(rows):
        part = prompt[starts[k]:(starts[k + 1] - 2 if k + 1 < len(rows) else len(prompt) - 1)]
        assert len(part.encode()) == r['section_bytes'], r['path']
        r['encoded_bytes'] = len(json.dumps(part, ensure_ascii=False).encode()) - 2
    head_text = prompt[:starts[0]]
    head_encoded = len(json.dumps(head_text, ensure_ascii=False).encode()) - 2
    head = prompt_bytes - sum(sections.values())
    return {'S_logical_packet_bytes': S, 'S_plus_reserve': S + RESERVE, 'ceiling': CEILING,
            'fits_S_check': S + RESERVE <= CEILING, 'over_by': max(0, S + RESERVE - CEILING),
            'prompt_text_bytes': prompt_bytes, 'json_escaping_and_envelope_bytes': S - prompt_bytes,
            'instructions_notice_shared_table_and_separators_bytes': head,
            'head_encoded_bytes': head_encoded,
            'envelope_bytes': S - head_encoded - sum(r['encoded_bytes'] for r in rows),
            'shared_json_objects': info['shared_objects'], 'sections': rows,
            'actual_request_projection': {'thread_start': thread_start, 'preflight': preflight,
                'maximal_chunks': len(chunks), 'chunk_wire_bytes': [c['wire_bytes'] for c in chunks],
                'final_R': R, 'transport_reserve': RESERVE, 'total': projection,
                'fits': projection <= CEILING,
                'rules': f'next_chunk: encoded(prefix+body, ack) <= min({chunk_cap}, {window} - {sum(reserves.values())} - P) '
                         f'with P = 0 (maximal chunks, a lower bound); wire = request_bytes.serialized with id {LONG_ID}, '
                         'UUID thread id, Astra model/effort and environments [] on every turn/start'},
            'driver_bindings': {ASSEMBLER: sha(head_bytes(ASSEMBLER)), ADAPTER: sha(head_bytes(ADAPTER)),
                                GUARD: sha(head_bytes(GUARD))},
            'prompt_sha256': sha(prompt.encode())}, prompt

QUOTED LINES 416-425
def quote(path, ranges, omitted, rev):
    full = head_bytes(path)
    out = [f'EXCERPT {path} at {rev}; full source sha256 {sha(full)}; {len(full.decode().splitlines())} lines. '
           'Verbatim quoted lines; original numbering.\n']
    for a, b in ranges:
        out.append(f'QUOTED LINES {a}-{b}\n' + lines(path, a, b))
    for a, b, why in omitted:
        body = lines(path, a, b).encode()
        out.append(f'OMITTED LINES {a}-{b} ({len(body)} bytes, sha256 {sha(body)}): {why}\n')
    return ''.join(out)

QUOTED LINES 428-445
def json_excerpt(path, keep, rev):
    doc = json.loads(head_bytes(path))
    out, omitted = {}, {}
    for keys in keep:
        src, dst = doc, out
        for k in keys[:-1]:
            src = src[k]; dst = dst.setdefault(k, {})
        dst[keys[-1]] = src[keys[-1]]
    def walk(src, dst, prefix):
        for k, v in src.items():
            if k not in dst:
                omitted['.'.join(prefix + [k])] = sha(json.dumps(v, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode())
            elif isinstance(v, dict) and isinstance(dst[k], dict) and dst[k] is not v:
                walk(v, dst[k], prefix + [k])
    walk(doc, out, [])
    return json.dumps({'excerpt_of': path, 'revision': rev, 'sha256': sha(head_bytes(path)),
                       'kept_complete': ['.'.join(k) for k in keep],
                       'omitted_blocks_sha256': omitted, 'record': out}, indent=1, ensure_ascii=False) + '\n'

OMITTED UNCHANGED RANGES
[{"first":1,"last":9,"bytes":525,"sha256":"b9eaa3b614d245ad57c9d3aebf36c622badd975387831de5ee07fcf38dff6f4b"},{"first":12,"last":12,"bytes":1,"sha256":"01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"},{"first":18,"last":18,"bytes":67,"sha256":"beec2ef0d33e196b49292012218fc7bd271707dab68d4b0c68298e2c7f4e262b"},{"first":20,"last":22,"bytes":215,"sha256":"a98f298cca3e1501dae8f82227e76be80624bbb7588d5b989098d10a135be0df"},{"first":30,"last":31,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":34,"last":35,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":37,"last":38,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":44,"last":45,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":48,"last":58,"bytes":387,"sha256":"be083733a4bf26fb82830bc84045f7791d5012691b4db9bc3638f26ffe745db6"},{"first":64,"last":65,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":69,"last":76,"bytes":478,"sha256":"0e214d864ad63fd8e1589e251cca3d2bf929a92a01af86cc7942ef000d4a1b30"},{"first":78,"last":84,"bytes":559,"sha256":"7f0954e16b2fd00e6338240ee8b2e43c890797be1229acd686b97fdb71f8c6c6"},{"first":87,"last":87,"bytes":48,"sha256":"f57f70a726b52faca5c006853d9bb62992c8eb1293ecf391be5634cd417aa68a"},{"first":90,"last":98,"bytes":740,"sha256":"65bca3b7e35cd44bb0db987e39d76d1e704a46fb89375df88dcf0c61aecca908"},{"first":108,"last":109,"bytes":88,"sha256":"9561494e7e45195378a6bea1067befd03f411f4a400f8562ad4247f59fccd1d8"},{"first":111,"last":113,"bytes":87,"sha256":"501907f3fac7c4cc67bf74f4d95a0f6abf81e2de722dcd38349efc8bf3d16507"},{"first":136,"last":137,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":163,"last":222,"bytes":3810,"sha256":"8275286545b248a73118cc2817daaa88e8d32a7409f4bb75052567479b1e2a7e"},{"first":237,"last":238,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":258,"last":309,"bytes":2791,"sha256":"ea14d94b3a1b9ecd6ec5f14b67b21c298e11764abdf4972953e04483f6fe5629"},{"first":393,"last":415,"bytes":1618,"sha256":"134a03432dfed138be503df98810cfda12ce4f00c9c524e29d2ec8f78ae85597"},{"first":426,"last":427,"bytes":2,"sha256":"75a11da44c802486bc6f65640aa48a730f0f684c5c07a42ba3cd1735eb3fb070"},{"first":446,"last":579,"bytes":9198,"sha256":"4b4b0fe5dfb8ee427f19b535a7202dec6d459dabeccefd763d62256c8ae8083f"}]
