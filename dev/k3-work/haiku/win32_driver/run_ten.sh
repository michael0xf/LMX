#!/bin/bash
# run_ten.sh (haiku, 23 December 2026; the design is DESIGN.md): the ten trial cases of ten_cases.tsv, one after another: win32_case.sh in
# WSL (prepare, translate, build for win32), then win32_run.ps1 on Windows for each .exe that was built (one minute at most each).
# Usage: run_ten.sh <tree root> <translator (with its .lmx beside it)> <out folder (WSL)> <results file (WSL path)>
set -u
ROOT=$1
TOOL=$2
OUT=$3
RES=$4
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
: > "$RES"
WINRUN=$(wslpath -w "$HERE/win32_run.ps1")
WINRES=$(wslpath -w "$RES")
while IFS=$'\t' read -r name file entry expect note <&3; do
    case "$name" in ''|\#*) continue ;; esac
    prog=$ROOT/lmx-dev/kernel-3/tests/$file
    line=$(bash "$HERE/win32_case.sh" "$ROOT" "$TOOL" "$OUT" "$name" "$prog" "$entry" "$ROOT/lmx-dev/kernel-3/tests/test_file.lm2" 2>&1 < /dev/null | tail -n 1)
    echo "$name WSL: $line" >> "$RES"
    case "$line" in
        *"WIN32 BUILD 0"*)
            WINDIR=$(wslpath -w "$OUT/$name/exe")
            powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$WINRUN" -Dir "$WINDIR" -Name "$name" -Expect "$expect" -Out "$WINRES" < /dev/null > /dev/null 2>&1
            ;;
    esac
done 3< "$HERE/ten_cases.tsv"
echo TEN-DONE >> "$RES"
