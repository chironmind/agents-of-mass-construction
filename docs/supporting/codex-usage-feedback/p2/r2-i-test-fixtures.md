# Complete unchanged test-fixture dependencies for R2-I

Only complete imported fixture helpers/constants are excerpted, with source identity and ranges. I changes remain supplied in full.

Full source common/tests/test_amc_check.py SHA-256: c201574b3f04f11da7526c312208b38ebcc9913d4b7c40c1689514a24f2ecc00

SOURCE common/tests/test_amc_check.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 1-81
1: """Tests for common/scripts/amc_check.py and for the charter-citation rule in common/.
2: Standard library only. The script runs bound to tests/fixture_host, a neutral test host (its
3: defaults.json only, no amc_host.py); each edition's own suite covers its host module.
4: 
5: Run: python3 -m unittest discover -s common/tests
6: """
7: import contextlib
8: import importlib.util
9: import io
10: import json
11: import os
12: import re
13: import subprocess
14: import tempfile
15: import unittest
16: from unittest import mock
17: from pathlib import Path
18: 
19: REPO = Path(__file__).resolve().parent.parent
20: spec = importlib.util.spec_from_file_location("amc_check", REPO / "scripts" / "amc_check.py")
21: amc = importlib.util.module_from_spec(spec)
22: spec.loader.exec_module(amc)
23: FIXTURE = Path(__file__).resolve().parent / "fixture_host"
24: amc.set_host(FIXTURE)
25: 
26: BRIEF = """---
27: type: brief
28: summary: Add the feed fetcher.
29: phase: 1
30: wave: 2
31: model: sonnet
32: effort: medium
33: depends_on: [wave-1/config]
34: files: [src/fetch.py, "tests/test_fetch.py", src/feeds/*.toml]
35: test: "python3 -m unittest tests.test_fetch"
36: status: draft
37: ---
38: 
39: # Add the feed fetcher
40: """
41: 
42: SPEC = """---
43: type: spec
44: summary: The AI news reader.
45: status: draft
46: phases: [fetch, render]
47: checks: ["python3 -m unittest", "ruff check ."]
48: merge: local
49: ---
50: """
51: 
52: PLAN = "---\ntype: plan\nsummary: p\nphase: 1\nstatus: draft\nui: no\n---\n\n# Plan\nbody  \n"
53: 
54: 
55: def run(*argv):
56:     out = io.StringIO()
57:     with contextlib.redirect_stdout(out):
58:         code = amc.main(["--host", str(FIXTURE)] + [str(a) for a in argv])
59:     return code, out.getvalue()
60: 
61: 
62: class TempDir(unittest.TestCase):
63:     def setUp(self):
64:         self._tmp = tempfile.TemporaryDirectory()
65:         self.dir = Path(self._tmp.name)
66:         # usage paths never reach the real home (status reads them without options)
67:         self._env = mock.patch.dict(os.environ, {
68:             "AMC_CLAUDE_PROJECTS": str(self.dir / ".empty-claude"),
69:             "AMC_CODEX_SESSIONS": str(self.dir / ".empty-codex"),
70:             "AMC_CLAUDE_USAGE": str(self.dir / ".empty-claude-usage.json")})
71:         self._env.start()
72: 
73:     def tearDown(self):
74:         self._env.stop()
75:         self._tmp.cleanup()
76: 
77:     def write(self, name, text):
78:         path = self.dir / name
79:         path.parent.mkdir(parents=True, exist_ok=True)
80:         path.write_text(text)
81:         return path

