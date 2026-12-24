#!/bin/sh
# written_cells.sh (speed, 24 December 2026), in WSL:  sh written_cells.sh ACCEPTANCE_OUT [case ...]
# Over the products of an acceptance run (ACCEPTANCE_OUT/<case>/product): each program's C is instrumented (written_cells.py),
# built and run once, and the report of its kernel's written records is printed. Without cases: every case that has a product.
set -u
A=${1:?}
shift
HERE=$(cd "$(dirname "$0")" && pwd)
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d /tmp/k3-written.XXXXXX) || exit 2
trap 'rm -rf "$W"' EXIT
[ $# -gt 0 ] || set -- $(cd "$A" && ls -d */product 2>/dev/null | sed 's|/product||')
ulimit -s 524288
for c in "$@"; do
    P=$A/$c/product
    [ -f "$P/lmx.c" ] && [ -f "$P/lmx.lmx" ] || continue
    python3 "$HERE/written_cells.py" "$P/lmx.c" "$W/$c.c" > /dev/null || { echo "$c: not instrumented"; continue; }
    "$TCC" -B"$LIB" -D_GNU_SOURCE -pthread -o "$W/$c" "$W/$c.c" "$ATOMIC" 2> "$W/$c.tcc" || { echo "$c: not built: $(head -1 "$W/$c.tcc")"; continue; }
    cp "$P/lmx.lmx" "$W/$c.lmx"
    ( cd "$W" && WC_OUT="$W/$c.txt" timeout 120 "./$c" > /dev/null 2>&1 )
    status=$?
    if [ -f "$W/$c.txt" ]; then echo "$c (exit $status): $(head -1 "$W/$c.txt")"; sed -n '2,12p' "$W/$c.txt"; else echo "$c (exit $status): no report"; fi
done
