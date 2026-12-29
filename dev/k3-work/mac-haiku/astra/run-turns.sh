#!/bin/bash
# run-turns.sh: check-turns.sh of pkt 71 with the tool two, without LMX_GUARD (the quarantine is skipped) (mac-haiku).
set -eu
. "$(dirname "$0")/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
cd "$ROOT"
bash lmx-dev/review/astra/collection/turns/check-turns.sh "$W/build/two/lmx"
