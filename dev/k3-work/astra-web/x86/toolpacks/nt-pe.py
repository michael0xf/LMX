"""Inspect GCC and the check.cmd products on either CI host, without loading them.

python3 -B nt-pe.py GCC_ROOT FULLDIR CHECK_OUTPUT [--fixture TEST_DIR]
Set NT4_DLLS to a directory of DLLs from the NT4 guest for a system export check.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
import os
from pathlib import Path
import struct
import sys

# NT Full r34, canonical sorted names from DLL SHA-256
# f1209924d6c59241b96e1197206f5e380ad49516a169f415beb4987cc9866290.
# Remove only the two imports shown missing by the SP6a guest.
EXPORT_SHA256 = '85bdf901f6dc4576f0c2f89da9359640ccde50f52978dbf0c183c505811bdd74'
IMPORT_SHA256 = 'f992536477ea515cfc41d8dc6cef831da4bf66e9d5c0414ff68c7938931f4c2f'
FORBIDDEN = {('msvcrt.dll', '_strtoi64'), ('msvcrt.dll', '_strtoui64')}
EXPORTS = 57258
REVIEWED = Path(__file__).resolve().parents[1] / 'nt/imports.txt'
PRODUCTS = ('demo.exe', 'demo.dll', 'client.exe', 'sqlite.exe', 'threads.exe', 'lmx_full.dll', 'full.exe', 'static.exe')
USES_DLL = {'client.exe': 'demo.dll', 'full.exe': 'lmx_full.dll'}

# Additional NT imports of the GCC 4.7.2 compiler, assembler, linker and CRT.
# No other compiler's DLLs can satisfy these dependencies during the audit.
TOOL_IMPORTS = {
    'kernel32.dll': '''CreateProcessA EnumResourceLanguagesA GetCommandLineA GetFullPathNameA
        GetVersionExA InterlockedDecrement InterlockedExchange InterlockedIncrement MapViewOfFileEx''',
    'msvcrt.dll': '''__dllonexit __lc_codepage __p__environ __p__pgmptr _cexit _chdir _filbuf
        _flsbuf _isctype _osver _pctype _tempnam _wcsnicmp asctime atexit fscanf rename sscanf
        vfwprintf vsprintf''',
    'user32.dll': 'CharLowerBuffA',
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


@lru_cache(maxsize=48)
def pe(path, *, guest=False):
    """Read PE32 import and export directories including repeated DLL descriptors."""
    data = path.read_bytes()

    def read(fmt, offset):
        return struct.unpack_from('<' + fmt, data, offset)

    def check(ok, reason):
        require(ok, f'{path}: {reason}')

    header, = read('I', 60)
    check(data[:2] == b'MZ' and data[header:header+4] == b'PE\0\0', 'invalid PE signature')
    machine, count, size, flags = read('HH12xHH', header + 4)
    opt = header + 24
    check(machine == 0x14c and read('H', opt) == (0x10b,) and flags & 2, 'expected PE32 i386')
    check(bool(flags & 0x2000) == (path.suffix.lower() == '.dll'), 'wrong EXE/DLL type')
    if not guest:
        check(read('HH', opt+40) == read('HH', opt+48) == (4, 0), 'expected NT 4.0 header')
        check(read('H', opt+68)[0] in (2, 3), 'expected Win32 subsystem')
    directories, = read('I', opt+92)
    check(2 <= directories <= (size-96)//8, 'bad data directory size')
    sections = [read('III', opt+size+i*40+12) for i in range(count)]

    def offset(rva, length=1):
        for base, raw_size, raw in sections:
            delta = rva - base
            if 0 <= delta and delta+length <= raw_size and raw+delta+length <= len(data):
                return raw + delta
        raise ValueError(f'{path}: unmapped RVA 0x{rva:x}')

    def text(rva):
        start = offset(rva)
        end = data.find(b'\0', start)
        check(end > start, 'invalid PE name')
        return data[start:end].decode('ascii')

    exports = set()
    table, length = read('II', opt+96)
    if table:
        functions, names, eat, pointers, ordinals = read('IIIII', offset(table, 40)+20)
        eat = offset(eat, functions*4)
        pointers, ordinals = offset(pointers, names*4), offset(ordinals, names*2)
        for i in range(names):
            name = text(read('I', pointers+4*i)[0])
            index, = read('H', ordinals+2*i)
            check(index < functions and name not in exports, f'invalid export {name}')
            target, = read('I', eat+4*index)
            check(target, f'empty export {name}')
            if not guest:
                check(not table <= target < table+length, f'forwarded export {name}')
            exports.add(name)
    imports = set()
    if not guest:
        check(directories <= 13 or read('II', opt+96+13*8) == (0, 0), 'unexpected delayed imports')
        table, length = read('II', opt+104)
        start = offset(table, length)
        for pos in range(start, start+length-19, 20):
            lookup, stamp, forwarder, dll_name, iat = read('IIIII', pos)
            if not (lookup or stamp or forwarder or dll_name or iat):
                break
            dll = text(dll_name).lower()
            thunk = lookup or iat
            check(iat and read('I', offset(thunk, 4))[0], f'empty import from {dll}')
            while True:
                ref, = read('I', offset(thunk, 4))
                if not ref:
                    break
                check(ref < 0x80000000, f'unreviewed ordinal import from {dll}')
                imports.add((dll, text(ref+2)))
                thunk += 4
        else:
            raise ValueError(f'{path}: unterminated import table')
        check(imports, 'missing imports')
    return imports, exports


def compare(label, actual, expected):
    require(actual == expected, f'{label}: missing {sorted(expected-actual)[:8]}, '
                                f'unexpected {sorted(actual-expected)[:8]}')


def audit(gcc, full, out, fixture=None):
    ref = full / 'lmx_full.dll'
    baseline, expected = pe(ref)
    require(not baseline & FORBIDDEN, f'{ref}: NT4 lacks {sorted(baseline & FORBIDDEN)}')
    symbols = ''.join(name + '\n' for name in sorted(expected))
    bindings = ''.join(f'{dll} {name}\n' for dll, name in sorted(baseline))
    require(sha256(symbols.encode('ascii')).hexdigest() == EXPORT_SHA256, 'Full ABI differs from r34')
    require(sha256(bindings.encode('ascii')).hexdigest() == IMPORT_SHA256,
            'Expected the 718 system imports verified on NT4 SP6a')
    names = (full / 'check/exports.txt').read_text(encoding='ascii').splitlines()
    require(len(expected) == len(names) == EXPORTS, 'expected 57258 r34 exports')
    compare('r34 export list', set(names), expected)
    reviewed = set(baseline)
    # Compact and the offline verifier use these additional system functions.
    reviewed.update({('kernel32.dll', 'VerifyVersionInfoW'), ('kernel32.dll', 'GetSystemDirectoryW'),
                     ('kernel32.dll', 'SetCurrentDirectoryA'), ('msvcrt.dll', '_chsize')})
    for line in REVIEWED.read_text(encoding='ascii').splitlines():
        dll, symbol = line.split()
        reviewed.add((dll.lower(), symbol))
    for dll, symbols in TOOL_IMPORTS.items():
        reviewed.update((dll, name) for name in symbols.split())
    system = {dll for dll, _ in reviewed}
    used = set()

    def inspect(path, private):
        imports, exports = pe(path)
        require(not imports & FORBIDDEN, f'{path}: NT4 lacks {sorted(imports & FORBIDDEN)}')
        for dll, symbol in sorted(imports):
            if dll in private:
                require(symbol in private[dll], f'{path}: unresolved {dll}!{symbol}')
            else:
                require((dll, symbol) in reviewed, f'{path}: unexpected import {dll}!{symbol}')
                used.add((dll, symbol))
        print(f'{path.name}: PE32 NT4, {len(imports)} imports, {len(exports)} exports')
        return imports, exports

    inspect(ref, {})
    if fixture:
        _, api = inspect(fixture/'compact/lmx.dll', {})
        inspect(fixture/'compact/lmx.exe', {'lmx.dll': api})
        inspect(fixture/'conversions.exe', {})
        inspect(fixture/'verify.exe', {})
        bindings, _ = inspect(fixture/'calls.exe', {ref.name: expected})
        require(any(dll == ref.name for dll, _ in bindings), 'Calls must import the Full DLL')
    tools = sorted(p for p in gcc.rglob('*') if p.suffix.lower() in ('.dll', '.exe'))
    for file in ('bin/gcc.exe', 'bin/as.exe', 'bin/ld.exe', 'libexec/gcc/mingw32/4.7.2/cc1.exe',
                 'libexec/gcc/mingw32/4.7.2/collect2.exe'):
        require(gcc / file in tools, f'Missing GCC executable {file}')
    private = {}
    for path in tools:
        if path.suffix.lower() == '.dll':
            dll = path.name.lower()
            require(dll not in private and dll not in system, f'Ambiguous compiler DLL {dll}')
            private[dll] = path
    for path in tools:
        # The loader searches the program directory and the package's bin on PATH.
        local = {dll: pe(file)[1] for dll, file in private.items()
                 if file.parent in (gcc / 'bin', path.parent)}
        inspect(path, local)
    print(f'GCC: {len(tools)} images, {len(private)} packaged DLLs, all imports resolved')

    require(not ref.samefile(out / ref.name), 'Full output must be separate from the input DLL')
    for name in PRODUCTS:
        path = out / name
        dep = USES_DLL.get(name)
        local = {dep: pe(out / dep)[1]} if dep else {}
        imports, exports = inspect(path, local)
        if dep:
            require(any(dll == dep for dll, _ in imports), f'{name} must import {dep}')
        if name == ref.name:
            compare('Full exports vs r34', exports, expected)
            require(imports <= baseline, f'Full added system imports: {sorted(imports-baseline)[:8]}')
            print(f'Full: {EXPORTS} named exports match r34, no new system imports')
    guest = os.environ.get('NT4_DLLS')
    if not guest:
        print('NT4_DLLS unset: actual guest DLL exports were not verified')
        return
    dlls = {p.name.lower(): p for p in Path(guest).iterdir() if p.is_file()}
    for dll in sorted({name for name, _ in used}):
        require(dll in dlls, f'Missing guest DLL {dll}')
        provided = pe(dlls[dll], guest=True)[1]
        missing = {symbol for lib, symbol in used if lib == dll} - provided
        require(not missing, f'{dll}: missing NT4 exports {sorted(missing)}')
    print(f'NT4_DLLS: verified {len(used)} named system imports against guest exports')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('gcc', 'full', 'out'):
        parser.add_argument(name, type=Path)
    parser.add_argument('--fixture', type=Path)
    args = parser.parse_args()
    try:
        audit(args.gcc, args.full, args.out, args.fixture)
    except (ValueError, OSError, struct.error) as error:
        sys.exit(str(error))
