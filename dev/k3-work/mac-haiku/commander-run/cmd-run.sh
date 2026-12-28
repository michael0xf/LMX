#!/bin/sh
# mac-haiku, 28 December 2026: the Commander (docs/com.mtk.map/lmx_commander/native, main a24715a10) translated by two tools, z3 and the clean 230, each raw product kept; then the methods of the program compared (program_methods.py, word Nc).
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
K=dev/k3-work/mac-haiku/commander-run/build_keep.sh
for name in z3 230; do
    case $name in
        z3) tool=build/texts/mc/z3/lmx ;;
        230) tool=build/mac/g230/3/lmx ;;
    esac
    out=build/mac-haiku/cmd-$name
    if [ -e "$out" ]; then echo "exists, skipped: $out"; continue; fi
    sh "$K" "$tool" "$out"
    echo "=== translation exit $? for $name"
done
python3 -I dev/k3-work/texts/twin/program_methods.py build/mac-haiku/cmd-z3/commander/product/lmx.c build/mac-haiku/cmd-230/commander/product/lmx.c Nc > dev/k3-work/mac-haiku/commander-run/METHODS.txt 2>&1
echo "=== compare exit $?; result in dev/k3-work/mac-haiku/commander-run/METHODS.txt"
