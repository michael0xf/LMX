#!/bin/sh
# measure-ac.sh (helper, 29 December 2026; fifth's request through opus: tree A (refs/opus/232L with apply_all as it is) against C = A + apply_nocache.py
# (a trial only, opus: the package look without its cache). Per tree: START of the generation-3 binary (callgrind totals, and the cpu, wall and peak of the
# native run, as the earlier measure), and one translation of the small program (the program without components of the earlier T1 measure, in fifth's
# folder /tmp/k3-fifth-t1jw/small) by the tree's generation-3 binary under callgrind (the instruction total). fifth, 29 December: the kernel's translation under
# callgrind is not wanted here (hours a tree); the small program and START are enough to see whether the package cache is needed.
# A reuses the generations of the 232L measure (/tmp/k3-helper-232l/g-A) when they are complete, else makes them; C is made here from a copy of A and its
# generations are made as in the earlier measure. Results: lines beginning with «generations», «START», «TRANSLATE». Nothing in the repository is written.
set -u
R=/mnt/c/Nyasha_Planet/LMX
O=/tmp/k3-helper-232l-ac
S=/tmp/k3-helper-232l
SMALL=/tmp/k3-fifth-t1jw/small
mkdir -p "$O"
[ -f "$SMALL/recipe.lm2" ] && [ -f "$SMALL/program.lm2" ] || { echo "no small program at $SMALL"; exit 2; }

# the trees: A is a copy of the earlier A tree (its kernel and tools), C is a copy of A with apply_nocache.py applied
rm -rf "$O/tree-A" "$O/tree-C"
cp -a "$S/tree-A" "$O/tree-A" || { echo "copy of A failed"; exit 3; }
cp -a "$S/tree-A" "$O/tree-C" || { echo "copy for C failed"; exit 3; }
python3 -I "$R/dev/k3-work/fifth/raw-pieces/apply_nocache.py" "$O/tree-C" > "$O/nocache.log" 2>&1 || { echo "apply_nocache failed"; tail -n 3 "$O/nocache.log"; exit 3; }
echo "C: $(tail -n 1 "$O/nocache.log" | cut -c1-160)"

# the generations: A from the earlier measure when complete (its generation-3 binary and its log's verdict), else made here; C made here
for w in A C; do
  T=$O/tree-$w
  G=$O/g-$w
  if [ "$w" = A ] && [ -x "$S/g-A/b/3/lmx" ] && grep -a -q 'GENERATIONS EQUAL' "$S/g-A.log" 2>/dev/null; then
    rm -rf "$G"; mkdir -p "$G"; cp -a "$S/g-A/." "$G/" || { echo "copy of the A generations failed"; exit 3; }
    echo "generations A: taken from the earlier measure (GENERATIONS EQUAL in its log)"
  else
    rm -rf "$G" "$G.log"
    cd "$T" && LMX_GENERATIONS_BOUND=900 LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx timeout 2400 bash tools/lmx_dev/generations_wsl.sh "$T" "$G" > "$G.log" 2>&1
    st=$?
    echo "generations $w: status $st $(grep -a -o 'GENERATIONS [A-Z]*' "$G.log")"
  fi
  [ -x "$G/b/3/lmx" ] || { echo "no generation 3 for $w:"; grep -a -v "part of a graph" "$G.log" 2>/dev/null | tail -n 6 | cut -c1-240; exit 2; }
done

# START: the generation-3 binary of each tree, with its text and build row beside it, the native cpu, wall and peak, and callgrind's total
for w in A C; do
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

# TRANSLATE: the small program translated by each tree's generation-3 binary under callgrind (its instruction total); the products compared
for w in A C; do
  D=$O/tr-$w
  rm -rf "$D"
  mkdir -p "$D"
  cp "$O/g-$w/b/3/lmx" "$O/g-$w/b/3/lmx.c" "$O/g-$w/b/3/lmx.lmx" "$O/g-$w/b/3/lmx.build" "$D/" || { echo "copy failed for translate $w"; exit 4; }
  (
    cd "$D" || exit 4
    ulimit -s 524288
    timeout 3600 valgrind --tool=callgrind --callgrind-out-file=cg.out ./lmx "$SMALL/recipe.lm2" "$SMALL" "$SMALL/program.lm2" "$PWD" > vrun.txt 2> vg.err
    code=$?
    echo "TRANSLATE small $w: exit $code instructions=$(awk '/^totals:/ {print $2}' cg.out) C_bytes=$(wc -c < lmx.c 2>/dev/null)"
  )
done
if [ -f "$O/tr-A/lmx.c" ] && [ -f "$O/tr-C/lmx.c" ]; then
  if cmp -s "$O/tr-A/lmx.c" "$O/tr-C/lmx.c"; then echo "products: A and C small translations IDENTICAL"; else echo "products: A and C small translations DIFFER: $(cmp "$O/tr-A/lmx.c" "$O/tr-C/lmx.c" 2>&1 | head -n 1)"; fi
fi
echo "measure-ac: done"
