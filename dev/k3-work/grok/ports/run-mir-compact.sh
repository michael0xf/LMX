#!/bin/sh
set -eu
c2m=/home/mtk/.local/opt/mir-b1360f38/c2m
root=/mnt/c/Nyasha_Planet/LMX
ports=$root/dev/k3-work/grok/ports
stage=/tmp/lmx-ports/compact-stage
vendor=$root/third_party/lmx_c99_compact/vendor
lib=$root/lmx-dev/libraries
work=/tmp/lmx-ports/mir-compact
mkdir -p "$work"
if [ ! -s "$work/https/https.a" ]; then
    CC=gcc TARGET=linux LMX_CHAT=0 sh "$lib/install/https/build.sh" "$work/https"
fi
set --
while IFS= read -r source; do
    case $source in ''|\#*) continue ;; esac
    set -- "$@" "$vendor/$source"
done <<EOF
$(sed '/^#/d;/^$/d' "$lib/crypto/crypto.sources")
$(sed '/^#/d;/^$/d' "$lib/install/install.sources")
EOF
echo "=== MIR compact compile and run ==="
set +e
"$c2m" -w -D_GNU_SOURCE \
    -I"$stage" -I"$work/https" -I"$lib/install" -I"$lib/install/https" \
    -I"$lib/crypto/include" -I"$lib/crypto/include/sodium" \
    -I"$vendor/libsodium/src/libsodium/include" \
    -I"$vendor/libsodium/src/libsodium/include/sodium" \
    -I"$vendor/curl/include" -I"$vendor/mbedtls/include" -I"$vendor/miniz" \
    -DCURL_STATICLIB -DCONFIGURED=1 \
    "$stage/embedded.c" "$ports/mir_atomic.c" \
    "$vendor/miniz/miniz.c" "$vendor/miniz/miniz_tinfl.c" "$vendor/miniz/miniz_zip.c" \
    "$@" "$work/https/https.a" -ei >"$work/run.log" 2>"$work/run.err"
status=$?
set -e
echo "compact exit $status"
tail -30 "$work/run.err"
tail -20 "$work/run.log"
