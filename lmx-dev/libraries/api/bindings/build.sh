#!/bin/sh
# Build an optional module from the pinned SQLite source and LMX registry.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh build.sh OUTPUT_DIRECTORY' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../../.." && pwd -P)
sqlite="$root/third_party/lmx_c99_compact/vendor/sqlite3"
cc=${CC:-gcc}
. "$root/docs/com.mtk.map/http/network/kit/release-gcc.sh"
require_release_gcc "$cc"
mkdir -p "$1"
out=$(cd "$1" && pwd -P)
case $("$cc" -dumpmachine) in
    *linux*)
        module=lmx_sqlite.so
        set -- -shared -fPIC -Wl,-z,defs,--gc-sections,-soname,"$module" ;;
    *darwin*)
        module=lmx_sqlite.dylib
        set -- -dynamiclib -Wl,-dead_strip,-install_name,@loader_path/"$module" ;;
    *mingw*)
        module=lmx_sqlite.dll
        set -- -shared -Wl,--gc-sections,--exclude-all-symbols ;;
    *) echo 'Unsupported GCC target' >&2; exit 2 ;;
esac
"${PYTHON:-python3}" -B "$here/generate.py" "$here/sqlite3.json" >"$out/lmx_sqlite.c"
"$cc" -std=c99 -Os -ffunction-sections -fdata-sections -fvisibility=hidden \
    -Werror=incompatible-pointer-types -Werror=implicit-function-declaration \
    -I"$here" -I"$root/html/c-api" -I"$sqlite" -DLMX_MODULE_BUILD \
    "$@" "$out/lmx_sqlite.c" "$sqlite/lmx_sqlite3.c" -o "$out/$module"
printf '%s\n' "$out/$module"
