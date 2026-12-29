#!/bin/sh
# net-control.sh (helper, 29 December 2026; opus's control of the net by an injected fault, his choice (в) of 29 December). From the tool's C (sonnet's
# b/3) the quarantine (quarantine.py, quarantine_pages.py) and the injected fault (inject.py) are made, built by TinyCC with the tool's own switches, and run
# with LMX_INJECT_ONLY=1 (the program ends after the two stale reads). Three runs: the threshold 65536 without the switch (the stale reads are silent, or the
# large one falls where the address is not reused), the same with LMX_QUARANTINE=1 (the large read must fall: the address is closed), and the threshold 4096
# with LMX_QUARANTINE=1 (the small read must fall too: every chunk of a page and more has its own mapping). Results in $W/summary.txt. Through room_wsl_q.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
F=$REPO/dev/k3-work/helper/fault-net
KT=/tmp/k3-tree-sonnet-s232s
B=/tmp/k3-coder-fast-sonnets232r/generations/b/3
W=/tmp/k3-helper-net
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
SUM=$W/summary.txt

rm -rf "$W"
mkdir -p "$W/b" || exit 2
cp "$B/lmx.c" "$B/lmx.build" "$B/lmx.lmx" "$W/b/" || exit 2
echo "base: $B (lmx.c $(wc -c < "$B/lmx.c") bytes)" > "$SUM"
python3 -I "$H/quarantine.py" "$W/b/lmx.c" "$W/b/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine transform failed" >> "$SUM"; exit 2; }
python3 -I "$H/quarantine_pages.py" "$W/b/lmx-q.c" "$W/b/lmx-qp.c" >> "$SUM" 2>&1 || { echo "== quarantine_pages transform failed" >> "$SUM"; exit 2; }
python3 -I "$F/inject.py" "$W/b/lmx-qp.c" "$W/b/lmx-i65.c" >> "$SUM" 2>&1 || { echo "== inject failed (65536)" >> "$SUM"; exit 2; }
python3 -I "$F/inject.py" "$W/b/lmx-qp.c" "$W/b/lmx-i4.c" 4096 >> "$SUM" 2>&1 || { echo "== inject failed (4096)" >> "$SUM"; exit 2; }

cd "$KT" || exit 2
HERE=$KT/tools/lmx_dev
CHECKOUT=$KT
TAB=$(printf '\t')
export HERE CHECKOUT TAB ATOMIC
. tools/lmx_dev/target_row.sh
lmx_target "$W/b/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
for v in i65 i4; do
    ( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/b/$v" "$W/b/lmx-$v.c" $LIBS ) > "$W/b/$v.build.out" 2>&1
    echo "TinyCC build $v: exit $?" >> "$SUM"
    [ -x "$W/b/$v" ] || { tail -n 4 "$W/b/$v.build.out" >> "$SUM"; echo "== no binary $v" >> "$SUM"; exit 2; }
done

# one run: the binary, the environment, the folder; the two INJECT lines and the exit code
run_net() {  # $1 label, $2 the binary (i65 or i4), $3 the environment
    X=$W/run-$1
    rm -rf "$X"
    mkdir -p "$X" || return 1
    ( cd "$X" && env LMX_INJECT_ONLY=1 $3 timeout 300 "$W/b/$2" > out.txt 2> err.txt )
    code=$?
    echo "$1: exit $code; $(grep -a 'INJECT' "$X/err.txt" | tr '\n' ' ')" >> "$SUM"
}

run_net t65off i65 "X=1"
run_net t65on i65 "LMX_QUARANTINE=1"
run_net t4on i4 "LMX_QUARANTINE=1"
echo "== net control done" >> "$SUM"
cat "$SUM"
