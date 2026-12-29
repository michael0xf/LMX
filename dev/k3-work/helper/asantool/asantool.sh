#!/bin/sh
# asantool.sh TOOLDIR TREE OUT (helper, 29 December 2026; opus's order, without the gaps): one tool of a generation under AddressSanitizer.
# TOOLDIR is the generation's b/3 folder (lmx.c, lmx.build, lmx, lmx.lmx); TREE is the opus tree (copied to OUT/tree; the copy is used).
# (0) the tool's C is built under ASan with the switches of its lmx.build (no ulimit: ASan needs the address space).
# (1) the tool translates the kernel of its own tree as the generations do (tool recipe.lm2 kernel-3 tool-program.lm2 OUTDIR, cwd OUTDIR), by the
#     plain tool and by the ASan tool, the ASan tool plain and with LMX_POISON_FREED=1; ASAN_OPTIONS=detect_leaks=0:allocator_may_return_null=1.
#     The outputs (C and text) are compared with the plain tool's (cmp).
# (2) the small program reader_check and the library row fx_library_foldl_catch_all by acceptance with the ASan tool, plain and poisoned.
# One at a time. Summary: OUT/summary.txt, with the first ASan report in full (stacks: freed by, read at).
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
TD=$1; SRC=$2; OUT=$3
BIN=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
SUM=$OUT/summary.txt
rm -rf "$OUT"
mkdir -p "$OUT" || exit 2
cp -a "$SRC" "$OUT/tree" || exit 2
TREE=$OUT/tree
K=$TREE/lmx-dev/kernel-3
{
    echo "tool folder: $TD"
    echo "tool C: sha256 $(sha256sum "$TD/lmx.c" | cut -c1-16), bytes $(wc -c < "$TD/lmx.c")"
    echo "tree (copy of): $SRC"
} > "$SUM"
mkdir -p "$OUT/asan" || exit 2
cp "$TD/lmx.c" "$OUT/asan/lmx.c" && cp "$TD/lmx.build" "$OUT/asan/lmx.build" && cp "$TD/lmx.lmx" "$OUT/asan/lmx.lmx" || exit 2
HERE=$TREE/tools/lmx_dev
CHECKOUT=$TREE
TAB=$(printf '\t')
export HERE CHECKOUT TAB ATOMIC=$BIN
cd "$TREE" || exit 2
. tools/lmx_dev/target_row.sh
lmx_target "$TD/lmx.build" "$BIN" || { echo "lmx_target failed" >> "$SUM"; exit 2; }
gcc -std=gnu11 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer $CFLAGS \
    -o "$OUT/asan/lmx" "$OUT/asan/lmx.c" $LMX_CSOURCES $LIBS > "$OUT/asan/build.out" 2>&1
code=$?
echo "asan build of the tool's C: exit $code, binary $(wc -c < "$OUT/asan/lmx" 2>/dev/null) bytes" >> "$SUM"
[ "$code" -eq 0 ] || { echo "== stopped: the ASan build failed" >> "$SUM"; exit 2; }
cp "$TD/lmx.lmx" "$OUT/asan/lmx.lmx" || exit 2
export ASAN_OPTIONS=detect_leaks=0:allocator_may_return_null=1
# translate NAME TOOL [ENV]: the tool translates the kernel of TREE into OUT/NAME (as the generations do)
translate() {
    d=$OUT/$1
    mkdir -p "$d" || return 2
    ( cd "$d" && exec env $3 timeout 5400 "$2" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$d" > "$d/run.out" 2> "$d/run.err" )
    code=$?
    echo "translate $1 ($3): exit $code, C $(wc -c < "$d/lmx.c" 2>/dev/null) bytes, text $(wc -c < "$d/lmx.lmx" 2>/dev/null) bytes, ASan reports $(grep -c 'ERROR: AddressSanitizer' "$d/run.err" 2>/dev/null), UBSan $(grep -c 'runtime error:' "$d/run.err" 2>/dev/null)" >> "$SUM"
}
translate plain "$TD/lmx" "X=1"
translate asan-plain "$OUT/asan/lmx" "X=1"
translate asan-poison "$OUT/asan/lmx" "LMX_POISON_FREED=1"
for n in asan-plain asan-poison; do
    if cmp -s "$OUT/plain/lmx.c" "$OUT/$n/lmx.c" && cmp -s "$OUT/plain/lmx.lmx" "$OUT/$n/lmx.lmx"; then
        echo "$n: C and text EQUAL to the plain tool's (C $(wc -c < "$OUT/$n/lmx.c") bytes)" >> "$SUM"
    else
        echo "$n: DIFFERS from the plain tool's" >> "$SUM"
    fi
done
# the small program and the library row, by acceptance with the ASan tool
for row in reader_check fx_library_foldl_catch_all; do
    if [ "$row" = fx_library_foldl_catch_all ]; then
        [ -f "$K/programs/fx_library_foldl_catch_all.lm2" ] || cp -rn "/tmp/k3-tree-opus-t232o/lmx-dev/kernel-3/programs" "$K/" || exit 2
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
        mkdir -p "$d"
        ( cd "$TREE" && exec env LMX_CASE_WAY=short LMX_KEEP=0 $ENVX timeout 5400 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$TREE" "$OUT/asan/lmx" "$d" --jobs 1 --table "$table" "$row" > "$d/acc.out" 2>&1 )
        echo "acceptance $row ($mode, ASan tool): exit $?; $(awk -F'\t' '{print $2}' "$d/results.tsv" 2>/dev/null | head -n 1 | cut -c1-120); ASan in tool.err $(grep -l 'ERROR: AddressSanitizer' "$d"/*/tool.err "$d"/*/*/tool.err 2>/dev/null | wc -l) case(s)" >> "$SUM"
    done
done
# the first ASan report in full (both stacks: who freed, who reads)
first=$(grep -l 'ERROR: AddressSanitizer' "$OUT"/plain/run.err "$OUT"/asan-plain/run.err "$OUT"/asan-poison/run.err "$OUT"/acc-*/*/tool.err "$OUT"/acc-*/*/*/tool.err "$OUT"/acc-*/*/*/run.err 2>/dev/null | head -n 1)
if [ -n "$first" ]; then
    echo "== FIRST ASan REPORT in $first:" >> "$SUM"
    sed -n '/ERROR: AddressSanitizer/,/SUMMARY/p' "$first" | head -n 80 >> "$SUM"
else
    echo "== no ASan report in any run" >> "$SUM"
fi
echo "== done" >> "$SUM"
cat "$SUM"
