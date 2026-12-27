#!/bin/sh
# Run on the target after build.sh. The host links only the module, not SQLite.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh check.sh OUTPUT_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../.." && pwd -P)
out=$(cd "$1" && pwd -P)
cc=${CC:-gcc}
. "$root/docs/com.mtk.map/http/network/kit/release-gcc.sh"
require_release_gcc "$cc"
LMX_GENERATED_C="$out/lmx_sqlite.c" "${PYTHON:-python3}" -B "$here/test_generate.py" -v
suffix=
case $(uname -s) in
    Linux)
        set -- "$out/lmx_sqlite.so" '-Wl,-rpath,$ORIGIN'
        [ "$(nm -D --defined-only -P "$1" | awk '{print $1}')" = lmx_module_v1 ] ;;
    Darwin) set -- "$out/lmx_sqlite.dylib" ;;
    MINGW*|MSYS*|CYGWIN*) set -- "$out/lmx_sqlite.dll"; suffix=.exe ;;
    *) exit 2 ;;
esac
"$cc" -std=c99 -pedantic-errors -I"$here" -I"$root/html/c-api" \
    -I"$root/third_party/lmx_c99_compact/vendor/sqlite3" \
    "$here/check.c" "$@" -o "$out/check$suffix"
"$out/check$suffix"
