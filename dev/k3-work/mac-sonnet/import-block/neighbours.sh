#!/bin/sh
# the neighbour rows of import-block: sh dev/k3-work/mac-sonnet/import-block/neighbours.sh OUTFOLDER  (from the repository root; reads mac-sonnet's scratchpad, writes OUTFOLDER only)
S=/private/tmp/claude-501/s/055008127824/scratchpad
mkdir -p "${1:?the output folder}"
OUT=$(cd "$1" && pwd)
export LMX_PREPARE=$(LMX_PREPARE_CACHE="$OUT/ppcache" sh tools/lmx_dev/prepare_program.sh "$PWD/build/mac/tool228/3/lmx" 2>"$OUT/pp.err" | tail -1)
[ -x "$LMX_PREPARE" ] || { echo "no preparer: $OUT/pp.err"; exit 4; }
export LMX_KERNEL_TEST_ROOT=$S/ib
python3 -I $S/rt/pkgrows.py $S/evib/3/lmx $S/ib $S/ib_neigh.tsv "$OUT/rows" > "$OUT/result.txt" 2>&1
grep "EXPECTED\|not as expected" "$OUT/result.txt"
