#!/bin/sh
# harness (helper, 24 December 2026): product 3 of the self-build of the layout, written by laid2's binary, run through the room.
# The daily compiles laid1 only, so laid2's binary is built here by the daily's own compile line, from laid2's C and lmx.build.
# Its text lmx.lmx is laid2's, copied from the daily; the layout's sources are a copy of the daily's src/. The daily folder is only read.
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/daily-fp
H=$F/harness
exec > "$H/harness.log" 2>&1
echo "== harness, $(date '+%d.%m.%Y %H:%M:%S'), free MiB: $(free -m | awk '/^Mem:/ {print $7}')"
TCCR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
CC="$TCCR/bin/tcc -B$TCCR/lib/x86_64-linux-gnu/tcc"
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
echo "CC=$CC"
echo "ATOMIC=$ATOMIC"
. "$F/evidence/target_row.sh"
lmx_target "$F/evidence/laid2/lmx.build" "$ATOMIC"
echo "CFLAGS=$CFLAGS"
echo "LIBS=$LIBS"
echo "== compile laid2 with the daily's line"
$CC $CFLAGS -o "$H/laid2/lmx" "$F/evidence/laid2/lmx.c" $LIBS > "$H/laid2/compile.out" 2>&1
echo "compile exit=$? warnings=$(grep -c warning "$H/laid2/compile.out")"
ls -la "$H/laid2"
echo "== product 3: laid2's binary on the layout's sources, the same arguments as product 2 in the daily"
mkdir -p "$H/laid3"
( cd "$H/laid3" && ulimit -v $((1212 * 1024)) && exec timeout 1800 "$H/laid2/lmx" "$H/src/tool/recipe.lm2" "$H/src/kernel" "$H/src/tool/tool-program.lm2" "$H/laid3" ) > "$H/laid3.run.log" 2>&1
echo "product 3 exit=$?, $(date '+%H:%M:%S')"
ls -la "$H/laid3"
echo "== cmp, whole files"
cmp "$H/laid2/lmx.c" "$H/laid3/lmx.c"; echo "cmp C exit=$?"
cmp "$H/laid2/lmx.lmx" "$H/laid3/lmx.lmx"; echo "cmp text exit=$?"
echo "== sha256"
sha256sum "$H/laid2/lmx.c" "$H/laid3/lmx.c" "$H/laid2/lmx.lmx" "$H/laid3/lmx.lmx"
echo "== diff of the C, line count"
diff "$H/laid2/lmx.c" "$H/laid3/lmx.c" > "$H/diff-laid2-laid3.txt"; echo "diff exit=$?, changed lines: $(grep -c '^[<>]' "$H/diff-laid2-laid3.txt")"
echo "== harness done, $(date '+%H:%M:%S')"
