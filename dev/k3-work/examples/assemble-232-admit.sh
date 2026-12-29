#!/bin/sh
# The base of admit-compatible (232): c2409cf9d + dev/k3-work/opus/base232/232.patch (state 232x, which holds admit-compatible 85e5dc626), then fix_232x; the programs of
# mac-haiku's admit rows.
#   sh dev/k3-work/examples/assemble-232-admit.sh TREE      (from the root of the checkout; TREE must not exist, under build/<agent>/)
set -e
mkdir -p "$1"
T=$(cd "$1" && pwd)
R=$PWD
git archive c2409cf9d lmx-dev/kernel-3 | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --include='lmx-dev/kernel-3/*' "$R/dev/k3-work/opus/base232/232.patch" && rm -rf .git)
python3 -B -I dev/k3-work/examples/admit-compatible/fix_232x.py "$T/lmx-dev/kernel-3/kernel"
cp dev/k3-work/mac-haiku/admit/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
echo "ASSEMBLED $T"
