#!/bin/sh
# harness (helper, 24 December 2026, run 2): product 3 of the self-build of the layout, written by laid2's binary, through the room.
# As the daily keeps a product, laid2's folder holds its C, its text and its build file beside its binary. The daily compiles laid1
# only, so laid2's binary is built here by the daily's own compile line, from laid2/lmx.c and laid2/lmx.build. The text lmx.lmx is
# laid2's (copied from the daily). The layout's sources are a copy of the daily's src/. The daily folder is only read.
# Run 1 (attempt1-harness.log) had no C beside laid2's binary; the tool said so, and that product 3 is not used.
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/daily-fp
H=$F/harness
DAILY=/tmp/k3-coder-daily.OAcKIA
exec > "$H/harness.log" 2>&1
echo "== harness run 2, $(date '+%d.%m.%Y %H:%M:%S'), free MiB: $(free -m | awk '/^Mem:/ {print $7}')"
TCCR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
CC="$TCCR/bin/tcc -B$TCCR/lib/x86_64-linux-gnu/tcc"
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
echo "CC=$CC"
echo "ATOMIC=$ATOMIC"
# laid1's text of the daily (a read copy), compared with laid2's text: the texts decide the mark of product 3
cp "$DAILY/laid1/lmx.lmx" "$F/evidence/laid1/lmx.lmx" || exit 2
echo "laid1 text sha256: $(sha256sum < "$F/evidence/laid1/lmx.lmx" | cut -c1-64)"
echo "laid2 text sha256: $(sha256sum < "$H/laid2/lmx.lmx" | cut -c1-64)"
echo "laid1 text against laid2 text, bytes that differ: $(cmp -l "$F/evidence/laid1/lmx.lmx" "$H/laid2/lmx.lmx" | wc -l)"
# laid2's own folder, as the daily has it: C, text, build file; then the binary, from the daily's compile line
cp "$F/evidence/laid2/lmx.c" "$H/laid2/lmx.c" && cp "$F/evidence/laid2/lmx.build" "$H/laid2/lmx.build" || exit 2
. "$F/evidence/target_row.sh"
lmx_target "$H/laid2/lmx.build" "$ATOMIC"
echo "CFLAGS=$CFLAGS"
echo "LIBS=$LIBS"
echo "== compile laid2 with the daily's line"
$CC $CFLAGS -o "$H/laid2/lmx" "$H/laid2/lmx.c" $LIBS > "$H/laid2/compile.out" 2>&1
code=$?
echo "compile exit=$code warnings=$(grep -c warning "$H/laid2/compile.out")"
ls -la "$H/laid2"
echo "== product 3: laid2's binary on the layout's sources, the same four arguments as product 2 in the daily"
rm -rf "$H/laid3" && mkdir -p "$H/laid3"
( cd "$H/laid3" && ulimit -v $((1212 * 1024)) && exec timeout 1800 "$H/laid2/lmx" "$H/src/tool/recipe.lm2" "$H/src/kernel" "$H/src/tool/tool-program.lm2" "$H/laid3" ) > "$H/laid3.run.log" 2>&1
code=$?
echo "product 3 exit=$code, $(date '+%H:%M:%S')"
echo "-- product 3 run log:"
cut -c1-300 "$H/laid3.run.log"
ls -la "$H/laid3"
echo "== cmp, whole files"
cmp "$H/laid2/lmx.c" "$H/laid3/lmx.c"; echo "cmp C exit=$?"
cmp "$H/laid2/lmx.lmx" "$H/laid3/lmx.lmx"; echo "cmp text exit=$?"
echo "== sha256"
sha256sum "$H/laid2/lmx.c" "$H/laid3/lmx.c" "$H/laid2/lmx.lmx" "$H/laid3/lmx.lmx"
echo "== line 2 (the mark) of laid2 and laid3"
sed -n '2p' "$H/laid2/lmx.c"
sed -n '2p' "$H/laid3/lmx.c"
echo "== diff of the C"
diff "$H/laid2/lmx.c" "$H/laid3/lmx.c" > "$H/diff-laid2-laid3.txt"
echo "diff exit=$?, changed lines: $(grep -c '^[<>]' "$H/diff-laid2-laid3.txt")"
grep -n '^[0-9]' "$H/diff-laid2-laid3.txt"
echo "== harness run 2 done, $(date '+%H:%M:%S')"
