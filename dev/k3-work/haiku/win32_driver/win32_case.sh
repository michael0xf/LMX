#!/bin/bash
# win32_case.sh (haiku, 23 December 2026; the design is DESIGN.md beside it): one case of the acceptance table for Windows, without a
# Windows build of the kernel. In WSL: the case prepared and translated by the tree's translator (as the Linux acceptance does), the C of
# the product built by the pinned win32 TinyCC (the flags of tools/lmx_dev/win32_check.sh), the program text copied beside the .exe as
# <name>.lmx (the binary's name without .exe, as the program looks for it), and the case's test file copied beside the .exe. The .exe is run on Windows by win32_run.ps1.
# Usage: win32_case.sh <tree root (lmx-dev/kernel-3 and tools/lmx_dev)> <translator (with its .lmx beside it)> <out folder> <case name> <program .lm2> <entry> [test file]
# Prints one line: TRANSLATE refused (the translator's words), PREPARE refused, WIN32 BUILD exit, or TRANSLATE 0, WIN32 BUILD 0 with the .exe folder.
set -u
ROOT=$1
TOOL=$2
OUT=$3
NAME=$4
SRC=$5
ENTRY=$6
TESTF=${7:-}
K3=$ROOT/lmx-dev/kernel-3
W32=/home/mtk/.local/opt/lmx-tcc-win32
D=$OUT/$NAME
rm -rf "$D"
mkdir -p "$D/src/product" "$D/exe"
if ! sh "$ROOT/tools/lmx_dev/prepare_case.sh" "$K3" "$D/src" "$SRC" "$ENTRY" > "$D/prep.out" 2>&1; then
    echo "$NAME PREPARE refused: $(head -n 1 "$D/prep.out" | cut -c1-200)"
    exit 0
fi
( cd "$D/src" && ulimit -v $((1212 * 1024)) && timeout 900 "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$D/src/product" ) > "$D/tool.out" 2> "$D/tool.err"
TE=$?
if [ "$TE" -ne 0 ]; then
    echo "$NAME TRANSLATE exit $TE: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 2 | tr '\n' ' ' | cut -c1-240)"
    exit 0
fi
( cd "$D/src/product" && "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" -o "$D/exe/$NAME.exe" lmx.c ) > "$D/build.out" 2>&1
BE=$?
if [ "$BE" -ne 0 ]; then
    echo "$NAME TRANSLATE 0, WIN32 BUILD exit $BE: $(head -n 2 "$D/build.out" | tr '\n' ' ' | cut -c1-240)"
    exit 0
fi
cp "$D/src/product/lmx.lmx" "$D/exe/$NAME.lmx"
if [ -n "$TESTF" ] && [ -f "$TESTF" ]; then
    mkdir -p "$D/exe/lmx-dev/kernel-3/tests"
    cp "$TESTF" "$D/exe/lmx-dev/kernel-3/tests/"
fi
echo "$NAME TRANSLATE 0, WIN32 BUILD 0 [$D/exe]"
