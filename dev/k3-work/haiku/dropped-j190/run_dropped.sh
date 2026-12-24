#!/bin/bash
# run_dropped.sh — haiku, 24 December 2026: speed's count of dropped rows over the join190 acceptance products (coder's /tmp/k3-coder-fast-j190).
# Each product: dropped.py instruments its lmx.c; TinyCC builds it as the acceptance does (sljit and decnumber include, lmx.build row when it names sources);
# the text is linked beside the binary (a symbolic link, no copy); the binary runs with timeout 120 and ulimit -s 524288; the line "dropped D asked A"
# is taken from stderr. Output: table.tsv (case, status, built, run status, dropped, asked, note). Nothing is removed.
set -u
SCR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/timing/dropped-j190
A=/tmp/k3-coder-fast-j190/generations/acceptance
RK=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/removal-190
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export PYTHONDONTWRITEBYTECODE=1
export LMX_LIBRARIES="$RK/third_party/lmx_c99_compact/vendor"
INC="-I$RK/third_party/sljit/sljit_src -I$LMX_LIBRARIES/decnumber"
ulimit -s 524288
TABLE=$SCR/table.tsv
: > "$TABLE"
printf 'case\tstatus\tbuilt\trun\tdropped\tasked\tnote\n' >> "$TABLE"
n=0
for P in "$A"/*/product; do
    c=$(basename "$(dirname "$P")")
    if [ ! -f "$P/lmx.c" ] || [ ! -f "$P/lmx.lmx" ]; then printf '%s\tno-product\t-\t-\t-\t-\tno lmx.c or lmx.lmx\n' "$c" >> "$TABLE"; continue; fi
    n=$((n + 1))
    python3 -I "$SCR/dropped.py" "$P/lmx.c" "$SCR/work/$c.c" > /dev/null 2> "$SCR/work/$c.instr.err" || { printf '%s\tnot-instrumented\t-\t-\t-\t-\t%s\n' "$c" "$(head -c 120 "$SCR/work/$c.instr.err" | tr '\n\t' '  ')" >> "$TABLE"; continue; }
    ( LMX_CSOURCES=""; LIBS="$ATOMIC"
      if grep -q '\.sources=' "$P/lmx.build" 2>/dev/null; then . "$RK/tools/lmx_dev/target_row.sh"; lmx_target "$P/lmx.build" "$ATOMIC"; fi
      "$TCC" -B"$LIB" -D_GNU_SOURCE -pthread $INC -o "$SCR/work/$c" "$SCR/work/$c.c" $LMX_CSOURCES $LIBS 2> "$SCR/work/$c.tcc" ) || { printf '%s\tnot-built\tno\t-\t-\t-\t%s\n' "$c" "$(head -c 120 "$SCR/work/$c.tcc" | tr '\n\t' '  ')" >> "$TABLE"; continue; }
    ln -sf "$P/lmx.lmx" "$SCR/work/$c.lmx"
    ( cd "$SCR/work" && timeout 120 "./$c" > "$c.out" 2> "$c.err" )
    st=$?
    line=$(grep -o 'dropped [0-9]* asked [0-9]*' "$SCR/work/$c.err" | tail -n 1)
    if [ -z "$line" ]; then printf '%s\tran\tyes\texit-%s\t-\t-\tno dropped line\n' "$c" "$st" >> "$TABLE"; continue; fi
    d=$(echo "$line" | awk '{print $2}'); a=$(echo "$line" | awk '{print $4}')
    printf '%s\tran\tyes\texit-%s\t%s\t%s\t\n' "$c" "$st" "$d" "$a" >> "$TABLE"
done
echo "products: $n" >> "$TABLE"
echo DROPPED-END
