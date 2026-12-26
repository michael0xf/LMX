#!/bin/sh
# asan_case.sh <source file> <entry | -> <out folder, not there yet> [<packages>]: any program or test of the kernel built with AddressSanitizer and UBSan over an arena that leaves poisoned bytes
# between its pieces (arena_gaps.sh). `Name\run` as in the acceptance table; - for a program with root lines of its own. TOOL: the kernel's tool. Then run <out>/product/lmx.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../../../.." && pwd); T=$REPO/lmx-dev/kernel-3
TOOL=${TOOL:-/home/mtk/k3-tool/lmx}; FILE=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); OUT=$3
[ -x "$TOOL" ] || { echo "no tool: $TOOL" >&2; exit 2; }
[ ! -e "$OUT" ] || { echo "the out folder is there already: $OUT" >&2; exit 2; }
mkdir -p "$OUT/product"; OUT=$(cd "$OUT" && pwd)
LMX_CASE_PACKAGES=${4:-} sh "$REPO/tools/lmx_dev/prepare_case.sh" "$T" "$OUT/sources" "$FILE" "$2"
sh "$HERE/arena_gaps.sh" "$OUT/sources/kernel/arena.lm2"
"$TOOL" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > "$OUT/tool.out" 2>&1 || { grep -v '^tool: text' "$OUT/tool.out" | head; exit 2; }
. "$REPO/tools/lmx_dev/target_row.sh"; . "$REPO/tools/lmx_dev/packages.sh"
lmx_target "$OUT/product/lmx.build"; packages_apply "$OUT/sources.packages"
gcc -O1 -g -w $CFLAGS -Wno-error -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize=alignment -o "$OUT/product/lmx" "$OUT/product/lmx.c" $LMX_CSOURCES $LIBS
echo "built $OUT/product/lmx"
