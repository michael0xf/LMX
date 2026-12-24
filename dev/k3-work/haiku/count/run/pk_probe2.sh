#!/bin/bash
# pk_probe2.sh (haiku, 24 December 2026): the same five rows, with the numbers library beside the generation sources (gen/libraries/numbers, the preparer looks there); see pk_probe.sh: the five rows of the count over f9373e0f9 that the preparer refused (the numbers library's test files were not
# in the extracted tree; now lmx-dev/libraries is extracted and case_one.sh passes the note's packages). A probe base next to the count's own folder:
# the same generation and wrapper, its own full/ folder. Rows by their index in the population of the count (0-based, comment lines skipped).
set -u
SRC=/tmp/k3-haiku-count-j192
P=/tmp/k3-haiku-pk-probe2
TREE=/tmp/k3-haiku-tree-f9373e0f9
L=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run
mkdir -p "$P/wrapper/product" "$P/full" || exit 2
mkdir -p "$P/gen/libraries" && ln -sfn "$SRC/gen/3" "$P/gen/3" && cp -a "$SRC/gen/sources" "$P/gen/sources" && cp -a /tmp/k3-haiku-tree-f9373e0f9/lmx-dev/libraries/numbers "$P/gen/libraries/numbers"
ln -sfn "$SRC/wrapper/product/acceptance-run" "$P/wrapper/product/acceptance-run"
ln -sfn "$SRC/wrapper/product/acceptance-run.lmx" "$P/wrapper/product/acceptance-run.lmx"
cp "$SRC/population.tsv" "$P/population.tsv"
cp "$SRC/kernel-id" "$P/kernel-id"
for n in decimal_compare decimal_ops decimal_values operator_branches power_check; do
  awk -F'\t' -v c="$n" '$1 !~ /^#/ { if ($1 == c) { print n; exit } n++ }' "$P/population.tsv"
done | xargs -P 4 -I{} bash "$L/case_one.sh" "$P" "$TREE" {}
echo "PK-PROBE-END $(date +%H:%M:%S)"
