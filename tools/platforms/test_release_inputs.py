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


class FreeDOSInputs(unittest.TestCase):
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
        for stage, workflow in inputs.FREEDOS_PRODUCERS.items():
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
        for stage in inputs.PRODUCERS.keys() - inputs.FREEDOS_PRODUCERS.keys():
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

    def test_common_release_still_requires_all_approvals_and_ports(self):
        for stage, workflow in inputs.FREEDOS_PRODUCERS.items():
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
