#!/bin/sh
# measure.sh (helper, 29 December 2026; fifth's request: the start of S1 and the T1 translation, by instructions). The same three builds as fifth's
# /tmp/k3-fifth-sl.sh (refs/opus/232t3 + apply_s1; B with apply_texts --per-piece; C with apply_texts), in folders of mine under /tmp/k3-helper-sl.
# Then, one run per variant: START (the tool's own binary, no arguments): a native run for the CPU time, the wall time and the peak resident set
# (/usr/bin/time %M, KiB), and a callgrind run for the instruction total (the `totals:` line). T1: small and post, new and old (LMX_NOAPART), the same.
# perf does not count in WSL (no kernel tools), so callgrind is the counter. Through room_wsl_q.sh. The lines beginning with generations, START, T1 are the result.
set -u
R=/mnt/c/Nyasha_Planet/LMX
O=/tmp/k3-helper-sl
W=/tmp/k3-fifth-t1jw
G1=/tmp/k3-fifth-t1jg/b/3
mkdir -p "$O"

for w in A B C; do
  T=$O/tree-$w
  G=$O/g-$w
  rm -rf "$T" "$G" "$G.log"
  mkdir -p "$T"
  cd "$R" && git archive refs/opus/232t3 lmx-dev tools third_party docs | tar -x -C "$T" || exit 3
  V=$T/third_party/lmx_c99_compact/vendor
  mkdir -p "$V"
  for d in /opt/apps/LMX/third_party/lmx_c99_compact/vendor/*; do
    [ -e "$V/$(basename "$d")" ] || ln -s "$d" "$V/"
  done
  python3 -I "$R/dev/k3-work/sonnet/emit/apply_s1.py" "$T" | tail -1 || exit 3
  if [ "$w" = B ]; then python3 -I "$R/dev/k3-work/fifth/texts/apply_texts.py" "$T" --per-piece | tail -1 || exit 3; fi
  if [ "$w" = C ]; then python3 -I "$R/dev/k3-work/fifth/texts/apply_texts.py" "$T" | tail -1 || exit 3; fi
  cd "$T" && LMX_GENERATIONS_BOUND=900 LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx timeout 2400 bash tools/lmx_dev/generations_wsl.sh "$T" "$G" > "$G.log" 2>&1
  st=$?
  echo "$w generations: status $st $(grep -a -o 'GENERATIONS [A-Z]*' "$G.log")"
  [ -x "$G/b/3/lmx" ] || { grep -a -v "part of a graph" "$G.log" | tail -8 | cut -c1-240; exit 2; }
done

# START: the binary of each variant, copied with its lmx.lmx and build file beside it, as meas.sh does
for w in A B C; do
  P=$O/start-$w
  rm -rf "$P"
  mkdir -p "$P"
  cp "$O/g-$w/b/3/lmx" "$O/g-$w/b/3/lmx.c" "$O/g-$w/b/3/lmx.lmx" "$O/g-$w/b/3/lmx.build" "$P/" || exit 4
  (
    cd "$P" || exit 4
    ulimit -s 524288
    /usr/bin/time -f "%U %S %e %M" -o time.txt ./lmx > /dev/null 2>&1
    valgrind --tool=callgrind --callgrind-out-file=cg.out ./lmx > /dev/null 2> vg.err
    echo "START $w: instructions=$(awk '/^totals:/ {print $2}' cg.out) cpu_s=$(awk '{print $1+$2}' time.txt) wall_s=$(awk '{print $3}' time.txt) peak_KiB=$(awk '{print $4}' time.txt)"
  )
done

# T1: a program without components, the program in its own arena (new) and on the tool's root (old)
for p in small post; do
  for way in new old; do
    D=$O/t1-$p-$way
    rm -rf "$D"
    mkdir -p "$D"
    (
      cd "$D" || exit 5
      if [ "$way" = old ]; then export LMX_NOAPART=1; else unset LMX_NOAPART; fi
      ulimit -s 524288
      /usr/bin/time -f "%U %S %e %M" -o time.txt "$G1/lmx" "$W/$p/recipe.lm2" "$W/$p" "$W/$p/program.lm2" . > run.txt 2>&1
      valgrind --tool=callgrind --callgrind-out-file=cg.out "$G1/lmx" "$W/$p/recipe.lm2" "$W/$p" "$W/$p/program.lm2" . > vrun.txt 2> vg.err
      echo "T1 $p $way: instructions=$(awk '/^totals:/ {print $2}' cg.out) cpu_s=$(awk '{print $1+$2}' time.txt) wall_s=$(awk '{print $3}' time.txt) peak_KiB=$(awk '{print $4}' time.txt)"
    )
  done
done
echo "measure: done"
