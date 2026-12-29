#!/bin/bash
# run-build.sh: build-tools.sh of pkt 71 into scratch: the seed, baseline and generations one, two, three (mac-haiku, 30 December 2026).
set -eu
. "$(dirname "$0")/shims.sh"
# macOS refuses ulimit -s 65536 (the hard limit is 65520): the shim sets the hard limit instead
ulimit() { if [ "$1" = "-s" ]; then builtin ulimit -s "$(builtin ulimit -Hs)" 2>/dev/null; else builtin ulimit "$@"; fi; }
export -f ulimit
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
cd "$ROOT"
rm -rf "$W/build"
bash "$ROOT/lmx-dev/review/astra/collection/turns/build-tools.sh" "$W/work" "$W/build"
echo "generations built in $W/build"
