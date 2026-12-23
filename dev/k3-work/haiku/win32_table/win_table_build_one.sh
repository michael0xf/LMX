#!/bin/bash
# win_table_build_one.sh (haiku, 23 December 2026, for opus): one case of the acceptance table for Windows. The C of the product of the
# j156 acceptance run (ACC/<case>/product/lmx.c) is built by the pinned win32 TinyCC (the flags of win32_case.sh) into OUT/<case>/lmx.exe, and
# the program text beside it (lmx.lmx, the product's text) is copied beside the .exe under the same base name. A case whose C is missing is
# NO-PRODUCT, a case whose C does not build is BUILD-FAILED: the table decides what that means.
# Usage: ACC=<j156 acceptance folder> OUT=<out folder> win_table_build_one.sh <case> <expected>
# Prints one tab-separated line: case, BUILT | BUILD-FAILED | NO-PRODUCT | NO-TEXT, the expectation of the table, the first line of the compiler's words.
set -u
name=$1
expected=$2
W32=/home/mtk/.local/opt/lmx-tcc-win32
d=$OUT/$name
src=$ACC/$name/product
mkdir -p "$d" || { printf '%s\tBUILD-FAILED\t%s\tno folder\n' "$name" "$expected"; exit 0; }
# one build at a time per free memory: at least 1500 MiB of the WSL machine free before a compile starts
while [ "$(awk '/^MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt 1500 ]; do sleep 2; done
if [ ! -f "$src/lmx.c" ]; then printf '%s\tNO-PRODUCT\t%s\t\n' "$name" "$expected"; exit 0; fi
( cd "$src" && timeout 300 "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" -o "$d/lmx.exe" lmx.c ) > "$d/build.out" 2>&1
b=$?
if [ "$b" != 0 ]; then
    printf '%s\tBUILD-FAILED\t%s\t%s\n' "$name" "$expected" "$(grep -m1 -v '^[[:space:]]*$' "$d/build.out" | tr -d '\r' | cut -c1-200)"
    exit 0
fi
if ! cp "$src/lmx.lmx" "$d/lmx.lmx"; then printf '%s\tNO-TEXT\t%s\t\n' "$name" "$expected"; exit 0; fi
printf '%s\tBUILT\t%s\t\n' "$name" "$expected"
