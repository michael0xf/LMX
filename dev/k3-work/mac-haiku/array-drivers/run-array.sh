#!/bin/sh
# run-array.sh (mac-haiku, 28 December 2026): the eight drivers of the array expressions (the contract's source with a driver that returns
# 0 when the element checks hold, 1 otherwise) on the clean 230: the translator road and the interpreter road. The outputs are
# build/mac-haiku/arr-long and build/mac-haiku/arr-short.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
D=dev/k3-work/mac-haiku/array-drivers
G=build/mac-haiku/g230-mine
ACC=dev/k3-work/mac/mac_acceptance.sh
cp -f $D/drivers/*.lm2 $G/sources/programs/ || exit 1
[ -e build/mac-haiku/arr-long ] || env LMX_CASE_WAY=long sh $ACC $G build/mac-haiku/arr-long --table $D/ACCEPTANCE-ARRAY-LONG.tsv --jobs 2
[ -e build/mac-haiku/arr-short ] || env LMX_CASE_WAY=short sh $ACC $G build/mac-haiku/arr-short --table $D/ACCEPTANCE-ARRAY-SHORT.tsv --jobs 2
echo "=== array drivers done"
