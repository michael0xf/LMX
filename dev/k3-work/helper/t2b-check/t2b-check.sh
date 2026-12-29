#!/bin/sh
# t2b-check.sh (helper, 29 December 2026; sonnet's request through opus: the new build in which the text read for a translation lives in the arena «work»,
# which is returned whole; the fear: an address left in «work» after its return). Tool: generation b/3 of /tmp/k3-coder-fast-sonnett2b (its lmx.c, lmx.build,
# lmx.lmx; b/4 is checked equal to b/3). Three translations of the kernel of /tmp/k3-tree-sonnet-t2b, one after another:
#   plain                         the tool as TinyCC builds it;
#   quarantined                   the same C through quarantine.py (threshold 4096) and quarantine_pages.py, LMX_QUARANTINE=1;
#   quarantined + poison          the same, with LMX_POISON_CHAIN=1: a chunk given back is filled with 0xAA first, so a read of a stale address sees it.
# The three products must be identical (both binaries are named tool and carry tool.lmx beside them, with no tool.c: the writer line is 0 in each).
# Then five acceptance rows with sys.translate (named in ROWS below) run by the harness with the quarantined tool, in a copy of the tree's kernel-3 and
# tools (the harness writes into its checkout), with LMX_LIBRARIES at the tree's vendor folder. Results in W/summary.txt and in the rows' OUT folder.
# Run through room_wsl_q.sh (ROOM_WHO=helper), one run at a time.
set -u
unset LMX_QUARANTINE LMX_POISON_CHAIN LMX_POISON_FREED LMX_INJECT_ONLY
GEN=/tmp/k3-coder-fast-sonnett2b/generations/b/3
T=/tmp/k3-tree-sonnet-t2b
K=$T/lmx-dev/kernel-3
REPO=/mnt/c/Nyasha_Planet/LMX
H=$REPO/dev/k3-work/helper/quarantine
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-helper-t2b-check
SUM=$W/summary.txt
ROWS="translate_asked platforms_asked interpreter_sys refused_rows_a translate_own_initial"

[ -f "$GEN/lmx.c" ] && [ -f "$GEN/lmx.lmx" ] && [ -f "$GEN/lmx.build" ] || { echo "no generation 3 at $GEN" >&2; exit 2; }
[ -f "$K/recipe.lm2" ] && [ -f "$K/tool-program.lm2" ] || { echo "no kernel at $K" >&2; exit 2; }
rm -rf "$W"
mkdir -p "$W/plain/run" "$W/q/run" || exit 2
{
  echo "tool: $GEN"
  echo "generations here: $(ls "$GEN/.." | tr '\n' ' ')"
  if [ -f "$GEN/../4/lmx.c" ]; then
    if cmp -s "$GEN/../4/lmx.c" "$GEN/lmx.c"; then echo "generation 4 C equals generation 3 C (fixed point)"; else echo "generation 4 C DIFFERS from generation 3 C"; fi
  fi
  echo "lmx.c sha256: $(sha256sum "$GEN/lmx.c" | cut -c1-16)"
} > "$SUM"

# 1. the build row of the tool, read through a copy of the target script (the tree is not written)
cp "$T/tools/lmx_dev/target_row.sh" "$W/target_row.sh" || exit 2
cp "$GEN/lmx.c" "$W/lmx.c" || exit 2
TAB=$(printf '\t')
HERE=$W
CHECKOUT=$T
export HERE CHECKOUT TAB ATOMIC
. "$W/target_row.sh"
lmx_target "$GEN/lmx.build" "$ATOMIC" || { echo "== lmx_target failed" >> "$SUM"; exit 2; }
echo "build flags: $CFLAGS $LIBS" >> "$SUM"

# 2. the plain tool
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

