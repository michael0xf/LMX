#!/bin/bash
# run-turns2.sh TOOL: check-turns.sh of pkt 71 on mac's shared tree 234, without LMX_GUARD (the quarantine is skipped) (mac-haiku).
set -eu
. "$(dirname "$0")/../astra/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
cd "$ROOT"
bash lmx-dev/review/astra/collection/turns/check-turns.sh "$1"
