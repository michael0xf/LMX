#!/bin/bash
# run-prepare.sh: prepare.sh of pkt 71 into a scratch directory outside the checkout (mac-haiku, 30 December 2026).
# Mac has no `realpath -m`: a shell function that prints the absolute path stands in for it, the repository files stay as they are.
set -eu
realpath() { python3 -c 'import os,sys; print(os.path.abspath(sys.argv[-1]))' "$@"; }
export -f realpath
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
rm -rf "$W"
mkdir -p "$W"
cd "$ROOT"
bash "$ROOT/lmx-dev/review/astra/collection/turns/prepare.sh" "$W/work"
echo "prepared: $W/work"
