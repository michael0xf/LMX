#!/bin/sh
# Cross-compile the translated compact loader for Linux RISC-V 64.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
here=$root/dev/k3-work/grok/ports
vendor=$root/third_party/lmx_c99_compact/vendor
lib=$root/lmx-dev/libraries
stage=${COMPACT_STAGE:-/tmp/lmx-ports/compact-stage}
out=${1:-/tmp/lmx-ports/compact-riscv}
cc=$here/riscv-cc.sh
chmod +x "$cc" "$here/riscv-cc.sh"
[ -s "$stage/embedded.c" ] || { echo "translate the compact loader first" >&2; exit 2; }
rm -rf "$out"
mkdir -p "$out"
CC="$cc" TARGET=linux LMX_CHAT=0 sh "$lib/install/https/build.sh" "$out/https"
vf="-Os -D_GNU_SOURCE -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES -I$stage -I$out/https -I$lib/install -I$lib/install/https -I$lib/crypto/include -I$lib/crypto/include/sodium -I$vendor/libsodium/src/libsodium/include -I$vendor/libsodium/src/libsodium/include/sodium -I$vendor/curl/include -I$vendor/mbedtls/include -I$vendor/miniz -DCURL_STATICLIB -DCONFIGURED=1 -DHAVE_MMAP=1 -DHAVE_MPROTECT=1 -DHAVE_MLOCK=1 -DHAVE_SYS_MMAN_H=1 -DHAVE_POSIX_MEMALIGN=1 -DHAVE_SYSCONF=1 -DHAVE_PTHREAD=1"
mkdir -p "$out/obj"
i=0
while IFS= read -r source; do
    case $source in ''|\#*) continue ;; esac
    i=$((i+1))
    "$cc" $vf -std=c99 -c -o "$out/obj/$i.o" "$vendor/$source"
done <<EOF
$(sed '/^#/d;/^$/d' "$lib/crypto/crypto.sources")
$(sed '/^#/d;/^$/d' "$lib/install/install.sources")
EOF
for source in miniz/miniz.c miniz/miniz_tinfl.c miniz/miniz_zip.c; do
    i=$((i+1))
    "$cc" $vf -std=c99 -c -o "$out/obj/$i.o" "$vendor/$source"
done
"$cc" $vf -std=c99 -c -o "$out/embedded.o" "$stage/embedded.c"
"$cc" -static -o "$out/lmx" "$out/embedded.o" "$out"/obj/*.o "$out/https/https.a" -lm
file "$out/lmx"
echo "built compact riscv $out/lmx"
