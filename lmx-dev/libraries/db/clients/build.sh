#!/bin/sh
# Only the final link flags go to stdout. Build the vendored clients with
# the native toolchain even when the generated application uses TinyCC.
set -eu
if [ "${LMX_DB_TARGET:-}" = android ]; then
    # The terminal and Activity use the same NDK client ABI. Include the
    # C++ runtime directly so the executable's RUNPATH locates both files.
    full=${LMX_ANDROID_FULL:?set the Android ABI directory}
    case "$full" in *" "*) echo "Database library paths must not contain spaces" >&2; exit 2 ;; esac
    test -s "$full/liblmx_full.so"
    test -s "$full/libc++_shared.so"
    printf '%s\n' "-L$full -llmx_full -Wl,--no-as-needed -lc++_shared -Wl,--as-needed" \
        '-Wl,-rpath,$ORIGIN/abi/full'
    exit 0
fi
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
dest=${LMX_DB_BUILD:-"$root/build/db-clients-$(uname -s)-$(uname -m)"}
mkdir -p "$dest"
out=$(cd "$dest" && pwd)
case "$here$out" in *" "*) echo "Database library paths must not contain spaces" >&2; exit 2 ;; esac
if command -v flock >/dev/null; then
    exec 9>"$out/.lock"
    flock 9
fi
unset CFLAGS CPPFLAGS LDFLAGS LIBS
if [ "${LMX_DB_TARGET:-}" = win ]; then
    exec sh "$here/win/build.sh" "$out"
fi
export CC=${LMX_DB_CC:-cc}
export LMX_DB_JOBS=${LMX_DB_JOBS:-2}
set --
if [ ! -f "$out/CMakeCache.txt" ] && command -v ninja >/dev/null; then set -- -G Ninja; fi
# Reset an earlier override when reusing this build directory.
if [ -n "${LMX_DB_CARES:-}" ]; then
    set -- "$@" -DLMX_DB_CARES:BOOL="$LMX_DB_CARES"
else
    set -- "$@" -ULMX_DB_CARES
fi
cmake -S "$here" -B "$out" "$@" -DCMAKE_BUILD_TYPE=Release >&2
cmake --build "$out" --target lmx_server_clients --parallel "$LMX_DB_JOBS" >&2
cat "$out/libs"
