"""Provider selection, complete native transport and one cross-provider review ledger."""
import copy
import json
import os
import tempfile
from pathlib import Path
from types import SimpleNamespace
import unittest
import uuid
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, check, manage, review, state, usage
import amc_codex_review_policy as policy
import amc_review_records as records
from amc_evidence import Execution
import amc_review_codex as native


READY = {'verdict':'ready','resolved':[],'findings':[]}


def historical_bundle_lap(meta, prompt, summary):
    """A ready Claude lap from before common dropped the host's bundle field."""
    return (
        f'---\ntype: review\nsummary: {summary}\nlap: 1\nverdict: ready\n'
        f'reviewer: claude\nclaude_session: {meta["session_id"]}\nreviewer_model: {meta["model"]}\n'
        f'reviewer_effort: {meta["effort"]}\nbundle_hash: {meta["bundle_hash"]}\n---\n'
        f'\n# Claude lap 1\n\n## Prompt\n\n{prompt}\n\n## Reply\n\n### Findings\n\nNone.\n'
        '\n**Verdict:** ready\n\n## Open findings\n\nNone.\n'
    )


class Policy(unittest.TestCase):
    def test_both_directions_preserve_preference_and_usage_only_fallback(self):
        for preferred,alternate in [('claude','codex'),('codex','claude')]:
            for value in ('ok','unknown native_window'):
                self.assertEqual(policy.select(preferred,'usage-only',value,'ok')['provider'],preferred)
            self.assertEqual(policy.select(preferred,'usage-only','stop: quota','ok')['provider'],alternate)
            self.assertEqual(policy.select(preferred,'usage-only','stop: quota','unknown window')['provider'],alternate)
            self.assertIsNone(policy.select(preferred,'never','stop: quota','ok')['provider'])
            self.assertIsNone(policy.select(preferred,'usage-only','stop: quota','stop: quota')['provider'])
            self.assertEqual(policy.select(preferred,'usage-only','ok','ok',True)['provider'],alternate)
        with self.assertRaises(ValueError): policy.select('claude','always','ok','ok')
        with self.assertRaises(ValueError): policy.select('claude','usage-only','maybe','ok')

    def test_receipt_rejects_changed_provider_and_reason(self):
        receipt=policy.receipt('claude','usage-only','stop: quota','ok')
        policy.validate_receipt(receipt,'codex')
        with self.assertRaises(ValueError): policy.validate_receipt(receipt,'claude')
        receipt['reason']='ready verdict'
        with self.assertRaises(ValueError): policy.validate_receipt(receipt,'codex')

    def test_packet_round_trip_and_native_capacity_refusal(self):
        prompt=('漢字🙂\\"\n'*20000)+'last required evidence'; offset=0; chunks=[]
        while offset<len(prompt):
            text,body,schema,proof=native.next_chunk(prompt,offset,len(chunks)+1,0)
            self.assertLessEqual(len(native.encoded(text,schema)),160000)
            chunks.append(body);offset+=len(body)
        self.assertEqual(''.join(chunks),prompt)
        for count in (None,True,-1,219000):
            with self.assertRaises(ValueError):native.admission(count,1)
        with self.assertRaises(ValueError): native.native_context({'last':{},'modelContextWindow':475000})


