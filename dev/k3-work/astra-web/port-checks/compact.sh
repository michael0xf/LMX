#!/usr/bin/env bash
# Reproduce Grok's RV64 loader and the hybrid MIR experiment. No release output.
set -eo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../../.."
mode=${1:?mir or rv64}
out=$(realpath -m "${2:?new work directory}")
case "$mode" in mir|rv64) ;; *) exit 2 ;; esac
mkdir "$out"
ulimit -s 65536
tool=$(realpath "${TOOL:?set TOOL to the host LMX tool}")
stage="$out/stage"
TOOL="$tool" sh docs/com.mtk.map/lmx_commander/native/android/translate-loader.sh "$stage"
lib=$PWD/lmx-dev/libraries
vendor=$PWD/third_party/lmx_c99_compact/vendor
if [[ $mode == mir ]]; then
    c2m=$(command -v "${C2M:-c2m}")
    cc=$out/pic
    printf '%s\n' '#!/bin/sh' 'exec gcc -fPIC "$@"' > "$cc"
    chmod +x "$cc"
else
    cc=$here/rv64-cc.sh
fi
CC="$cc" TARGET=linux LMX_CHAT=0 sh "$lib/install/https/build.sh" "$out/https"
flags=(-D_GNU_SOURCE -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES
       -I"$stage" -I"$out/https" -I"$lib/install" -I"$lib/install/https"
       -I"$lib/crypto/include" -I"$lib/crypto/include/sodium"
       -I"$vendor/libsodium/src/libsodium/include" -I"$vendor/libsodium/src/libsodium/include/sodium"
       -I"$vendor/curl/include" -I"$vendor/mbedtls/include" -I"$vendor/miniz"
       -DCURL_STATICLIB -DCONFIGURED=1 -DHAVE_MMAP=1 -DHAVE_MPROTECT=1 -DHAVE_MLOCK=1
       -DHAVE_SYS_MMAN_H=1 -DHAVE_POSIX_MEMALIGN=1 -DHAVE_SYSCONF=1 -DHAVE_PTHREAD=1)
mkdir "$out/obj"
i=0
while IFS= read -r src; do
    case "$src" in ''|'#'*) continue ;; esac
    i=$((i+1))
    "$cc" -Os "${flags[@]}" -std=c99 -c -o "$out/obj/$i.o" "$vendor/$src"
done < <(cat "$lib/crypto/crypto.sources" "$lib/install/install.sources"; printf '\n%s\n' miniz/miniz{,_tinfl,_zip}.c)
if [[ $mode == mir ]]; then
    # c2m takes C inputs, not static archives. Use the host ABI and real atomics.
    gcc -shared -Wl,-z,defs -o "$out/liblmxlibraries.so" "$out"/obj/*.o \
        -Wl,--whole-archive "$out/https/https.a" -Wl,--no-whole-archive -lm -pthread
    ln -s "$(gcc -print-file-name=libatomic.so)" "$out/libatomic.so"
    "$c2m" -w "${flags[@]}" -L"$out" -latomic -llmxlibraries "$stage/embedded.c" -ei check
else
    "$cc" -Os "${flags[@]}" -std=c99 -c -o "$out/embedded.o" "$stage/embedded.c"
    "$cc" -static -o "$out/lmx" "$out/embedded.o" "$out"/obj/*.o "$out/https/https.a" -lm
    "${QEMU_RV:-qemu-riscv64}" "$out/lmx" check
    "${QEMU_RV:-qemu-riscv64}" "$out/lmx" install list
fi
