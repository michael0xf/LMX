"""Check selective FreeDOS and WASI releases and a later common release offline."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
from zipfile import ZipFile

spec = spec_from_file_location('update_downloads', Path(__file__).with_name('update-downloads.py'))
update = module_from_spec(spec)
spec.loader.exec_module(update)
from release_packages import check_freedos_replacements, freedos_editions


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

    def test_freedos_after_wasi_then_common_release(self):
        old = set(freedos_editions('233-r34'))
        new = set(freedos_editions('233-r36'))
        after_wasi = set(self.plan(self.request, self.files | old).values())
        for request in (self.initial, self.request):
            renamed = self.plan(dict(request, freedos='233-r36'), after_wasi)
            self.assertEqual({key for key, value in renamed.items() if key != value}, old)
            self.assertEqual(set(renamed.values()), after_wasi - old | new)
        after_dos = set(renamed.values())
        merged = self.plan(dict(version='233-r37', sdk='233-abi1-r37'), after_dos)
        self.assertEqual(set(merged.values()), {f.replace('r34', 'r37') for f in self.files | old})
        for request in (dict(self.initial, freedos='233-r35'), dict(self.initial, freedos='bad'),
                        dict(version='233-r35', sdk='233-abi1-r35'), self.request):
            with self.assertRaises(SystemExit):
                self.plan(request, after_dos)
        for broken in (after_wasi - old, after_wasi - {min(old)}, after_wasi | new):
            with self.assertRaisesRegex(SystemExit, 'four FreeDOS ZIPs'):
                self.plan(dict(self.request, freedos='233-r36'), broken)

    def test_freedos_retire_requires_all_four_replacements(self):
        old = set(freedos_editions('233-r34'))
        new = set(freedos_editions('233-r36'))
        self.assertTrue(check_freedos_replacements(old | self.files, new | self.files))
        self.assertFalse(check_freedos_replacements(self.files, old | self.files))
        self.assertFalse(check_freedos_replacements(old | self.files, new))
        for removed, current in ((old, set()), (old, new - {min(new)}), (old - {min(old)}, new),
                                 (old, new | {min(old)}), (new, old)):
            with self.assertRaises(SystemExit):
                check_freedos_replacements(removed, current)

    def test_only_changed_kit_needs_approval(self):
        name = self.wasm.replace('r34', 'r35')
        with patch.object(update, 'load', side_effect=[{name: {'sha256': 'a' * 64}}, {}]):
            self.assertEqual(update.pins({name}, '233-r34'), {name: 'a' * 64})
        with patch.object(update, 'load', return_value={}):
            self.assertRaises(SystemExit, update.pins, {name}, '233-r34')
        names = set(freedos_editions('233-r36'))
        approvals = dict.fromkeys(names, {'sha256': 'a' * 64})
        with patch.object(update, 'load', side_effect=[{}, approvals]):
            self.assertEqual(update.pins(names, '233-r34'), dict.fromkeys(names, 'a' * 64))
        with patch.object(update, 'load', side_effect=[approvals, {}]):
            self.assertRaises(SystemExit, update.pins, names, '233-r34')

    def test_freedos_only_local_measurement(self):
        editions = freedos_editions('233-r36')
        def report(path):
            return dict(version='233-r36', variant=editions[path.name],
                        mapping={}, archives={}, missing=[], service_hashes={})
        with TemporaryDirectory() as tmp, patch.object(update.verify_freedos, 'verify', side_effect=report), \
                patch.object(update.verify_freedos, 'verify_compact', side_effect=report):
            source = Path(tmp)
            digests = {}
            for name in editions:
                with ZipFile(source / name, 'w') as z:
                    z.writestr('LMX/LMX.EXE', b'data')
                digests[name] = sha256((source / name).read_bytes()).hexdigest()
            sizes, wasi = update.measure_all(None, digests, partial=True, freedos_dir=source)
            self.assertIsNone(wasi)
            self.assertEqual(sizes, {n: dict(size=(source / n).stat().st_size, unpacked=4) for n in editions})
            with patch.object(update.verify_freedos, 'verify', return_value=dict(version='233-r34', variant='lmx')):
                with self.assertRaisesRegex(SystemExit, 'descriptor'):
                    update.measure_all(None, digests, partial=True, freedos_dir=source)
            digests[min(editions)] = '0' * 64
            with self.assertRaisesRegex(SystemExit, 'SHA-256'):
                update.measure_all(None, digests, partial=True, freedos_dir=source)

    def test_partial_download_cannot_skip_other_checks(self):
        with TemporaryDirectory() as folder:
            for names in ([], ['LMX-233-r34-android.apk'], list(self.files)):
                with self.assertRaisesRegex(SystemExit, 'selective release'):
                    update.measure_all(Path(folder), dict.fromkeys(names), partial=True)
            with self.assertRaisesRegex(SystemExit, 'four FreeDOS ZIPs'):
                update.measure_all(Path(folder), {'LMX-233-r36-freedos-x86.zip': '0' * 64}, partial=True)
            with self.assertRaisesRegex(SystemExit, 'FreeDOS-only'):
                update.measure_all(Path(folder), {self.wasm: '0' * 64}, partial=True, freedos_dir=Path(folder))
            with self.assertRaisesRegex(SystemExit, 'missing NT images'):
                update.measure_all(Path(folder), {})


if __name__ == '__main__':
    main()
