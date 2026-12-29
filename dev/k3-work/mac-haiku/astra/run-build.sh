#!/bin/bash
# run-build.sh: build-tools.sh of pkt 71 into scratch: the seed, baseline and generations one, two, three (mac-haiku, 30 December 2026).
set -eu
. "$(dirname "$0")/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
cd "$ROOT"
rm -rf "$W/build"
bash "$ROOT/lmx-dev/review/astra/collection/turns/build-tools.sh" "$W/work" "$W/build"
echo "generations built in $W/build"