SOURCE common/tests/test_amc_check.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 663-734
663: class GitRepo(TempDir):
664:     def setUp(self):
665:         super().setUp()
666:         self.git("init", "-q", "-b", "main")
667:         self.git("config", "user.name", "t")
668:         self.git("config", "user.email", "t@t")
669:         self.git("config", "commit.gpgsign", "false")
670:         self.write("README.md", "x\n")
671:         self.git("add", "-A")
672:         self.git("commit", "-q", "-m", "base")
673: 
674:     def git(self, *argv, cwd=None):
675:         r = subprocess.run(["git", "-C", cwd or self.dir, *argv], check=True, capture_output=True, text=True)
676:         return r.stdout.strip()
677: 
678: 
679: class ReviewPartitions(GitRepo):
680:     parent = 'phase-1/briefs'
681:     children = ['phase-1/brief-a', 'phase-1/brief-b', 'phase-1/brief-integration']
682: 
683:     def commit(self):
684:         self.git('add', '-A');self.git('commit', '-qm', 'fixture', '--allow-empty')
685:         return self.git('rev-parse', 'HEAD')
686: 
687:     def ref(self, path):
688:         return {'path':path, 'sha256':amc.hashlib.sha256((self.dir/path).read_bytes()).hexdigest()}
689: 
690:     def owner(self, name, tag, payload):
691:         path = 'docs/supporting/decisions/' + name + '.md'
692:         self.write(path, '**Asked:** approve this exact scope?\n**Answer:** Approved\n\n```' + tag +
693:                    '\n' + json.dumps(payload) + '\n```\n')
694:         return {'record':self.ref(path), 'question':'approve this exact scope?', 'answer':'Approved'}
695: 
696:     scope_file = 'docs/phase-1/wave-1/a.md'
697: 
698:     def declare(self, allocations=(1, 1, 1), accept_parent=False, kind='brief set'):
699:         self.write('docs/spec.md', SPEC.replace('status: draft', 'status: approved').replace(
700:             'checks:', 'doc_checks: ["python3 validate_docs.py"]\nchecks:', 1) + '\n')
701:         self.write(self.scope_file, BRIEF.replace('wave: 2', 'wave: 1'))
702:         self.write('docs/phase-1/wave-1/b.md', BRIEF.replace('wave: 2', 'wave: 1'))
703:         base = self.commit()
704:         carried = []
705:         for n in (1, 2):
706:             path = amc.REVIEW_ROOT + self.parent + f'/lap-{n}.md'
707:             reply = {'verdict':'not ready', 'resolved':[], 'findings':[
708:                 {'severity':severity, 'file':'src.py', 'line':1, 'problem':'fixture', 'fix':'fix'}
709:                 for severity in ('BLOCKING', 'MINOR')] if n == 1 else []}
710:             carried = amc.open_after_lap(reply, n, carried)
711:             self.write(path, amc.render_lap(reply, 'fixture', 'fixture', n, 1, carried))
712:         self.declaration = {'version':1, 'parent':self.parent, 'type':kind,
713:             'completed_parent_laps':2, 'parent_limit':2 + sum(allocations),
714:             'scope':{'base':base, 'source_ref':None}, 'acceptances':{},
715:             'history':{amc.REVIEW_ROOT+self.parent+f'/lap-{n}.md':self.ref(amc.REVIEW_ROOT+self.parent+f'/lap-{n}.md')['sha256'] for n in (1, 2)},
716:             'children':[{'subject':s, 'type':kind, 'cross_part':i==2, 'starting_lap':3,
717:                          'allocation':allocations[i], 'owned_finding_ids':[f'L1-{i+1}'] if i<2 else []}
718:                         for i,s in enumerate(self.children)]}
719:         if accept_parent:
720:             decision = self.owner('parent-accept', 'amc-review-finding', {'subject':self.parent, 'id':'L1-1', 'action':'accept'})
721:             self.declaration['acceptances']['L1-1'] = decision
722:             self.write(amc.REVIEW_ROOT+self.parent+'/settlements.json', json.dumps({'subject':self.parent,
723:                        'findings':[{'id':'L1-1', 'status':'accepted', 'decision':decision}]}))
724:         self.save_declaration()
725: 
726:     def save_declaration(self):
727:         payload = {k:v for k,v in self.declaration.items() if k != 'decision'}
728:         self.declaration['decision'] = self.owner('split', 'amc-review-split', payload)
729:         self.write(amc.SPLIT_ROOT+self.parent+'.json', json.dumps(self.declaration))
730:         self.commit()
731: 
732:     def statuses(self, ref=None):
733:         return amc._reviews(amc.Source(self.dir, ref), amc.REVIEW_ROOT)
734: 

Full source codex/tests/test_review_policy.py SHA-256: 0411adab6292152c547b97a643375d386771eb4c3a4da45650989b75229d59a0

SOURCE codex/tests/test_review_policy.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 1-20
1: """Provider selection, complete native transport and one cross-provider review ledger."""
2: import copy
3: import hashlib
4: import json
5: import os
6: from pathlib import Path
7: from types import SimpleNamespace
8: import unittest
9: import uuid
10: from unittest.mock import patch
11: 
12: from test_runtime import Repo, check, manage, review, state, usage
13: from amc_core import review_policy
14: from amc_evidence import Execution
15: import amc_review_codex as native
16: 
17: 
18: READY = {'verdict':'ready','resolved':[],'findings':[]}
19: 
20: 

