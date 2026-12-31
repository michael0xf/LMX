#!/usr/bin/env bash
# Translate one program on the selected engine, then execute its translation.
set -eo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../../.."
mode=${1:?mir, wasm or rv64}
out=$(realpath -m "${2:?new work directory}")
mkdir "$out"
ulimit -s 65536
mkdir -p "$out/sample/modules" "$out/product"
echo '# probe' > "$out/sample/modules/probe.lm2"
echo 'c.puts("LMX-PROBE-233")' > "$out/sample/main.lm2"
printf '%s\n' 'recipe:' '    start: compact' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$out/sample/recipe.lm2"
sample=("$out/sample/recipe.lm2" "$out/sample" "$out/sample/main.lm2" "$out/product")
cp seed/linux/lmx.{c,lmx} "$out/"
case $mode in
    mir)
        # Use an isolated c2m next to the graph. The system copy is untouched.
        cp "$(command -v "${C2M:-c2m}")" "$out/c2m"
        cp "$out/lmx.c" "$out/c2m.c"
        cp "$out/lmx.lmx" "$out/c2m.lmx"
        ln -s "$(gcc -print-file-name=libatomic.so)" "$out/libatomic.so"
        "$out/c2m" -D_GNU_SOURCE -L"$out" -latomic "$out/c2m.c" -eg "${sample[@]}"
        cp "$out/c2m" "$out/product/lmx"
        "$out/product/lmx" -D_GNU_SOURCE -L"$out" -latomic "$out/product/lmx.c" -eg > "$out/result" ;;
    rv64)
        qemu=${QEMU_RV:-qemu-riscv64}
        for dir in "$out" "$out/product"; do
            "$here/rv64-cc.sh" -std=c99 -O1 -D_GNU_SOURCE -pthread -static "$dir/lmx.c" -o "$dir/lmx" -lm
            if [[ $dir == "$out" ]]; then
                "$qemu" "$dir/lmx" "${sample[@]}"
            else
                "$qemu" "$dir/lmx" > "$out/result"
            fi
        done ;;
    wasm)
        wasm=dev/k3-work/cloud-opus-2/wasm
        grok=dev/k3-work/grok/ports
        read -ra flags <<< "$(sed -n 's/^default\.switches=//p' seed/linux/lmx.build | tr -d '\r' | sed 's/-pthread//g')"
        mkdir "$out/files"
        for dir in "$out" "$out/product"; do
            "${ZIG_WASM:-zig}" cc -target wasm32-wasi -O1 "${flags[@]}" \
                -include "$grok/wasi_compat.h" -D_WASI_EMULATED_MMAN -D_WASI_EMULATED_SIGNAL \
                -D_WASI_EMULATED_PROCESS_CLOCKS -Dpthread_getattr_np=lmx_pthread_getattr_np \
                -Dpthread_create=lmx_pthread_create -Dpthread_cond_timedwait=lmx_pthread_cond_timedwait \
                -Wno-everything -Werror=implicit-function-declaration -mexception-handling \
                -mllvm -wasm-enable-sjlj -mllvm -wasm-use-legacy-eh=true \
                "$dir/lmx.c" "$wasm/system.c" "$grok/wasi_stubs.c" "$wasm/tag.s" \
                -o "$dir/lmx.wasm" -lwasi-emulated-mman -lwasi-emulated-signal \
                -lwasi-emulated-process-clocks -Wl,--stack,8388608
            run=(node --stack-size=60000 "$wasm/node.mjs" "$dir/lmx.wasm" "$dir/lmx.lmx")
            if [[ $dir == "$out" ]]; then
                "${run[@]}" "$out/product" "/lmx.c=$dir/lmx.c" "/sample=$out/sample" -- \
                    /sample/recipe.lm2 /sample /sample/main.lm2 /out
            else
                "${run[@]}" "$out/files" -- > "$out/result"
            fi
        done ;;
    *) echo 'Use mir, rv64 or wasm' >&2; exit 2 ;;
esac
grep -Fx 'LMX-PROBE-233' "$out/result"
