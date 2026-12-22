#!/bin/sh
# Fifth: a one-off dump probe by the bootstrap (the tool does not write a cast the probe needs yet). usage: sh probe.sh <out under /tmp/k3-fifth-*> <list in tests>
OUT="$1"; LIST="$2"; REPO=/mnt/c/Nyasha_Planet/LMX; ME="$REPO/dev/k3-work/fifth"
case "$OUT" in /tmp/k3-fifth-*) ;; *) exit 2 ;; esac
TC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
rm -rf "$OUT"; mkdir -p "$OUT/tree" || exit 2
git -C "$REPO" archive "$(head -n 1 "$ME/BASE" | tr -d '\r ')" lmx-dev tests tools | tar -x -C "$OUT/tree" || exit 2
T="$OUT/tree"; cp -r "$ME/kernel-3/." "$T/lmx-dev/kernel-3/"; cp "$ME/probe/"* "$T/lmx-dev/kernel-3/tests/"; cp -r "$REPO/tests/parser/current/." "$T/tests/parser/current/"
[ -f "$ME/percent/fixtures.patch" ] && { (cd "$T" && patch -p1 -s < "$ME/percent/fixtures.patch") || exit 3; }
cd "$T" && ulimit -v $((2048 * 1024)) && timeout 1800 python3 -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests --entry 'FifthProbe\run' --data-model lp64 --target-os linux -o "$OUT/p.c" > "$OUT/translate.log" 2>&1 || { tail -3 "$OUT/translate.log"; exit 1; }
"$TC/bin/tcc" -B"$TC/lib/x86_64-linux-gnu/tcc" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$OUT/p" "$OUT/p.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -pthread -lm || exit 1
LMX_KERNEL_TEST_ROOT="$T" LMX_PROBE_SOURCE="$LIST" timeout 300 "$OUT/p" > "$OUT/dumps.txt" 2>&1
echo "probe exit $?"
