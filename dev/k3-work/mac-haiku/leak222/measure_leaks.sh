#!/bin/sh
# The count of leaked blocks of a translation: /usr/bin/leaks --atExit around product 2 translating its kernel (the same run as the
# product 3 step of generations_mac.py: TOOL recipe.lm2 KERNEL tool-program.lm2 FOLDER, run in FOLDER). The report is OUT/leaks.out; the
# summary line (`N leaks for M total leaked bytes`) is printed. Each run goes through the memory window.
#   sh dev/k3-work/mac-haiku/leak222/measure_leaks.sh TOOL KERNEL_ROOT OUT (not there yet)
# Run from the root of the checkout. KERNEL_ROOT is the kernel-3 folder (recipe.lm2, tool-program.lm2, kernel/).
set -u
[ "$#" = 3 ] || { echo "usage: sh $0 TOOL KERNEL_ROOT OUT (not there yet)" >&2; exit 2; }
T=$1
K=$2
O=$3
[ ! -e "$O" ] || { echo "exists: $O" >&2; exit 2; }
mkdir -p "$O" || exit 2
A=$(cd "$O" && pwd)
T=$(cd "$(dirname "$T")" && pwd)/$(basename "$T")
K=$(cd "$K" && pwd)
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 60 --mib 800 "mac-haiku: leaks count of product 2 translating the kernel ($(basename "$(dirname "$(dirname "$T")")"))" -- sh -c "cd '$A' && /usr/bin/leaks --atExit -- '$T' '$K/recipe.lm2' '$K' '$K/tool-program.lm2' '$A' > '$A/leaks.out' 2>&1"
code=$?
echo "measure exit: $code"
grep -E 'leaks for|Process [0-9]+:' "$A/leaks.out" | tail -n 2
exit $code
