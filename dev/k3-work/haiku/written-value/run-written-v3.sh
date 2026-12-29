#!/bin/sh
# run-written-v3.sh (haiku, 28 Dec 2026; opus: the written value v3, the marks probe and the s3921 lmx rows, in one fast check).
# Tree: a copy of join229 with apply_decl_value.py and apply_written_value.py (v3) applied, made on Windows in the scratchpad folder uncalled/wv3.
# Rows: decl_s3215 (7, the walk road), decl_gives (77, the interpreter road), decl_marks (77 when gives 8 holds for `value :int 7 {color: b} + {end: b} 1`),
# lmx_rows (77: s3921 03a 0, 04b 0, 04a 1). The ready tool of 229 (a folder with lmx and lmx.lmx). It detaches itself: log
# /tmp/k3-coder-fast-haiku-written3/log, last line FAST-DONE. Runs through room_wsl_q.sh only.
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/wv3
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/decl-value
W=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/written-value
L=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/lmx-half
TOOLDIR=/tmp/k3-opus-tool229b
D=/tmp/k3-haiku-written3
T=$D/tree
TAB=$(printf '\t')
rm -rf "$D"
mkdir -p "$T" || exit 2
test -f "$TOOLDIR/lmx" && test -f "$TOOLDIR/lmx.lmx" || { echo "no ready tool folder at $TOOLDIR"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
mkdir -p "$T/lmx-dev/kernel-3/tests" || exit 2
cp "$H/decl_gives.lm2" "$H/decl_s3215.lm2" "$W/decl_marks_gives.lm2" "$L/lmx_rows.lm2" "$T/lmx-dev/kernel-3/tests/" || { echo "copy of the tests failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
while IFS= read -r line; do
    n=${line%%$TAB*}; rest=${line#*$TAB}; e=${rest%%$TAB*}; en=${rest#*$TAB}
    printf '%s\t%s\t%s\t%s\t%s\n' "$n" "$n.lm2" "$en" "$e" 'written value v3, 28 Dec' >> "$C"
done < "$H/decl_rows.tsv"
printf '%s\t%s\t%s\t%s\t%s\n' decl_marks decl_marks_gives.lm2 'DeclValue\run' 77 'interpreter: value 8 with marks inside' >> "$C"
printf '%s\t%s\t%s\t%s\t%s\n' lmx_rows lmx_rows.lm2 'LmxRows\run' 77 's3921 lmx place: 0, 0, 1' >> "$C"
cd "$T" || exit 2
bash tools/lmx_dev/fast_check_wsl.sh haiku-written3 "$T" "$TOOLDIR" decl_s3215 decl_gives decl_marks lmx_rows
echo "fast check v3 started $(date +%H:%M:%S)"
