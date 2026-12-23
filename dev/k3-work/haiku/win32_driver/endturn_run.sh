#!/bin/bash
# endturn_run.sh (haiku, 23 December 2026, for opus): the three sys.endturn cases of texts/kernel-3 (endturn_deep 0, endturn_past_catch 0,
# endturn_not_reached 9) with the product 2 of the slice's tool: first on Linux (the expected exit), then built for win32 in WSL and run once on
# Windows (one minute at most; Windows must have 2 GB free, else wait). Usage: endturn_run.sh <tree> <product 2 tool (with its .lmx beside it)> <out folder> <results file (WSL path)>
set -u
TREE=$1
TOOL=$2
OUT=$3
RES=$4
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
: > "$RES"
WINRUN=$(wslpath -w "$HERE/win32_run.ps1")
WINRES=$(wslpath -w "$RES")
while IFS=$'\t' read -r name entry expect; do
    prog=$TREE/lmx-dev/kernel-3/tests/$name.lm2
    lin=$(bash "$HERE/../../haiku/test_candidate/run_entry.sh" "$TREE" "$TOOL" "$OUT/linux" "$prog" "$entry" < /dev/null 2>&1 | tail -n 1)
    echo "$name LINUX: $lin" >> "$RES"
    w=$(bash "$HERE/win32_case.sh" "$TREE" "$TOOL" "$OUT/win" "$name" "$prog" "$entry" < /dev/null 2>&1 | tail -n 1)
    echo "$name WSL: $w" >> "$RES"
    case "$w" in
        *"WIN32 BUILD 0"*)
            for i in 1 2 3 4 5 6 7 8 9 10; do
                free=$(powershell.exe -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" < /dev/null 2>/dev/null | tr -d '\r\n ')
                [ -n "$free" ] && [ "$free" -ge 2048 ] 2>/dev/null && break
                echo "$name waits: Windows free ${free:-unknown} MiB" >> "$RES"; sleep 30
            done
            powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$WINRUN" -Dir "$(wslpath -w "$OUT/win/$name/exe")" -Name "$name" -Expect "$expect" -Out "$WINRES" < /dev/null > /dev/null 2>&1
            ;;
    esac
done <<'LIST'
endturn_deep	EndturnDeep\run	0
endturn_past_catch	EndturnPastCatch\run	0
endturn_not_reached	EndturnNotReached\run	9
LIST
echo ENDTURN-RUN-DONE >> "$RES"