SOURCE codex/tests/test_review_policy.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 53-93
53: class FakeServer:
54:     reused=False
55:     bad_context=False
56:     tool=False
57:     usage_error=False
58:     final=READY
59:     instances=[]
60:     def __init__(self,cwd,event_handler,**kwargs):
61:         self.event=event_handler;self.texts=[];self.turns={};self.sid='author-session' if self.reused else str(uuid.uuid4())
62:         self.instances.append(self)
63:     def __enter__(self):return self
64:     def __exit__(self,*args):pass
65:     def initialize(self):return {'userAgent':'amc/0.167.2 synthetic'}
66:     def call(self,name,args):
67:         if name=='config/read':
68:             config={'mcp_servers':{}}
69:             for key,value in native.CONFIG.items():
70:                 cursor=config;parts=key.split('.')
71:                 for part in parts[:-1]:cursor=cursor.setdefault(part,{})
72:                 cursor[parts[-1]]=value
73:             return {'config':config}
74:         if name=='model/list':return {'data':[{'model':'gpt-6.1-sol','supportedReasoningEfforts':[{'reasoningEffort':'xhigh'}]}]}
75:         if name=='thread/start':return {'model':'gpt-6.1-sol','reasoningEffort':'xhigh','modelProvider':'openai',
76:             'approvalPolicy':'never','sandbox':{'type':'readOnly','networkAccess':False},'thread':{'id':self.sid,'turns':[]}}
77:         if name=='mcpServerStatus/list':return {'data':[]}
78:         if name=='account/rateLimits/read':
79:             if self.usage_error: raise native.ProtocolError('Synthetic account read unavailable')
80:             return {'rateLimits':{}}
81:         if name=='turn/start':
82:             ident=str(len(self.turns)+1);self.turns[ident]=args;self.texts.append(args['input'][0]['text'])
83:             return {'turn':{'id':ident}}
84:         raise AssertionError(name)
85:     def wait_turn(self,ident,timeout):
86:         args=self.turns[ident];schema=args['outputSchema']
87:         reply={'received':schema['properties']['received']['enum'][0]} if 'received' in schema['properties'] else self.final
88:         self.event({'method':'item/completed','params':{'item':{'type':'commandExecution' if self.tool else 'agentMessage','text':json.dumps(reply)}}})
89:         count=10000+sum(len(t.encode())//4 for t in self.texts)
90:         last={'inputTokens':count,'outputTokens':20,'cachedInputTokens':0,'totalTokens':count+20}
91:         self.event({'method':'thread/tokenUsage/updated','params':{'threadId':self.sid,'turnId':ident,
92:             'tokenUsage':{'modelContextWindow':1 if self.bad_context else 475000,'last':last,'total':last}}})
93:         return {'status':'completed','id':ident}

Full source codex/tests/test_evidence.py SHA-256: a60d00aae237e9578993e5b3e013957b97016035168676979f7c71e21531e593

SOURCE codex/tests/test_evidence.py at 38ee4fbb0d5ab4e4709469a247fb8107580dc83b, lines 1-49
1: """Regression cases from interrupted demo run 5 (RULE-20, RULE-21, RULE-32)."""
2: import datetime
3: import hashlib
4: import json
5: import os
6: from pathlib import Path
7: import signal
8: import subprocess
9: import sys
10: import time
11: import unittest
12: import uuid
13: from unittest.mock import patch
14: 
15: from test_runtime import Repo, PACKAGE
16: import amc_evidence as evidence
17: import amc_manage as manage
18: import amc_preflight as preflight
19: import amc_review as review
20: import amc_rpc as rpc
21: import amc_run as run
22: import amc_state as state
23: import amc_usage as usage
24: from amc_core import check
25: 
26: FAKE = '''#!/usr/bin/env python3
27: import json,os,sys,time
28: prompt=sys.stdin.read()
29: mode=os.environ.get('AMC_TEST_MODE','success')
30: if prompt.strip()=='/effort status':
31:  if mode=='effort-fail': print('ENOTFOUND effort',flush=True);sys.exit(2)
32:  print(json.dumps({'is_error':False,'result':'Current effort level: xhigh'}));sys.exit(0)
33: print(json.dumps({'type':'system','subtype':'init','tools':['StructuredOutput'],'mcp_servers':[],
34:  'claude_code_version':'synthetic-test-cli','model':'other' if mode.startswith('wrong-model') else 'claude-opus-5-5','session_id':'test-review'}),flush=True)
35: if mode=='wrong-model-dns-content': print(json.dumps({'type':'assistant','message':{'content':'Code mentions ENOTFOUND'}}),flush=True)
36: if mode=='timeout': print('partial-output',flush=True);time.sleep(30)
37: if mode=='malformed': print('not json',flush=True);sys.exit(0)
38: if mode=='truncated-dns': print('{',flush=True);print('ENOTFOUND',file=sys.stderr,flush=True);sys.exit(1)
39: if mode.startswith('prompt-too-long'):
40:  print(json.dumps({'type':'result','session_id':'test-review','subtype':'success','is_error':True,
41:   'result':'Prompt is too long · the request is ~1061402 tokens (limit 1000000)' if mode.endswith('zero') else 'prompt_too_long',
42:   'usage':{'input_tokens':0,'output_tokens':0},'modelUsage':{}}),flush=True);sys.exit(0 if mode.endswith('zero') else 1)
43: if mode=='stdout-error':
44:  print(json.dumps({'type':'result','session_id':'test-review','is_error':True,'result':'ENOTFOUND api.anthropic.com PRIVATE_SENTINEL',
45:   'usage':{'input_tokens':3,'output_tokens':0},'modelUsage':{}}),flush=True);sys.exit(1)
46: print(json.dumps({'type':'result','subtype':'success','is_error':False,'permission_denials':[],
47:  'modelUsage':{'claude-opus-5-5':{'contextWindow':1000000,'maxOutputTokens':128000}},'session_id':'test-review','usage':{'input_tokens':4,'output_tokens':2},
48:  'structured_output':{'verdict':'ready','resolved':[],'findings':[]}}),flush=True)
49: '''
