#!/bin/bash
# run-rows2.sh: the table of pkt 71 by mac_acceptance on the generation folder of gen-t234.sh (mac-haiku). Needs the table from table.py.
set -eu
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra2
cd "$ROOT"
rm -rf "$W/rows-out"
python3 -B dev/k3-work/mac-haiku/astra2/table.py /private/tmp/claude-501/s/431164140249/scratchpad/astra/work "$W/table.tsv"
env LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh "$W/gen" "$W/rows-out" --jobs 2 --table "$W/table.tsv"
