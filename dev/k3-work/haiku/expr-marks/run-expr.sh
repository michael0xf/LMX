#!/bin/sh
# run-expr.sh (haiku, 28 Dec 2026; opus: the row of the expression with marks, for 231, after the marks check: `value :int 7 {color: b} + {end: b} 1`
# gives 8 on both roads beside its control `value :int 7 + 1` without marks). Two tools, one after the other, one job each: the product of the
# marks check (new builder) and the ready tool of 229 (stock). Tree: the marks check's tree (/tmp/k3-haiku-marks-check/tree).
# Runs in WSL through room_wsl_q.sh only; start it after the marks check's FAST-DONE (its product is made there).
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/expr-marks
NEW=/tmp/k3-coder-fast-haiku-marks/generations/tool-gcc/lmx
STOCK=/tmp/k3-opus-tool229b/lmx
T=/tmp/k3-haiku-marks-check/tree
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
for f in expr_plain.lm2 expr_marks.lm2 expr_gives.lm2 expr_lead_plain.lm2 expr_lead.lm2 expr_rows.tsv; do
    test -f "$S/$f" || { echo "no $f"; exit 2; }
done
test -x "$NEW" && test -f "$(dirname "$NEW")/lmx.lmx" || { echo "no new tool with its text beside it: $NEW"; exit 2; }
test -x "$STOCK" && test -f "$(dirname "$STOCK")/lmx.lmx" || { echo "no stock tool with its text beside it: $STOCK"; exit 2; }
cp "$S/expr_plain.lm2" "$S/expr_marks.lm2" "$S/expr_gives.lm2" "$S/expr_lead_plain.lm2" "$S/expr_lead.lm2" "$T/lmx-dev/kernel-3/tests/" || { echo "copy of the programs failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
grep -q '^expr_plain' "$C" || cat "$S/expr_rows.tsv" >> "$C"
cd "$T" || exit 2
for tag in new stock; do
    if [ "$tag" = new ]; then TOOL=$NEW; else TOOL=$STOCK; fi
    O=/tmp/k3-haiku-marks-check/expr-$tag
    rm -rf "$O"
    LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list expr_plain expr_marks expr_gives expr_lead_plain expr_lead > "$O.log" 2>&1
    echo "expr $tag exit $?"
    cut -c1-240 "$O/results.tsv" 2>/dev/null
done
echo "expr done $(date '+%H:%M:%S')"
