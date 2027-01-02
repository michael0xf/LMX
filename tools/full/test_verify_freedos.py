"""Exercise the 8.3 manifest and target-object checks without downloading kits."""
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory
import json
import unittest
from zipfile import ZipFile

import verify_freedos as audit


def member(name, data):
    header = f'{name:<16}{0:<12}{0:<6}{0:<6}{644:<8}{len(data):<10}'.encode()
    return header + b'\x60\n' + data + b'\n' * (len(data) % 2)


def library(number):
    symbol = f'_{number:05d}'.encode()
    # One COFF section and one external symbol, with a GNU ar index.
    obj = pack('<HHIIIHH', 0x14c, 1, 0, 60, 1, 0, 0x104) + bytes(40)
    obj += pack('<8sIhHBB', symbol, 0, 1, 0x20, 2, 0) + pack('<I', 4)
    start = 8 + 60 + 8 + len(symbol) + 1
    index = pack('>II', 1, start + start % 2) + symbol + b'\0'
    return b'!<arch>\n' + member('/', index) + member('0.o/', obj)


class FreeDOS(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'kit.zip'

    def build(self, count=198, role='lmx', replace=None, metadata=None, services=None):
        names = audit.EXPECTED[:count]
        if services is None:
            services = sorted(audit.SERVICES) if count == 198 else []
        entries = names + services
        files = {'LMX/PACKAGE.LMX': f'''package:
    name: "{role}"
    version: "233-r35"
    platform: "freedos-i386"
    entry: "LMX/LMX.EXE"
''', 'LMX/LMX.EXE': b'entry', 'LMX/ABI/LIBLMX.A': b'loader'}
        mapping = 'L0000001.JSN  contents.json\r\n'
        for i, name in enumerate(entries, 2):
            short = f'L{i:07d}.A'
            mapping += f'{short}  {name}\r\n'
            files[audit.FULL + short] = library(i)
        index = dict(target='freedos-x86', files=entries, present=names, missing=audit.EXPECTED[count:])
        if services:
            index['services'] = services
        index.update(metadata or {})
        files[audit.FULL + 'L0000001.JSN'] = json.dumps(index)
        files[audit.MAP] = mapping
        files.update(replace or {})
        with ZipFile(self.path, 'w') as output:
            for name, data in files.items():
                output.writestr(name, data)
        return self.path

    def test_pair(self):
        first = audit.verify(self.build())
        second = audit.verify(self.build(role='lmx-terminal'))
        audit.check_pair(first, second)
        self.assertEqual((first['present'], first['objects'], first['missing']), (198, 198, []))
        with self.assertRaisesRegex(ValueError, 'graphical and terminal'):
            audit.check_pair(first, first)
        changed = audit.verify(self.build(role='lmx-terminal',
                                          replace={audit.FULL + 'L0000002.A': library(999)}))
        with self.assertRaisesRegex(ValueError, 'archives'):
            audit.check_pair(first, changed)

    def test_compact(self):
        files = dict.fromkeys(('LMX/LMX.EXE', 'LMX/LOADER.LMX', 'LMX/SOURCE.ZIP', 'LMX/REBUILD.BAT'), b'data')
        files['LMX/ABI/LIBLMX.A'] = library(1)
        for role in ('loader', 'loader-terminal', 'lmx'):
            files['LMX/PACKAGE.LMX'] = (f'package:\r\n    name: "{role}"\r\n    version: "233-r36"\r\n'
                                        '    platform: "freedos-i386"\r\n    entry: "LMX/LMX.EXE"\r\n')
            for extra in ({}, {audit.MAP: b'bad'}, {'LMX/TOO-LONG.TXT1': b'bad'},
                          {'LMX/ABI/LIBLMX.A': b'bad'}):
                with ZipFile(self.path, 'w') as output:
                    for path, data in (files | extra).items():
                        output.writestr(path, data)
                if extra or role == 'lmx':
                    with self.assertRaises(ValueError):
                        audit.verify_compact(self.path)
                else:
                    self.assertEqual(audit.verify_compact(self.path), dict(variant=role, version='233-r36'))

    def test_services_are_verified_separately(self):
        result = audit.verify(self.build())
        self.assertEqual(set(result['archives']), set(audit.EXPECTED))
        self.assertEqual(result['services'], ['libpthread.a', 'libsupport.a', 'libwatt.a'])
        for name in audit.SERVICES:
            with self.subTest(name), self.assertRaisesRegex(ValueError, 'Missing services'):
                audit.verify(self.build(services=sorted(audit.SERVICES - {name})))
        for bad in ([], ['libpthread.a'] * 3, sorted(audit.SERVICES) + ['libz.a']):
            with self.subTest(bad), self.assertRaisesRegex(ValueError, 'services'):
                audit.verify(self.build(metadata={'services': bad}), allow_partial=True)
        with self.assertRaisesRegex(ValueError, 'ar archive'):
            audit.verify(self.build(replace={audit.FULL + 'L0000200.A': b'not an archive'}))
        with self.assertRaisesRegex(ValueError, 'service_hashes'):
            changed = self.build(role='lmx-terminal', replace={audit.FULL + 'L0000200.A': library(999)})
            audit.check_pair(result, audit.verify(changed))

    def test_incomplete_needs_explicit_diagnostic_mode(self):
        zip_path = self.build(137)
        with self.assertRaisesRegex(ValueError, 'Missing 61'):
            audit.verify(zip_path)
        result = audit.verify(zip_path, allow_partial=True)
        self.assertEqual(result['present'], 137)
        self.assertEqual(result['missing'], sorted(audit.EXPECTED[137:]))

    def test_invalid_paths_and_maps(self):
        for extra in ({'LMX/longfilename.exe': b''}, {'LMX/CON.TXT': b''}, {'lmx/lmx.exe': b''},
                      {'LMX/LMX.EXE/X': b''}, {audit.FULL + 'UNLISTED.A': library(1)},
                      {audit.MAP: 'L0000001.JSN  contents.json\r\nL0000002.A  contents.json\r\n'},
                      {audit.MAP: 'L0000001.JSN  contents.json\r\nL0000003.A  missing.a\r\n'},
                      {audit.FULL + 'L0000002.A': library(3)}):
            with self.subTest(list(extra)), self.assertRaises(ValueError):
                audit.verify(self.build(2, replace=extra), allow_partial=True)

    def test_bad_index(self):
        for metadata in (dict(target='wasm-wasi-node'), dict(missing=[]), dict(present=[]),
                         dict(files=[]), dict(present=[audit.EXPECTED[0]] * 2)):
            with self.subTest(metadata), self.assertRaises(ValueError):
                audit.verify(self.build(1, metadata=metadata), allow_partial=True)

    def test_bad_object_or_index(self):
        good = library(1)
        for data in (b'!<arch>\n', good[:-2], good + member('1.o/', b'\x7fELF' + bytes(60)),
                     good[:72] + pack('>I', 42) + good[76:]):
            with self.subTest(data), self.assertRaises(ValueError):
                audit.object_count('x.a', data)


if __name__ == '__main__':
    unittest.main()
