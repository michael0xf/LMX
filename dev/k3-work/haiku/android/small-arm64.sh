#!/bin/sh
# small-arm64.sh (haiku, 28 December 2026; opus: three small rows before the big tool: return3_alone (no letter, no Array), letter_graph (a small
# actor with a letter), array_flat_six (an Array). Each is translated here by k3-tool (its text beside it, LMX_KEEP=1); its product C is compiled for
# arm64 by the NDK (-O1, static); the product's text, if it has one, is put beside the binary under the binary's name with .lmx; then it runs under
# qemu-aarch64 with a bound of 60 s. Through the WSL room only.
J=/tmp/k3-coder-haiku-android
O=/tmp/k3-coder-haiku-arm64
T=/tmp/k3-haiku-deep33/tree
K3=/home/mtk/k3-tool/lmx
NDK=/home/mtk/.local/opt/android-ndk
CC=$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android21-clang
Q=/home/mtk/.local/opt/qemu/usr/bin/qemu-aarch64-static
ROWS="return3_alone letter_graph array_flat_six"
test -x "$K3" && test -f /home/mtk/k3-tool/lmx.lmx || { echo "no k3-tool with its text"; exit 2; }
test -x "$CC" || { echo "no NDK clang"; exit 2; }
test -x "$Q" || { echo "no qemu"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
rm -rf "$O" "$O.log"
mkdir -p "$(dirname "$O")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
LMX_KEEP=1 LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$K3" "$O" --jobs 1 --list $ROWS > "$O.log" 2>&1
echo "k3-tool acceptance of the three rows: exit $? in $(( $(date +%s) - s )) s"
cut -c1-200 "$O/results.tsv" 2>/dev/null
for r in $ROWS; do
    p=$O/$r/product
    echo "== $r: products $(ls "$p" 2>/dev/null | tr '\n' ' ')"
    d=$J/arm64/$r
    rm -rf "$d"; mkdir -p "$d" || continue
    if [ ! -f "$p/lmx.c" ]; then echo "$r: no product C"; continue; fi
    cp "$p/lmx.c" "$d/prog.c"
    "$CC" -O1 -static -pthread -o "$d/prog" "$d/prog.c" -lm > "$d/cc.err" 2>&1
    echo "$r arm64 compile exit $?; error lines $(grep -c 'error' "$d/cc.err"); warning lines $(grep -c 'warning' "$d/cc.err")"
    if [ -f "$p/lmx.lmx" ]; then cp "$p/lmx.lmx" "$d/prog.lmx"; echo "$r: text beside it $(stat -c %s "$d/prog.lmx") bytes"; fi
    if [ -x "$d/prog" ]; then
        s=$(date +%s)
        timeout 60 "$Q" "$d/prog" > "$d/run.out" 2> "$d/run.err" < /dev/null
        echo "$r under qemu: exit $? in $(( $(date +%s) - s )) s; stdout $(wc -c < "$d/run.out") bytes; stderr $(wc -c < "$d/run.err") bytes"
        head -c 200 "$d/run.err" | tr -d '\r'
    fi
done
echo "small arm64 done $(date '+%H:%M:%S')"
