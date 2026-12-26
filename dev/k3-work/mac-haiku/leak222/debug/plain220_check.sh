#!/bin/sh
# The nested-run probe (debug/interp_nested_nopiece.lm2) on kernel-3 of 700447ced0 with no share: a clean copy of that commit, its own seed
# built with its own flags at -O1 (the generation-1 tool of that kernel), then the case through the memory window with 5 minutes.
# The expected exit is 57 (50 + 7). Any other value means the fault is older than the shares of 221.
#   sh dev/k3-work/mac-haiku/leak222/debug/plain220_check.sh
# Run from the root of the checkout; the copy is under build/mac-haiku/plain220.
set -u
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
D=dev/k3-work/mac-haiku/leak222/debug
P=/Users/mtk0xf/nyahska_planet/git/LMX/build/mac-haiku/plain220
rm -rf "$P"
mkdir -p "$P/kern" "$P/seed" "$P/tool" || exit 2
git archive 700447ced0 lmx-dev/kernel-3 | tar -x -C "$P/kern" --strip-components=2 || { echo "archive of kernel-3 failed"; exit 2; }
git archive 700447ced0 seed/linux | tar -x -C "$P/seed" || { echo "archive of seed failed"; exit 2; }
SEED="$P/seed/seed/linux"
FL=$(sh -ec '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\n%s\n" "$CFLAGS" "$LIBS"' sh "$SEED/lmx.build") || { echo "no flags of the seed"; exit 2; }
CF=$(printf '%s\n' "$FL" | sed -n 1p)
LB=$(printf '%s\n' "$FL" | sed -n 2p)
cp "$SEED/lmx.lmx" "$P/tool/lmx.lmx" || exit 2
(cd "$SEED" && clang $CF -O1 -o "$P/tool/lmx" lmx.c $LB) || { echo "the seed of 700447ced0 does not build"; exit 2; }
echo "seed tool of 700447ced0 built"
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 5 --mib 400 "mac-haiku: nested-run probe on 700447ced0 with no share" -- python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$P/kern" "$P/tool/lmx" "$D/interp_nested_nopiece.lm2" 'PieceRow2\run' "$P/case" > "$P/case.log" 2>&1
echo "700447ced0 without shares: $(grep '^program exit' "$P/case.log" | tail -n 1)"
echo "tool words: $(grep -i 'refus\|tool:' "$P/case.log" | head -n 2 | cut -c1-160 | tr '\n' ' ')"
