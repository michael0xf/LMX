#!/bin/bash
# race_turns.sh ROUNDS OUT NAME:ROOT:PRODUCT … (haiku, 24 December 2026): the products of one case run BY TURNS for an equal load (opus, 24 December):
# in each round every product runs RACE_WIDTH (8) copies side by side, then the next product does the same. A product is the case's ready binary
# (its folder holds lmx.lmx beside it); ROOT is the checkout the driver would run it in (LMX_KERNEL_TEST_ROOT and _MODULES). The environment and the
# limits are those of acceptance_by_tool_wsl.sh (ulimit -v 1212 MiB, timeout 120 s, a copy starts while 1200 MiB are free; LMX_KERNEL_TEST_CASE=post_interpreted).
# Output: OUT/NAME/r<round>-<i>/{exit,run.out,run.err,built}; OUT/summary.tsv: per product the runs, the exits with counts and the runs with exit 139.
set -u
R=$1; OUT=$2; shift 2
W=${RACE_WIDTH:-8}; TO=${RACE_TIMEOUT:-120}; FREE=${RACE_MEM_MIB:-1200}; ULIM=$(( ${RACE_MEM_LIMIT_MIB:-1212} * 1024 ))
CASE=${RACE_CASE:-post_interpreted}
mkdir -p "$OUT" || exit 2
declare -a NAMES ROOTS PRODS
for s in "$@"; do n=${s%%:*}; rest=${s#*:}; ROOTS+=("${rest%%:*}"); PRODS+=("${rest#*:}"); NAMES+=("$n"); done
for n in "${NAMES[@]}"; do mkdir -p "$OUT/$n" || exit 2; done
for r in $(seq 1 "$R"); do
  for k in "${!NAMES[@]}"; do
    CK=${ROOTS[$k]}; P=${PRODS[$k]}; N=${NAMES[$k]}
    MODULES=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
    for i in $(seq 1 "$W"); do
      while [ "$(awk '/^MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt "$FREE" ]; do sleep 0.3; done
      RUN=$OUT/$N/r$r-$i
      mkdir -p "$RUN/built" || exit 2
      ( cd "$CK" && ulimit -v "$ULIM" && env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_CASE="$CASE" LMX_KERNEL_TEST_OUT="$RUN/built" timeout "$TO" "$P" > "$RUN/run.out" 2> "$RUN/run.err"; echo $? > "$RUN/exit" ) &
    done
    wait
  done
done
printf 'product\truns\texits\texit139\n' > "$OUT/summary.tsv"
for n in "${NAMES[@]}"; do
  runs=$(cat "$OUT/$n"/r*-*/exit 2>/dev/null | wc -l)
  counts=$(cat "$OUT/$n"/r*-*/exit 2>/dev/null | sort -n | uniq -c | awk '{printf "%s%s:%s", (NR>1?" ":""), $2, $1}')
  c139=$(cat "$OUT/$n"/r*-*/exit 2>/dev/null | grep -c '^139$')
  printf '%s\t%s\t%s\t%s\n' "$n" "$runs" "$counts" "$c139" >> "$OUT/summary.tsv"
done
echo "TURNS-END rounds $R products ${#NAMES[@]} width $W"
