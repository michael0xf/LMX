#!/bin/bash
# run-idle2.sh: the commands of IdleLarge.run (idle_l11) with the tree 234 tool and with the before tool build/mac/t233m/3/lmx,
# counted by the Mac copy of check-idle.sh (mac-haiku). Output: build/mac-haiku/astra2/idle/
set -eu
. "$(dirname "$0")/../astra/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
OUT=$ROOT/build/mac-haiku/astra2/idle
mkdir -p "$OUT"
cd "$ROOT"
bash "$ROOT/dev/k3-work/mac-haiku/astra2/idle-mac/check-idle.sh" "$ROOT/build/mac/t234/3/lmx" --count-only > "$OUT/count-234.txt" 2>&1
bash "$ROOT/dev/k3-work/mac-haiku/astra2/idle-mac/check-idle.sh" "$ROOT/build/mac/t233m/3/lmx" --count-only > "$OUT/count-before.txt" 2>&1
echo "idle counts written: $OUT"
