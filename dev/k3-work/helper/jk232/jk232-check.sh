#!/bin/sh
# jk232-check.sh (helper, 29 December 2026; opus's last tool of 232: «jk232's tool with the threshold 4096: its kernel, then the batches»).
# The tool is generation b/3 of /tmp/k3-coder-fast-jk232 (its lmx.c, its build row lmx.build, its text lmx.lmx). Two binaries are made from the same lmx.c:
# the plain one (TinyCC) and the quarantined one (quarantine.py, threshold 4096, quarantine_pages.py, TinyCC). Both are named tool and carry tool.lmx
# beside them, with no tool.c, so both stamp the writer line 0. Each translates the kernel of /tmp/k3-tree-opus-jk232; the second runs with
# LMX_QUARANTINE=1. The two products must be identical. Results in W/summary.txt. Run through room_wsl_q.sh (ROOM_WHO=helper).
set -u
unset LMX_QUARANTINE LMX_POISON_CHAIN LMX_POISON_FREED LMX_INJECT_ONLY
GEN=/tmp/k3-coder-fast-jk232/generations/b/3
T=/tmp/k3-tree-opus-jk232
K=$T/lmx-dev/kernel-3
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=${1:-/tmp/k3-helper-jk232-check}
SUM=$W/summary.txt

[ -f "$GEN/lmx.c" ] && [ -f "$GEN/lmx.lmx" ] && [ -f "$GEN/lmx.build" ] || { echo "no generation 3 folder at $GEN" >&2; exit 2; }
[ -f "$K/recipe.lm2" ] && [ -f "$K/tool-program.lm2" ] || { echo "no kernel at $K" >&2; exit 2; }
rm -rf "$W"
mkdir -p "$W/plain/run" "$W/q/run" || exit 2
{
  echo "tool: $GEN"
  echo "generations here: $(ls "$GEN/.." | tr '\n' ' ')"
  if [ -f "$GEN/../4/lmx.c" ]; then
    if cmp -s "$GEN/../4/lmx.c" "$GEN/lmx.c"; then echo "generation 4 C equals generation 3 C (fixed point)"; else echo "generation 4 C DIFFERS from generation 3 C"; fi
  else
    echo "no generation 4 folder beside generation 3"
  fi
  echo "lmx.c sha256: $(sha256sum "$GEN/lmx.c" | cut -c1-16)"
} > "$SUM"

# 1. the build row (flags) from the tree's own target_row.sh; read from a copy so that the tree is not written
cp "$T/tools/lmx_dev/target_row.sh" "$W/target_row.sh" || exit 2
cp "$GEN/lmx.c" "$W/lmx.c" || exit 2
TAB=$(printf '\t')
HERE=$W
CHECKOUT=$T
export HERE CHECKOUT TAB ATOMIC
. "$W/target_row.sh"
lmx_target "$GEN/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
echo "build flags: $CFLAGS $LIBS" >> "$SUM"

# 2. the plain tool (TinyCC, the flags of the row)
mkdir -p "$W/plain" "$W/q"
cp "$W/lmx.c" "$W/plain/lmx.c" || exit 2
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/plain/run/tool" "$W/plain/lmx.c" $LIBS ) > "$W/plain/build.out" 2>&1
echo "TinyCC build of the plain tool: exit $?" >> "$SUM"
[ -x "$W/plain/run/tool" ] || { tail -n 4 "$W/plain/build.out" >> "$SUM"; echo "== no plain tool" >> "$SUM"; exit 2; }

# 3. the quarantined tool: quarantine.py, the threshold 4096, quarantine_pages.py, TinyCC
cp "$W/lmx.c" "$W/q/lmx.c" || exit 2
python3 -I "$H/quarantine.py" "$W/q/lmx.c" "$W/q/lmx-q.c" >> "$SUM" 2>&1 || { echo "== quarantine failed" >> "$SUM"; exit 2; }
sed -i "s/^#define QUARANTINE_MIN_ 65536U\$/#define QUARANTINE_MIN_ 4096U/" "$W/q/lmx-q.c"
n=$(grep -c '^#define QUARANTINE_MIN_ 4096U$' "$W/q/lmx-q.c")
echo "threshold line set: $n" >> "$SUM"
[ "$n" = 1 ] || { echo "== threshold line not set" >> "$SUM"; exit 2; }
python3 -I "$H/quarantine_pages.py" "$W/q/lmx-q.c" "$W/q/lmx-qp.c" >> "$SUM" 2>&1 || { echo "== quarantine_pages failed" >> "$SUM"; exit 2; }
( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" -g $CFLAGS -o "$W/q/run/tool" "$W/q/lmx-qp.c" $LIBS ) > "$W/q/build.out" 2>&1
echo "TinyCC build of the quarantined tool: exit $?" >> "$SUM"
[ -x "$W/q/run/tool" ] || { tail -n 4 "$W/q/build.out" >> "$SUM"; echo "== no quarantined tool" >> "$SUM"; exit 2; }

# 4. both tools carry the text of generation 3 beside them, under the name of the binary
cp "$GEN/lmx.lmx" "$W/plain/run/tool.lmx" || exit 2
cp "$GEN/lmx.lmx" "$W/q/run/tool.lmx" || exit 2

# 5. the plain tool translates the kernel of the tree
cd "$W/plain/run" || exit 2
timeout 5400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "plain tool translates the kernel: exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
[ "$code" -eq 0 ] || { tail -n 3 run.err >> "$SUM"; echo "== plain translation did not pass; the quarantined one is not run" >> "$SUM"; cat "$SUM"; exit 1; }

# 6. the quarantined tool translates the same kernel with LMX_QUARANTINE=1
cd "$W/q/run" || exit 2
LMX_QUARANTINE=1 timeout 5400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "quarantined tool translates the kernel (threshold 4096, LMX_QUARANTINE=1): exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
if [ "$code" -ge 128 ]; then
  LMX_QUARANTINE=1 timeout 900 gdb -batch -ex run -ex bt --args ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > gdb.txt 2>&1
  echo "== gdb, first frames:" >> "$SUM"
  grep -E '^#[0-9]|received signal' gdb.txt | head -n 12 | cut -c1-240 >> "$SUM"
fi

# 7. the products of both runs
for f in lmx.c lmx.build lmx.lmx; do
  if [ -f "$W/plain/run/$f" ] && [ -f "$W/q/run/$f" ]; then
    if cmp -s "$W/plain/run/$f" "$W/q/run/$f"; then echo "$f: IDENTICAL" >> "$SUM"; else echo "$f: DIFFERENT, $(cmp "$W/plain/run/$f" "$W/q/run/$f" 2>&1 | head -n 1)" >> "$SUM"; fi
  else
    echo "$f: missing in a run" >> "$SUM"
  fi
done
echo "differing lines of lmx.c: $(diff "$W/plain/run/lmx.c" "$W/q/run/lmx.c" 2>/dev/null | grep -c '^[<>]')" >> "$SUM"
echo "== jk232 check done" >> "$SUM"
cat "$SUM"
