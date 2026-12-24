#!/bin/bash
# setup_kernel.sh BASE TREE TOOLDIR KID (haiku, 24 December 2026): the parts of one interpreted count: the generation folder (the tool of TOOLDIR with its
# text beside it, the kernel sources of TREE), the population (the expected-0 rows of TREE's acceptance table), the kernel label, and the turn wrapper
# built from count/wrapper/acceptance_run.lm2 by count/wrapper/build_wrapper_wsl.sh. The wrapper folder must not exist yet.
set -u
BASE=$1; TREE=$2; TOOLDIR=$3; KID=$4
GEN=$BASE/gen; WRAP=$BASE/wrapper
mkdir -p "$BASE/full" "$GEN/3" "$GEN/sources/kernel" || exit 2
ln -sf "$TOOLDIR/lmx" "$GEN/3/lmx" && ln -sf "$TOOLDIR/lmx.lmx" "$GEN/3/lmx.lmx" || exit 2
cp "$TREE"/lmx-dev/kernel-3/kernel/*.lm2 "$GEN/sources/kernel/" || exit 2
echo "$KID" > "$BASE/kernel-id"
# pop-all (a marker file in BASE, made before this script): every row of the table, whatever its expected exit (Opus, 24 December)
if [ -e "$BASE/pop-all" ]; then cp "$TREE/tools/lmx_dev/acceptance_cases.tsv" "$BASE/population.tsv" || exit 2
else awk -F'\t' '$1 ~ /^#/ || $4=="0"' "$TREE/tools/lmx_dev/acceptance_cases.tsv" > "$BASE/population.tsv"; fi
echo "population rows: $(awk -F'\t' '$1 !~ /^#/' "$BASE/population.tsv" | wc -l)"
[ -e "$WRAP" ] && { echo "wrapper folder exists: $WRAP"; exit 3; }
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/wrapper/build_wrapper_wsl.sh "$GEN" "$WRAP" "$TREE" > "$BASE/wrapper-build.out" 2>&1
echo "wrapper build exit $?"; tail -n 2 "$BASE/wrapper-build.out" | cut -c1-200
