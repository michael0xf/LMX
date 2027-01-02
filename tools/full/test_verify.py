"""Reject plausible but incomplete Full packages. No downloads or compilers."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from zipfile import ZipFile
import json
import struct
import verify


class TestKit(TestCase):
    def setUp(self):
        files = (verify.HERE / 'archives.txt').read_text().splitlines()
        self.assertEqual(len(files), 198)
        self.assertTrue({'libcrypto.a', 'libssl.a'} <= set(files))
        rows = [dict(path=name, objects=1, strong=1, exported=1, mapped=1, ok=True, discarded=[],
                     missingObjects=[], missingSymbols=[]) for name in files]
        self.binary = b'\x7fELF\2\1' + bytes(10) + struct.pack('<HH', 3, 62)
        digest = sha256(self.binary).hexdigest()
        self.report = dict(ok=True, sectionsMatch=True, exportsMatch=True, missing=0,
                           missingExports=[], mapped=198, objects=198, strong=198,
                           requiredExports=len((verify.HERE / "required-exports.txt").read_text().splitlines()),
                           target='linux-x86_64', binary='liblmx_full.so',
                           sha256=digest, client=dict(status='passed', sha256=digest,
                           shared=dict.fromkeys(('sqlite3_libversion_number', 'ZSTD_versionNumber',
                                                'LZ4_versionNumber', 'mz_zip_validate_file_archive')),
                           inline={'glm_sign': 'math'}), libraries=rows)

    def check(self, image=None, package='LMX-233-r32-linux-x86_64.zip'):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / package
            with ZipFile(path, 'w') as out:
                out.writestr('LMX/abi/full/inventory.json', json.dumps(self.report))
                out.writestr('LMX/abi/full/liblmx_full.so', image or self.binary)
                out.writestr('LMX/abi/full/check/check.sh', '')
                out.writestr('LMX/abi/full/bindings/archive.lm2', '')
            verify.verify(path)

    def test_gui_and_terminal(self):
        self.check()
        self.check(package='LMX-Terminal-233-r32-linux-x86_64.zip')

    def test_unrelated_archive_cannot_pad_the_count(self):
        self.report['libraries'][0]['path'] = 'librt.a'
        self.assertRaises(ValueError, self.check)

    def test_empty_implementation(self):
        self.report['libraries'][0]['strong'] = 0
        self.assertRaises(ValueError, self.check)

    def test_no_exposed_names(self):
        self.report['libraries'][0]['exported'] = 0
        self.assertRaises(ValueError, self.check)

    def test_changed_binary(self):
        self.assertRaises(ValueError, self.check, self.binary+b'!')

    def test_unrun_client(self):
        self.report['client']['status'] = 'not_run'
        self.assertRaises(ValueError, self.check)

    def test_client_missing_call(self):
        del self.report['client']['shared']['mz_zip_validate_file_archive']
        self.assertRaises(ValueError, self.check)

    def test_wrong_platform_name(self):
        self.report['target'] = 'windows-x64'
        self.assertRaises((ValueError, struct.error), self.check, package='LMX-233-r32-windows-x64.zip')

    def test_wrong_architecture(self):
        self.report['target'] = 'linux-arm64'
        self.assertRaises(ValueError, self.check, package='LMX-233-r32-linux-arm64.zip')

    def test_android_images_and_reported_missing_archives(self):
        from contextlib import redirect_stderr
        from io import StringIO
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'LMX-233-r32-android.apk'

            def package(claim=False, corrupt=False, complete=False):
                with ZipFile(path, 'w') as out:
                    for abi, target, arch in [('arm64-v8a', 'android-arm64', 183),
                                              ('x86_64', 'android-x86_64', 62)]:
                        binary = self.binary[:18] + struct.pack('<H', arch)
                        digest = sha256(binary).hexdigest()
                        rows = [dict(library=r['path'], members=1) for r in self.report['libraries']]
                        if not complete:
                            rows[-1] = dict(library=rows[-1]['library'], reason='target compiler failed')
                        shared = dict(linked=True, sha256=digest, image='liblmx_full.so', strong=197)
                        report = dict(target=target, binary='liblmx_full.so', sha256=digest,
                                      full=claim, built=198 if complete else 197, expected=198, shared=shared, libraries=rows)
                        out.writestr(f'assets/full/{abi}/inventory.json', json.dumps(report))
                        out.writestr(f'lib/{abi}/liblmx_full.so', binary + (b'x' if corrupt else b''))
            with redirect_stderr(StringIO()) as errors:
                package()
                self.assertRaises(ValueError, verify.verify, path)
                self.assertIn('target compiler failed', errors.getvalue())
                package(claim=True)
                self.assertRaises(ValueError, verify.verify, path)
                package(claim=True, complete=True)
                verify.verify(path)
                package(claim=True, complete=True, corrupt=True)
                self.assertRaises(ValueError, verify.verify, path)

    def test_compact_and_embedded_independent(self):
        for filename in ('LMX-Compact-233-r32-linux-x86_64.zip',
                         'LMX-Embedded-233-abi1-r32-linux-x86_64.zip'):
            verify.verify(Path(filename))


if __name__ == '__main__':
    main()
