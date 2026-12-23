#!/bin/sh
# start_profile.sh (speed, 23 December 2026), in WSL, after reader_counts.sh RUN: samples and arena bytes of the start alone,
# whole text and without comment lines, in the same run folder.
set -u
RUN=${1:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export PYTHONDONTWRITEBYTECODE=1
"$TCC" -B"$LIB" -shared -o "$W/libdeep.so" "$HERE/deep.c" || exit 2
"$TCC" -B"$LIB" -pthread -g -o "$W/gwhole" "$W/lmx.c" "$ATOMIC" 2> /dev/null || exit 2
cp "$W/gwhole" "$W/gbare" && cp "$W/lmx.lmx" "$W/gwhole.lmx" && cp "$W/bare.lmx" "$W/gbare.lmx" || exit 2
for side in whole bare; do
    for k in 1 2 3 4 5 6 7 8; do
        LD_PRELOAD="$W/libdeep.so" SAMPLER_OUT="$W/s-$side-$k.bin" "$W/g$side" > /dev/null 2>&1
    done
    echo "== $side text"
    python3 "$HERE/start_split.py" "$W/gwhole" "$W"/s-$side-*.bin 2>/dev/null
done > "$W/split.txt"
python3 "$HERE/instrument_alloc.py" "$W/lmx.c" "$W/al.c" && "$TCC" -B"$LIB" -pthread -o "$W/alloc" "$W/al.c" "$ATOMIC" 2> /dev/null && cp "$W/lmx.lmx" "$W/alloc.lmx" &&
    CT_ALLOC="$W/alloc.txt" "$W/alloc" > /dev/null 2>&1
/usr/bin/time -o "$W/rss.txt" -f "peak_KiB %M user_s %U" "$W/gwhole" > /dev/null 2>&1
cat "$W/split.txt" "$W/alloc.txt" "$W/rss.txt"
python3 "$HERE/incl.py" "$W/gwhole" "$W/s-whole-1.bin" '^Operations_arena_to_ref_sign_table' | head -3
