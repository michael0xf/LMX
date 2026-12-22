#!/bin/sh
# Fifth: the native checks of one tree, run inside WSL Ubuntu (TinyCC only; runs under /tmp).
# usage: sh run.sh <out under /tmp/k3-fifth-*> <case> [<case> ...]
#   a case: reader | printer | lines | walk | probe:<file of tests/parser to read, relative to the tree>
# The tree is `git archive <BASE> lmx-dev tests tools` plus the files of this folder (kernel-3/...). Each case is translated by the
# Python bootstrap, built by the pinned TinyCC and run with LMX_KERNEL_TEST_ROOT = the tree; at most two cases at a time.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
ME="$REPO/dev/k3-work/fifth"
OUT="$1"; shift
case "$OUT" in /tmp/k3-fifth-*) ;; *) echo "the out folder is to stand under /tmp/k3-fifth-*: $OUT" >&2; exit 2 ;; esac
BASE=$(head -n 1 "$ME/BASE" | tr -d '\r ')
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "$OUT"
mkdir -p "$OUT/tree" || exit 2
git -C "$REPO" archive "$BASE" lmx-dev tests tools | tar -x -C "$OUT/tree" || exit 2
T="$OUT/tree"
# an out folder that ends in -bare holds BASE alone, to compare with
case "$OUT" in *-bare) ;; *) [ -d "$ME/kernel-3" ] && cp -r "$ME/kernel-3/." "$T/lmx-dev/kernel-3/" ;; esac
[ -d "$ME/probe" ] && cp "$ME/probe/"* "$T/lmx-dev/kernel-3/tests/"
MODULES=$(cd "$T" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | paste -sd ';' -)

one() {  # one <case>
    name="$1"; arg=""
    case "$name" in
        reader) entry='ReaderCheck\run' ;;
        printer) entry='PrinterCheck\run' ;;
        lines) entry='KernelLinesCheck\run' ;;
        walk) entry='WalkCheck\run' ;;
        probe) entry='FifthProbe\run' ;;
    esac
    D="$OUT/$name"; mkdir -p "$D"
    ( cd "$T" && ulimit -v $((2048 * 1024)) && exec timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel \
        "lmx-dev/kernel-3/tests" --entry "$entry" --data-model lp64 --target-os linux -o "$D/p.c" > "$D/translate.log" 2>&1 )
    r=$?
    if [ $r != 0 ] || [ ! -f "$D/p.c" ]; then echo "$name: TRANSLATE rc $r"; tail -5 "$D/translate.log" | cut -c1-300; return 1; fi
    ( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$TCCB" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$D/p" "$D/p.c" "$ATOMIC" -pthread -lm > "$D/tcc.log" 2>&1 )
    r=$?
    if [ $r != 0 ]; then echo "$name: TCC rc $r"; head -5 "$D/tcc.log"; return 1; fi
    ( cd "$T" && ulimit -v $((1212 * 1024)) && LMX_KERNEL_TEST_ROOT="$T" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_PROBE_SOURCE="$PROBE" exec timeout 900 stdbuf -o0 "$D/p" > "$D/run.out" 2>&1 )
    echo "$name: run rc $?" > "$D/rc"
    cat "$D/rc"
}

PROBE=""
pending=0
for c in "$@"; do
    case "$c" in
        probe:*) PROBE="${c#probe:}"; c=probe ;;
    esac
    one "$c" &
    pending=$((pending + 1))
    if [ $pending -ge 2 ]; then wait; pending=0; fi
done
wait
echo DONE
