#!/bin/sh
# s1-control.sh (helper, 29 December 2026; opus's control of the quarantine on the fault of S1 at 48df83fd7, sonnet's reproduction). The tool of the
# fault is generation 3 of /tmp/k3-coder-fast-sonnets232r (b/3, built by TinyCC), run as sonnet runs it: its own tree /tmp/k3-tree-sonnet-s232s, a folder
# with bin/ and out/, the translation of the tree's kernel into out/lmx.c; the fault shows as a number where the line `lm_e6[16] = ` names left_right_to_int.
# Controls: (1) the reference tool, twice (the fault as before); (2) the same C with the quarantine (quarantine.py), built by TinyCC with its own switches,
# without the switch (twice); (3) with LMX_QUARANTINE=1 (twice, must fall at the read every time: a signal, exit 139). Through room_wsl_q.sh.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
KT=/tmp/k3-tree-sonnet-s232s
B=/tmp/k3-coder-fast-sonnets232r/generations/b/3
W=/tmp/k3-helper-s1ctl
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
K=$KT/lmx-dev/kernel-3
SUM=$W/summary.txt

rm -rf "$W"
mkdir -p "$W/q" || exit 2
cp "$B/lmx.c" "$B/lmx.build" "$B/lmx.lmx" "$W/q/" || exit 2
echo "reference tool: $B (lmx.c $(wc -c < "$B/lmx.c") bytes)" > "$SUM"
python3 -I "$H/quarantine.py" "$W/q/lmx.c" "$W/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine transform failed" >> "$SUM"; exit 2; }
python3 -I "$H/quarantine_pages.py" "$W/q/lmx-q.c" "$W/q/lmx-qp.c" >> "$SUM" 2>&1 || { echo "== quarantine_pages transform failed" >> "$SUM"; exit 2; }

cd "$KT" || exit 2
HERE=$KT/tools/lmx_dev
CHECKOUT=$KT
TAB=$(printf '\t')
export HERE CHECKOUT TAB ATOMIC
. tools/lmx_dev/target_row.sh
lmx_target "$W/q/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/q/lmx" "$W/q/lmx-qp.c" $LIBS ) > "$W/q/build.out" 2>&1
echo "TinyCC build of the quarantined tool: exit $?" >> "$SUM"
[ -x "$W/q/lmx" ] || { tail -n 4 "$W/q/build.out" >> "$SUM"; echo "== no binary" >> "$SUM"; exit 2; }

# one run as sonnet runs the tool: the folder with bin/ and out/, the tool and its lmx.lmx in bin/, the translation of the kernel into out/
run_tool() {  # $1 label, $2 the binary, $3 the environment ("" or LMX_QUARANTINE=1)
    X=$W/run-$1
    rm -rf "$X"
    mkdir -p "$X/bin" "$X/out" || return 1
    cp "$2" "$X/bin/lmx" && cp "$B/lmx.lmx" "$X/bin/lmx.lmx" || return 1
    ( cd "$X/out" && ulimit -s 524288 && env $3 timeout 1800 ../bin/lmx "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err )
    code=$?
    line=$(grep -a 'lm_e6\[16\] = ' "$X/out/lmx.c" 2>/dev/null | head -n 1 | cut -c1-160)
    echo "$1: exit $code, lm_e6 line: ${line:-none}" >> "$SUM"
}

run_tool ref1 "$B/lmx" ""
run_tool ref2 "$B/lmx" ""
run_tool qoff1 "$W/q/lmx" ""
run_tool qoff2 "$W/q/lmx" ""
run_tool qon1 "$W/q/lmx" "LMX_QUARANTINE=1"
run_tool qon2 "$W/q/lmx" "LMX_QUARANTINE=1"
run_tool pon1 "$W/q/lmx" "LMX_POISON_CHAIN=1"
run_tool pon2 "$W/q/lmx" "LMX_QUARANTINE=1 LMX_POISON_CHAIN=1"
echo "== s1 control done" >> "$SUM"
cat "$SUM"
