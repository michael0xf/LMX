#!/usr/bin/env bash
# Reuse the native build's complete source, feature and dependency lists.
# Compile vendor libraries as PIC. Split only its final link into .so and MIR.
set -euo pipefail
if [[ " $* " != *"/lmx_commander "* ]]; then exec gcc -fPIC "$@"; fi
here=$(cd "$(dirname "$0")" && pwd -P)
vendor=$MIR_ROOT/third_party/lmx_c99_compact/vendor
native=$MIR_ROOT/docs/com.mtk.map/lmx_commander/native
headers=()
libs=()
sdl=
while (( $# )); do
    case "$1" in
        -o) shift; launcher=$1; shift; continue ;;
        */product/lmx.c|*/gui/launch.c) shift; continue ;;
        */gui/port_sdl.c) sdl=$1; shift; continue ;;
        -D__builtin_unreachable*) ;; # GCC-only function-like macro
        -I*|-D*|-U*) headers+=("$1") ;;
        */https.a)
            libs+=(-Wl,--whole-archive "$1" -Wl,--no-whole-archive)
            shift; continue ;;
    esac
    libs+=("$1")
    shift
done
stage=$(dirname "$launcher")
out=$(dirname "$stage")
inc=$stage/mir
mkdir "$inc"
python3 -B "$here/prepare.py" "$stage/product/lmx.c" "$vendor" "$native" "$inc"

# c2m resolves each external symbol by dlsym. The MIR objects use
# libatomic directly and call the bundled SQLite through sqlite3.h.
gcc -fPIC -shared -Wl,-z,defs -Wl,--no-as-needed -o "$out/liblmxlibraries.so" \
    "$here/bridge.c" "$vendor/sqlite3/lmx_sqlite3.c" "${libs[@]}" -latomic
compiler=("$out/c2m" -w -I"$inc" "${headers[@]}")
"${compiler[@]}" -c -o "$out/commander.bmir" "$here/entry.c"
if [[ -n $sdl ]]; then
    # The event harness replaces only the GUI port during the test.
    compiler+=(-Dvterm_unicode_width=nc_mir_width)
    "${compiler[@]}" -c -o "$out/sdl.bmir" "$sdl"
    "${compiler[@]}" -DNC_SDL_TEST -c -o "$MIR_TEST_PORT" "$sdl"
fi
install -m 755 "$here/launch.sh" "$launcher"
