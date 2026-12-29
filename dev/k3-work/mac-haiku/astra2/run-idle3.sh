#!/bin/bash
# run-idle3.sh TOOL BEFORE: the commands of IdleLarge.run counted by the Mac copy of check-idle.sh, for TOOL (mac's r2x) and for BEFORE
# (the 233M tool, build/mac/t233m). Both counts are kept with their exit codes (mac-haiku, 30 December 2026).
. "$(dirname "$0")/../astra/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/astra2
OUT=$ROOT/build/mac-haiku/astra2/idle
mkdir -p "$OUT"
cd "$ROOT" || exit 1
bash "$A/idle-mac/check-idle.sh" "$1" --count-only > "$OUT/count-tool.txt" 2>&1; echo "tool exit $?" >> "$OUT/count-tool.txt"
bash "$A/idle-mac/check-idle.sh" "$2" --count-only > "$OUT/count-before.txt" 2>&1; echo "before exit $?" >> "$OUT/count-before.txt"
tail -n 3 "$OUT/count-tool.txt" "$OUT/count-before.txt"
