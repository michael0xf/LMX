"""Exercise the selective and common release input paths with offline Actions artifacts."""
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO, StringIO
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from zipfile import ZipFile

spec = spec_from_file_location('release_inputs', Path(__file__).with_name('release-inputs.py'))
inputs = module_from_spec(spec)
spec.loader.exec_module(inputs)
from release_packages import freedos_editions
from verify_platform_run import producer


class ReleaseInputs(unittest.TestCase):
    old = '233-r34'
    tag = '233-r36'
    nt = 'LMX-Compact-233-r34-windows-nt4-x86.zip'

    def setUp(self):
        self.data = {}
        self.enterContext(patch.object(inputs, 'api', side_effect=self.data.__getitem__))
        self.enterContext(redirect_stdout(StringIO()))

    def template(self, stage):
        packages = dict.fromkeys([*freedos_editions(self.old), self.nt], dict(run=11, sha256='a' * 64))
        if stage == 'platform-publication':
            return packages
        return dict(packages=packages, build=['wasm-wasi-node'], ntFullOnly=True,
                    previewVersion='233-r35', previewInput=self.old, wasmRevision=12,
                    ports={'wasm-wasi-node': dict(run=22, artifact=21, input='b' * 64)})

    def artifact(self, workflow, name):
        repo = dict(id=1, full_name=inputs.REPO)
        run = dict(id=31, head_sha='c' * 40, repository=repo, head_repository=repo, event='push',
                   head_branch='main', path=f'.github/workflows/{workflow}.yml', conclusion='success')
        jobs = [dict(name=job, head_sha=run['head_sha'], conclusion='success', html_url='job')
                for job in producer(workflow, name)]
        body = BytesIO()
        with ZipFile(body, 'w') as z:
            z.writestr(name, name.encode('ascii'))
        aid = len(self.data) + 1
        self.data[f'actions/artifacts/{aid}/zip'] = body.getvalue()
        item = dict(id=aid, name=Path(name).stem, digest='sha256:' + inputs.digest(body.getvalue()))
        return workflow, run, jobs, item

    def test_selective_build_and_publication(self):
        for stage, workflow in inputs.X86_PRODUCERS.items():
            with self.subTest(stage=stage):
                template = self.template(stage)
                artifacts = [self.artifact(workflow, name) for name in freedos_editions(self.tag)]
                # A Windows build produced in the same run must not replace the current approval.
                artifacts.append(self.artifact(workflow, self.nt))
                output = inputs.collect(stage, self.old, json.dumps(template), artifacts, freedos=self.tag)
                expected = {name: dict(run=31, sha256=inputs.digest(name.encode('ascii')))
                            for name in freedos_editions(self.tag)}
                expected[self.nt] = dict(run=11, sha256='a' * 64)
                if stage == 'kit-inputs':
                    expected = dict(template, packages=expected, build=['freedos-x86'])
                self.assertEqual(output, expected)

    def test_reject_unverified_inputs(self):
        stage = 'kit-inputs'
        template = json.dumps(self.template(stage))
        artifacts = [self.artifact('platforms', name) for name in freedos_editions(self.tag)]
        for bad in (artifacts[:-1], artifacts + artifacts[:1],
                    [self.artifact('release-kits', name) for name in freedos_editions(self.tag)]):
            with self.assertRaises(ValueError):
                inputs.collect(stage, self.old, template, bad, freedos=self.tag)
        jobs, item = artifacts[0][2:]
        jobs[0]['conclusion'] = 'failure'
        with self.assertRaisesRegex(ValueError, 'unsuccessful'):
            inputs.collect(stage, self.old, template, artifacts, freedos=self.tag)
        jobs[0]['conclusion'] = 'success'
        item['digest'] = 'sha256:' + '0' * 64
        with self.assertRaisesRegex(ValueError, 'LMX'):
            inputs.collect(stage, self.old, template, artifacts, freedos=self.tag)

    def test_wrong_version_or_stage(self):
        for stage in inputs.PRODUCERS.keys() - inputs.X86_PRODUCERS.keys():
            with self.assertRaisesRegex(ValueError, '--freedos'):
                inputs.collect(stage, self.old, '{}', [], freedos=self.tag)
        stage = 'platform-publication'
        for version in ('', '233-r33', '233-abi1-r36', '233-r36-beta'):
            with self.assertRaises(ValueError):
                inputs.collect(stage, self.old, json.dumps(self.template(stage)), [], freedos=version)

    def test_publication_needs_all_four_execution_results(self):
        stage = 'platform-publication'
        template = json.dumps(self.template(stage))
        artifacts = [self.artifact('release-kits', name) for name in freedos_editions(self.tag)]
        jobs = artifacts[0][2]
        for variant in ('graphics', 'terminal'):
            for mode in ('direct', 'fat16'):
                name = f'freedos-test ({variant}, {mode})'
                job, = (j for j in jobs if j['name'] == name)
                job['conclusion'] = 'skipped'
                with self.assertRaisesRegex(ValueError, 'freedos-test'):
                    inputs.collect(stage, self.old, template, artifacts, freedos=self.tag)
                job['conclusion'] = 'success'

    def test_index_ignores_other_kit_producers(self):
        _, run, jobs, item = self.artifact('platforms', min(freedos_editions(self.tag)))
        responses = {
            'actions/runs/5': {'path': '.github/workflows/compact-clients.yml'},
            'actions/runs/31': run,
            'actions/runs/31/jobs?per_page=100': {'jobs': jobs},
            'actions/runs/31/artifacts?per_page=100': {
                'artifacts': [dict(item, expired=False, workflow_run={'id': 31})]},
        }
        with patch.object(inputs, 'metadata', side_effect=responses.__getitem__), \
                patch.object(inputs.subprocess, 'check_output', return_value=b'current\ncurrent\n'):
            records = list(inputs.indexed('kit-inputs', ['5', '31'], freedos=self.tag))
            self.assertEqual([(workflow, data['name']) for workflow, _, _, data in records],
                             [('platforms', item['name'])])

    def test_complete_arm_release_joined_only_at_publication(self):
        names = [f'LMX-{prefix}233-r39-linux-arm64-gnu.zip'
                 for prefix in ('', 'Terminal-', 'Compact-', 'Compact-Terminal-')]
        names.append('LMX-Embedded-233-abi1-r39-linux-arm64-gnu.zip')
        other = 'LMX-233-r39-linux-x86_64.zip'
        arm = [self.artifact('arm-kits', name) for name in names]
        normal = self.artifact('release-kits', other)
        self.assertIn('arm-kits', inputs.PRODUCERS['kit-publication'])
        self.assertNotIn('arm-kits', inputs.PRODUCERS['kit-inputs'])
        self.assertNotIn('arm-kits', inputs.PRODUCERS['platform-publication'])
        for previous in ([other], [other, *names]):
            template = json.dumps(dict.fromkeys(previous, {})).replace('r39-', 'r38-')
            actual = inputs.collect('kit-publication', '233-r39', template, [normal, *arm])
            self.assertEqual(actual, {n: dict(run=31, sha256=inputs.digest(n.encode('ascii')))
                                      for n in [other, *names]})
        for partial in (arm[:-1], arm[1:], [('release-kits', *arm[0][1:]), *arm[1:]]):
            with self.assertRaisesRegex(ValueError, 'Missing .*linux-arm64-gnu'):
                inputs.collect('kit-publication', '233-r39', template, [normal, *partial])
        arm[-1][2][0]['conclusion'] = 'failure'
        with self.assertRaisesRegex(ValueError, 'unsuccessful.*assemble'):
            inputs.collect('kit-publication', '233-r39', template, [normal, *arm])

    def nt_names(self, stage, version):
        suffix = '-full198' if stage == 'platform-publication' else ''
        return [f'LMX-{version}-windows-nt4-x86{suffix}.zip',
                f'LMX-Terminal-{version}-windows-nt4-x86{suffix}.zip',
                f'LMX-Compact-{version}-windows-nt4-x86.zip',
                f'LMX-Compact-Terminal-{version}-windows-nt4-x86.zip']

    def nt_template(self, stage):
        doc = self.template(stage)
        packages = doc.get('packages', doc)
        packages.update(dict.fromkeys(self.nt_names(stage, self.old), packages[self.nt]))
        return doc

    def test_nt4_updates_only_the_four_requested_builds(self):
        for stage, workflow in inputs.X86_PRODUCERS.items():
            with self.subTest(stage=stage):
                doc = self.nt_template(stage)
                template = json.dumps(doc)
                packages = doc.get('packages', doc)
                artifacts = []
                for old, name in zip(self.nt_names(stage, self.old), self.nt_names(stage, '233-r37')):
                    artifacts.append(self.artifact(workflow, name))
                    del packages[old]
                    packages[name] = dict(run=31, sha256=inputs.digest(name.encode('ascii')))
                artifacts.append(self.artifact(workflow, min(freedos_editions(self.old))))
                if stage == 'kit-inputs':
                    del doc['ntFullOnly']
                    doc['build'] = ['windows-nt4-x86']
                self.assertEqual(inputs.collect(stage, self.old, template, artifacts, nt4='233-r37'), doc)

    def test_nt4_requires_exact_archive_names_and_successful_jobs(self):
        for stage, workflow in inputs.X86_PRODUCERS.items():
            with self.subTest(stage=stage):
                doc = self.nt_template(stage)
                template = json.dumps(doc)
                names = self.nt_names(stage, '233-r37')
                artifacts = [self.artifact(workflow, name) for name in names]
                for bad in (artifacts[1:], artifacts + artifacts[:1]):
                    with self.assertRaises(ValueError):
                        inputs.collect(stage, self.old, template, bad, nt4='233-r37')
                job = artifacts[0][2][-1]
                expected = 'nt-full' if stage == 'platform-publication' else 'packages (nt4)'
                self.assertEqual(job['name'], expected)
                job['conclusion'] = 'skipped'
                with self.assertRaisesRegex(ValueError, 'unsuccessful'):
                    inputs.collect(stage, self.old, template, artifacts, nt4='233-r37')
                job['conclusion'] = 'success'
                packages = doc.get('packages', doc)
                full = self.nt_names(stage, self.old)[0]
                other = 'kit-inputs' if stage == 'platform-publication' else 'platform-publication'
                packages[self.nt_names(other, self.old)[0]] = packages.pop(full)
                with self.assertRaisesRegex(SystemExit, 'NT4 ZIPs'):
                    inputs.collect(stage, self.old, json.dumps(doc), artifacts, nt4='233-r37')

    def test_nt4_rejects_rollback_mixed_selection_and_wrong_stage(self):
        stage = 'kit-inputs'
        doc = self.nt_template(stage)
        for version in ('', '233-r033', '233-r33', '233-abi1-r37', '233-r37-beta'):
            with self.assertRaisesRegex(ValueError, 'Invalid|roll back'):
                inputs.collect(stage, self.old, json.dumps(doc), [], nt4=version)
        with self.assertRaisesRegex(ValueError, 'either'):
            inputs.collect(stage, self.old, json.dumps(doc), [], freedos=self.tag, nt4='233-r37')
        with self.assertRaisesRegex(ValueError, '--nt4'):
            inputs.collect('kit-publication', self.old, '{}', [], nt4='233-r37')
        doc['packages'][self.nt.replace(self.old, self.tag)] = doc['packages'].pop(self.nt)
        with self.assertRaisesRegex(SystemExit, 'NT4 ZIPs'):
            inputs.collect(stage, self.old, json.dumps(doc), [], nt4='233-r37')

    def test_common_release_still_requires_all_approvals_and_ports(self):
        for stage, workflow in inputs.X86_PRODUCERS.items():
            template = json.dumps(self.template(stage))
            artifacts = [self.artifact(workflow, name) for name in freedos_editions(self.tag)]
            with self.assertRaisesRegex(ValueError, 'windows-nt4'):
                inputs.collect(stage, self.tag, template, artifacts)
            nt = self.nt.replace(self.old, self.tag)
            artifacts.append(self.artifact(workflow, nt))
            if stage == 'kit-inputs':
                with self.assertRaisesRegex(ValueError, 'Missing'):
                    inputs.collect(stage, self.tag, template, artifacts)
                run = artifacts[0][1]
                for port, (origin, pattern) in inputs.PORTS.items():
                    item = dict(id=123, digest='sha256:' + 'a' * 64,
                                name=pattern.format(version=self.tag, sha=run['head_sha']))
                    artifacts.append((origin, run, [], item))
            output = inputs.collect(stage, self.tag, template, artifacts)
            if stage == 'kit-inputs':
                self.assertNotIn('ntFullOnly', output)
                self.assertEqual(output['previewVersion'], self.tag)
                self.assertEqual(output['ports'].keys(), inputs.PORTS.keys())
                self.assertIn('wasm-wasi-node', output['build'])
                self.assertIn('windows-nt4-x86', output['build'])
                output = output['packages']
            self.assertEqual(output.keys(), {*freedos_editions(self.tag), nt})


if __name__ == '__main__':
    unittest.main()
