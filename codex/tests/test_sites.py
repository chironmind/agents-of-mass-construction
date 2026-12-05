"""Local-only presentation, faithful question boundaries and immutable exports."""
import hashlib
import io
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

from test_runtime import FIXTURE_BASE, Repo, manage, run, state
import amc_sites as sites
import amc_questions as questions


class Sites(Repo):
    def setUp(self):
        super().setUp(); self.spec(); manage.initialize(self.root)

    def test_settings_are_closed_and_unqualified_hosting_is_rejected(self):
        config = state.settings(self.root)
        self.assertEqual(config['presentation'], {'progress':'native','design':'local'})
        config['presentation']['progress'] = 'sites'
        state.atomic_json(self.root/'amc-codex.json',config)
        with self.assertRaisesRegex(ValueError,'unqualified'): state.settings(self.root)
        config['presentation']['progress'] = 'native'; config['site_bindings']['credential'] = 'not allowed'
        state.atomic_json(self.root/'amc-codex.json',config)
        with self.assertRaisesRegex(ValueError,'site_bindings'): state.settings(self.root)

    def test_projection_uses_committed_allowlist_and_export_has_no_raw_documents(self):
        first = sites.projection(self.root)
        self.write(f'{FIXTURE_BASE}/spec.md', 'secret draft token=example-secret')
        self.write('credentials.json', '{"password":"do-not-project"}')
        self.write('docs/supporting/private.md','Sensitive transcript')
        self.assertEqual(first,sites.projection(self.root))
        exported = sites.export(self.root)
        rendered = (Path(exported['path'])/'index.html').read_text()
        self.assertIn('Delivery history',rendered)
        for secret in ('example-secret','do-not-project','Sensitive transcript',str(self.root)):
            self.assertNotIn(secret,rendered)
        self.assertEqual(exported['path'],sites.export(self.root)['path'])
        self.assertNotIn('credentials',json.dumps(exported['projection']))

    def test_progress_reviews_show_the_committed_verdict_and_lap_count(self):
        subject = {'laps': 2, 'verdict': 'ready with edits'}
        with patch.object(sites.check, '_reviews', return_value={'spec': subject}):
            data = sites.projection(self.root)
        self.assertEqual(data['reviews'], [{'subject': 'spec', **subject}])
        self.assertIn('spec: ready with edits (2 laps)', sites.render(data))

    def test_permission_recovery_unknown_and_uncommitted_questions_are_generic(self):
        for kind in ('permission','recovery','unknown'):
            pending = questions.pending('Run /home/private/command? token=example', ['secret-option'],
                       questions.scope(self.root,kind,'Run /home/private/command? token=example'),kind)
            self.assertEqual(sites.projection(self.root,pending)['pending'],{'status':'host decision pending'})
        text = 'Approve current spec?'
        pending = questions.pending(text,['Approve','Stop'],questions.scope(self.root,'stage',text),'stage')
        self.assertEqual(sites.projection(self.root,pending)['pending']['question'],text)
        self.write(f'{FIXTURE_BASE}/spec.md',(self.root/f'{FIXTURE_BASE}/spec.md').read_text()+'Changed draft')
        self.assertEqual(sites.projection(self.root,pending)['pending'],{'status':'host decision pending'})

    def test_resume_uncertain_update_and_stale_results_never_replace_snapshot(self):
        relay = sites.RelayState(self.root)
        event = relay.request('stage')
        result = {k:event[k] for k in ('id','source_revision','source_hash')}
        result.update(status='uncertain',binding=None)
        self.assertEqual(relay.result(result)['authority'],'none')
        self.write('README.md','New revision');self.commit()
        self.assertEqual(relay.request('wave'),event)
        result['status']='failed';relay.result(result)
        newer=relay.request('wave')
        self.assertNotEqual(newer['source_revision'],event['source_revision'])
        with self.assertRaisesRegex(ValueError,'Unmatched'):relay.result(dict(result,status='exported'))
        done={k:newer[k] for k in ('id','source_revision','source_hash')};done.update(status='exported',binding=None)
        relay.result(done)
        self.assertIsNone(relay.request('stage'))
        self.assertEqual(relay.read()['last'],newer)

    def test_optional_presentation_failure_never_answers_or_stops_controller(self):
        class Relay:
            def presentation(self,event):raise RuntimeError('Unavailable native tools')
        controller=run.Controller(self.root,input_fn=Relay(),output=lambda *a:None)
        config=state.settings(self.root);config['presentation']['progress']='sites'
        with patch.object(run,'settings',return_value=config):
            controller.present('stage')
        self.assertTrue(controller.state['presentation_unavailable'])
        self.assertNotIn('pending',controller.state)
        self.assertNotIn('answers',controller.state)

    def test_standard_svg_namespace_is_portable_as_asset_and_entry(self):
        config=json.loads((self.root/'amc.json').read_text());config['design']='ask'
        state.atomic_json(self.root/'amc.json',config);self.commit()
        for entry in ('index.html','drawing.svg'):
            with self.subTest(entry=entry), tempfile.TemporaryDirectory() as directory:
                source=Path(directory)
                svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><rect width="10" height="10"/></svg>'
                (source/'drawing.svg').write_text(svg)
                files=['drawing.svg']
                if entry=='index.html':
                    (source/entry).write_text('<img src="drawing.svg">');files.append(entry)
                hashes={name:hashlib.sha256((source/name).read_bytes()).hexdigest() for name in files}
                digest=hashlib.sha256(sites.encoded(hashes)).hexdigest()
                decision=f'{FIXTURE_BASE}/supporting/decisions/select-svg.md'
                self.write(decision,'---\ntype: log\nsummary: Selected portable SVG\n---\n\n**Asked:** Select this design?\n\n**Answer:** Select\n\n'
                           '```amc-design-selection\n'+json.dumps({'deliverable':'d0001','source_hash':digest,'action':'select'})+'\n```\n')
                self.commit()
                inspection=source/'inspection.md';inspection.write_text('Inspected static SVG fixture; no native visual claim.')
                saved=sites.save_design(self.root,source,files,decision,inspection)
                self.assertEqual((self.root/saved['path']/'source/drawing.svg').read_text(),svg)
                for rejected in ('<svg xmlns="http://www.w3.org/2000/svg"><image href="http://www.w3.org/2000/svg"/></svg>',
                                 '<svg xmlns="http://www.w3.org/2000/svg"><script>fetch("local")</script></svg>'):
                    (source/'drawing.svg').write_text(rejected)
                    with self.assertRaisesRegex(ValueError,'network resource'):
                        sites.save_design(self.root,source,files,decision,inspection)

    def test_design_selection_is_hashed_portable_and_never_overwritten(self):
        config=json.loads((self.root/'amc.json').read_text());config['design']='ask'
        state.atomic_json(self.root/'amc.json',config);self.commit()
        with tempfile.TemporaryDirectory() as directory:
            source=Path(directory)
            (source/'index.html').write_text('<h1>Design</h1><img src="asset.svg">')
            (source/'asset.svg').write_text('<svg></svg>')
            files=['index.html','asset.svg']
            hashes={name:hashlib.sha256((source/name).read_bytes()).hexdigest() for name in files}
            digest=hashlib.sha256(sites.encoded(hashes)).hexdigest()
            decision=f'{FIXTURE_BASE}/supporting/decisions/select.md'
            self.write(decision,'---\ntype: log\nsummary: Selected local design\n---\n\n**Asked:** Select this design?\n\n**Answer:** Select\n\n'
                       '```amc-design-selection\n'+json.dumps({'deliverable':'d0001','source_hash':digest,'action':'select'})+'\n```\n')
            self.commit()
            inspection=source/'inspection.md';inspection.write_text('Owner inspected the supplied static fixture.')
            saved=sites.save_design(self.root,source,files,decision,inspection)
            self.assertEqual(saved,sites.save_design(self.root,source,files,decision,inspection))
            original=(self.root/saved['path']/'source/index.html').read_bytes()
            (source/'index.html').write_text('<h1>Changed later</h1>')
            with self.assertRaisesRegex(ValueError,'exact exported source'):
                sites.save_design(self.root,source,files,decision,inspection)
            self.assertEqual((self.root/saved['path']/'source/index.html').read_bytes(),original)
            (source/'index.html').write_text('<img src="https://remote.invalid/image.png">')
            with self.assertRaisesRegex(ValueError,'network resource'):
                sites.save_design(self.root,source,files,decision,inspection)

    def test_renderer_change_versions_export_without_changing_source(self):
        original = sites.export(self.root)
        old_page = Path(original['path']) / 'index.html'
        before = old_page.read_bytes()
        with patch.object(sites, 'render', return_value='<section>New renderer</section>'):
            updated = sites.export(self.root)
            self.assertEqual(sites.export(self.root)['path'], updated['path'])
        with tempfile.TemporaryDirectory() as folder:
            template = Path(folder)/'templates/progress.html'
            template.parent.mkdir()
            template.write_text('Updated template <!-- AMC_SNAPSHOT -->')
            with patch.object(sites, 'PLUGIN_ROOT', Path(folder)):
                restyled = sites.export(self.root)
            self.assertNotEqual(original['path'], restyled['path'])
            self.assertEqual(original['source_hash'], restyled['source_hash'])
            self.assertIn('Updated template', (Path(restyled['path'])/'index.html').read_text())
        self.assertNotEqual(original['path'], updated['path'])
        self.assertEqual(original['source_hash'], updated['source_hash'])
        self.assertEqual(old_page.read_bytes(), before)
        self.assertIn('New renderer', (Path(updated['path']) / 'index.html').read_text())

    def test_cli_projects_saved_question_and_redacts_its_choices(self):
        from contextlib import redirect_stdout
        controller = run.Controller(self.root)
        question = 'Approve / revise “/srv/Private Files/plan” or /opt/project?'
        choices = [dict(id='select', label=r'Use C:\Program Files\Acme\plan',
                        description=r'Located at \\server\share\private', aliases=[])]
        pending = questions.pending(question, choices, questions.scope(self.root, 'stage', question, inputs=[]),
                                    'stage', inputs=[])
        controller.state.update(pending=pending, state='pending')
        controller.save()
        before = controller.path.read_bytes()

        def export_pending():
            output = io.StringIO()
            with patch('sys.argv', ['amc_sites.py', '--root', str(self.root), 'export']), redirect_stdout(output):
                sites.main()
            exported = json.loads(output.getvalue())
            target = Path(exported['path'])
            for text in (output.getvalue(), (target/'snapshot.json').read_text(), (target/'index.html').read_text()):
                for fragment in ('/srv/', 'Private Files', '/opt/project', 'Program', 'Acme', 'Files', 'server', 'private'):
                    self.assertNotIn(fragment, text)
            return exported['projection']['pending']

        display = export_pending()
        self.assertEqual(display['status'], 'decision pending')
        self.assertIn('Approve / revise [PATH]', display['question'])
        for fragment in ('/srv', 'Private Files', '/opt', 'project', 'server', 'private'):
            self.assertNotIn(fragment, json.dumps(display))
        self.write(f'{FIXTURE_BASE}/spec.md', 'Uncommitted change')
        self.assertEqual(export_pending(), {'status':'host decision pending'})
        self.assertEqual(controller.path.read_bytes(), before)

    def test_terminal_without_presentation_and_relay_result_during_question(self):
        from amc_evidence import Execution
        from amc_pbbm import Relay
        controller = run.Controller(self.root, input_fn=lambda *_: None)
        config = state.settings(self.root)
        config['presentation']['progress'] = 'sites'
        with patch.object(run, 'settings', return_value=config), patch.object(sites.RelayState, 'request') as request:
            controller.present('stage')
            request.assert_not_called()

        event = sites.RelayState(self.root).request('stage')
        receipt = {k:event[k] for k in ('id','source_revision','source_hash')}
        receipt.update(status='exported', binding=None)
        pending = questions.pending('Continue?', ['Continue'], questions.scope(self.root, 'stage', 'Continue?'))
        incoming = io.StringIO('\n'.join(map(json.dumps, [
            {'presentation_result':receipt}, {'id':pending['id'], 'answer':'Continue'}])) + '\n')
        output = io.StringIO()
        relay = Relay(Execution(self.root, 'scratch', 'relay', public=False), stdin=incoming, stdout=output)
        self.addCleanup(relay.close)
        relay.presentation(event)
        self.assertEqual(relay.question(pending)['answer'], 'Continue')
        frames = [json.loads(s) for s in output.getvalue().splitlines()]
        self.assertEqual([f['type'] for f in frames],
                         ['presentation','question','presentation_result','question','answer'])
        self.assertEqual(frames[0], event)
        self.assertEqual(frames[1], frames[3])
        self.assertEqual(frames[2]['authority'], 'none')
        self.assertEqual(sites.RelayState(self.root).read()['last'], event)

    def test_nested_portable_design_with_optional_site_binding(self):
        config = json.loads((self.root/'amc.json').read_text())
        config['design'] = 'ask'
        state.atomic_json(self.root/'amc.json', config)
        self.commit()
        markup = ('<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01//EN">'
                  '<math xmlns="http://www.w3.org/1998/Math/MathML"><mn>1</mn></math>'
                  '<p title="Info at https://example.invalid" aria-label="See https://example.invalid">Example</p>'
                  '<img src="icon.svg" alt="See https://example.invalid">'
                  '<a href="https://example.invalid">See https://example.invalid</a>'
                  '<OBJECT DATA=icon.svg></OBJECT><video poster=icon.svg></video>'
                  '<img SRCSET="icon.svg 1x, icon.svg 2x"><link HREF=style.css>')
        for selected in (False, True):
            with self.subTest(binding=selected), tempfile.TemporaryDirectory() as directory:
                source = Path(directory)
                pages = {'nested/index.html':markup + '<script>// ordinary comment\n</script>' + str(selected),
                         'nested/style.css':'@import "theme.css"; @import url(theme.css);',
                         'nested/theme.css':'body { background: url(icon.svg) }',
                         'nested/icon.svg':('<?xml-stylesheet href="theme.css"?><svg xmlns:xlink="http://www.w3.org/1999/xlink" '
                                            'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><metadata>'
                                            '<rdf:Description rdf:resource="https://example.invalid/art"/></metadata>'
                                            '<use xlink:href="#icon"/></svg>')}
                for name, text in pages.items():
                    file = source/name
                    file.parent.mkdir(parents=True, exist_ok=True)
                    file.write_text(text)
                hashes = {name:hashlib.sha256(text.encode()).hexdigest() for name,text in pages.items()}
                digest = hashlib.sha256(sites.encoded(hashes)).hexdigest()
                selection = {'action':'select','deliverable':'d0001','source_hash':digest}
                binding = None
                if selected:
                    selection['site'] = {'site_id':'example','version_id':'v1'}
                    binding = dict(selection['site'], url='https://example.invalid/design', source_hash=digest,
                                   source_revision=self.git('rev-parse','HEAD'), updated_at='2026-11-30')
                decision = f'{FIXTURE_BASE}/supporting/decisions/portable-{selected}.md'
                self.write(decision, '**Asked:** Select these files?\n\n**Answer:** Select\n\n'
                           + '```amc-design-selection\n' + json.dumps(selection) + '\n```\n')
                self.commit()
                inspection = source/'inspection.md'
                inspection.write_text('Inspected the local fixture.')
                saved = sites.save_design(self.root, source, list(pages), decision, inspection, binding)
                self.assertEqual(saved['path'], f'{FIXTURE_BASE}/design/snapshots/{digest}')
                metadata = json.loads((self.root/saved['path']/'snapshot.json').read_text())
                self.assertEqual((metadata['files'], metadata['site']), (hashes, binding))
                if selected:
                    continue
                for text in ('<img SRC=missing.png>', '<use xlink:href="missing.svg"/>',
                             '<img srcset="icon.svg 1x, missing.png 2x">',
                             '<img srcset="data:image/png;base64,AA==, missing.png 2x">', '<object data=missing.svg>',
                             '<video poster=missing.png>', '<style>@import "missing.css";</style>'):
                    (source/'nested/index.html').write_text(text)
                    with self.subTest(text=text), self.assertRaisesRegex(ValueError, 'Missing portable design asset'):
                        sites.save_design(self.root, source, list(pages), decision, inspection)
                for text in ('<?xml-stylesheet href="https://remote.invalid/a"?>',
                             '<base href="/remote">', '<meta http-equiv=refresh content="2">',
                             '<svg><use href="//remote.invalid/image.svg"/></svg>',
                             '<image href="HTTPS://remote.invalid/a"/>', '<feImage href="//remote.invalid/a"/>',
                             '<img srcset="icon.svg 1x, //remote.invalid/icon 2x">',
                             '<style>@import "https://remote.invalid/theme.css";</style>',
                             '<style>p {background:image-set("//remote.invalid/i" 1x)}</style>',
                             '<iframe src="data:text/plain,local"></iframe>',
                             '<object data="data:image/svg+xml,local"></object>',
                             '<img srcset="data:image/png;base64,AA==, https://remote.invalid/icon 2x">',
                             '<a href="javascript:void(0)">Link</a>'):
                    (source/'nested/index.html').write_text(text)
                    with self.subTest(text=text), self.assertRaisesRegex(ValueError, 'network resource'):
                        sites.save_design(self.root, source, list(pages), decision, inspection)
