"""Offline tests for the release matrix, publisher list and payload comparison."""
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import check


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_signed_catalogue(self):
        current = check.INSTALL / 'modules.v2.lmx'
        raw, _, modules = check.catalogue(current, self.root)
        hashes = check.checksums()
        for row in check.matrix():
            if row['full']:
                module = check.unique_module(modules, row['module'], row['selector'], row['full'])
                self.assertEqual(module['sha256'], hashes[row['full']])
            if row['compact']:
                client = check.client_for(row, modules, False)
                self.assertEqual(client['sha256'], hashes[row['compact']])
                self.assertEqual(check.client_for(row, modules, True), client)
        damaged = self.root / 'wrong.lmx'
        damaged.write_bytes(raw + b' ')
        with self.assertRaisesRegex(ValueError, 'signature verification failed'):
            check.catalogue(damaged, self.root)

    def test_separate_abis_and_joint_preview(self):
        matrix = list(check.matrix())
        keys = {(row['abi'], row['variant']) for row in matrix}
        self.assertEqual(len(keys), len(matrix))
        for variant in ('window', 'terminal'):
            linux = [r for r in matrix if r['platform'] == 'linux-x86_64' and r['variant'] == variant]
            self.assertEqual({r['selector'] for r in linux}, {'linux-x86_64-gnu', 'linux-x86_64-musl'})
            self.assertEqual(len({r['full'] for r in linux}), 1)
        android = [r for r in matrix if r['selector'] == 'android']
        self.assertEqual({r['abi'] for r in android}, {'arm64-v8a', 'x86_64'})
        self.assertEqual(len({r['full'] for r in android}), 1)
        wasm = [r for r in matrix if r['platform'] == 'wasm-wasi-node']
        self.assertEqual(len(wasm), 2)
        self.assertEqual(len({r['full'] for r in wasm}), 1)
        self.assertEqual({r['selector'] for r in wasm}, {'wasm-wasi-node'})
        self.assertTrue(any(r['platform'] == 'linux-arm64' for r in matrix))

    def test_compact_cannot_hide_a_library_in_source_zip(self):
        src = BytesIO()
        with ZipFile(src, 'w') as z:
            z.writestr('subdir/' + min(check.EXPECTED), b'archive')
        path = self.root / 'compact.zip'
        with ZipFile(path, 'w') as z:
            z.writestr('LMX/lmx-cli', b'cli')
            z.writestr('LMX/liblmx.so', b'core')
            z.writestr('LMX/SOURCE.ZIP', src.getvalue())
        with self.assertRaisesRegex(ValueError, 'Full payload'):
            check.compact(path, {'platform': 'linux-x86_64'})

    def test_partial_inventory_and_duplicate_input(self):
        path = self.root / 'partial.zip'
        names = sorted(check.EXPECTED)
        for duplicate in (False, True):
            present = names[:2]
            manifest = dict(target='linux-x86_64', files=present, present=present, missing=names[2:])
            with ZipFile(path, 'w') as z:
                prefix = 'LMX/abi/full/'
                z.writestr(prefix + 'contents.json', json.dumps(manifest))
                for i, name in enumerate(present):
                    z.writestr(prefix + name, b'!<arch>\n' + bytes([0 if duplicate else i]) * 80)
            if duplicate:
                with self.assertRaisesRegex(ValueError, 'duplicated'):
                    check.inventory(path, 'linux-x86_64')
            else:
                self.assertEqual(check.inventory(path, 'linux-x86_64'), set(present))
                with self.assertRaisesRegex(ValueError, 'Wrong target'):
                    check.inventory(path, 'linux-arm64')

    def test_same_sdk_binary_is_required(self):
        sdk, client = self.root/'sdk.zip', self.root/'kit.zip'
        for platform, lib in [('windows-x64', 'lmx.dll'), ('macos-arm64', 'liblmx.dylib'),
                              ('linux-arm64', 'liblmx.so')]:
            with ZipFile(sdk, 'w') as z:
                z.writestr('LMX-Embedded/' + lib, b'library')
            for data in (b'library', b'changed'):
                with ZipFile(client, 'w') as z:
                    z.writestr('LMX/' + lib, data)
                if data == b'library':
                    self.assertIn(lib, check.desktop_sdk(sdk, client, platform))
                else:
                    with self.assertRaisesRegex(ValueError, 'SDK and Compact differ'):
                        check.desktop_sdk(sdk, client, platform)

    def test_android_checks_every_shared_library(self):
        sdk, compact, full = (self.root / n for n in ('sdk.zip', 'compact.apk', 'full.apk'))
        row = {'abi': 'x86_64'}
        elf = b'\x7fELF\x02\x01' + bytes(12) + b'\x3e\x00'

        def package(path, prefix, content):
            with ZipFile(path, 'w') as z:
                z.writestr(prefix + '/x86_64/liblmx.so', elf)
                z.writestr(prefix + '/x86_64/libextra.so', elf + content)

        package(sdk, 'LMX-Embedded/jniLibs', b'a')
        package(compact, 'lib', b'a')
        package(full, 'lib', b'a')
        check.android_sdk(row, sdk, compact, full)
        self.assertEqual(set(row['sdk_libraries']['full']), {'liblmx.so', 'libextra.so'})
        for apk in [compact, full]:
            package(apk, 'lib', b'b')
            with self.assertRaisesRegex(ValueError, 'libextra.so'):
                check.android_sdk(row, sdk, compact, full)
            package(apk, 'lib', b'a')


if __name__ == '__main__':
    unittest.main()
