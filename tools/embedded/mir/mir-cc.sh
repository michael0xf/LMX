#!/usr/bin/env bash
# Reuse the native build's complete source, feature and dependency lists.
# Compile vendor libraries as PIC. Split only its final link into .so and MIR.
set -euo pipefail
# The audio editor already includes miniaudio with the shared device and codec
# configuration. Build its implementation here for GCC and leave the API to MIR.
if [[ " $* " == *"/audio_edit/port_audio_edit.c "* && " $* " == *" -DNC_AUDIO "* ]]; then
    exec "$MUSL_CC" -fPIC -DMINIAUDIO_IMPLEMENTATION "$@"
fi
if [[ " $* " != *"/lmx_commander "* ]]; then exec "$MUSL_CC" -fPIC "$@"; fi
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
        -latomic|*/libatomic.so|*/libatomic.so.*) shift; continue ;;
        */https.a|*/liblmx_server_clients.a)
            # Public entry points referenced from MIR are not in GCC's link
            # graph. Keep both adapters, then use normal archive resolution.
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
# atomic entry points that the linker cannot see in the native objects.
# Pull only these functions, excluding unrelated 16-byte GNU IFUNCs.
atomics=()
while read -r name; do
    atomics+=("-Wl,--require-defined=$name")
done < <(grep -Eo '__atomic_[[:alnum:]_]+' "$inc/lmx.c" | sort -u)
"$MUSL_CC" -fPIC -shared -Wl,-z,defs -Wl,--no-as-needed -o "$out/liblmxlibraries.so" \
    "$here/bridge.c" "$vendor/sqlite3/lmx_sqlite3.c" "${libs[@]}" \
    "${atomics[@]}" "$("$MUSL_CC" -print-file-name=libatomic.a)"
# Both compilation and execution use the same loader as the staged target.
compiler=("$out/ld-musl-x86_64.so.1" --library-path "$out" "$out/c2m"
          -w -I"$inc" -I"$MUSL_INCLUDE" -I"$MIR_KERNEL" "${headers[@]}")
"${compiler[@]}" -c -o "$out/commander.bmir" "$here/entry.c"
if [[ -n $sdl ]]; then
    # The event harness replaces only the GUI port during the test.
    compiler+=(-Dvterm_unicode_width=nc_mir_width)
    "${compiler[@]}" -c -o "$out/sdl.bmir" "$sdl"
    "${compiler[@]}" -DNC_SDL_TEST -c -o "$MIR_TEST_PORT" "$sdl"
fi
"$MUSL_CC" -std=c99 -Os -static -s -DLMX_MIR \
    "$MIR_ROOT/docs/com.mtk.map/http/network/kit/window-musl.c" -o "$launcher"
