"""Check selective NT4, FreeDOS and WASI releases and a later common release offline."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
from zipfile import ZipFile

spec = spec_from_file_location('update_downloads', Path(__file__).with_name('update-downloads.py'))
update = module_from_spec(spec)
spec.loader.exec_module(update)
from release_packages import (check_freedos_replacements, check_nt4_replacements,
                              freedos_editions, nt4_editions)
import release_packages


class ReleasePlan(TestCase):
    initial = {'version': '233-r34', 'sdk': '233-abi1-r34'}
    request = dict(initial, wasm='233-r35')
    wasm = 'LMX-Preview-233-r34-wasm-wasi-node-full198.zip'
    files = {wasm, 'LMX-233-r34-android.apk', 'LMX-Compact-233-r34-android.apk',
             'LMX-Embedded-233-abi1-r34-linux-x86_64.zip', 'LMX-Terminal-233-r34-linux-x86_64.zip'}

    def plan(self, request, files):
        return update.release_names(request, files, self.initial['version'], self.initial['sdk'])

    def test_add_arm64_once_with_all_five_approvals(self):
        special = set(nt4_editions('233-r34')) | set(freedos_editions('233-r36')) | {
            self.wasm.replace('r34', 'r35')}
        old = self.files - {self.wasm} | special
        request = dict(version='233-r38', sdk='233-abi1-r38', nt4='233-r34',
                       wasm='233-r35', freedos='233-r36', add=['linux-arm64-gnu'])
        renamed = self.plan(request, old)
        self.assertEqual({f for f in old if renamed[f] == f}, special)
        new = update.catalog.desktop_files(update.catalog.linux_arm64(request['version']))
        self.assertEqual(new, {f'LMX-{p}233-r38-linux-arm64-gnu.zip' for p in
                               ('', 'Terminal-', 'Compact-', 'Compact-Terminal-')} |
                         {'LMX-Embedded-233-abi1-r38-linux-arm64-gnu.zip'})
        approvals = dict.fromkeys(new, {'sha256': 'a' * 64})
        with patch.object(update, 'load', side_effect=[approvals, {}]):
            self.assertEqual(set(update.pins(new, request['version'])), new)
        for name in new:
            partial = {k: v for k, v in approvals.items() if k != name}
            with patch.object(update, 'load', side_effect=[partial, {}]), self.assertRaisesRegex(
                    SystemExit, 'approvals'):
                update.pins(new, request['version'])
        for change in (self.initial, {'add': ['linux-arm64']}, {'add': request['add'] * 2},
                       {'add': 'linux-arm64-gnu'}, {'version': '233-r33', 'sdk': '233-abi1-r33'}):
            with self.assertRaises(SystemExit):
                self.plan(request | change, old)
        active = set(renamed.values()) | new
        next_release = request | {'version': '233-r39', 'sdk': '233-abi1-r39'}
        with self.assertRaisesRegex(SystemExit, 'only once'):
            update.release_names(next_release, active, '233-r38', '233-abi1-r38')
        del next_release['add']
        moved = update.release_names(next_release, active, '233-r38', '233-abi1-r38')
        self.assertEqual({moved[f] for f in new}, {f.replace('r38', 'r39') for f in new})

    def test_arm64_common_registry_and_bilingual_guides(self):
        catalog = update.catalog
        linux = next(t for t in catalog.targets if 'linux-x86_64-gnu' in t['loader'])
        previous = catalog.version(linux['window'])
        files = catalog.validate()
        special = {f for f in files if f.endswith((update.WASI_SUFFIX, update.FREEDOS_SUFFIX,
                                                   *update.NT4_SUFFIXES))}
        request = dict(version='999-r38', sdk='999-abi1-r38', nt4=update.nt4_version(files),
                       wasm=catalog.version(catalog.wasi_commander()), freedos=update.freedos_version(files))
        addition = None
        if not any(f.endswith(catalog.ARM64_SUFFIX) for f in files):
            request['add'] = [catalog.ARM64]
            addition = catalog.linux_arm64(request['version'])
        rename = update.release_names(request, files, previous, catalog.version(linux['sdk']))
        native = update.native_payloads(rename, addition)
        self.assertCountEqual(native['LMX-999-r38-android.apk'], ['android-arm64', 'android-x86_64'])
        text = update.registry_text(catalog.registry.read_text(encoding='utf8'), rename, previous,
                                    request['version'], addition, dict(static=198, dynamic=198), True)
        proposed = json.loads(text)
        arm = next(t for t in proposed['targets'] if catalog.ARM64 in t['loader'])
        names = set(rename.values()) | catalog.desktop_files(arm)
        self.assertEqual({f for f in names if f in files}, special)
        self.assertEqual(len(special), 9)
        proposed['sizes'] = {n: dict(size=7, unpacked=17) for n in names}
        with patch.multiple(catalog, catalog=proposed, targets=proposed['targets'], sizes=proposed['sizes']):
            self.assertEqual(catalog.validate(), names)
            for view in catalog.views:
                self.assertEqual(native[arm[view]], ['linux-arm64'])
                self.assertNotIn(arm['clients'][view], native)
            self.assertNotIn(arm['sdk'], native)
            for page in sorted(update.PAGES):
                path = catalog.ROOT / page
                result = catalog.render(path, path.read_text(encoding='utf8'), names)
                self.assertEqual(result, catalog.render(path, result, names))
                self.assertIn('ARM64', result, page)
                if path.name.startswith('language.'):
                    self.assertIn('| Linux ARM64 | C, Python, Fortran', result)
                    for file in (*arm['clients'].values(), arm['sdk']):
                        self.assertEqual(result.count(catalog.BASE + file), 1)
                elif path.name.startswith('index.'):
                    for view in catalog.views:
                        self.assertEqual(result.count(catalog.BASE + arm[view]), 1)
                    self.assertIn('198', catalog.full_note('ru' if '.ru.' in page else 'en'))
                elif path.name.startswith('verify-downloads.'):
                    for tag in {catalog.version(f) for f in names}:
                        self.assertEqual(result.count(f'downloads/{tag}/SHA256SUMS'), 1)
            for key, reduced in (('wasmCoverage', [198, 197]), ('freedosCoverage', 137)):
                row = next(t for t in catalog.targets if key in t)
                with patch.dict(row, {key: reduced}), self.assertRaises(SystemExit):
                    catalog.validate()
            with patch.dict(arm, sdk=linux['sdk']), self.assertRaisesRegex(SystemExit, 'five Linux ARM64'):
                catalog.validate()

    def test_arm64_zip_checks_actual_abi_and_edition(self):
        arm = update.catalog.linux_arm64('233-r38')
        elf = b'\x7fELF\x02\x01' + b'\0' * 10 + b'\x03\x00\xb7\x00'
        with TemporaryDirectory() as folder:
            for name in update.catalog.desktop_files(arm):
                path = Path(folder) / name
                sdk = name == arm['sdk']
                full = not sdk and name not in arm['clients'].values()
                root = 'LMX-Embedded/' if sdk else 'LMX/'
                abi = root + ('abi/' if full else '')
                entries = {abi + 'lmx-cli': elf, abi + 'liblmx.so': elf}
                if full:
                    entries.update({'LMX/lmx': elf, 'LMX/terminal/lmx': elf, abi + 'full/liblmx_full.so': elf})
                if name not in (arm['terminal'], arm['clients']['terminal']):
                    entries[root + ('window/lmx' if full else 'lmx-gui')] = elf
                if sdk:
                    entries.update({root + f: b'data' for f in ('lmx.h', 'bindings/files.txt', 'fortran/lmx.f90',
                                                              'pascal/lmx.pas', 'lmx/_api.py')})
                def write(extra):
                    with ZipFile(path, 'w') as z:
                        for member, blob in (entries | extra).items():
                            z.writestr(member, blob)
                write({})
                update.check_arm64(path)
                for bad in ({abi + 'liblmx.so': elf[:-2] + b'\x3e\x00'}, {'../escape': b''},
                            {abi + 'lmx-cli': b''}, {'LMX/abi/full/liblmx_full.so': b'wrong'}):
                    write(bad)
                    with self.assertRaises(SystemExit):
                        update.check_arm64(path)
                if name == arm['clients']['terminal']:
                    write({'LMX/lmx-gui': b'wrong edition'})
                    with self.assertRaisesRegex(SystemExit, 'interface'):
                        update.check_arm64(path)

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

    def test_nt4_after_freedos_keeps_other_platforms(self):
        old = set(nt4_editions('233-r34'))
        new = set(nt4_editions('233-r37'))
        retained = set(self.plan(self.request, self.files).values()) | set(freedos_editions('233-r36'))
        for request in (self.initial, dict(self.request, freedos='233-r36')):
            renamed = self.plan(dict(request, nt4='233-r37'), old | retained)
            self.assertEqual({k for k, v in renamed.items() if k != v}, old)
            self.assertEqual(set(renamed.values()), new | retained)
        for version in ('233-r35', '233-r37', '233-abi1-r38', 'bad'):
            with self.assertRaises(SystemExit):
                self.plan(dict(self.initial, nt4=version), new | retained)
        for broken in (set(), old - {min(old)}, old | new,
                       {n.replace('-full198.zip', '.zip') for n in old}):
            with self.assertRaisesRegex(SystemExit, 'four NT4 ZIPs'):
                self.plan(dict(self.initial, nt4='233-r37'), retained | broken)
        merged = self.plan(dict(version='233-r38', sdk='233-abi1-r38'), new | retained)
        self.assertEqual(set(merged.values()), set(nt4_editions('233-r38')) |
                         set(freedos_editions('233-r38')) | {f.replace('r34', 'r38') for f in self.files})
        approvals = dict.fromkeys(new, {'sha256': 'b' * 64})
        with patch.object(update, 'load', side_effect=[{}, approvals]):
            self.assertEqual(update.pins(new, '233-r34'), dict.fromkeys(new, 'b' * 64))
        with patch.object(update, 'load', side_effect=[approvals, {}]):
            self.assertRaises(SystemExit, update.pins, new, '233-r34')

    def test_nt4_retire_rejects_partial_mixed_and_older_releases(self):
        old = set(nt4_editions('233-r34'))
        new = set(nt4_editions('233-r37'))
        dos = set(freedos_editions('233-r36'))
        self.assertTrue(check_nt4_replacements(old | dos, new | dos))
        self.assertFalse(check_nt4_replacements(dos, new))
        for removed, active in ((old, set()), (old, new - {min(new)}), (old - {min(old)}, new),
                                (old, new | {min(old)}), (new, old), (old | dos, new),
                                (old | {self.wasm}, new)):
            with self.assertRaises(SystemExit):
                check_nt4_replacements(removed, active)
        linux = 'LMX-233-r34-linux-x86_64.zip'
        self.assertTrue(check_nt4_replacements(old | {linux}, new | {linux.replace('r34', 'r37')}))

    def test_nt4_retire_selects_only_the_exact_previous_public_assets(self):
        old = dict.fromkeys(nt4_editions('233-r34'), 'a' * 64)
        active = dict.fromkeys(set(nt4_editions('233-r37')) | set(freedos_editions('233-r36')) |
                               set(self.plan(self.request, self.files).values()), 'b' * 64)
        assets = dict(active, **old)
        assets['LMX-233-r33-windows-nt4-x86-full198.zip'] = 'c' * 64
        assets['gcc472n1.zip'] = 'd' * 64

        def query(command, text):
            if command[:2] == ['gh', 'api']:
                return json.dumps({'assets': [dict(name=n, digest='sha256:' + h) for n, h in assets.items()]})
            self.assertEqual(command[:3], ['git', '-C', release_packages.ROOT])
            self.assertEqual(command[-1], 'html/downloads/*/SHA256SUMS' if command[3] != 'show' else 'release')
            if command[3] == 'log':
                return 'release'
            if command[3] == 'show':
                return 'parent'
            if command[3:5] == ['diff', '--name-only']:
                return ''
            self.assertEqual(command[3:6], ['diff', '--no-renames', '-U0'])
            return ''.join(f'-{h}  {n}\n' for n, h in old.items())

        with patch('sys.argv', ['release_packages.py', '--retire']), \
                patch.object(release_packages, 'inventory', return_value=active), \
                patch.object(release_packages.subprocess, 'check_output', side_effect=query), \
                patch.object(release_packages, 'gh') as remove, patch('builtins.print'):
            release_packages.sync()
            self.assertEqual([c.args for c in remove.call_args_list],
                             [('release', 'delete-asset', release_packages.TAG, n, '--yes') for n in sorted(old)])
            for name in (min(old), min(active)):
                remove.reset_mock()
                with patch.dict(assets, {name: 'e' * 64}), self.assertRaises(SystemExit):
                    release_packages.sync()
                remove.assert_not_called()

    def test_local_nt4_checks_scripts_descriptors_and_shared_images(self):
        editions = nt4_editions('233-r37')
        gcc, = (r for r in update.catalog.catalog['x86_tools']
                if r['name'] == 'gcc' and r['platform'] == 'windows-i686')
        version = gcc['version']
        dll = ('MZ' + gcc['path'] + gcc['sha256']).encode()
        with TemporaryDirectory() as tmp, patch.object(update, 'verify', return_value={'image': 'dll'}) as verify, \
                patch('builtins.print'):
            source = Path(tmp)
            digests = {}
            def kit(name, extra=None):
                role = editions[name]
                full = role.startswith('lmx')
                files = {'LMX/abi/lmx.dll' if full else 'LMX/lmx.dll': dll}
                for root in (['LMX/', 'LMX/abi/'] if full else ['LMX/']):
                    edition = role if root == 'LMX/' else role.replace('lmx', 'compact')
                    files[root + 'PACKAGE.LMX'] = (f'package:\n    name: "{edition}"\n    version: "233-r37"\n'
                                                   '    platform: "windows-i686"\n    entry: "LMX/lmx.exe"\n')
                    files[root + 'lmx.exe'] = b'MZ'
                    files[root + 'GET.CMD'] = f'set LMARG=gcc {version}\r\n'
                    files[root + 'GCCENV.CMD'] = rf'gcc@{version}\bin\gcc.exe'
                with ZipFile(source / name, 'w') as z:
                    for path, data in (files | (extra or {})).items():
                        z.writestr(path, data)
                digests[name] = sha256((source / name).read_bytes()).hexdigest()

            for name in editions:
                kit(name)
            sizes, wasi = update.measure_all(None, digests, partial=True, nt4_dir=source)
            self.assertIsNone(wasi)
            self.assertEqual(verify.call_count, 2)
            self.assertEqual(sizes, {n: update.measure(source / n) for n in editions})
            for path, data, message in (('LMX/GET.CMD', 'gcc old', 'GCC version'),
                                        ('LMX/GCCENV.CMD', 'gcc old', 'GCC version'),
                                        ('LMX/PACKAGE.LMX', 'wrong', 'descriptor'),
                                        ('LMX/lmx.dll', b'MZold', 'approved GCC'),
                                        ('LMX/lmx.dll', dll + b'other', 'Different NT4 loaders')):
                kit('LMX-Compact-233-r37-windows-nt4-x86.zip', {path: data})
                with self.assertRaisesRegex(SystemExit, message):
                    update.measure_all(None, digests, partial=True, nt4_dir=source)
            kit('LMX-Compact-233-r37-windows-nt4-x86.zip')
            verify.side_effect = [{'image': 'first'}, {'image': 'second'}]
            with self.assertRaisesRegex(SystemExit, 'missing NT images'):
                update.measure_all(None, digests, partial=True, nt4_dir=source)
            with self.assertRaisesRegex(SystemExit, 'NT4-only'):
                update.measure_all(None, {self.wasm: '0' * 64}, partial=True, nt4_dir=source)
            digests.pop(min(editions))
            with self.assertRaisesRegex(SystemExit, 'four NT4 ZIPs'):
                update.measure_all(None, digests, partial=True, nt4_dir=source)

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
