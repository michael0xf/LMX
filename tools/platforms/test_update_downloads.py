"""Check selective WASI releases and a later common release without network access."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

spec = spec_from_file_location('update_downloads', Path(__file__).with_name('update-downloads.py'))
update = module_from_spec(spec)
spec.loader.exec_module(update)


class ReleasePlan(TestCase):
    initial = {'version': '233-r34', 'sdk': '233-abi1-r34'}
    request = dict(initial, wasm='233-r35')
    wasm = 'LMX-Preview-233-r34-wasm-wasi-node-full198.zip'
    files = {wasm, 'LMX-233-r34-android.apk', 'LMX-Compact-233-r34-android.apk',
             'LMX-Embedded-233-abi1-r34-linux-x86_64.zip', 'LMX-Terminal-233-r34-linux-x86_64.zip'}

    def plan(self, request, files):
        return update.release_names(request, files, self.initial['version'], self.initial['sdk'])

    def test_only_wasi_then_common_release(self):
        renamed = self.plan(self.request, self.files)
        changed = {old: new for old, new in renamed.items() if old != new}
        self.assertEqual(changed, {self.wasm: self.wasm.replace('r34', 'r35')})
        partial = set(renamed.values())
        for revision in ('r35', 'r36'):
            together = {'version': f'233-{revision}', 'sdk': f'233-abi1-{revision}'}
            merged = self.plan(together, partial)
            self.assertEqual(set(merged.values()), {f.replace('r34', revision) for f in self.files})

    def test_no_implicit_wasi_rollback(self):
        partial = set(self.plan(self.request, self.files).values())
        for request in (self.request, self.initial, dict(self.initial, wasm='bad'),
                        dict(self.initial, wasmi='233-r36')):
            with self.assertRaises(SystemExit):
                self.plan(request, partial)

    def test_only_changed_kit_needs_approval(self):
        name = self.wasm.replace('r34', 'r35')
        with patch.object(update, 'load', side_effect=[{name: {'sha256': 'a' * 64}}, {}]):
            self.assertEqual(update.pins({name}, '233-r34'), {name: 'a' * 64})
        with patch.object(update, 'load', return_value={}):
            self.assertRaises(SystemExit, update.pins, {name}, '233-r34')

    def test_partial_download_cannot_skip_other_checks(self):
        with TemporaryDirectory() as folder:
            for names in ([], ['LMX-233-r34-android.apk'], list(self.files)):
                with self.assertRaisesRegex(SystemExit, 'exactly one ZIP'):
                    update.measure_all(Path(folder), dict.fromkeys(names), wasi_only=True)
            with self.assertRaisesRegex(SystemExit, 'missing NT images'):
                update.measure_all(Path(folder), {})


if __name__ == '__main__':
    main()
