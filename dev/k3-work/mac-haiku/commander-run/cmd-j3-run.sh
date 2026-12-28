#!/bin/sh
# mac-haiku, 28 December 2026: the Commander (docs/com.mtk.map/lmx_commander/native) translated by the new tool j3 (mac-opus, after the fix of the double name), compared with the clean 230 product by program_methods.py (word Nc). Nothing runs unless j3 is there.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
D=dev/k3-work/mac-haiku/commander-run
tool=build/texts/mc/j3/lmx
test -x "$tool" || { echo "j3 tool is not there: $tool"; exit 2; }
out=build/mac-haiku/cmd-j3
[ ! -e "$out" ] || { echo "exists, not repeated: $out"; exit 2; }
sh "$D/build_keep.sh" "$tool" "$out"
echo "=== translation exit $? for j3"
test -s build/mac-haiku/cmd-j3/commander/product/lmx.c || { echo "no product lmx.c from j3"; exit 3; }
python3 -I dev/k3-work/texts/twin/program_methods.py build/mac-haiku/cmd-230/commander/product/lmx.c build/mac-haiku/cmd-j3/commander/product/lmx.c Nc > $D/METHODS-j3.txt 2>&1
echo "=== compare exit $?; result in $D/METHODS-j3.txt"
