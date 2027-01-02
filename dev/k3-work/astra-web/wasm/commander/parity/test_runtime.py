"""Test the two standalone WASI validators. Optional: --kit DIRECTORY ZIP [LEGACY_ZIP]."""
from io import BytesIO
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / 'tools/embedded'))
import check_runtime as runtime
import publish


def imports(view):
    targets = dict(runtime.COMMANDER_IMPORTS)
    if view == 'terminal':
        targets['lmx_tty'] = 'raw size poll'
    else:
        targets['lmx_tty'] = 'size poll'
        targets['commander_gui'] = ('screen close open resize present copy paste cursor capture poll '
                                    'pcm_pending pcm_close pcm_push pcm_open')
    return [dict(module=m, name=n, kind='function') for m, functions in targets.items()
            for n in functions.split()]


class RuntimeChecks(unittest.TestCase):
    def test_roles_and_host_calls(self):
        for view in ('terminal', 'window'):
            rows = imports(view)
            runtime.check_commander_imports(view, rows)
            for bad in (rows[:-1], rows + rows[:1], [dict(rows[0], kind='memory')] + rows[1:],
                        [dict(rows[0], name='unexpected')] + rows[1:],
                        imports('window' if view == 'terminal' else 'terminal')):
                with self.assertRaises(ValueError):
                    runtime.check_commander_imports(view, bad)

    def test_native_dependencies(self):
        for name in ('host.node', 'server.EXE', 'helper.dll', 'lib.so.1', 'x/lib.dylib', 'koffi/main.js'):
            with self.assertRaises(ValueError):
                runtime.check_portable_file(name, b'data')
        with self.assertRaises(ValueError):
            runtime.check_portable_file('no-extension', b'\x7fELF')
        runtime.check_portable_file('host/x11/node_modules/os-homedir/index.js', b'data')

    def test_mixed_or_partial_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'lmx.wasm').touch()
            (root / 'terminal').mkdir()
            with self.assertRaisesRegex(ValueError, 'legacy panels'):
                runtime.check_commander_layout(root)
            (root / 'lmx.wasm').unlink()
            with self.assertRaisesRegex(ValueError, 'missing'):
                runtime.check_commander_layout(root)
        with ZipFile(BytesIO(), 'w') as z:
            z.writestr('window/lmx.wasm', b'data')
            z.writestr('programs/panels/program.lm2', b'Panels.app')
            with self.assertRaisesRegex(ValueError, 'Legacy panels'):
                publish.check_wasi_zip(z, require_abi=True)

    def test_truncated_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'lmx.wasm').write_bytes(b'\0asm\x01\0\0\0\x01\x7f')
            result = subprocess.run([sys.executable, '-B', runtime.__file__, 'wasi', tmp],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('CompileError', result.stderr)


def check_kit(directory, archive, *legacy):
    root = Path(directory).resolve()
    runtime.check_wasi(root)
    with ZipFile(archive) as z:
        publish.check_abi(z, 'wasm-wasi-node')
        names = {p.relative_to(root).as_posix() for p in runtime.files(root)}
        if names != set(z.namelist()):
            raise ValueError('Tree and ZIP inventory disagree')
        for name in names:
            if z.read(name) != (root / name).read_bytes():
                raise ValueError(f'Changed after runtime validation: {name}')
    for path in legacy:
        with ZipFile(path) as z:
            publish.check_abi(z, 'wasm-wasi-node')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--kit']:
        check_kit(*sys.argv[2:])
        sys.argv[1:] = []
    unittest.main()
