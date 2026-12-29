#!/bin/sh
# hunt227_flake.sh LABEL (haiku, 27 Dec 2026; Opus: catch the one line of start_compact_asks on the candidate 227, once it answered 0 instead of
# the refusal 15, seen by mac-numbers once in 2540 rows). LABEL: plain (the candidate's tool /tmp/k3-coder-fast-j227c/generations/tool-gcc/lmx,
# run in place with its text beside it) or twin (the same C with the five TYPE-index hashes at 0, built by hunt227_flake_job.sh).
# The row alone, the way the acceptance runs it: the entry `-` goes to prepare_case.sh as written, with the runner's environment (LMX_CASE_CLOSURE
# unset, LMX_DEV_TOOLS the tree's tools), the long way, and the start line of the row's note (`start: compact;`: the recipe gets `start: compact`);
# then the tool with the recipe, the sources, the program and the product folder. Three steps, in fl227/LABEL/:
#   1. forty runs, each with an output path of another length (60 + 7*i characters), without MALLOC_PERTURB_; then the same forty lengths with
#      MALLOC_PERTURB_ at 0, 85, 170 and 255 (0 is glibc's no-perturbation control). Each answer keeps the exit code AND the words, together.
#   2. only if no run of step 1 differs: twenty batches of six runs side by side (lengths cycling); fewer side by side when the WSL memory
#      available is under 4000 MiB (the batch size is kept in batches.txt).
#   3. one memcheck of the tool (its C built with gcc -g -O0, the switches of its lmx.build, its text beside it) on the row at the length of
#      the first run; the valgrind log is read by memfirst.py into memcheck.txt.
# The reference answer: exit 15 and the words containing the refusal of the table row. Every run that differs is written to DIFF at once,
# with its command, length, perturbation, exit and words; the Monitor follows DIFF.
set -u
LABEL=${1:?plain or twin}
H=/tmp/k3-haiku-flake
CK=/tmp/k3-tree-opus-j227c
FILE=$CK/lmx-dev/kernel-3/tests/../programs/start_asking.lm2
PREP=$CK/tools/lmx_dev/prepare_case.sh
PHRASE='the recipe says start: compact, and here the program asks the graph of the kernel in BookDriver\start'
HERE=$(cd "$(dirname "$0")" && pwd)
case $LABEL in
  plain) TOOL=/tmp/k3-coder-fast-j227c/generations/tool-gcc/lmx ;;
  twin)  TOOL=$H/twin/lmx ;;
  *) echo "LABEL must be plain or twin"; exit 2 ;;
esac
[ -x "$TOOL" ] && [ -f "$(dirname "$TOOL")/lmx.lmx" ] || { echo "no tool or no text beside it: $TOOL"; exit 3; }
[ -f "$PREP" ] || { echo "no prepare_case.sh in $CK"; exit 3; }
F=$H/fl227/$LABEL
rm -rf "$F"
mkdir -p "$F/w" "$F/rows" || exit 4
BASE=$F/w
ULIM=1241088
# the way is explicit (27 Dec: the first flake runs had their recipes in the short way, without the components line, though the script did not set
# it: its source was not found): the long way unless CASE_WAY=short is given on purpose; the way check gave exit 15 and the same words on both ways
if [ "${CASE_WAY:-long}" = short ]; then LMX_CASE_WAY=short; export LMX_CASE_WAY; else unset LMX_CASE_WAY; fi
REF_SHA=
DIFFS=0
{
  echo "label $LABEL"
  echo "tool $TOOL sha16 $(sha256sum "$TOOL" | cut -c1-16)"
  echo "text $(dirname "$TOOL")/lmx.lmx sha16 $(sha256sum "$(dirname "$TOOL")/lmx.lmx" | cut -c1-16)"
  echo "tree $CK (commit none, generations equal)"
  echo "way seen by the preparer: ${LMX_CASE_WAY:-unset (long)}"
  echo "started $(date '+%H:%M:%S')"
} > "$F/header.txt"
printf 'step\trun\tlength\tperturb\texit\twords_sha16\twords\n' > "$F/results.tsv"
: > "$F/DIFF"
: > "$F/batches.txt"

