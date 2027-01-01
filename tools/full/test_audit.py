"""Run with python3 -B tools/full/test_audit.py. Cross-links need LLVM on PATH."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from unittest.mock import patch

from audit import identity, map_entries, symbols


def available(*names):
    return all(shutil.which(name) for name in names)


class Audit(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='audit full ')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def write(self, filename, text):
        (self.root / filename).write_text(text, encoding='utf-8')

    def run_tool(self, *args):
        subprocess.run(args, cwd=self.root, check=True)

    def build(self, cc, ar):
        self.write('public.c', 'int entry(void) {return 7;}\n')
        self.write('internal.c', '''
            __attribute__((visibility("hidden"))) int unused(void) {return 2;}
            const char marker[] = "unchanged content";
            int writable = 7;
        ''')
        self.write('adapter.c', 'extern int entry(void); int adapter(void) {return entry();}\n')
        self.run_tool(*cc, '-ffunction-sections', '-c', 'public.c', 'internal.c', 'adapter.c')
        self.library = str(self.root / 'core lib.a')
        self.run_tool(ar, 'rcs', self.library, 'public.o', 'internal.o')
        self.write('inputs', self.library+'\nadapter.o\n')
        self.write('api', '# Public surface\nadapter\n')

    def audit(self, *args, ok=True):
        script = Path(__file__).resolve().with_name('audit.py')
        proc = subprocess.run([sys.executable, '-B', script, '--binary', 'library',
                               '--map', 'link.map', '--output', 'report', '--inputs', 'inputs',
                               '--expect-archives', '1', '--required-exports', 'api', *args],
                              cwd=self.root, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0 if ok else 1, proc.stderr + proc.stdout)
        report = json.loads((self.root / 'report').read_text(encoding='utf-8'))
        self.assertIs(report['ok'], ok)
        return report

    @unittest.skipUnless(sys.platform.startswith('linux') and available('cc','nm','ar'),
                         'needs the ELF host toolchain')
    def test_loader_after_strip(self):
        self.build(['cc', '-fPIC'], 'ar')
        self.run_tool('cc', '-shared', '-o', 'kit.so', '-Wl,--whole-archive',
                      self.library, '-Wl,--no-whole-archive', '-s')
        script = Path(__file__).resolve().with_name('resolve.py')
        self.run_tool(sys.executable, '-B', script, 'kit.so', '--inputs', 'inputs',
                      '--output', 'loader.json')
        report = json.loads((self.root / 'loader.json').read_text())
        self.assertEqual(report['missing'], [])
        self.assertEqual(report['resolvedByArchive'], {'core lib.a': 3})

    def test_darwin_symbol_flags(self):
        lines = [
            '0000000000001010 (__TEXT,__text) external [cold func] _slow',
            '0000000000001020 (__DATA,__data) external [no dead strip] _registrar',
            '0000000000001030 (__TEXT,__text) private external [no dead strip] [cold func] _hidden',
            '0000000000001040 (__TEXT,__text) weak external [cold func] _optional',
        ]
        with patch('audit.run', return_value=lines):
            self.assertEqual(symbols('nm', 'input.a', 'Mach-O', inputs=True),
                             {'slow', 'registrar', 'hidden'})

    def test_map_needs_exact_paths_and_duplicate_member_counts(self):
        link_map = self.root / 'link.map'
        self.write('link.map', '''Archive member included to satisfy reference by file (symbol)

a/libs.a(x.o)    (--whole-archive)
a/libs.a(x.o)    (--whole-archive)
Discarded input sections
 .data          0x0        0x8 b/libs.a(x.o)
Linker script and memory map
LOAD b/libs.a
''')
        _, loaded, discarded = map_entries(link_map)
        self.assertEqual(loaded[identity('a/libs.a(x.o)')], 2)
        self.assertEqual(loaded[identity('b/libs.a(x.o)')], 0)
        self.assertEqual(discarded, [(identity('b/libs.a(x.o)'), '.data')])

    @unittest.skipUnless(sys.platform.startswith('linux') and available('cc', 'ar', 'strip', 'nm', 'objcopy'),
                         'ELF test needs a Linux C toolchain')
    def test_elf(self):
        self.build(['cc', '-fPIC'], 'ar')
        command = ['cc', '-shared', '-Wl,-Map,link.map', '-o', 'library', 'adapter.o',
                   '-Wl,--whole-archive', self.library, '-Wl,--no-whole-archive']
        self.run_tool(*command, '-Wl,--no-gc-sections')
        self.run_tool('strip', '-o', 'stripped', 'library')
        full = self.audit('--after', 'stripped')
        self.assertEqual(full['internalOnly'], ['unused'])
        self.assertEqual(full['mapped'], 3)
        self.assertEqual(full['strong'], 5)

        stripped = self.root / 'stripped'
        stripped.write_bytes(stripped.read_bytes().replace(b'unchanged content', b'different content'))
        self.assertFalse(self.audit('--after', 'stripped', ok=False)['sectionsMatch'])

        self.write('api', 'unused\n')
        self.assertEqual(self.audit(ok=False)['missingExports'], ['unused'])
        self.write('api', 'adapter\n')

        # Same symbols from another archive must not satisfy the member audit.
        shutil.copyfile(self.library, self.root / 'other.a')
        self.write('inputs', 'other.a\nadapter.o\n')
        stale = self.audit(ok=False)
        self.assertEqual(stale['missing'], 0)
        self.assertEqual(stale['libraries'][0]['missingObjects'], ['public.o', 'internal.o'])

        self.write('inputs', self.library+'\nadapter.o\n')
        self.run_tool('objcopy', '--strip-symbol=unused', 'library')
        pruned = self.audit(ok=False)
        self.assertIn('unused', pruned['libraries'][0]['missingSymbols'])

    @unittest.skipUnless(available('clang', 'llvm-ar', 'llvm-nm', 'llvm-objdump', 'llvm-strip'),
                         'cross tests need LLVM')
    def test_cross_links(self):
        cases = [
            ('ELF', 'aarch64-linux-gnu', ['ld.lld', '-shared', '-Map=link.map',
                                         '--whole-archive']),
            ('Mach-O', 'arm64-apple-darwin', ['ld64.lld', '-arch', 'arm64', '-dylib',
                                             '-platform_version', 'macos', '11.0', '11.0',
                                             '-map', 'link.map', '-force_load']),
            ('PE', 'x86_64-w64-windows-gnu', ['ld', '-mi386pep', '-shared',
                                             '-Map=link.map', '--export-all-symbols',
                                             '--whole-archive']),
        ]
        for fmt, target, link in cases:
            with self.subTest(target=target):
                if not available(link[0]):
                    self.skipTest('requires '+link[0])
                if fmt == 'PE' and b'i386pep' not in subprocess.check_output(['ld', '-V']):
                    self.skipTest('requires GNU ld with MinGW support')
                self.build(['clang', '-target', target], 'llvm-ar')
                self.run_tool(*link, self.library, 'adapter.o', '-o', 'library')
                self.run_tool('llvm-strip', '-x', '-o', 'stripped', 'library')
                report = self.audit('--ar', 'llvm-ar', '--nm', 'llvm-nm',
                                    '--objdump', 'llvm-objdump', '--after', 'stripped')
                self.assertEqual(report['format'], fmt)
                self.assertIn('unused', report['internalOnly'])
                Path(self.library).unlink()


if __name__ == '__main__':
    unittest.main()
