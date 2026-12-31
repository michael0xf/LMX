#!/bin/sh
# Continue WASM and MIR kernel probes after the first WASI compile stop.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
zig17=/home/mtk/.local/opt/zig-0.17.1/zig
node=/home/mtk/.local/opt/lmx-pages-node/node-v20.19.6-linux-x64/bin/node
c2m=/home/mtk/.local/opt/mir-b1360f38/c2m
seed=$root/seed/linux
work=/tmp/lmx-ports
mkdir -p "$work/wasm" "$work/mir"

echo "=== WASM seed with WASI emulation ==="
row=$seed/lmx.build
switches=$(sed -n 's/^default\.switches=//p' "$row" | tr -d '\r' | sed 's/-pthread//')
# Drop -Werror so the remaining POSIX gaps can be listed in one compile.
switches=$(printf '%s' "$switches" | sed 's/-Werror//g;s/-Wimplicit-function-declaration//g')
set +e
# shellcheck disable=SC2086
"$zig17" cc -target wasm32-wasi -O1 $switches \
    -D_WASI_EMULATED_MMAN -D_WASI_EMULATED_SIGNAL -D_WASI_EMULATED_PROCESS_CLOCKS \
    -Dpthread_getattr_np=lmx_pthread_getattr_np -Dpthread_create=lmx_pthread_create \
    -Dpthread_cond_timedwait=lmx_pthread_cond_timedwait \
    -Wno-everything -mexception-handling -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=true \
    "$seed/lmx.c" "$root/dev/k3-work/cloud-opus-2/wasm/system.c" \
    "$root/dev/k3-work/cloud-opus-2/wasm/tag.s" \
    -o "$work/wasm/lmx.wasm" -lwasi-emulated-mman -lwasi-emulated-signal \
    -lwasi-emulated-process-clocks -Wl,--stack,8388608 \
    >"$work/wasm/build.log" 2>&1
wasm_status=$?
set -e
echo "wasm compile status $wasm_status"
tail -60 "$work/wasm/build.log"
if [ "$wasm_status" = 0 ]; then
    ls -l "$work/wasm/lmx.wasm"
    mkdir -p "$work/wasm/out"
    "$node" "$root/dev/k3-work/cloud-opus-2/wasm/node.mjs" \
        "$work/wasm/lmx.wasm" "$seed/lmx.lmx" "$work/wasm/out" -- 2>&1 | tail -20 || true
fi

echo "=== MIR c2m ==="
if [ ! -x "$c2m" ]; then
    src=$work/mir-b1360f38e4e041b3f79a34e4ddee965214b5eace
    make -C "$src" -j2
    mkdir -p /home/mtk/.local/opt/mir-b1360f38
    cp "$src/c2m" "$c2m"
fi
"$c2m" -h 2>&1 | head -8 || true
printf '%s\n' '#include <stdio.h>' 'int main(void){puts("mir-ok");return 42;}' > "$work/mir/hello.c"
set +e
"$c2m" "$work/mir/hello.c" -ei
echo "hello interpreter exit $?"
"$c2m" -c -D_GNU_SOURCE "$seed/lmx.c" -o "$work/mir/lmx.bmir" >"$work/mir/seed.log" 2>&1
mir_status=$?
set -e
echo "mir seed status $mir_status"
tail -40 "$work/mir/seed.log"
echo PROBES_DONE
