#!/bin/sh
# measure.sh (helper, 29 December 2026; fifth's request through opus: the price of the strict Emit check at start, on refs/opus/232L).
# A: the tree as apply_all.py leaves it. B: the same, then kernel/emit.lm2 replaced by the earlier one (git show 131da0f47:dev/k3-work/sonnet/emit/kernel/emit.lm2),
# then apply_emit_storage.py on the tree again. For each tree: the generations (tools/lmx_dev/generations_wsl.sh, the call of the earlier measure of
# fifth-sl-instr/measure.sh) and START: the callgrind total of the generation-3 binary, as that measure took it. Result lines begin with
# «generations» and «START». Nothing in the repository is written: the trees are in /tmp/k3-helper-232l. Run through room_wsl_q.sh.
set -u
R=/mnt/c/Nyasha_Planet/LMX
O=/tmp/k3-helper-232l
mkdir -p "$O"

for w in A B; do
  T=$O/tree-$w
  G=$O/g-$w
  rm -rf "$T" "$G" "$G.log"
  mkdir -p "$T"
  cd "$R" && git archive refs/opus/232L lmx-dev tools third_party docs | tar -x -C "$T" || { echo "archive failed for $w"; exit 3; }
  V=$T/third_party/lmx_c99_compact/vendor
  mkdir -p "$V"
  for d in /opt/apps/LMX/third_party/lmx_c99_compact/vendor/*; do
    [ -e "$V/$(basename "$d")" ] || ln -s "$d" "$V/"
  done
  python3 "$R/dev/k3-work/fifth/s1-texts/apply_all.py" "$T" > "$O/apply-$w.log" 2>&1 || { echo "apply_all failed for $w"; tail -n 4 "$O/apply-$w.log" | cut -c1-240; exit 3; }
  echo "apply_all $w: $(tail -n 1 "$O/apply-$w.log" | cut -c1-200)"
  if [ "$w" = B ]; then
    cd "$R" && git show 131da0f47:dev/k3-work/sonnet/emit/kernel/emit.lm2 > "$T/lmx-dev/kernel-3/kernel/emit.lm2" || { echo "old emit.lm2 not read"; exit 3; }
    python3 -I "$R/dev/k3-work/fifth/emit-storage/apply_emit_storage.py" "$T" > "$O/emit-B.log" 2>&1 || { echo "apply_emit_storage failed for B"; tail -n 4 "$O/emit-B.log" | cut -c1-240; exit 3; }
    echo "emit step on B: $(tail -n 1 "$O/emit-B.log" | cut -c1-200)"
  fi
  cd "$T" && LMX_GENERATIONS_BOUND=900 LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx timeout 2400 bash tools/lmx_dev/generations_wsl.sh "$T" "$G" > "$G.log" 2>&1
  st=$?
  echo "generations $w: status $st $(grep -a -o 'GENERATIONS [A-Z]*' "$G.log")"
  [ -x "$G/b/3/lmx" ] || { echo "no generation 3 for $w:"; grep -a -v "part of a graph" "$G.log" | tail -n 8 | cut -c1-240; exit 2; }
done

for w in A B; do
  P=$O/start-$w
  rm -rf "$P"
  mkdir -p "$P"
  cp "$O/g-$w/b/3/lmx" "$O/g-$w/b/3/lmx.c" "$O/g-$w/b/3/lmx.lmx" "$O/g-$w/b/3/lmx.build" "$P/" || { echo "copy failed for $w"; exit 4; }
  (
    cd "$P" || exit 4
    ulimit -s 524288
    /usr/bin/time -f "%U %S %e %M" -o time.txt ./lmx > /dev/null 2>&1
    valgrind --tool=callgrind --callgrind-out-file=cg.out ./lmx > /dev/null 2> vg.err
    echo "START $w: instructions=$(awk '/^totals:/ {print $2}' cg.out) cpu_s=$(awk '{print $1+$2}' time.txt) wall_s=$(awk '{print $3}' time.txt) peak_KiB=$(awk '{print $4}' time.txt)"
  )
done
echo "measure: done"
