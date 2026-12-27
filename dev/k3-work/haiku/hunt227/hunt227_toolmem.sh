#!/bin/sh
# hunt227_toolmem.sh (haiku, 27 Dec 2026; Opus, 27 Dec, question 3: can the TOOL print a name after it released it?): the refusal row
# bigint_into_pointer through the 227 tool p227 under valgrind memcheck. The tool is the same C (gcc -g -O0, the switches of memcheck227) with its
# lmx.lmx beside it; a wrapper runs it under valgrind, and hunt_row.sh runs the row exactly as the table does. The memcheck's own limit is raised by
# HUNT_ULIMIT_KB (valgrind reserves more address space than the table's 1212 MiB limit allows). The tool's words are in row/row.tsv; memcheck's
# log is toolmem227/valgrind.log, read by memctx.py into memcheck-tool.txt.
set -u
H=/tmp/k3-haiku-hunt
HERE=$(cd "$(dirname "$0")" && pwd)
HUNT226=$(cd "$HERE/../hunt226" && pwd)
CK=$H/root227
W=$H/toolmem227
FL='-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1'
rm -rf "$W"
mkdir -p "$W/tool" || exit 2
cp "$H/p227/lmx.c" "$W/tool/lmx.c" && cp "$H/p227/lmx.lmx" "$W/tool/lmx.lmx" || exit 3
( cd "$W/tool" && gcc -g -O0 $FL -o lmx lmx.c -latomic -lm ) || { echo "TOOL DEBUG BUILD FAILED"; exit 4; }
printf '#!/bin/sh\nexec valgrind --tool=memcheck --track-origins=yes --num-callers=30 --log-file=%s/valgrind.log %s/tool/lmx "$@"\n' "$W" "$W" > "$W/tool-under-valgrind.sh"
chmod +x "$W/tool-under-valgrind.sh"
LMX_TOOL_PATH="$W/tool-under-valgrind.sh" HUNT_ULIMIT_KB=4194304 sh "$HUNT226/hunt_row.sh" "$CK" "$CK/lmx-dev/kernel-3/tests/bigint_into_pointer.lm2" BigintIntoPointer "$W/row" > "$W/row.tsv" 2>&1
echo "row: $(cut -c1-300 "$W/row.tsv")"
echo "valgrind: $(tail -n 1 "$W/valgrind.log" 2>/dev/null)"
python3 -I -B "$HERE/memctx.py" "$W/valgrind.log" > "$W/memcheck-tool.txt" 2>&1
echo "memctx: $(head -n 1 "$W/memcheck-tool.txt")"
echo "toolmem done $(date '+%H:%M:%S')"
