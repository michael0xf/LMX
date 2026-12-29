#!/bin/bash
# run-idle-count.sh: the commands of IdleLarge.run with the tool two and with the baseline (the tree before) (mac-haiku).
set -eu
. "$(dirname "$0")/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
LOG=$ROOT/build/mac-haiku/astra
mkdir -p "$LOG"
cd "$ROOT"
bash lmx-dev/review/astra/collection/turns/idle/check-idle.sh "$W/build/two/lmx" --count-only > "$LOG/count-two.txt" 2>&1
bash lmx-dev/review/astra/collection/turns/idle/check-idle.sh "$W/build/baseline/lmx" --count-only > "$LOG/count-before.txt" 2>&1
echo "counts written"
