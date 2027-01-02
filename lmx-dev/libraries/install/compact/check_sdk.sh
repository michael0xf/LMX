#!/bin/sh
# Acceptance test for an unpacked native SDK. C++ and Python are used only
# here, never to build, link or run the library or its bundled self-check.
set -eu
unset LMX_APP_DIR
[ "$#" = 1 ] || { echo 'usage: sh check_sdk.sh SDK_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
api=$(cd "$here/../../../../html/c-api" && pwd -P)
sdk=$(cd "$1" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
work=$(cd "$work" && pwd -P)
export HOME="$work/home"
unset LD_PRELOAD LD_LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_INSERT_LIBRARIES
mkdir "$HOME" "$work/C API"
cd "$work/C API"
cc=${SDK_CC:-${CC:-gcc}}
cxx=${CXX:-g++}
python=${PYTHON:-python3}
if [ -d "$sdk/bindings" ]; then
    "$python" -B "$sdk/bindings/check_abi.py"
fi
suffix=
case $(uname -s) in
    Linux) dll=liblmx.so; set -- -L. '-Wl,-rpath,$ORIGIN' -llmx ;;
    Darwin) dll=liblmx.dylib; set -- -L. -llmx ;;
    MINGW*|MSYS*|CYGWIN*)
        dll=lmx.dll
        suffix=.exe
        export USERPROFILE="$(cygpath -w "$HOME")"
        cp "$sdk/lmx.def" "$sdk/liblmx.dll.a" .
        set -- liblmx.dll.a ;;
    *) exit 2 ;;
esac
for file in lmx.h message.c actors.c example.c example.py; do
    cmp "$api/$file" "$sdk/$file"
    cp "$sdk/$file" .
done
cp "$sdk/$dll" "$sdk/check$suffix" "$sdk/lmx_loader.h" "$sdk/check.c" "$sdk/exports.txt" .
mkdir lmx
cp "$sdk/lmx/"*.py lmx/
PATH='' "./check$suffix"
"$cc" -std=c90 -pedantic-errors message.c "$@" -o "message$suffix"
PATH='' "./message$suffix" >message.out
grep -q '"name":"catalogue"' message.out
"$cc" -std=c90 -pedantic-errors actors.c "$@" -o "actors$suffix"
PATH='' "./actors$suffix" 3 >actors.out
[ "$(grep -c '^actor [012]: 7' actors.out)" = 3 ]
"$cc" -std=c90 -pedantic-errors example.c "$@" -o "c90$suffix"
"$cc" -std=c17 -pedantic-errors example.c "$@" -o "c17$suffix"
"$cxx" -std=c++98 -pedantic-errors -x c++ example.c -x none "$@" -o "cpp$suffix"
for host in c90 c17 cpp; do
    PATH='' "./$host$suffix" >"$host.out"
done
"$python" -I -S -B example.py "$PWD/$dll" >python.out
for host in c90 c17 cpp; do cmp "$host.out" python.out; done
"$python" -I -S -B - "$PWD/$dll" <<'PY'
import ctypes as C
import os
from pathlib import Path
import runpy
import sys

lib = runpy.run_path('example.py')['load'](sys.argv[1])
names = Path('exports.txt').read_text(encoding='ascii').splitlines()
assert len(names) == 36 and names == sorted(set(names)) and lib.lmx_abi() == 1
assert {'lmx_loader_check', 'lmx_loader_apply', 'lmx_loader_list', 'lmx_loader_install'} <= set(names)
for name in names:
    getattr(lib, name)
assert not lib.lmx_open(2)
data = Path('python.out').read_bytes()
ctx = lib.lmx_open(1)
assert ctx
doc = field = None
try:
    doc = lib.lmx_read(ctx, data, len(data))
    assert doc
    field = lib.lmx_get(doc, b'count')
    n = C.c_long()
    assert field and lib.lmx_as_long(field, C.byref(n)) == 0 and n.value == 1
finally:
    lib.lmx_release(field)
    lib.lmx_release(doc)
    assert lib.lmx_close(ctx) == 0

sys.path.insert(0, str(Path.cwd()))
import lmx
loader = lmx.Loader()
sdk = Path.cwd()
os.chdir(sdk.parent)
assert loader.check() == 0
assert not (sdk / 'data').exists()
assert loader.apply('list') == 0
assert (sdk / 'data/modules/modules.v2.lmx').is_file()
rows = loader.list()
assert rows and all(len(r) == 9 and '@' in r[0] and r[8] in ('0', '1') for r in rows)
try:
    loader.install(rows[0])
except lmx.ModuleError as failure:
    assert failure.diagnostic['completed'] == 0
else:
    raise AssertionError('Installation without consent was accepted')
for pair in [('a\nb', '1'), ('a', '1\rb'), ('a', '1\tb'), ('a\0', '1'), ()]:
    try:
        loader.install(pair, consent=True)
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid selection was accepted')
assert not list((sdk / 'data/modules').glob('*@*'))
assert not (sdk / 'data/modules/.busy').exists()
assert not Path('data').exists()
assert not (Path.home() / '.lmx-modules').exists()
assert not (Path.home() / 'data').exists()
os.chdir(sdk)
with lmx.Context() as c, c.read(b'count: 0\n') as document:
    document['count'] += 1
    assert document.dump_bytes() == data
PY
echo 'PASS: ABI 1, 36 exports, C90/C17/C++, ctypes and the lmx package agree, count reads back as 1.'
