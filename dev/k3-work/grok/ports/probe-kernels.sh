#!/bin/sh
# First kernel probes for RISC-V, WASM and MIR. Outputs stay in /tmp.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
zig15=/home/mtk/.local/opt/zig-0.15.2/zig
zig17=/home/mtk/.local/opt/zig-0.17.1/zig
qemu=/home/mtk/.local/opt/qemu/usr/bin/qemu-riscv64-static
node=/home/mtk/.local/opt/lmx-pages-node/node-v20.19.6-linux-x64/bin/node
c2m=/home/mtk/.local/opt/mir-b1360f38/c2m
seed=$root/seed/linux
work=/tmp/lmx-ports
mkdir -p "$work/riscv" "$work/wasm" "$work/mir" "$work/host"

echo "=== host seed ==="
if [ ! -x "$work/host/lmx" ]; then
    gcc -std=c99 -pthread -D_GNU_SOURCE -Wimplicit-function-declaration \
        "$seed/lmx.c" -o "$work/host/lmx" -latomic -lm
fi
cp "$seed/lmx.lmx" "$work/host/lmx.lmx"
"$work/host/lmx" 2>&1 | head -3 || true

echo "=== RISC-V seed ==="
"$zig15" cc -target riscv64-linux-musl -static -std=c99 -pthread -D_GNU_SOURCE \
    -mcpu=baseline_rv64+m+a+f+d+c+zicsr+zifencei -mabi=lp64d \
    "$seed/lmx.c" -o "$work/riscv/lmx" -lm
cp "$seed/lmx.lmx" "$work/riscv/lmx.lmx"
file "$work/riscv/lmx"
"$qemu" "$work/riscv/lmx" 2>&1 | head -5 || true

echo "=== WASM seed ==="
ZIG=$zig17 sh "$root/dev/k3-work/cloud-opus-2/wasm/build.sh" "$seed" "$work/wasm/lmx.wasm"
ls -l "$work/wasm/lmx.wasm"
mkdir -p "$work/wasm/out"
cp "$seed/lmx.lmx" "$work/wasm/lmx.lmx"
cp "$seed/lmx.c" "$work/wasm/lmx.c"
"$node" "$root/dev/k3-work/cloud-opus-2/wasm/node.mjs" \
    "$work/wasm/lmx.wasm" "$work/wasm/lmx.lmx" "$work/wasm/out" -- 2>&1 | tail -20 || true

echo "=== MIR c2m ==="
if [ ! -x "$c2m" ]; then
    src=$work/mir-b1360f38e4e041b3f79a34e4ddee965214b5eace
    make -C "$src" -j2
    mkdir -p /home/mtk/.local/opt/mir-b1360f38
    cp "$src/c2m" "$c2m"
fi
"$c2m" -h 2>&1 | head -8 || true
printf '%s\n' '#include <stdio.h>' 'int main(void){puts("mir-ok");return 42;}' > "$work/mir/hello.c"
"$c2m" "$work/mir/hello.c" -ei; echo "hello interpreter exit $?"
"$c2m" -c "$seed/lmx.c" -o "$work/mir/lmx.bmir" 2>"$work/mir/seed.err" && echo MIR_SEED_OK || {
    echo MIR_SEED_FAIL
    tail -40 "$work/mir/seed.err"
}
echo PROBES_DONE