class FakeServer:
    reused=False
    bad_context=False
    tool=False
    usage_error=False
    final=READY
    instances=[]
    def __init__(self,cwd,event_handler,**kwargs):
        self.event=event_handler;self.texts=[];self.turns={};self.sid='author-session' if self.reused else str(uuid.uuid4())
        self.instances.append(self)
    def __enter__(self):return self
    def __exit__(self,*args):pass
    def initialize(self):return {'userAgent':'amc/0.167.2 synthetic'}
    def call(self,name,args):
        if name=='config/read':
            config={'mcp_servers':{}}
            for key,value in native.CONFIG.items():
                cursor=config;parts=key.split('.')
                for part in parts[:-1]:cursor=cursor.setdefault(part,{})
                cursor[parts[-1]]=value
            return {'config':config}
        if name=='model/list':return {'data':[{'model':'gpt-6.1-sol','supportedReasoningEfforts':[{'reasoningEffort':'xhigh'}]}]}
        if name=='thread/start':return {'model':'gpt-6.1-sol','reasoningEffort':'xhigh','modelProvider':'openai',
            'approvalPolicy':'never','sandbox':{'type':'readOnly','networkAccess':False},'thread':{'id':self.sid,'turns':[]}}
        if name=='mcpServerStatus/list':return {'data':[]}
        if name=='account/rateLimits/read':
            if self.usage_error: raise native.ProtocolError('Synthetic account read unavailable')
            return {'rateLimits':{}}
        if name=='turn/start':
            ident=str(len(self.turns)+1);self.turns[ident]=args;self.texts.append(args['input'][0]['text'])
            return {'turn':{'id':ident}}
        raise AssertionError(name)
    def wait_turn(self,ident,timeout):
        args=self.turns[ident];schema=args['outputSchema']
        reply={'received':schema['properties']['received']['enum'][0]} if 'received' in schema['properties'] else self.final
        self.event({'method':'item/completed','params':{'item':{'type':'commandExecution' if self.tool else 'agentMessage','text':json.dumps(reply)}}})
        count=10000+sum(len(t.encode())//4 for t in self.texts)
        last={'inputTokens':count,'outputTokens':20,'cachedInputTokens':0,'totalTokens':count+20}
        self.event({'method':'thread/tokenUsage/updated','params':{'threadId':self.sid,'turnId':ident,
            'tokenUsage':{'modelContextWindow':1 if self.bad_context else 475000,'last':last,'total':last}}})
        return {'status':'completed','id':ident}


class NativeBoundary(Repo):
    def setUp(self):
        super().setUp();manage.initialize(self.root)
        self.profile={'native_cli':'amc/0.167.2'}
        self.schema=json.loads((Path(__file__).parents[2]/'common/schemas/review.schema.json').read_text())
    def run_native(self,prompt,forbidden=(),gate='ok'):
        execution=Execution(self.root,'review','synthetic')
        directory=self.root.parent/'synthetic-native-cwd';directory.mkdir(exist_ok=True)
        # Fake transport does not inspect files; keep the real directory guard separately covered.
        with patch.object(native,'AppServer',FakeServer),patch.object(native,'budget',return_value=gate),\
             patch.object(review,'reviewer_cwd',return_value=(directory,{'TMPDIR':str(directory)})):
            return native.run(self.root,prompt,self.schema,execution,'gpt-6.1-sol','xhigh',forbidden,10,profile=self.profile)
    def test_large_complete_evidence_uses_one_fresh_session_and_one_verdict(self):
        prompt='required evidence before\n'+('synthetic code value += 1\n'*15000)+'required evidence after'
        reply,meta=self.run_native(prompt)
        self.assertEqual(reply,READY);self.assertTrue(meta['fresh_thread'])
        server=FakeServer.instances[-1]
        evidence=[t.split('\n',1)[1] for t in server.texts[:-1]]
        self.assertEqual(''.join(evidence),prompt)
        self.assertGreater(len(evidence),1)
        self.assertTrue(server.texts[-1].startswith('FINAL REVIEW'))
    def test_known_author_session_unexpected_tool_and_changed_context_refused(self):
        with patch.object(FakeServer,'reused',True):
            with self.assertRaisesRegex(ValueError,'independence'):self.run_native('evidence',['author-session'])
        with patch.object(FakeServer,'tool',True):
            with self.assertRaisesRegex(ValueError,'tool'):self.run_native('evidence')
        with patch.object(FakeServer,'bad_context',True):
            with self.assertRaisesRegex(ValueError,'context changed'):self.run_native('evidence')
    def test_profile_source_change_requires_requalification(self):
        profile={'state':'qualified','source_binding':native.source_binding(),'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},
                 'context_window':475000,'ceiling':600000,'native_cli':'amc/0.167.2'}
        state.atomic_json(native.profile_path(self.root,'gpt-6.1-sol','xhigh'),profile)
        self.assertEqual(native.profile_for(self.root,'gpt-6.1-sol','xhigh'),profile)
        with patch.object(native,'source_binding',return_value={'changed':'source'}):
            self.assertIsNone(native.profile_for(self.root,'gpt-6.1-sol','xhigh'))

    def test_account_read_failure_obeys_unknown_policy_and_preserves_known_stop(self):
        with patch.object(FakeServer,'usage_error',True):
            reply,_=self.run_native('evidence',gate='unknown codex_10080')
            self.assertEqual(reply,READY)
            with self.assertRaisesRegex(ValueError,'usage gate'):
                self.run_native('evidence',gate='stop: recorded quota')
        manifests=[json.loads(p.read_text()) for p in (self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json')]
        self.assertTrue(all(m['usage_reads'][0]['verified'] is False for m in manifests))


def routed_fixture(root,subject='spec',revisions=None):
    def gate(root,provider,*args):return 'stop: claude_weekly quota' if provider=='claude' else 'ok'
    directory=root.parent/'synthetic-native-cwd';directory.mkdir(exist_ok=True)
    profile={'native_cli':'amc/0.167.2','state':'qualified','source_binding':native.source_binding(),
             'binding':{'model':'gpt-6.1-sol','effort':'xhigh'},'context_window':475000,'ceiling':600000}
    bundle,_,inputs=review.evidence(root,['README.md'])
    with patch.object(review,'evidence',return_value=(bundle,revisions,inputs)),patch.object(usage,'budget',side_effect=gate),patch.object(native,'budget',return_value='ok'),\
         patch.object(native,'AppServer',FakeServer),patch.object(native,'profile_for',return_value=profile),\
         patch.object(review,'reviewer_cwd',return_value=(directory,{'TMPDIR':str(directory)})):
        reply,meta,_=review.review_selected(root,'Review source',['README.md'],subject=subject)
        return reply,meta,'Review source'


class RoutedReview(Repo):
    def setUp(self):
        super().setUp();manage.initialize(self.root)
        self.start_fixture()
    def fallback(self,subject='spec'):
        return routed_fixture(self.root,subject)
    def save_lap(self,reply,meta,prompt,lap):
        scratch=Execution(self.root,'scratch','lap',public=False).path
        state.atomic_json(scratch/'reply.json',reply);state.atomic_json(scratch/'meta.json',meta)
        (scratch/'prompt.md').write_text(prompt)
        out=self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-{lap}.md'
        args=SimpleNamespace(reply=str(scratch/'reply.json'),meta=str(scratch/'meta.json'),prompt=str(scratch/'prompt.md'),
            out=str(out),summary='Synthetic review',lap=lap,phase=None,previous=str(out.with_name(f'lap-{lap-1}.md')) if lap>1 else None,
            reviewer=None,reviewer_session=None,codex_session=None,reviewed=None)
        self.assertEqual(review.record_lap(args,check),[])
        return out
    def test_fallback_and_mixed_vendor_ledger_cannot_reset_or_repeat_unrecorded_lap(self):
        old={'provider':'claude','model':'claude-opus-5-5','effort':'xhigh','session_id':'old-claude',
             'bundle_hash':'legacy','inputs':[{'path':'README.md','source':'project','hash':'legacy'}]}
        prior=self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md'
        prior.parent.mkdir(parents=True)
        prior.write_text(historical_bundle_lap(old,'Prior canonical Claude review','Legacy import'))
        state.atomic_json(prior.with_suffix('.meta.json'),old)
        self.commit()  # Existing canonical Claude pair, not a newly manufactured native result.
        reply,meta,prompt=self.fallback()
        self.assertEqual(meta['provider'],'codex');self.assertEqual(meta['review_scope']['lap'],2)
        with self.assertRaisesRegex(ValueError,'awaits recording'):review.subject_scope(self.root,'spec')
        out=self.save_lap(reply,meta,prompt,2)
        with self.assertRaisesRegex(check.CheckError, 'highest committed lap is 1'):
            review.subject_scope(self.root, 'spec')
        self.commit()
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],3)
        with self.assertRaisesRegex(check.CheckError,'not the next lap'):review.subject_scope(self.root,'spec',1)
        original=out.read_text()
        out.write_text(original+'\n## Outcome\n\nFollow-up complete.\n')
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],3)
        out.write_text(original.replace('Synthetic review','Changed review'))
        with self.assertRaises(check.CheckError):review.subject_scope(self.root,'spec')
    def test_forged_provider_model_or_known_author_metadata_refused(self):
        _,meta,_=self.fallback()
        for key,value in [('provider','claude'),('model','unrequested'),('forbidden_sessions',[meta['session_id']])]:
            forged=copy.deepcopy(meta);forged[key]=value
            with self.assertRaises(check.CheckError):review.validate_bundle_meta(forged,check)

    def test_record_rejects_changed_prompt_or_reply_for_both_routes(self):
        from test_evidence import FAKE
        fake=self.root/'fake-claude';fake.write_text(FAKE);fake.chmod(0o700)
        def fake_cwd(run):
            directory=run.path/'empty';directory.mkdir();return directory,os.environ.copy()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',fake_cwd):
            reply,meta,_=review.review_selected(self.root,'Review',['README.md'],executable=str(fake),subject='spec')
            preferred=(reply,meta,'Review')
        fallback=self.fallback(subject='alternative')
        for reply,meta,prompt in (preferred,fallback):
            forged = dict(meta, provider='claude' if meta['provider'] == 'codex' else 'codex')
            with self.assertRaisesRegex(check.CheckError, 'selection receipt'):
                review.validate_bundle_meta(forged, check)
            with self.assertRaisesRegex(check.CheckError,'Submitted prompt/reply'):
                self.save_lap(reply,meta,prompt+'Unreviewed instructions',1)
            changed={**reply,'verdict':'not ready'}
            with self.assertRaisesRegex(check.CheckError,'Submitted prompt/reply'):
                self.save_lap(changed,meta,prompt,1)
            for keys in [('selection',),tuple(k for k in meta if k not in
                         ('provider','model','effort','session_id','bundle_hash','inputs','revisions'))]:
                forged=copy.deepcopy(meta)
                for key in keys:forged.pop(key,None)
                with self.assertRaises(check.CheckError):self.save_lap(changed,forged,prompt,1)

    def test_scope_accepts_a_symlinked_project_root_and_refuses_another_subject(self):
        scope = {'review_scope': {'subject': 'spec', 'lap': 1, 'limit': 5, 'deliverable': 'd0001'}}
        with tempfile.TemporaryDirectory() as directory:
            checkout = Path(directory) / 'checkout'
            checkout.symlink_to(self.root, target_is_directory=True)
            ledger = checkout / f'{FIXTURE_BASE}/supporting/reviews'
            lap = ledger / 'spec/lap-1.md'
            root, context = check.review_location(lap)
            self.assertEqual(root, self.root.resolve())
            records.validate_review_scope(scope, lap, 1)
            # A location provider can preserve a checkout alias in the returned root.
            with patch.object(check, 'review_location', return_value=(checkout, context)):
                records.validate_review_scope(scope, lap, 1)
                with self.assertRaisesRegex(check.CheckError, 'subject ledger'):
                    records.validate_review_scope(scope, ledger / 'other/lap-1.md', 1)

    def test_copied_lap_and_injected_findings_cannot_advance_ledger(self):
        reply,meta,prompt=self.fallback()
        shared_command = check.cmd_review
        def record_identity(args):
            self.assertEqual(set(json.loads(Path(args.meta).read_text())),
                             {'provider', 'session_id', 'model', 'effort'})
            return shared_command(args)
        with patch.object(check, 'cmd_review', side_effect=record_identity) as common_review:
            out = self.save_lap(reply, meta, prompt, 1)
        self.assertEqual(common_review.call_count, 1)
        fields = check.parse_frontmatter(out)
        self.assertEqual(fields['review_subject'], 'spec')
        self.assertEqual(fields['review_lap_limit'], '5')
        self.assertEqual(fields['preferred_reviewer'], 'claude')
        self.assertEqual(fields['review_route'], 'fallback')
        other=out.parent.parent/'plan'/out.name;other.parent.mkdir()
        other.write_bytes(out.read_bytes());other.with_suffix('.meta.json').write_bytes(out.with_suffix('.meta.json').read_bytes())
        with self.assertRaises(check.CheckError):review.subject_scope(self.root,'plan')
        copylap=out.with_name('lap-2.md');copylap.write_bytes(out.read_bytes())
        copylap.with_suffix('.meta.json').write_bytes(out.with_suffix('.meta.json').read_bytes())
        with self.assertRaisesRegex(check.CheckError,'filename'):review.verify_lap(copylap,check)
        original=out.read_text()
        out.write_text(original+'\n## Outcome\n\nChanged.\n\n## Open findings\n\nNone.\n')
        with self.assertRaisesRegex(check.CheckError,'redefines'):records.read_open_findings(out)
        with self.assertRaises(check.CheckError):review.verify_lap(out,check)

    def test_failed_pair_verification_cleans_up_and_the_validated_attempt_can_retry(self):
        reply, meta, prompt = self.fallback()
        out = self.root / f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md'
        with patch.object(review, 'verify_lap', side_effect=check.CheckError('Incomplete lap')):
            with self.assertRaisesRegex(check.CheckError, 'Incomplete lap'):
                self.save_lap(reply, meta, prompt, 1)
        self.assertFalse(out.exists())
        self.assertFalse(out.with_suffix('.meta.json').exists())
        self.assertEqual(self.save_lap(reply, meta, prompt, 1), out)

    def test_new_review_cannot_downgrade_to_legacy_or_drop_its_subject(self):
        reply,meta,prompt=self.fallback()
        for keys in [('selection',),('review_scope',),('selection','review_scope','submission',
                     'policy_config','policy_config_hash','requested_binding','native','context_profile')]:
            changed=copy.deepcopy(meta)
            # A Claude-looking legacy object must not bypass new-record native provenance.
            changed['provider']='claude'
            for key in keys:changed.pop(key,None)
            with self.assertRaises(check.CheckError):self.save_lap({**reply,'verdict':'not ready'},changed,prompt,1)
        with self.assertRaisesRegex(ValueError,'explicit canonical subject'):
            review.review_selected(self.root,'Review',['README.md'])
        out=self.save_lap(reply,meta,prompt,1)
        saved=json.loads(out.with_suffix('.meta.json').read_text());saved.pop('review_scope')
        state.atomic_json(out.with_suffix('.meta.json'),saved)
        with self.assertRaises(check.CheckError):review.verify_lap(out,check)

    def test_owner_extra_lap_is_subject_bound_and_cannot_reset_count(self):
        config=json.loads((self.root/'amc.json').read_text());config['review_laps']=1
        state.atomic_json(self.root/'amc.json',config)
        reply,meta,prompt=self.fallback();out=self.save_lap(reply,meta,prompt,1)
        self.commit()
        with self.assertRaisesRegex(check.CheckError, 'past the limit'):
            review.subject_scope(self.root, 'spec')
        with out.open('a') as record:
            record.write('\n## User decision\n\nQuestion: One more lap?\nAnswer: Yes, one more.\n')
        with self.assertRaisesRegex(check.CheckError, 'past the limit'):
            review.subject_scope(self.root, 'spec')
        self.commit()
        reply, meta, prompt = self.fallback()
        self.assertEqual(meta['review_scope'], {'subject':'spec', 'lap':2, 'limit':1, 'deliverable':'d0001'})
        second = self.save_lap(reply, meta, prompt, 2)
        self.commit()
        self.assertFalse(list(out.parent.glob('extra-lap-*.json')))
        with self.assertRaisesRegex(check.CheckError, 'past the limit'):
            review.subject_scope(self.root, 'spec')
        sidecar = second.with_suffix('.meta.json')
        saved = json.loads(sidecar.read_text())
        before = (second.read_bytes(), sidecar.read_bytes())
        review.verify_lap(second, check)
        self.assertEqual(review.prior_lap(second, check)[0], saved)
        self.assertEqual(before, (second.read_bytes(), sidecar.read_bytes()))

    def test_interrupted_first_qualification_is_scoped_and_blocks_live_child_retry(self):
        parent=Execution(self.root,'review','spec')
        parent.update('prepared',review_scope=review.subject_scope(self.root, 'spec'))
        seen=[]
        def crash(root,prompt,schema,child,*args,**kwargs):
            saved=json.loads((parent.path/'manifest.json').read_text())
            self.assertEqual(saved['qualification_attempt'],child.id)
            self.assertEqual(child.data['parent_attempt'],parent.id)
            self.assertEqual(child.data['review_scope'],saved['review_scope'])
            seen.append(child);raise RuntimeError('Synthetic helper interruption')
        with patch.object(native,'run',side_effect=crash):
            with self.assertRaises(RuntimeError):native.qualify(self.root,'gpt-6.1-sol','xhigh',[],parent=parent)
        parent.update('failed')
        seen[0].update('started',pid=None,native_process_pid=os.getpid())
        with self.assertRaisesRegex(ValueError,'still be running'):review.subject_scope(self.root,'spec')
        seen[0].update('failed',native_process_pid=None)
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],1)

    def test_design_writer_is_a_known_author_exclusion(self):
        session=str(uuid.uuid4())
        usage.register(self.root,session,'codex','design_writer','spec','gpt-6.1-sol','xhigh')
        self.assertIn(session,review.forbidden_review_sessions(self.root))
    def test_negative_preferred_verdict_never_tries_fallback(self):
        reply={'verdict':'not ready','resolved':[],'findings':[]}
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'review',return_value=(reply,{},'')) as preferred,\
             patch.object(native,'run',side_effect=AssertionError('Must not shop verdicts')):
            self.assertEqual(review.review_selected(self.root,'Review',[],subject='spec')[0],reply)
        self.assertEqual(preferred.call_count,1)
    def test_usage_stop_preserves_an_attempt_without_model_call(self):
        with patch.object(usage,'budget',return_value='stop: quota'),patch.object(native,'run',side_effect=AssertionError('Must stop')):
            with self.assertRaises(review.ReviewFailure):review.review_selected(self.root,'Review',[],subject='spec')
        records=list((self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json'))
        self.assertEqual(json.loads(records[0].read_text())['state'],'stopped')
    def test_only_explicit_native_quota_error_is_a_fallback_trigger(self):
        folder=Execution(self.root,'scratch','native-error',public=False).path
        error=SimpleNamespace(attempt_dir=str(folder));path=folder/'review.stdout.jsonl'
        path.write_text(json.dumps({'type':'result','is_error':False,'structured_output':{'problem':'rate_limit_error'}}))
        self.assertFalse(review.native_quota_refusal(error))
        path.write_text(json.dumps({'type':'result','is_error':True,'error':{'type':'rate_limit_error'}}))
        self.assertTrue(review.native_quota_refusal(error))
        path.write_text(json.dumps({'type':'result','is_error':True,'error':{'type':'authentication_error'}}))
        self.assertFalse(review.native_quota_refusal(error))

    def test_failed_attempt_keeps_native_usage_window_without_a_verdict(self):
        import time
        execution=Execution(self.root,'review','preflight')
        events=[{'type':'rate_limit_event','rate_limit_info':{'unifiedWindows':{
            'seven_day':{'utilization':.99,'resetsAt':time.time()+3600}}}},
            {'type':'result','is_error':True,'session_id':'synthetic-quota','modelUsage':{}}]
        (execution.path/'review.stdout.jsonl').write_text('\n'.join(json.dumps(x) for x in events))
        review.observed_attempt(self.root,execution,'preflight',False)
        self.assertTrue(usage.budget(self.root,'claude',1,check.load_settings(self.root)['usage']).startswith('stop:'))
        self.assertFalse(usage.read_ledger(self.root)['sessions']['synthetic-quota']['accepted_review'])


if __name__=='__main__':unittest.main()
