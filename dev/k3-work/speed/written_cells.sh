#!/bin/sh
# written_cells.sh (speed, 24 December 2026), in WSL:  sh written_cells.sh ACCEPTANCE_OUT [case ...]
# Over the products of an acceptance run (ACCEPTANCE_OUT/<case>/product): each program's C is instrumented (written_cells.py),
# built and run once, and the report of its kernel's written records is printed. Without cases: every case that has a product.
# Exit 0 where no record of a kernel's module is written; the programs it could not prove it on are named at the end.
set -u
A=${1:?}
shift
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../../.." && pwd)
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export PYTHONDONTWRITEBYTECODE=1
export LMX_LIBRARIES="${LMX_LIBRARIES:-$ROOT/third_party/lmx_c99_compact/vendor}"
INC=""
[ -d "$ROOT/third_party/sljit/sljit_src" ] && INC="$INC -I$ROOT/third_party/sljit/sljit_src"
[ -d "$LMX_LIBRARIES/decnumber" ] && INC="$INC -I$LMX_LIBRARIES/decnumber"
W=$(mktemp -d /tmp/k3-written.XXXXXX) || exit 2
trap 'rm -rf "$W"' EXIT
[ $# -gt 0 ] || set -- $(cd "$A" && ls -d */product 2>/dev/null | sed 's|/product||')
ulimit -s 524288
# the modules of the kernel by name: a written record under one of them is the finding; under a module of the case itself it is the program's own data
grep -h -E '^    [A-Za-z_][A-Za-z0-9_]*:[[:space:]]*$' "$ROOT"/lmx-dev/kernel-3/kernel/*.lm2 | sed 's/[: \t\r]//g' | sort -u > "$W/kernel.names"
: > "$W/clean"; : > "$W/own"; : > "$W/found"; : > "$W/unproved"; : > "$W/binds"
for c in "$@"; do
    P=$A/$c/product
    [ -f "$P/lmx.c" ] && [ -f "$P/lmx.lmx" ] || continue
    python3 "$HERE/written_cells.py" "$P/lmx.c" "$W/$c.c" > /dev/null || { echo "$c(not-instrumented)" >> "$W/unproved"; continue; }
    ( LMX_CSOURCES=""; LIBS="$ATOMIC"
      if grep -q '\.sources=' "$P/lmx.build" 2>/dev/null; then HERE="$ROOT/tools/lmx_dev"; . "$ROOT/tools/lmx_dev/target_row.sh"; lmx_target "$P/lmx.build" "$ATOMIC"; fi
      "$TCC" -B"$LIB" -D_GNU_SOURCE -pthread $INC -o "$W/$c" "$W/$c.c" $LMX_CSOURCES $LIBS 2> "$W/$c.tcc" ) || { echo "$c(not-built)" >> "$W/unproved"; continue; }
    cp "$P/lmx.lmx" "$W/$c.lmx"
    ( cd "$W" && WC_OUT="$W/$c.txt" timeout 120 "./$c" > /dev/null 2>&1 )
    status=$?
    if [ ! -f "$W/$c.txt" ]; then echo "$c(exit-$status)" >> "$W/unproved"; continue; fi
    awk -v c="$c" '/^bind-by / { print c, $2, $3 }' "$W/$c.txt" >> "$W/binds"
    if head -1 "$W/$c.txt" | grep -q "written 0$"; then echo "$c" >> "$W/clean"; continue; fi
    sed -n 's/^item [0-9]*: \\\([^\\ ]*\).*/\1/p' "$W/$c.txt" | sort -u > "$W/tops"
    if grep -qxF -f "$W/kernel.names" "$W/tops" && ! grep -qF "$c" "$W/clean"; then
        for n in $(grep -xF -f "$W/kernel.names" "$W/tops"); do echo "$c: a record of the kernel's module $n is written" >> "$W/found"; done
    else
        echo "$c" >> "$W/own"
    fi
done
echo "written_cells: $(wc -l < "$W/clean") programs write nothing, $(wc -l < "$W/own") only their own modules, $(wc -l < "$W/found") writes of the kernel's records"
cat "$W/found"
awk '{ n[$2] += $3; p[$2 " " $1] = 1 } END { for (k in p) { split(k, a, " "); progs[a[1]]++ } t = 0; for (w in n) { t += n[w]; printf "  bind of a kernel address by %s: %d times in %d programs\n", w, n[w], progs[w] } printf "binds of a kernel address after the start: %d\n", t }' "$W/binds"
[ ! -s "$W/binds" ] || echo "in: $(awk '{ print $1 }' "$W/binds" | sort -u | tr '\n' ' ')"
[ ! -s "$W/unproved" ] || echo "NOT PROVED (no report): $(tr '\n' ' ' < "$W/unproved")"
[ ! -s "$W/found" ]
