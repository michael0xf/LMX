#!/bin/sh
# run-letters6.sh (mac-haiku, 28 December 2026): the letter rows of 231 on the sixth generation (the rule foreign_letter in
# state_node_to_int, two calls), in the acceptance form: the words of the refusal in the fifth column; L02_letter and L08_letter
# expect 126; L13 reads tests/. The rows are in dev/k3-work/mac-haiku/letters-part; the outputs are build/mac-haiku/ov6-*.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
G=build/mac-haiku/letters-gen-overlay6
L=dev/k3-work/mac-haiku/letters-part
ACC=dev/k3-work/mac/mac_acceptance.sh
cp -f $L/programs/*.lm2 $G/sources/programs/ || exit 1
cp -f $L/tests/sys_names_roundtrip.lm2 $L/tests/sys_names_roundtrip_letter.lm2 $G/sources/tests/ || exit 1
run() {
    road=$1; table=$2; out=$3
    echo "=== table $table, road $road, out $out"
    if [ -e "$out" ] || [ -e "$out.work" ]; then echo "out exists, skipped: $out"; return 0; fi
    env LMX_CASE_WAY="$road" sh "$ACC" "$G" "$out" --table "$table" --jobs 2
    echo "=== exit $? for $out"
}
run long  $L/ACCEPTANCE-ROWS.tsv        build/mac-haiku/ov6-letters-long
run long  $L/ACCEPTANCE-PAIR-ROWS.tsv   build/mac-haiku/ov6-pairs-long
run short $L/ACCEPTANCE-LETTER-ROWS.tsv build/mac-haiku/ov6-letters-short
echo "=== letter rows of the sixth round done"
