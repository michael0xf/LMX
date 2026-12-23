#!/bin/sh
# run_case.sh (haiku's helper for the hexadecimal reader, 23 December 2026): one program, translated by the j156 tool, built for
# Linux (the pinned TinyCC with the flags of lmx.build and of the acceptance) and for Windows (the pinned win32 TinyCC), and run
# on Linux here. The Windows .exe, with its text beside it, is run on Windows by run_win.ps1.
#   run_case.sh <tag> <case> <program .lm2> <group> <method>
# The tree is /tmp/k3-hexfloat-<tag>/tree: the kernel-3 and tools/lmx_dev of one commit, with the kernel's memory.lm2 replaced.
# Scratch files live under /tmp/k3-hexfloat-<tag>/<case>; nothing else is written. One translation at a time (1500 MiB free first).
set -u
tag=$1
name=$2
file=$3
group=$4
method=$5
T=/tmp/k3-hexfloat-$tag
TREE=$T/tree
D=$T/$name
TOOL=/tmp/k3-coder-fast-j156/generations/b/3/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W32=/home/mtk/.local/opt/lmx-tcc-win32
entry="$group\\$method"
rm -rf "$D"
mkdir -p "$D/src" "$D/product" "$D/exe" "$D/built" || exit 2
while [ "$(awk '/^MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt 1500 ]; do sleep 5; done
if ! sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$D/src" "$file" "$entry" > "$D/prep.out" 2>&1; then
    echo "$name PREPARE refused: $(grep -v '^[[:space:]]*$' "$D/prep.out" | head -n 2 | tr '\n' ' ' | cut -c1-300)"
    exit 1
fi
( cd "$D/product" && ulimit -v $((1212 * 1024)) && exec timeout 900 "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$D/product" ) > "$D/tool.out" 2> "$D/tool.err"
te=$?
if [ "$te" != 0 ] || [ ! -f "$D/product/lmx.c" ]; then
    echo "$name TRANSLATE refused, exit $te: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 2 | tr '\n' ' ' | cut -c1-300)"
    exit 1
fi
echo "$name TRANSLATED ($(wc -c < "$D/product/lmx.c") bytes of C)"
( cd "$D/product" && ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$D/product/lmx" lmx.c "$ATOMIC" ) > "$D/compile.out" 2>&1
lb=$?
if [ "$lb" != 0 ]; then
    echo "$name LINUX BUILD exit $lb: $(grep -v '^[[:space:]]*$' "$D/compile.out" | head -n 2 | tr '\n' ' ' | cut -c1-300)"
    exit 1
fi
MODULES=$(cd "$TREE" && ls lmx-dev/kernel-3/kernel/*.lm2 | tr '\n' ';' | sed 's/;$//')
( cd "$TREE" && ulimit -v $((1212 * 1024)) && exec env LMX_KERNEL_TEST_ROOT="$TREE" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_CASE="$name" LMX_KERNEL_TEST_OUT="$D/built" timeout 120 "$D/product/lmx" ) > "$D/run.out" 2> "$D/run.err"
rl=$?
echo "$name LINUX RUN exit $rl; last line: $(grep -v '^[[:space:]]*$' "$D/run.out" | tail -n 1 | cut -c1-160)"
( cd "$D/product" && exec "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" -Wimplicit-function-declaration -Werror -o "$D/exe/lmx.exe" lmx.c ) > "$D/build_win.out" 2>&1
wb=$?
if [ "$wb" != 0 ]; then
    echo "$name WIN32 BUILD exit $wb: $(grep -v '^[[:space:]]*$' "$D/build_win.out" | head -n 2 | tr '\n' ' ' | cut -c1-300)"
    exit 1
fi
cp "$D/product/lmx.lmx" "$D/exe/lmx.lmx" || exit 2
echo "$name WIN32 BUILT: $D/exe/lmx.exe and lmx.lmx"
