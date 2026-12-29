#!/bin/sh
# run_probe.sh (helper, 29 December 2026; fifth's probe «один ли порядок построения»): two runs of the same text under the ordinary ASLR, one after the
# other, and their lines compared. Nothing runs before fifth's line «инструмент 233D готов». The variables are set by the caller:
#   MODE     tool (probe_tool.gdb) or product (probe_product.gdb, with PRODUCT_FILE, LINE, ARENA_NAME filled in the copy of the driver)
#   TOOL     the binary (built with -g -O0 from b/3/lmx.c in /tmp, through room_wsl_q.sh)
#   OUT      the output folder, under dev/k3-work/helper/graph-positions/ (must not exist)
#   ARGS     the arguments of the tool (the same text in both runs)
# Output: run1.tsv, run2.tsv (the records), diff.txt (the first differing lines), summary.txt (the lines that agree, the first differences).
set -u
: "${MODE:?MODE}" "${TOOL:?TOOL}" "${OUT:?OUT}" "${ARGS:?ARGS}"
GP=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-positions
test -e "$OUT" && { echo "out exists: $OUT" >&2; exit 2; }
mkdir -p "$OUT" || exit 2
if [ "$MODE" = product ]; then
  # the driver of the product, filled in its copy: the line of the statement that writes lm0_graph, and the arena name of that frame
  : "${PRODUCT_FILE:?PRODUCT_FILE}" "${LINE:?LINE}"
  sed -e "s|PRODUCT_FILE:LINE|$PRODUCT_FILE:$LINE|" -e "s|ARENA_NAME|${ARENA_NAME:-arena}|" "$GP/probe_product.gdb" > "$OUT/driver.gdb"
  DRIVER="$OUT/driver.gdb"
else
  DRIVER="$GP/probe_tool.gdb"
fi
for r in 1 2; do
  ( mkdir -p "$OUT/cwd$r" && cd "$OUT/cwd$r" && gdb -batch -x "$DRIVER" --args "$TOOL" $ARGS > "$OUT/run$r.raw" 2>&1 )
  grep -P '^(R|R\.[0-9.]+)\t' "$OUT/run$r.raw" > "$OUT/run$r.tsv"
  grep '^# records' "$OUT/run$r.raw" > "$OUT/run$r.count"
done
diff "$OUT/run1.tsv" "$OUT/run2.tsv" > "$OUT/diff.txt"
total=$(wc -l < "$OUT/run1.tsv")
same=$(awk 'NR == FNR { a[FNR] = $0; next } a[FNR] == $0 { n++ } END { print n + 0 }' "$OUT/run1.tsv" "$OUT/run2.tsv")
{
  echo "records in run1: $total, in run2: $(wc -l < "$OUT/run2.tsv")"
  echo "same line at the same position in both runs: $same"
  echo "first differences (diff, up to 10 lines):"
  head -n 10 "$OUT/diff.txt"
} > "$OUT/summary.txt"
cat "$OUT/summary.txt"
