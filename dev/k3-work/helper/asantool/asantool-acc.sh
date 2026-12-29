#!/bin/sh
# asantool-acc.sh OUT (helper, 29 December 2026): the acceptance part of asantool.sh, on the OUT folder of an earlier run (its tree copy and its ASan
# tool OUT/asan/lmx are used; the translations are not repeated). The small program reader_check and the library row fx_library_foldl_catch_all, by
# acceptance with the ASan tool, plain and with LMX_POISON_FREED=1. Each acceptance gets a folder that does not exist yet (the acceptance refuses an
# existing one). The first ASan report, if any, is appended to the summary in full.
set -u
OUT=$1
TREE=$OUT/tree
K=$TREE/lmx-dev/kernel-3
SUM=$OUT/summary.txt
test -x "$OUT/asan/lmx" && test -d "$TREE" || { echo "missing tool or tree in $OUT" >> "$SUM"; exit 2; }
export ASAN_OPTIONS=detect_leaks=0:allocator_may_return_null=1
# the acceptance's own limit (ulimit -v 1212 MiB) on the calls of the TOOL only: ASan cannot map its shadow under it. The copy lives in the tree copy of
# this run; the compile and the product runs keep the limit. The shared script is not changed.
sed '/\$TOOL/ s/ulimit -v \$((1212 \* 1024)) && //' "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" > "$TREE/tools/lmx_dev/acceptance_noulimit.sh" || exit 2
grep -c 'ulimit -v' "$TREE/tools/lmx_dev/acceptance_noulimit.sh" > "$OUT/noulimit-count.txt"
for row in reader_check fx_library_foldl_catch_all; do
    if [ "$row" = fx_library_foldl_catch_all ]; then
        [ -f "$K/programs/fx_library_foldl_catch_all.lm2" ] || cp -rn /tmp/k3-tree-opus-t232o/lmx-dev/kernel-3/programs "$K/" || exit 2
        [ -d "$TREE/lmx-dev/libraries/fx" ] || cp -rn /tmp/k3-tree-opus-t232o/lmx-dev/libraries/fx "$TREE/lmx-dev/libraries/" 2>/dev/null
        [ -d "$TREE/docs/spec/patterns/LMX_Fn_Receivers/src" ] || { mkdir -p "$TREE/docs/spec/patterns/LMX_Fn_Receivers" && cp -rn /tmp/k3-tree-opus-t232o/docs/spec/patterns/LMX_Fn_Receivers/src "$TREE/docs/spec/patterns/LMX_Fn_Receivers/"; }
        awk -F'\t' '$1 == "fx_library_foldl_catch_all"' /tmp/k3-tree-opus-t232o/tools/lmx_dev/acceptance_cases.tsv > "$OUT/fx-row.tsv"
        table=$OUT/fx-row.tsv
    else
        awk -F'\t' -v r="$row" '$1 == r' "$TREE/tools/lmx_dev/acceptance_cases.tsv" > "$OUT/$row-row.tsv"
        table=$OUT/$row-row.tsv
    fi
    for mode in plain poison; do
        if [ "$mode" = poison ]; then ENVX="LMX_POISON_FREED=1"; else ENVX="X=1"; fi
        d=$OUT/acc-$row-$mode
        rm -rf "$d"
        ( cd "$TREE" && exec env LMX_CASE_WAY=short LMX_KEEP=0 $ENVX timeout 5400 bash tools/lmx_dev/acceptance_noulimit.sh "$TREE" "$OUT/asan/lmx" "$d" --jobs 1 --table "$table" "$row" > "$OUT/acc-$row-$mode.out" 2>&1 )
        code=$?
        echo "acceptance $row ($mode, ASan tool): exit $code; $(awk -F'\t' '{print $2}' "$d/results.tsv" 2>/dev/null | head -n 1 | cut -c1-120); ASan in tool.err: $(grep -l 'ERROR: AddressSanitizer' "$d"/*/tool.err "$d"/*/*/tool.err 2>/dev/null | wc -l) case(s); UBSan: $(grep -l 'runtime error:' "$d"/*/tool.err 2>/dev/null | wc -l)" >> "$SUM"
    done
done
first=$(grep -l 'ERROR: AddressSanitizer' "$OUT"/acc-*/*/tool.err "$OUT"/acc-*/*/*/tool.err "$OUT"/acc-*/*/run.err 2>/dev/null | head -n 1)
if [ -n "$first" ]; then
    echo "== FIRST ASan REPORT in $first:" >> "$SUM"
    sed -n '/ERROR: AddressSanitizer/,/SUMMARY/p' "$first" | head -n 80 >> "$SUM"
else
    echo "== no ASan report in the acceptances" >> "$SUM"
fi
echo "== acceptance part done" >> "$SUM"
cat "$SUM"
