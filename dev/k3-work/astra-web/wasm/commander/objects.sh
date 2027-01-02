#!/bin/sh
# Compile the generated Commander code, including the real inlined ports.
# This produces relocatable objects for the platform link, not runnable modules.
set -eu
[ "$#" = 1 ] || { echo "usage: ZIG=zig sh objects.sh WASI_STAGE" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../.." && pwd)
stage=$(cd "$1" && pwd)
ulimit -s 65536
native=$root/docs/com.mtk.map/lmx_commander/native
vendor=$root/third_party/lmx_c99_compact/vendor
lib=$root/lmx-dev/libraries
sh "$here/services.sh" "$stage"
sh "$here/media.sh" "$stage"
for view in terminal window; do
    dir=$stage/$view
    grep -Fqx 'NcDbCommand.app\run()' "$dir/src/program.lm2"
    test -s "$dir/product/lmx.lmx"
    test -s "$dir/product/lmx.rows"
    # The bundled compact Tool can reproduce the full graph but omits
    # native thunks. Compile the host Tool's C for wasm32, never the empty
    # dispatch table (which breaks c.puts and other interpreted calls).
    source=$stage/../native/$view/product
    cmp "$source/lmx.lmx" "$dir/product/lmx.lmx"
    grep -Eq 'lm_program_c_rows\[[1-9][0-9]+\]' "$source/lmx.c"
    python3 -B "$here/posix/debugger.py" "$source/lmx.c" "$dir/product/commander.c"
    sh "$lib/install/https/ca.sh" "$dir"
    set -- -I"$here/include" -I"$here/tty" -I"$dir" -I"$native" -I"$native/tables" \
        -I"$native/panels" -I"$native/audio" -I"$native/gui" -I"$lib/crypto/include" \
        -I"$lib/install" -I"$lib/install/https" -I"$lib/db" -I"$lib/db/clients" \
        -I"$root/docs/com.mtk.map/http/app" -I"$vendor/../extensions/xlsxio/adapters"
    for name in libsodium/src/libsodium/include/sodium quirc/lib qrcodegen/c xxhash miniz \
        sqlite3 stb libvterm/include decnumber cjson curl/include mbedtls/include \
        libssh2/include zlib kissfft llhttp/include geodesic/src libsodium/src/libsodium/include \
        utf8 expat/lib expat xlsxio/include dyad/src md4c/src jsmn miniaudio sdl3/include; do
        set -- "$@" "-I$vendor/$name"
    done
    if [ "$view" = window ]; then
        set -- -I"$here/gui" "$@" -DNC_GUI -DNC_AUDIO -DNC_PHOTO_WEBP
        if [ "${NC_SDL_CHECK:-0}" = 1 ]; then set -- "$@" -DNC_SDL_TEST; fi
    else
        set -- "$@" -DNC_TERM_KEYBOARD
    fi
    # Read Tool's normal switches, excluding OS threads on the WASI target.
    for switch in $(sed -n 's/^default.switches=//p' "$root/seed/linux/lmx.build"); do
        case "$switch" in -pthread) ;; *) set -- "$@" "$switch";; esac
    done
    for name in pthread_getattr_np pthread_create pthread_cond_timedwait; do
        set -- "$@" "-D$name=lmx_$name"
    done
    echo "Compiling $view Commander for wasm32-wasi"
    "${ZIG:-zig}" cc -target wasm32-wasi -mexception-handling -mllvm -wasm-enable-sjlj \
        -mllvm -wasm-use-legacy-eh=true -std=gnu99 "${OPT:--O1}" -g0 -fno-lto -fno-sanitize=undefined \
        -include "$here/include/host.h" -include "$here/posix/port.h" -include "$here/network/redirect.h" "$@" -Wno-everything -Werror=implicit-function-declaration \
        -D_WASI_EMULATED_MMAN -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_GETPID \
        -D_WASI_EMULATED_PROCESS_CLOCKS -DLMX_NAV_SERVERS -DDECNUMDIGITS=34 \
        -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES -Dkiss_fft_scalar=double \
        -DBUILD_XLSXIO_STATIC -DXML_STATIC -DLIBSSH2_STATIC \
        -c "$dir/product/commander.c" -o "$dir/product/commander.o"
done
