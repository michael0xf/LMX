#!/bin/sh
# helper, 24 December 2026: share 0. The calls of one start of each product folder (its lmx.c and lmx.lmx): the counting build of its C
# (sampler/instrument_counts.py, TinyCC), run with address randomization off (setarch -R), so the count is the same from run to run.
# Prints the exit of the run, the total of the calls and the nine greatest by calls.
set -u
OUT=/tmp/k3-helper-share0/calls
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/sampler
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$OUT" && mkdir -p "$OUT" || exit 2
i=0
for D in "$@"; do
    i=$((i + 1))
    W="$OUT/t$i"
    mkdir -p "$W" || exit 2
    cp "$D/lmx.c" "$W/lmx.c" && cp "$D/lmx.lmx" "$W/whole.lmx" || { echo "no C or text in $D"; continue; }
    python3 "$H/instrument_counts.py" "$W/lmx.c" "$W/c.c" > /dev/null 2>&1 || { echo "instrument failed: $D"; continue; }
    "$TCC" -B"$LIB" -pthread -o "$W/whole" "$W/c.c" "$ATOMIC" 2> "$W/tcc.txt" || { echo "tcc failed: $D"; continue; }
    (cd "$W" && CT_OUT="$W/counts.txt" setarch x86_64 -R ./whole > "$W/run.out" 2>&1; echo "exit $?" > "$W/exit.txt")
    total=$(awk 'NR>1 && NF==2 {s+=$1} END {print s+0}' "$W/counts.txt")
    echo "product $i ($D): $(cat "$W/exit.txt"), total calls $total"
    awk 'NR>1 && NF==2' "$W/counts.txt" | sort -rn | head -n 9 | awk '{n=$2; sub(/^l_/,"",n); sub(/_[0-9a-f]+$/,"",n); printf "    %s %s\n", $1, substr(n,1,60)}'
done
echo calls-done
