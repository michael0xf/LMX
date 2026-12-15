#!/usr/bin/env bash
# battery-str10 item 4 -- the emitted route of the multi-line block probes (D-106).
#   run_one.sh MODE SRC OUTDIR   (MODE: native | forced)
# emit-check -> l1trans -> gcc -c -> gcc link -> run; every step logged AS-IS.
set -u
MODE=$1; SRC=$2; OUT=$3
S=/opt/apps/LMX/build2/opus-lw/stage-linux-str10
GRAPH=$S/opus-linux-str10-graph02/graph_trans-prod.exe
FE=$S/opus-linux-str10-feh01
L1=$FE/l1trans.exe
HDR=$S/headers
RT=$S/opus-linux-str10-rt02/driver.o
LIBC=$FE/l2_libc.o
mkdir -p "$OUT"
cd "$OUT"
OUT=$(pwd)
"$GRAPH" 0 entry 0 -- emit-check "$SRC" "$OUT/p.lm1" "$MODE" 1 > emit.log 2> emit.err
echo "emit-check exit $?" > steps.txt
if [ -f p.lm1 ]; then
  ( cd "$S/src" && "$L1" "$OUT/p.lm1" "$OUT/p.c" ) > L1.log 2> L1.err
  echo "l1trans exit $?" >> steps.txt
fi
if [ -f p.c ]; then
  /usr/bin/gcc -pipe -std=c99 -H -D_POSIX_C_SOURCE=200809L -D_DEFAULT_SOURCE -pthread -O0 -DLMX_OBSERVE_WALK=0 -Wall -Wextra \
    -Werror=implicit-function-declaration -Werror=implicit-int -Werror=incompatible-pointer-types -Werror=discarded-qualifiers \
    -I "$HDR" --param ggc-min-heapsize=16384 --param ggc-min-expand=20 \
    -Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped \
    -Dlmx_merge_owned=l2_driver_merge_owned -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned \
    -Dlmx_merge_used_owned=l2_driver_merge_used_owned -Dlmx_service_post=l2_driver_service_post \
    -c p.c -o p.o > CC.log 2> CC.err
  echo "gcc -c exit $?" >> steps.txt
fi
if [ -f p.o ]; then
  /usr/bin/gcc p.o "$RT" "$LIBC" -pthread -Wl,--strip-debug -o p-prod.exe > LD.log 2> LD.err
  echo "gcc link exit $?" >> steps.txt
fi
if [ -f p-prod.exe ]; then
  ./p-prod.exe 0 entry 0 > run.log 2> run.err
  echo "run exit $?" >> steps.txt
fi
grep -n "lmx_graph_word" p.lm1 > word-rows.lm1.txt 2>/dev/null || true
grep -n "lmx_graph_word" p.c > word-rows.c.txt 2>/dev/null || true
cat steps.txt