# 5. the three translations of the kernel, one after another
cd "$W/plain/run" || exit 2
timeout 5400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "plain tool translates the kernel: exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
[ "$code" -eq 0 ] || { tail -n 3 run.err >> "$SUM"; echo "== plain translation did not pass; the quarantined ones are not run" >> "$SUM"; cat "$SUM"; exit 1; }

mkdir -p "$W/q/run/quar" "$W/q/run/poison"
cd "$W/q/run" || exit 2
LMX_QUARANTINE=1 timeout 5400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "quarantined tool translates the kernel (threshold 4096, LMX_QUARANTINE=1): exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
cp lmx.c lmx.build lmx.lmx quar/ 2>/dev/null
if [ "$code" -ge 128 ]; then
  LMX_QUARANTINE=1 timeout 900 gdb -batch -ex run -ex bt --args ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > gdb.txt 2>&1
  echo "== gdb, first frames:" >> "$SUM"
  grep -E '^#[0-9]|received signal' gdb.txt | head -n 12 | cut -c1-240 >> "$SUM"
fi

cd "$W/q/run" || exit 2
LMX_QUARANTINE=1 LMX_POISON_CHAIN=1 timeout 5400 ./tool "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$PWD" > run.out 2> run.err
code=$?
echo "quarantined tool with the poison (LMX_POISON_CHAIN=1) translates the kernel: exit $code, C $(wc -c < lmx.c 2>/dev/null) bytes" >> "$SUM"
cp lmx.c lmx.build lmx.lmx poison/ 2>/dev/null
if [ "$code" -ge 128 ]; then
  echo "== poison run crashed: exit $code" >> "$SUM"
fi

# 6. the products compared
for v in quar poison; do
  for f in lmx.c lmx.build lmx.lmx; do
    if [ -f "$W/plain/run/$f" ] && [ -f "$W/q/run/$v/$f" ]; then
      if cmp -s "$W/plain/run/$f" "$W/q/run/$v/$f"; then echo "$v $f: IDENTICAL to plain" >> "$SUM"; else echo "$v $f: DIFFERENT from plain, $(cmp "$W/plain/run/$f" "$W/q/run/$v/$f" 2>&1 | head -n 1)" >> "$SUM"; fi
    else
      echo "$v $f: missing" >> "$SUM"
    fi
  done
  echo "$v: differing lines of lmx.c against plain: $(diff "$W/plain/run/lmx.c" "$W/q/run/$v/lmx.c" 2>/dev/null | grep -c '^[<>]')" >> "$SUM"
done
echo "== translation checks done" >> "$SUM"
cat "$SUM"

# 7. the five rows with sys.translate, run by the harness with the quarantined tool, in a copy of the tree's kernel and tools
C=/tmp/k3-helper-t2b-tree
if [ -e "$C" ]; then echo "== copy exists, not made again: $C" >> "$SUM"; else
  mkdir -p "$C/lmx-dev" "$C/tools" || exit 2
  cp -r "$T/lmx-dev/kernel-3" "$C/lmx-dev/" || exit 2
  cp -r "$T/tools/lmx_dev" "$C/tools/" || exit 2
  [ -d "$T/tools/lm3" ] && cp -r "$T/tools/lm3" "$C/tools/"
fi
export LMX_LIBRARIES="$T/third_party/lmx_c99_compact/vendor"
out=/tmp/k3-coder-helper-t2b-rows-$(date +%H%M%S)
cases=""
for r in $ROWS; do cases="$cases $r"; done
echo "== rows: $cases; out $out" >> "$SUM"
LMX_QUARANTINE=1 bash "$C/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$C" "$W/q/run/tool" "$out" --jobs 1 --table "$C/tools/lmx_dev/acceptance_cases.tsv" $cases > "$W/rows.log" 2>&1
rc=$?
echo "== rows: harness exit $rc" >> "$SUM"
cat "$out/results.tsv" 2>/dev/null | cut -c1-240 >> "$SUM"
echo "== t2b check done" >> "$SUM"
cat "$SUM"
