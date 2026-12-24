#!/bin/bash
# race_wsl.sh ACCEPTANCE_FOLDER [ROUNDS] [CASE …] (haiku, 24 December 2026): the race acceptance of the tool's products. A single run of each case
# does not show a failure that comes in some runs only (f9373e0f9: post_interpreted crashed 4 times in 32 between two Threads). For each case
# with a Thread the ready product (product/lmx, with lmx.lmx beside it) runs ROUNDS rounds of RACE_WIDTH copies side by side, so 32 runs by default.
#   ACCEPTANCE_FOLDER  an acceptance run by the tool: <case>/product/lmx and lmx.lmx (e.g. /tmp/k3-coder-fast-j190/generations/acceptance)
#   ROUNDS             rounds per case (default 4)
#   CASE …             the cases; without them, the search on CHECKOUT's table and tests: a row is selected when its test file
#                      (CHECKOUT/lmx-dev/kernel-3/tests/<test file>, ../ resolved) or its note contains sys.thread or post: (substrings) or the
#                      word letter; case-insensitive. On f9373e0f9 this selects the 54 cases of finder's list (dev/k3-work/finder/RACE-WSL-SEARCH.tsv).
# Env: RACE_CHECKOUT (required: the checkout of the same commit; its tools/lmx_dev/acceptance_cases.tsv and lmx-dev/kernel-3 are used),
#      RACE_PLACES (3: cases at once, one room job each), RACE_WIDTH (8), RACE_TIMEOUT (120), RACE_MEM_MIB (1200), RACE_MEM_LIMIT_MIB (1212),
#      RACE_OUT (default /tmp/k3-haiku-race/<time>-<acceptance tag>).
# Output: OUT/summary.tsv (case, expected exit, runs, exits with counts, verdict) and one final line. Exit 1 when a run's exit differs from the
# table's expected exit, or a raced case has no run. A case that is not raced (no product, two builds, expected not a number) is named in the summary.
set -u
ACC=${1:?usage: race_wsl.sh ACCEPTANCE_FOLDER [ROUNDS] [CASE ...]}; shift
ROUNDS=4
if [ $# -gt 0 ] && [[ "$1" =~ ^[0-9]+$ ]]; then ROUNDS=$1; shift; fi
CK=${RACE_CHECKOUT:?set RACE_CHECKOUT to the checkout of the same commit}
TABLE=$CK/tools/lmx_dev/acceptance_cases.tsv
[ -f "$TABLE" ] || { echo "no table: $TABLE" >&2; exit 2; }
PLACES=${RACE_PLACES:-3}
ROOMQ=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh
HERE=$(cd "$(dirname "$0")" && pwd)
TAG=$(echo "$ACC" | awk -F/ '{print $3}')
OUT=${RACE_OUT:-/tmp/k3-haiku-race/$(date +%H%M%S)-$TAG}
mkdir -p "$OUT" || exit 2
export RACE_WIDTH=${RACE_WIDTH:-8} RACE_TIMEOUT=${RACE_TIMEOUT:-120} RACE_MEM_MIB=${RACE_MEM_MIB:-1200} RACE_MEM_LIMIT_MIB=${RACE_MEM_LIMIT_MIB:-1212}
START=$(date +%s)

select_cases() {
  awk -F'\t' '$1 !~ /^#/ && NF >= 4 {print $1 "\t" $2 "\t" $5}' "$TABLE" | while IFS=$'\t' read -r c tf note; do
    f=$(realpath -m "$CK/lmx-dev/kernel-3/tests/$tf")
    hit=""
    if [ -f "$f" ] && grep -q -i -E 'sys\.thread|post:|\bletter\b' "$f"; then hit=test; fi
    if printf '%s' "$note" | grep -q -i -E 'sys\.thread|post:|\bletter\b'; then hit="${hit:+$hit+}note"; fi
    [ -n "$hit" ] && printf '%s\t%s\n' "$c" "$hit"
  done
}

if [ $# -gt 0 ]; then
  CASES=("$@")
else
  select_cases > "$OUT/selected.tsv"
  mapfile -t CASES < <(cut -f1 "$OUT/selected.tsv")
  echo "search selected ${#CASES[@]} rows (see $OUT/selected.tsv)"
fi
[ ${#CASES[@]} -gt 0 ] || { echo "no cases"; exit 2; }

# one room job per case: the place runs the case's rounds; PLACES cases at once
printf '%s\n' "${CASES[@]}" | xargs -P "$PLACES" -I{} bash -c 'ROOM_WHO=haiku-race bash '"$ROOMQ"' bash '"$HERE"'/race_case.sh '"$CK"' '"$ACC"' {} '"$ROUNDS"' '"$OUT"' > '"$OUT"'/{}.job 2>&1'

# the summary: every case, its expected exit, its runs by exit, and the verdict
red=0; raced=0; notraced=0; runs=0
printf 'case\texpected\truns\texits\tverdict\n' > "$OUT/summary.tsv"
for c in "${CASES[@]}"; do
  exp=$(awk -F'\t' -v c="$c" '$1==c {print $4; exit}' "$TABLE")
  [ "$exp" = abort ] && exp=134   # the table's 'abort': the process ends by SIGABRT (134)
  if [ -d "$ACC/$c/second" ]; then notraced=$((notraced+1)); printf '%s\t%s\t-\t-\tnot raced: two builds\n' "$c" "$exp" >> "$OUT/summary.tsv"; continue; fi
  if [ ! -f "$ACC/$c/product/lmx" ]; then notraced=$((notraced+1)); printf '%s\t%s\t-\t-\tnot raced: no product\n' "$c" "$exp" >> "$OUT/summary.tsv"; continue; fi
  if ! [[ "$exp" =~ ^[0-9]+$ ]]; then notraced=$((notraced+1)); printf '%s\t%s\t-\t-\tnot raced: expected is not a number\n' "$c" "$exp" >> "$OUT/summary.tsv"; continue; fi
  raced=$((raced+1))
  n=$(cat "$OUT/$c"/r*-*/exit 2>/dev/null | wc -l)
  runs=$((runs+n))
  counts=$(cat "$OUT/$c"/r*-*/exit 2>/dev/null | sort -n | uniq -c | awk '{printf "%s%s:%s", (NR>1?" ":""), $2, $1}')
  bad=$(cat "$OUT/$c"/r*-*/exit 2>/dev/null | awk -v e="$exp" '$1 != e' | wc -l)
  if [ "$n" -eq 0 ]; then verdict="RED no runs"; red=$((red+1))
  elif [ "$bad" -gt 0 ]; then verdict="RED $bad of $n differ"; red=$((red+1))
  else verdict="ok"; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$c" "$exp" "$n" "$counts" "$verdict" >> "$OUT/summary.tsv"
done
SECS=$(( $(date +%s) - START ))
echo "RACE ${#CASES[@]} selected, $raced raced, $notraced not raced, $runs runs, $red red, ${SECS} s (width $RACE_WIDTH, rounds $ROUNDS, checkout $CK, summary $OUT/summary.tsv)"
[ "$red" -eq 0 ]