# one RUNTOOL ULIMIT_KB: one run of the row. Args: step run length perturb resultfile. Writes one TSV line to resultfile, and the run's folder to resultfile.w
one() {
  s=$1; r=$2; len=$3; pv=$4; res=$5
  pad_n=$(( len - ${#BASE} - 9 ))
  pad=$(head -c "$pad_n" /dev/zero | tr '\0' 'p')
  W=$BASE/$pad
  rm -rf "$W"
  mkdir -p "$W/product" || { printf '%s\t%s\t%s\t%s\tMKDIR\t-\t-\n' "$s" "$r" "$len" "$pv" > "$res"; return 0; }
  if ! env -u LMX_CASE_CLOSURE LMX_DEV_TOOLS="$CK/tools/lmx_dev" sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$FILE" "-" > "$W/prep.out" 2>&1 < /dev/null; then
    printf '%s\t%s\t%s\t%s\tPREP\t-\t%s\n' "$s" "$r" "$len" "$pv" "$(head -n 1 "$W/prep.out" | tr '\t' ' ' | cut -c1-200)" > "$res"
    echo "$W" > "$res.w"
    return 0
  fi
  # the row's note says `start: compact;` (the candidate table): its recipe gets the start line, as the acceptance runner gives it
  sed -i 's/^recipe:$/recipe:\n    start: compact/' "$W/sources/recipe.lm2"
  actual=$(( ${#W} + 8 ))
  if [ "$pv" = none ]; then
    ( cd "$W" && ulimit -v "$ULIM" && exec nice -n 19 timeout 1500 "$RUNTOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err"
  else
    ( cd "$W" && ulimit -v "$ULIM" && exec env MALLOC_PERTURB_="$pv" nice -n 19 timeout 1500 "$RUNTOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err"
  fi
  rc=$?
  words=$(cat "$W/tool.out" "$W/tool.err" | grep -v '^[[:space:]]*$' | sed 's/\t/ /g' | paste -sd'|' - | cut -c1-2000)
  sha=$(printf '%s' "$words" | sha256sum | cut -c1-16)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$s" "$r" "$actual" "$pv" "$rc" "$sha" "$(printf '%s' "$words" | cut -c1-300)" > "$res"
  echo "$W" > "$res.w"
  return 0
}

# check: the result line of one run; writes DIFF when it is not the reference answer
check() {
  line=$1; W=$2
  rc=$(printf '%s' "$line" | cut -f5); sha=$(printf '%s' "$line" | cut -f6); words=$(printf '%s' "$line" | cut -f7-)
  ok=0
  # the tool's lines are joined by | here; the acceptance joins them by a space (the phrase runs over two lines of the tool's words)
  if [ "$rc" = 15 ] && printf '%s' "$words" | tr '|' ' ' | grep -qF "$PHRASE"; then ok=1; fi
  if [ $ok = 1 ] && [ -n "$REF_SHA" ] && [ "$sha" != "$REF_SHA" ]; then ok=0; fi
  if [ $ok = 1 ] && [ -z "$REF_SHA" ]; then REF_SHA=$sha; fi
  if [ $ok = 0 ]; then
    DIFFS=$((DIFFS + 1))
    cmd="cd $W && $( [ "$(printf '%s' "$line" | cut -f4)" = none ] || printf 'MALLOC_PERTURB_=%s ' "$(printf '%s' "$line" | cut -f4)")$RUNTOOL $W/sources/recipe.lm2 $W/sources $W/sources/program.lm2 $W/product"
    printf 'DIFF %s step=%s run=%s length=%s perturb=%s exit=%s words=%s | reference: exit 15 with the phrase, words sha16 %s\n    command: %s\n' \
      "$LABEL" "$(printf '%s' "$line" | cut -f1)" "$(printf '%s' "$line" | cut -f2)" "$(printf '%s' "$line" | cut -f3)" "$(printf '%s' "$line" | cut -f4)" "$rc" "$(printf '%s' "$words" | cut -c1-300)" "${REF_SHA:-none yet}" "$cmd" >> "$F/DIFF"
    printf 'DIFF %s step=%s run=%s length=%s perturb=%s exit=%s words=%s\n' \
      "$LABEL" "$(printf '%s' "$line" | cut -f1)" "$(printf '%s' "$line" | cut -f2)" "$(printf '%s' "$line" | cut -f3)" "$(printf '%s' "$line" | cut -f4)" "$rc" "$(printf '%s' "$words" | cut -c1-300)"
  fi
}

RUNTOOL=$TOOL
export RUNTOOL
echo "step 1: 40 lengths without MALLOC_PERTURB_" >> "$F/batches.txt"
i=0
while [ $i -lt 40 ]; do
  res=$F/rows/s1_$i.tsv
  one 1 "$i" $((60 + 7 * i)) none "$res"
  cat "$res" >> "$F/results.tsv"
  check "$(cat "$res")" "$(cat "$res.w" 2>/dev/null)"
  i=$((i + 1))
done
for pv in 0 85 170 255; do
  echo "step 1: 40 lengths with MALLOC_PERTURB_=$pv" >> "$F/batches.txt"
  i=0
  while [ $i -lt 40 ]; do
    res=$F/rows/s1_p${pv}_$i.tsv
    one 1 "p${pv}_$i" $((60 + 7 * i)) "$pv" "$res"
    cat "$res" >> "$F/results.tsv"
    check "$(cat "$res")" "$(cat "$res.w" 2>/dev/null)"
    i=$((i + 1))
  done
done
echo "step 1 done: $DIFFS run(s) differ from the reference" >> "$F/batches.txt"

# step 2: only when step 1 gives the reference answer everywhere
if [ "$DIFFS" -eq 0 ]; then
  avail=$(free -m | awk '/Mem:/{print $7}')
  if [ "${avail:-0}" -ge 4000 ]; then side=6; else side=3; fi
  echo "step 2: $side side by side (WSL available ${avail:-?} MiB)" >> "$F/batches.txt"
  k=0
  while [ $k -lt 20 ]; do
    avail=$(free -m | awk '/Mem:/{print $7}')
    echo "batch $k: $side side by side, available ${avail:-?} MiB, $(date '+%H:%M:%S')" >> "$F/batches.txt"
    j=0
    while [ $j -lt $side ]; do
      idx=$(( (k * side + j) % 40 ))
      one 2 "b${k}_$j" $((60 + 7 * idx)) none "$F/rows/s2_${k}_$j.tsv" &
      j=$((j + 1))
    done
    wait
    j=0
    while [ $j -lt $side ]; do
      res=$F/rows/s2_${k}_$j.tsv
      cat "$res" >> "$F/results.tsv"
      check "$(cat "$res")" "$(cat "$res.w" 2>/dev/null)"
      j=$((j + 1))
    done
    k=$((k + 1))
  done
  echo "step 2 done: $DIFFS run(s) differ in all" >> "$F/batches.txt"
else
  echo "step 2 not run: step 1 has $DIFFS differing run(s), see DIFF" >> "$F/batches.txt"
fi

# step 3: memcheck of the tool on the row, its C built with -g -O0 beside its text
M=$F/mem
mkdir -p "$M" || exit 5
SRCC=$(dirname "$TOOL")/lmx.c
cp "$SRCC" "$M/lmx.c" || exit 5
cp "$(dirname "$TOOL")/lmx.build" "$M/lmx.build" 2>/dev/null
cp "$(dirname "$TOOL")/lmx.lmx" "$M/lmx.lmx" || exit 5
SW=$(grep '^default.switches=' "$M/lmx.build" | cut -d= -f2-)
LIBS=""
for l in $(grep '^default.libraries=' "$M/lmx.build" | cut -d= -f2-); do LIBS="$LIBS -l$l"; done
( cd "$M" && gcc -g -O0 $SW -o lmx lmx.c $LIBS ) > "$M/compile.out" 2>&1 || { echo "step 3: DEBUG BUILD FAILED" >> "$F/batches.txt"; exit 6; }
printf '#!/bin/sh\nexec valgrind --tool=memcheck --track-origins=yes --num-callers=30 --log-file=%s/valgrind.log %s/lmx "$@"\n' "$M" "$M" > "$M/tool-under-valgrind.sh"
chmod +x "$M/tool-under-valgrind.sh"
MLEN=60
if [ -s "$F/DIFF" ]; then MLEN=$(sed -n 's/.*length=\([0-9]*\).*/\1/p' "$F/DIFF" | head -n 1); MLEN=${MLEN:-60}; fi
RUNTOOL=$M/tool-under-valgrind.sh
export RUNTOOL
res=$F/rows/s3_mem.tsv
ULIM=4194304
one 3 mem "$MLEN" none "$res"
cat "$res" >> "$F/results.tsv"
{
  echo "memcheck run at length $MLEN: the row's line $(cat "$res" | cut -c1-200)"
  python3 -I -B "$HERE/memfirst.py" "$M/valgrind.log"
} > "$F/memcheck.txt" 2>&1
echo "step 3 done: memcheck in memcheck.txt" >> "$F/batches.txt"
echo "flake $LABEL done $(date '+%H:%M:%S'); differing runs: $DIFFS"
