#!/bin/sh
# helper, 24 December 2026: the driver double_build.lm2 as a product. Arguments: the kernel folder (lmx-dev/kernel-3 of a tree), the tool, the
# build folder. The test folder of the product (the program) holds the driver, pair.lm2 (the comparer) and test_file.lm2 (TestFile, which
# is a test helper of tests/, not of kernel/). Prepared by prepare_case.sh, translated, compiled with TinyCC as run_list.sh does it.
# Run it through the room (tools/lmx_dev/room_wsl.sh); it does not run the product.
set -u
K3=$1
TOOL=$2
B=$3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "$B" && mkdir -p "$B" || exit 2
sh /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/prepare_case.sh "$K3" "$B" \
  /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/double-build/double_build.lm2 'DoubleBuild\kernel\run' > "$B.prep.out" 2>&1
echo "prepare exit $?"
[ -f "$B/recipe.lm2" ] || { echo "no recipe"; cat "$B.prep.out"; exit 2; }
T="$K3/tests"
cp "$T/pair.lm2" "$T/test_file.lm2" "$B/test/" || { echo "no pair.lm2 or test_file.lm2 under $T"; exit 2; }
echo "--- test folder:"; ls "$B/test"
# the shape prepare_case gives a kernel test with an entry (its lines 62-64 and the dotted root): the test folder is read into the system root
# by packages:, the root is one line `Group.group\method()` (the first backslash of the entry is the dot), and there is no program: line
printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$B/recipe.lm2"
printf 'DoubleBuild.kernel\\run()\n' > "$B/program.lm2"
echo "--- recipe:"; cat "$B/recipe.lm2"; echo "--- program.lm2:"; cat "$B/program.lm2"
cd "$B" && mkdir -p out && timeout 1500 "$TOOL" recipe.lm2 . program.lm2 out > tool.out 2> tool.err
echo "translate exit $?"
head -c 600 tool.out; echo
cc=$(ls out/*.c 2>/dev/null | head -n 1)
[ -n "$cc" ] || { echo "no C file"; exit 2; }
timeout 300 "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -o out/lmx "$cc" "$AT" > build.out 2>&1
echo "compile exit $?"
