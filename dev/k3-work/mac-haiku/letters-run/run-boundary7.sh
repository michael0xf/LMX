#!/bin/sh
# run-boundary7.sh (mac-haiku, 28 December 2026): the boundary rows of the seventh generation, as mac-opus asked (the bare path; the
# declared-only nested group): both roads. The outputs are build/mac-haiku/ov7c-boundary-*.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
G=build/mac-haiku/letters-gen-overlay7
L=dev/k3-work/mac-haiku/letters-part
ACC=dev/k3-work/mac/mac_acceptance.sh
cp -f $L/programs/*.lm2 $G/sources/programs/ || exit 1
run() {
    road=$1; table=$2; out=$3
    echo "=== table $table, road $road, out $out"
    if [ -e "$out" ] || [ -e "$out.work" ]; then echo "out exists, skipped: $out"; return 0; fi
    env LMX_CASE_WAY="$road" sh "$ACC" "$G" "$out" --table "$table" --jobs 2
    echo "=== exit $? for $out"
}
run long  $L/ACCEPTANCE-BOUNDARY-ROWS.tsv        build/mac-haiku/ov7c-boundary-long
run short $L/ACCEPTANCE-BOUNDARY-LETTER-ROWS.tsv build/mac-haiku/ov7c-boundary-short
echo "=== boundary rows of the seventh generation done"
