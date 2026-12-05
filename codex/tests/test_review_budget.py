"""Packet completeness, qualification, refusal and unchanged-lap regressions; synthetic providers only."""
import copy
import json
import os
from pathlib import Path
import shutil
import unittest
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, PACKAGE
from test_evidence import FAKE
from test_review_policy import FakeServer, historical_bundle_lap
import amc_review_budget as budget
import amc_review as review
import amc_review_codex as native
import amc_usage as usage
import amc_manage as manage
import amc_state as state
from amc_evidence import Execution
from amc_core import check

BINDING={'model':'gpt-6.1-sol','effort':'xhigh'}
CLAUDE={'model':'claude-opus-5-5','effort':'xhigh'}


class ReviewBudget(Repo):
    synthetic_budget_qualification=False

    def setUp(self):
        super().setUp();manage.initialize(self.root)
        self.start_fixture()
        self.schema=json.loads((PACKAGE.parent/'common/schemas/review.schema.json').read_text())
        self.version=patch.object(budget,'cli_version',side_effect=lambda provider,*a:'codex-cli 0.167.2' if provider=='codex' else '2.1.322 (Claude Code)')
        self.version.start();self.addCleanup(self.version.stop)
        self.directory=self.root.parent/(self.root.name+'-native');self.directory.mkdir()
        self.addCleanup(shutil.rmtree,self.directory)
        self.profile={'state':'qualified','source_binding':native.source_binding(),'binding':BINDING,
                      'native_cli':'amc/0.167.2','context_window':475000,'ceiling':600000}

    def qualify_native(self):
        with patch.object(native,'profile_for',return_value=self.profile),patch.object(native,'AppServer',FakeServer),\
             patch.object(native,'budget',return_value='ok'),patch.object(usage,'budget',return_value='ok'),\
             patch.object(review,'reviewer_cwd',return_value=(self.directory,{'TMPDIR':str(self.directory)})):
            return budget.qualify(self.root,'codex',BINDING)

    def admit(self, text='synthetic source',provider='codex',schema=None):
        run=Execution(self.root,'review','budget-test')
        return budget.admit(self.root,provider,BINDING if provider=='codex' else CLAUDE,text,
                            schema or self.schema,[],run),run

    def test_closed_settings_reject_unknown_boolean_nonpositive_and_impossible_totals(self):
        original=state.settings(self.root)['review_budget']
        for delta in ({'unknown':1},{'output_reserve':True},{'visible_input_budget':0},
                      {'visible_input_budget':900000},{'count_mode':'guess'},{'model':''}):
            with self.subTest(delta=delta),self.assertRaises(ValueError):budget.validate(dict(original,**delta))
        budget.validate(original)
        config=state.settings(self.root);config['review_budget']['unexpected']=1
        state.atomic_json(self.root/'amc-codex.json',config)
        with self.assertRaisesRegex(ValueError,'supported profile fields'):state.settings(self.root)

    def test_sub_four_megabyte_hash_packet_refuses_before_any_qualification_or_provider_call(self):
        packet='\n'.join(budget.digest(str(n).encode()) for n in range(12000))
        self.assertLess(len(packet.encode()),4_000_000)
        with patch.object(budget,'qualified',side_effect=AssertionError('must not qualify oversized input')),\
             self.assertRaisesRegex(budget.BudgetError,'exceeds budget'):
            self.admit(packet)
        records=list((self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json'))
        data=json.loads(records[0].read_text())
        self.assertGreater(data['review_budget']['required_reduction'],0)
        self.assertTrue((records[0].parent/'serialized-packet.json').exists())
        self.assertFalse((records[0].parent/'reply.json').exists())
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],1)

    def test_prompt_schema_utf8_and_escaping_all_count(self):
        config=state.settings(self.root);config['review_budget']['visible_input_budget']=2000
        state.atomic_json(self.root/'amc-codex.json',config)
        with self.assertRaises(budget.BudgetError):self.admit('x',provider='claude',schema={'description':'x'*2500})
        with self.assertRaises(budget.BudgetError):self.admit('漢字🙂"\\\n'*300,provider='claude')
        self.assertGreater(len(budget.serialize('claude','"\\\n',{})),len('"\\\n'.encode()))

    def test_dedup_retains_every_path_revision_and_unique_body(self):
        self.write('a.txt','same canonical body\n'*50);self.write('b.txt','same canonical body\n'*50)
        self.write('c.txt','different required evidence\n');self.commit()
        result,_,inputs=review.evidence(self.root,['a.txt','b.txt','c.txt'])
        self.assertEqual(result.count('same canonical body'),50)
        self.assertIn('ALIAS project:b.txt',result);self.assertIn('project:a.txt',result)
        self.assertIn('different required evidence',result);self.assertIn(self.git('rev-parse','HEAD'),result)
        self.assertEqual([i['path'] for i in inputs],['a.txt','b.txt','c.txt'])
        self.assertEqual(inputs[0]['hash'],inputs[1]['hash'])

    def test_safe_legacy_packet_shapes_and_inflight_subject_remain_admitted(self):
        self.qualify_native()
        meta={'provider':'claude','model':'claude-opus-5-5','effort':'xhigh','session_id':'legacy',
              'bundle_hash':'legacy','inputs':[{'path':'README.md','source':'project','hash':'legacy'}]}
        prior=f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md'
        self.write(prior,historical_bundle_lap(meta,'Legacy review','Fixture'))
        self.write(prior.replace('.md','.meta.json'),json.dumps(meta));self.commit()
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],2)
        executable=self.fake_claude()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
            budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
        # Recorded packet classes: four routine shapes, successful 361671-byte plan,
        # 1858019/2185433 near-window retries, and the original 2329382 overflow.
        cases=[('spec',24000,3),('plan',361671,8),('brief-set',48000,12),('code',72000,8),
               ('near-1',1858019,81),('near-2',2185433,81),('overflow',2329382,81)]
        for label,target,count in cases:
            paths=[f'fixtures/{label}-{n}.txt' for n in range(count)]
            for n,path in enumerate(paths):self.write(path,f'# Synthetic {label} {n}\ndef add(a, b): return a + b\n# payload: \n')
            initial,_,_=review.evidence(self.root,paths);padding=target-len(initial.encode())
            for n,path in enumerate(paths):
                length=padding//count+(n<padding%count);token=budget.digest(f'{label}-{n}'.encode())
                text=(self.root/path).read_text().rstrip('\n')+(token*((length+63)//64))[:length]+'\n'
                self.write(path,text)
            self.commit();packet,_,_=review.evidence(self.root,paths)
            self.assertEqual(len(packet.encode()),target)
            for provider in ('claude','codex'):
                with self.subTest(label=label,provider=provider):
                    if label.startswith(('near','overflow')):
                        with self.assertRaisesRegex(budget.BudgetError,'exceeds budget'):self.admit(packet,provider)
                    else:self.assertTrue(self.admit(packet,provider)[0]['qualification'])
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],2)

    def test_unqualified_refusal_preserves_subject_lap_and_exact_resume_without_dispatch(self):
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'invoke',side_effect=AssertionError('no provider call')):
            with self.assertRaisesRegex(review.ReviewFailure,'Review profile unqualified'):
                review.review_selected(self.root,'Required review scope',['README.md'],subject='spec',lap=1)
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],1)
        path=next((self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json'))
        data=json.loads(path.read_text())
        self.assertEqual(data['review_scope']['subject'],'spec');self.assertEqual(data['review_scope']['lap'],1)
        self.assertIn('--subject spec --lap 1',data['resume_command'])
        self.assertIn('--review-budget',data['review_budget']['qualification_resume_command'])
        self.assertFalse((path.parent/'reply.json').exists())

    def test_finite_native_qualification_commits_receipt_and_preserves_other_staging(self):
        self.write('unrelated.txt','owner staged work');self.git('add','unrelated.txt')
        before=len(FakeServer.instances);receipt=self.qualify_native()
        self.assertEqual(len(FakeServer.instances)-before,6)
        self.assertEqual([p['case'] for p in receipt['probes']],list(budget.CASES))
        self.assertTrue(all(p['visible_bytes']<=8192 for p in receipt['probes']))
        self.assertEqual(self.git('diff','--cached','--name-only'),'unrelated.txt')
        self.assertEqual(self.git('status','--porcelain','--','docs/supporting/executions'),'')
        self.assertTrue(budget.qualified(self.root,budget.binding_record(self.root,'codex',BINDING)))
        count=len(FakeServer.instances);self.qualify_native();self.assertEqual(len(FakeServer.instances),count)
        self.assertEqual(self.git('status','--porcelain','--','docs/supporting/executions'),'')
        self.assertEqual(self.admit()[0]['qualification']['path'],receipt['receipt'])
        self.assertEqual(review.subject_scope(self.root,'spec')['lap'],1)

    def test_changed_cli_model_effort_package_or_candidate_profile_invalidates_receipt(self):
        self.qualify_native();binding=budget.binding_record(self.root,'codex',BINDING)
        for key,value in [('cli_version','codex-cli changed'),('package_hash','changed'),
                          ('binding',dict(BINDING,effort='high')),('binding',dict(BINDING,model='changed'))]:
            self.assertIsNone(budget.qualified(self.root,dict(binding,**{key:value})))
        changed=copy.deepcopy(binding);changed['profile']['host_reserve']+=1
        self.assertIsNone(budget.qualified(self.root,changed))
        import amc_package
        with patch.object(amc_package,'identity',return_value='changed'):
            with self.assertRaisesRegex(budget.BudgetError,'unqualified'):self.admit()

    def test_uncommitted_or_missing_probe_evidence_never_admits(self):
        receipt=self.qualify_native();path=self.root/receipt['receipt'];raw=path.read_bytes()
        path.write_bytes(raw+b' ')
        with self.assertRaisesRegex(budget.BudgetError,'unqualified'):self.admit()
        path.write_bytes(raw)
        evidence=next(iter(receipt['probes'][0]['evidence']));(self.root/evidence).unlink()
        with self.assertRaisesRegex(budget.BudgetError,'unqualified'):self.admit()
        with patch.object(native,'run',side_effect=AssertionError('invalid receipt must stop before probes')):
            with self.assertRaisesRegex(ValueError,'Invalid qualification receipt'):self.qualify_native()

    def test_qualification_commit_failure_resumes_without_another_model_call(self):
        with patch.object(budget,'persist_receipt',side_effect=OSError('signer unavailable')):
            with self.assertRaises(OSError):self.qualify_native()
        with self.assertRaisesRegex(budget.BudgetError,'unqualified'):self.admit()
        count=len(FakeServer.instances);receipt=self.qualify_native()
        self.assertEqual(len(FakeServer.instances),count)
        self.assertEqual(self.admit()[0]['qualification']['path'],receipt['receipt'])

    def test_known_usage_stop_prevents_probe_and_unknown_window_fails_qualification(self):
        with patch.object(usage,'budget',return_value='stop: quota'),patch.object(native,'run',side_effect=AssertionError('no model call')):
            with self.assertRaisesRegex(ValueError,'stop:'):budget.qualify(self.root,'codex',BINDING)
        with patch.object(FakeServer,'bad_context',True),self.assertRaisesRegex(ValueError,'context changed'):
            self.qualify_native()
        self.assertEqual(list((self.root/'docs/supporting/review-profiles').glob('*.json')),[])

    def test_native_version_failure_remains_an_unqualified_checkpoint(self):
        self.version.stop()
        path=Execution(self.root,'scratch','bad-version',public=False).path/'cli'
        path.write_text('#!/bin/sh\nexit 2\n');path.chmod(0o700)
        with self.assertRaisesRegex(ValueError,'profile remains unqualified'):
            budget.qualify(self.root,'claude',CLAUDE,executable=str(path))
        self.assertEqual(list((self.root/'docs/supporting/review-profiles').glob('*.json')),[])
        records=list((self.root/'docs/supporting/temp/amc').glob('review-probe-budget-claude-*/manifest.json'))
        self.assertEqual(json.loads(records[-1].read_text())['state'],'failed')

    def test_stale_native_transport_cli_requalifies_even_with_valid_budget_receipt(self):
        self.qualify_native();stale=dict(self.profile,native_cli='amc/old')
        with patch.object(native,'profile_for',return_value=stale),patch.object(native,'qualify',return_value=self.profile) as requalify,\
             patch.object(usage,'budget',return_value='ok'):
            self.assertTrue(budget.qualify(self.root,'codex',BINDING));requalify.assert_called_once()

    def test_protocol_and_settings_failures_return_structured_checkpoints(self):
        import amc_preflight,amc_review_budget
        with patch.object(amc_review_budget,'qualify',side_effect=RuntimeError('native protocol')),patch.object(usage,'budget',return_value='ok'):
            result=amc_preflight.review_budget_preflight(self.root)
            self.assertEqual(result['state'],'unqualified');self.assertTrue(Path(result['attempt']).is_dir())
        self.write('amc.json','{"unknown": true}')
        self.assertEqual(amc_preflight.review_budget_preflight(self.root)['state'],'unqualified')

    def test_unchanged_overflow_is_not_retried_but_changed_preparation_is(self):
        self.qualify_native();report,run=self.admit('one complete packet')
        run.update('failed',diagnostic='Provider rejected prompt_too_long',overflow_packet=report['packet_sha256'])
        with self.assertRaisesRegex(budget.BudgetError,'Unchanged overflow'):self.admit('one complete packet')
        self.assertTrue(self.admit('changed complete packet')[0]['qualification'])

    def test_native_context_error_classification_uses_only_matching_structured_transport(self):
        run=Execution(self.root,'review','native-error');run.update('started',session_id='expected')
        path=run.path/'codex.events.jsonl'
        event={'method':'error','params':{'threadId':'expected','turnId':'turn','willRetry':False,
                                       'error':{'codexErrorInfo':'contextWindowExceeded','message':'capacity'}}}
        path.write_text(json.dumps(event)+'\n');self.assertTrue(review.native_packet_refusal(run,ValueError('failed')))
        event['params']['threadId']='another';path.write_text(json.dumps(event)+'\n')
        self.assertFalse(review.native_packet_refusal(run,ValueError('failed')))
        path.write_text(json.dumps({'method':'item/completed','params':{'item':{'text':'contextWindowExceeded'}}})+'\n')
        self.assertFalse(review.native_packet_refusal(run,ValueError('failed')))

    def fake_claude(self):
        script=FAKE.replace("'claude_code_version':'synthetic-test-cli'", "'claude_code_version':'2.1.322'")
        script=script.replace("'modelUsage':{'claude-opus-5-5':{}}", "'modelUsage':{'claude-opus-5-5':{'contextWindow':1000000,'maxOutputTokens':128000}}")
        point="print(json.dumps({'type':'result','subtype':'success'"
        probe="print(json.dumps({'type':'assistant','message':{'usage':{'input_tokens':100+len(prompt.encode())//4,'cache_read_input_tokens':30,'cache_creation_input_tokens':20}}}),flush=True)\n"
        script=script.replace(point,probe+point)
        path=Execution(self.root,'scratch','fake-cli',public=False).path/'claude';path.write_text(script);path.chmod(0o700)
        return path

    def test_claude_probes_count_cache_fields_once_and_verify_observed_window(self):
        executable=self.fake_claude()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
            receipt=budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
        for probe in receipt['probes']:
            name=next(n for n in probe['evidence'] if n.endswith('prompt.txt'))
            self.assertEqual(probe['peak_input_tokens'],150+len((self.root/name).read_bytes())//4)
        self.assertTrue(self.admit(provider='claude')[0]['qualification'])

    def test_unknown_claude_window_or_counter_underestimate_cannot_qualify(self):
        executable=self.fake_claude();original=executable.read_text()
        for script in (original.replace("'contextWindow':1000000","'contextWindow':0"),
                       original.replace('100+len(prompt.encode())//4',"100+len(json.dumps({'prompt':prompt,'schema':json.loads(sys.argv[sys.argv.index('--json-schema')+1])},ensure_ascii=False).encode())*101//100"),
                       original.replace("'maxOutputTokens':128000","'maxOutputTokens':128001")):
            executable.write_text(script)
            with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())),self.assertRaises(ValueError):
                budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
        self.assertEqual(list((self.root/'docs/supporting/review-profiles').glob('*.json')),[])

    def test_dispatched_claude_version_and_window_must_match_receipt(self):
        executable=self.fake_claude();original=executable.read_text()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
            budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
            for script in (original.replace("'claude_code_version':'2.1.322'","'claude_code_version':'changed'"),original.replace("'contextWindow':1000000","'contextWindow':1000")):
                executable.write_text(script)
                with self.assertRaisesRegex(review.ReviewFailure,'Dispatched CLI/window'):
                    review.review(self.root,'Synthetic review',[],**CLAUDE,executable=str(executable))

    def test_submission_recomputes_budget_from_dispatched_prompt_and_provider(self):
        from types import SimpleNamespace
        executable=self.fake_claude()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
            budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
            _,meta,_=review.review_selected(self.root,'Synthetic review',['README.md'],subject='spec',executable=str(executable))
        directory=Path(meta['attempt_dir']);manifest=json.loads((directory/'manifest.json').read_text())
        args=SimpleNamespace(out=self.root/f'{FIXTURE_BASE}/supporting/reviews/spec/lap-1.md',reply=directory/'reply.json',prompt=directory/'instructions.md')
        review.verify_submission(args,meta,check)
        for provider in ('codex','claude'):
            modified=copy.deepcopy(meta);saved=copy.deepcopy(manifest)
            wire=budget.serialize(provider,'forged different packet',self.schema)
            report=modified['review_budget'];report.update(provider=provider,packet_sha256=budget.digest(wire))
            saved['review_budget']=report
            state.atomic_json(directory/'reply.meta.json',modified);state.atomic_json(directory/'manifest.json',saved)
            (directory/'serialized-packet.json').write_bytes(wire)
            with self.assertRaisesRegex(check.CheckError,'budget admission'):review.verify_submission(args,modified,check)

    def test_diff_bytes_are_distinct_from_instructions_and_serialization(self):
        self.write('change.py','print(1)\n');self.commit();base=self.git('rev-parse','HEAD')
        self.write('change.py','print(2)\n');self.commit()
        text,revisions,inputs=review.evidence(self.root,['change.py'],base,'HEAD',['change.py'])
        self.qualify_native();run=Execution(self.root,'review','contributors')
        report=budget.admit(self.root,'codex',BINDING,text,self.schema,inputs,run,
            sections=review.admission_sections(text,self.schema,text,revisions,inputs))
        counts={r.get('source'):r['visible_bytes'] for r in report['largest_contributors']}
        self.assertGreater(counts['diff'],0);self.assertIn('JSON serialization overhead',counts)

    def test_routed_base_review_records_for_both_providers_with_distinct_diff_bytes(self):
        from test_review_policy import RoutedReview
        self.qualify_native();executable=self.fake_claude()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
            budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
        self.write('README.md','Before\n');self.commit();base=self.git('rev-parse','HEAD')
        self.write('README.md','After\n');self.commit();head=self.git('rev-parse','HEAD')
        for lap,provider in enumerate(('claude','codex'),1):
            def gate(root,selected,*args):return 'stop: claude quota' if provider=='codex' and selected=='claude' else 'ok'
            with patch.object(usage,'budget',side_effect=gate),patch.object(native,'budget',return_value='ok'),\
                 patch.object(native,'AppServer',FakeServer),patch.object(native,'profile_for',return_value=self.profile),\
                 patch.object(review,'reviewer_cwd',return_value=(self.directory,dict(os.environ,TMPDIR=str(self.directory)))):
                reply,meta,_=review.review_selected(self.root,'Review source',['README.md'],subject='spec',lap=lap,
                    executable=str(executable),base=base,head=head,diff_paths=['README.md'])
            self.assertEqual(meta['provider'],provider);self.assertEqual(meta['revisions'],{'base':base,'head':head})
            counts={r.get('source'):r['visible_bytes'] for r in meta['review_budget']['largest_contributors']}
            self.assertGreater(counts['diff'],0);self.assertIn('instructions/schema',counts)
            out=RoutedReview.save_lap(self,reply,meta,'Review source',lap);review.verify_lap(out,check)
            self.commit()

    def test_probe_roles_retain_usage_without_accepted_review_or_forced_chunking(self):
        before=len(FakeServer.instances);self.qualify_native()
        servers=FakeServer.instances[before:]
        self.assertEqual(len(servers),6)
        self.assertTrue(all(len(server.texts)==2 for server in servers))
        for server in servers:
            item=usage.read_ledger(self.root)['sessions'][server.sid]
            self.assertEqual(item['role'],'probe');self.assertFalse(item['accepted_review'])
            self.assertGreater(item['tokens']['inputTokens'],0)
        executable=self.fake_claude()
        for mode in ('success','stdout-error'):
            with patch.dict(os.environ,{'AMC_TEST_MODE':mode}),patch.object(usage,'budget',return_value='ok'),\
                 patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
                if mode=='success':budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
                else:
                    with self.assertRaises(review.ReviewFailure):
                        review.review(self.root,'Synthetic',[],**CLAUDE,executable=str(executable),_qualification=True,stage='review-budget-qualification')
            item=usage.read_ledger(self.root)['sessions']['test-review']
            self.assertEqual(item['role'],'probe');self.assertFalse(item['accepted_review'])
            self.assertEqual(item['stage'],'review-budget-qualification');self.assertIn('tokens',item)
        with patch.object(FakeServer,'bad_context',True),self.assertRaises(ValueError):
            # Changed binding prevents existing receipt reuse and runs a failing probe.
            with patch.object(budget,'qualified',return_value=None),patch.object(budget,'receipt_path',return_value=self.root/'absent'):
                self.qualify_native()
        self.assertEqual(usage.read_ledger(self.root)['sessions'][FakeServer.instances[-1].sid]['role'],'probe')

    def test_unsupported_model_retains_packet_and_specific_resume_before_dispatch(self):
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'invoke',side_effect=AssertionError('no call')):
            with self.assertRaises(review.ReviewFailure) as caught:
                review.review_selected(self.root,'Review',['README.md'],model='unsupported-model',subject='spec')
        self.assertEqual(caught.exception.diagnostic,'Review profile unqualified')
        directory=Path(caught.exception.attempt_dir);data=json.loads((directory/'manifest.json').read_text())
        self.assertTrue((directory/'serialized-packet.json').is_file())
        self.assertIn('--review-budget',data['qualification_resume_command'])
        self.assertIn('--subject spec --lap 1',data['resume_command'])
        self.assertEqual(data['profile_detail'],'unsupported provider/model/profile')

    def test_resume_only_next_unfinished_scoped_lap_including_changed_dispatch_binding(self):
        import amc_preflight
        from test_review_policy import RoutedReview
        executable=self.fake_claude();original=executable.read_text()
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
            for subject in ('spec','pending',None):
                with self.assertRaises(review.ReviewFailure):
                    review.review_selected(self.root,'Review',['README.md'],subject=subject,stage='preflight' if subject is None else 'review',executable=str(executable))
            receipt=budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
            reply,meta,_=review.review_selected(self.root,'Review',['README.md'],subject='spec',executable=str(executable))
            RoutedReview.save_lap(self,reply,meta,'Review',1)
            # Validated but unrecorded result also cannot be redispatched.
            review.review_selected(self.root,'Review',['README.md'],subject='pending',executable=str(executable))
            executable.write_text(original.replace("'claude_code_version':'2.1.322'","'claude_code_version':'changed'"))
            with self.assertRaises(review.ReviewFailure):
                review.review_selected(self.root,'Review',['README.md'],subject='changed',executable=str(executable))
            with patch.object(budget,'qualify',return_value=receipt):result=amc_preflight.review_budget_preflight(self.root)
        self.assertEqual(result['state'],'qualified')
        self.assertEqual([r['review_scope']['subject'] for r in result['resume_reviews']],['changed'])
        manifests=[json.loads(p.read_text()) for p in (self.root/'docs/supporting/temp/amc').glob('review-*/manifest.json')]
        self.assertTrue(all('resume_command' not in m for m in manifests if not m.get('review_scope')))

    def test_preflight_reuse_commits_its_records_without_other_staged_work(self):
        import amc_preflight
        self.qualify_native();self.write('unrelated.txt','Owner staged work');self.git('add','unrelated.txt')
        def gate(root,provider,*args):return 'stop: claude quota' if provider=='claude' else 'ok'
        with patch.object(usage,'budget',side_effect=gate),patch.object(native,'profile_for',return_value=self.profile):
            result=amc_preflight.review_budget_preflight(self.root)
        self.assertEqual(result['state'],'qualified')
        self.assertEqual(self.git('status','--porcelain','--','docs/supporting/executions'),'')
        self.assertEqual(self.git('diff','--cached','--name-only'),'unrelated.txt')

    def test_estimator_uses_first_request_not_generated_baseline_slack(self):
        executable=self.fake_claude();script=executable.read_text()
        script=script.replace('100+len(prompt.encode())//4',"100+len(json.dumps({'prompt':prompt,'schema':json.loads(sys.argv[sys.argv.index('--json-schema')+1])},ensure_ascii=False).encode())*101//100")
        point="print(json.dumps({'type':'result','subtype':'success'"
        extra="print(json.dumps({'type':'assistant','message':{'usage':{'input_tokens':50000 if 'DATA\\n\\nEND' in prompt else 10000}}}),flush=True)\n"
        executable.write_text(script.replace(point,extra+point))
        with patch.object(usage,'budget',return_value='ok'),patch.object(review,'reviewer_cwd',return_value=(self.directory,os.environ.copy())):
            with self.assertRaisesRegex(ValueError,'underestimate'):budget.qualify(self.root,'claude',CLAUDE,executable=str(executable))
