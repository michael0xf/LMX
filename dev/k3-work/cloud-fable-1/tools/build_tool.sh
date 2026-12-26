#!/bin/sh
# build_tool.sh [<checkout>] [<out folder>] : the tool of the checkout's kernel (lmx-dev/kernel-3) on a machine that is not the WSL of the project.
# The seed's tool (seed/linux) translates the kernel's sources (product 1), product 1's tool translates them (product 2), product 2's tool
# once more (product 3); products 2 and 3 are compared byte for byte, the C and the text. The steps are those of tools/lmx_dev/generations_wsl.sh,
# which is not run here because it asks for the libatomic of Ubuntu 22.04 by its SHA-256; this machine's libatomic is taken instead.
# The compiler is the pinned TinyCC 0.9.27 of seed/README.md, unpacked to /home/mtk/.local/opt/lmx-tcc-jammy/root.
# The tool that stands at the end: <out>/3/lmx with lmx.c, lmx.lmx, lmx.build beside it; COMMIT holds the commit of the checkout.
# Exit: 0 the fixed point holds; 1 it does not; 2 a step failed.
set -u
CHECKOUT=${1:-$(cd "$(dirname "$0")/../../../.." && pwd)}
OUT=${2:-$CHECKOUT/build/cloud-fable-1/tool}
R=${LMX_TCC_ROOT:-/home/mtk/.local/opt/lmx-tcc-jammy/root}
# LMX_TCC: another TinyCC, the whole command (the trial of a newer TinyCC)
TCC=${LMX_TCC:-"$R/usr/bin/tcc -B$R/usr/lib/x86_64-linux-gnu/tcc"}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1}
K=$CHECKOUT/lmx-dev/kernel-3
[ -f "$K/recipe.lm2" ] && [ -d "$K/kernel" ] || { echo "no lmx-dev/kernel-3 under $CHECKOUT" >&2; exit 2; }
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT" >&2; exit 2; }
mkdir -p "$OUT/1" "$OUT/2" "$OUT/3" "$OUT/4" || exit 2
. "$CHECKOUT/tools/lmx_dev/target_row.sh"
compile() { # <folder>: its lmx.c into its lmx, by the row of its lmx.build
    lmx_target "$1/lmx.build" "$ATOMIC"
    $TCC $CFLAGS -o "$1/lmx" "$1/lmx.c" $LIBS > "$1/compile.out" 2>&1 || { echo "TinyCC refused $1/lmx.c: $(head -n 2 "$1/compile.out")" >&2; exit 2; }
}
translate() { # <tool folder> <product folder>
    ( cd "$2" && "$1/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$2" > "$2/tool.out" 2>&1 ) || { echo "the tool of $1 stopped: $(head -n 3 "$2/tool.out")" >&2; exit 2; }
    [ -f "$2/lmx.c" ] || { echo "no C in $2" >&2; exit 2; }
}
cp "$CHECKOUT/seed/linux/lmx.c" "$CHECKOUT/seed/linux/lmx.lmx" "$OUT/1/" || exit 2
[ -f "$CHECKOUT/seed/linux/lmx.build" ] && cp "$CHECKOUT/seed/linux/lmx.build" "$OUT/1/"
compile "$OUT/1"
translate "$OUT/1" "$OUT/2"; compile "$OUT/2"
translate "$OUT/2" "$OUT/3"; compile "$OUT/3"
translate "$OUT/3" "$OUT/4"
git -C "$CHECKOUT" log -1 --format=%H -- lmx-dev/kernel-3 > "$OUT/3/COMMIT" 2> /dev/null
if cmp -s "$OUT/3/lmx.c" "$OUT/4/lmx.c" && cmp -s "$OUT/3/lmx.lmx" "$OUT/4/lmx.lmx"; then
    echo "FIXED POINT: products 2 and 3 are equal; the tool is $OUT/3/lmx (kernel sources of $(cat "$OUT/3/COMMIT"))"
    exit 0
fi
echo "NO FIXED POINT: $OUT/3 and $OUT/4 differ"
exit 1
