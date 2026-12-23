#!/bin/bash
# stack_trial_build.sh (haiku, 23 December 2026, for opus): the acceptance cases named on the command line, from the C of the j156 run, built for
# Windows by the pinned win32 TinyCC with the switch -Wl,-stack=8388608 beside the win32 switches (the stack reserve of the first Thread: 8 MiB,
# as Linux and macOS give it). Each .exe gets its program text beside it (lmx.lmx). The reserve in the .exe's header is read on Windows by the runner's
# check (see README.md of this folder). Usage: stack_trial_build.sh <out folder (WSL path, not there yet)> <case> [<case> ...]
# Output: <out>/<case>/lmx.exe, lmx.lmx, build.out; one line per case with the build's exit and its last line.
set -u
OUT=$1
shift
ACC=/tmp/k3-coder-fast-j156/generations/acceptance
W32=/home/mtk/.local/opt/lmx-tcc-win32
[ -e "$OUT" ] && { echo "out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT" || exit 2
for c in "$@"; do
    d=$OUT/$c
    mkdir -p "$d" || exit 2
    ( cd "$ACC/$c/product" && timeout 300 "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" -Wl,-stack=8388608 -o "$d/lmx.exe" lmx.c ) > "$d/build.out" 2>&1
    b=$?
    cp "$ACC/$c/product/lmx.lmx" "$d/lmx.lmx" 2>/dev/null
    echo "$c build exit $b: $(grep -v '^[[:space:]]*$' "$d/build.out" | tail -n 1 | cut -c1-160)"
done
