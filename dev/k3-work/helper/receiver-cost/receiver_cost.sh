#!/bin/sh
# receiver_cost.sh (helper, 29 December 2026; coder's request, tree /tmp/k3-tree-opus-bm234): the cost of two commands before and after apply_receiver.py, in
# instructions (callgrind, summary Ir), not in seconds (seconds are noisy at 1 %). T0 = the untouched tree; T1 = /tmp/k3-helper-receiver/T1 (the script applied to a
# hard-link copy with the four changed files replaced). Each tree's own generation-3 tool translates two programs: loop/program.lm2 (100000 steps of int -> double ->
# int by the standard table) and tests/interpreter_whole.lm2 (entry InterpreterWhole\run, its root line appended). Each product is compiled by TinyCC and run under
# callgrind. Output: /tmp/k3-helper-receiver-cost/RESULTS.tsv and a copy in dev/k3-work/helper/receiver-cost/RESULTS.tsv.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/receiver-cost
TREE0=/tmp/k3-tree-opus-bm234
T1=/tmp/k3-helper-receiver/T1
X=/tmp/k3-helper-receiver-cost
TOOL0=/tmp/k3-coder-fast-bm234/generations/tool-gcc
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
[ -d "$TREE0" ] && [ -d "$T1" ] || { echo "no tree"; exit 1; }
[ -f "$TOOL0/lmx.c" ] || { echo "no T0 tool at $TOOL0"; exit 1; }
# the generation-3 tool of T1: fast_check (the coder's own script), detached; wait for its FAST-DONE line
F1=/tmp/k3-coder-fast-helper-bm234after
if [ ! -f "$F1/log" ]; then
  cd "$T1" && bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/fast_check_wsl.sh helper-bm234after "$T1" > /dev/null 2>&1
  echo "fast_check started for T1 $(date +%H:%M:%S)"
fi
until grep -q FAST-DONE "$F1/log" 2>/dev/null; do sleep 30; done
echo "T1 generations done $(date +%H:%M:%S): $(tail -n 2 "$F1/log" | tr '\n' ' ' | cut -c1-200)"
TOOL1="$F1/generations/b/3"
[ -f "$TOOL1/lmx.c" ] || { echo "no T1 tool at $TOOL1"; exit 1; }
rm -rf "$X"; mkdir -p "$X/prog" || exit 2
cp "$GC/loop/program.lm2" "$X/prog/loop.lm2" || exit 2
{ cat "$TREE0/lmx-dev/kernel-3/tests/interpreter_whole.lm2"; echo ""; echo "InterpreterWhole\\run()"; } > "$X/prog/whole.lm2" || exit 2
printf 'tree\tprogram\tIr\texit\tcompiler\tflags\n' > "$X/RESULTS.tsv"
run_one() {   # run_one TREE TOOLDIR LABEL PROGFILE
  L="$1-$3"; P="$X/work-$L"; rm -rf "$P"; mkdir -p "$P/src" "$P/out" || return 1
  cp "$2/lmx.c" "$2/lmx.lmx" "$2/lmx.build" "$P/" || return 1
  cd "$TREE0" && . tools/lmx_dev/target_row.sh && lmx_target "$P/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
  "$TCC" -B"$TCC_LIBDIR" ${CFLAGS:-} ${XFLAGS:-} -o "$P/lmx" "$P/lmx.c" ${LIBS:-} 2>&1 | head -3
  cp "$4" "$P/src/program.lm2" || return 1
  printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$P/src/recipe.lm2"
  cd "$P/out" && ulimit -s 524288 && ../lmx ../src/recipe.lm2 ../src ../src/program.lm2 . > run.txt 2>&1
  TX=$?
  if [ ! -f lmx.c ]; then echo "$1 $3: no product (translation exit $TX)" >&2; printf '%s\t%s\t-\t%s\n' "$1" "$3" "$TX" >> "$X/RESULTS.tsv"; return 1; fi
  [ -f "$P/out/lmx.build" ] || cp "$P/lmx.build" "$P/out/lmx.build"
  cd "$TREE0" && . tools/lmx_dev/target_row.sh && lmx_target "$P/out/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null
  gcc -O1 ${CFLAGS:-} ${XFLAGS:-} -o "$P/out/lmx" "$P/out/lmx.c" ${LIBS:-} 2>&1 | head -3
  cd "$P/out" && timeout 3000 valgrind --tool=callgrind --callgrind-out-file="$P/cg.out" ./lmx > "$P/run.out" 2>&1
  EX=$?
  IR=$(grep -a "^summary:" "$P/cg.out" 2>/dev/null | awk '{print $2}')
  printf '%s\t%s\t%s\t%s\tgcc 11.4.0 -O1\t%s %s %s\n' "$1" "$3" "${IR:--}" "$EX" "${CFLAGS:-}" "${XFLAGS:-}" "${LIBS:-}" >> "$X/RESULTS.tsv"
  echo "$1 $3: Ir=${IR:--} exit=$EX"
}
run_one T0 "$TOOL0" loop "$X/prog/loop.lm2"
run_one T0 "$TOOL0" whole "$X/prog/whole.lm2"
run_one T1 "$TOOL1" loop "$X/prog/loop.lm2"
run_one T1 "$TOOL1" whole "$X/prog/whole.lm2"
mkdir -p "$GC" && cp "$X/RESULTS.tsv" "$GC/RESULTS.tsv" && echo "== receiver cost done $(date +%H:%M:%S)"
