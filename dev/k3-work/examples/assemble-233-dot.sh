#!/bin/sh
# The base of the part array-dot (233): the joined tree of 232 (c2409cf9d + dev/k3-work/opus/base232/232.patch, its kernel), then array-dot with its programs.
#   sh dev/k3-work/examples/assemble-233-dot.sh TREE      (from the root of the checkout; TREE must not exist, under build/<agent>/)
# The kernel of the result is TREE/lmx-dev/kernel-3; the rows are dev/k3-work/examples/array-dot/ROWS.tsv, the table dev/k3-work/opus/base232/acceptance_cases-232.tsv.
set -e
mkdir -p "$1"
T=$(cd "$1" && pwd)
R=$PWD
git archive c2409cf9d lmx-dev/kernel-3 | tar -x -C "$T"
(cd "$T" && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn --include='lmx-dev/kernel-3/*' "$R/dev/k3-work/opus/base232/232.patch" && rm -rf .git)
python3 -B -I dev/k3-work/examples/array-dot/apply.py "$T/lmx-dev/kernel-3/kernel"
cp dev/k3-work/examples/array-dot/programs/*.lm2 "$T/lmx-dev/kernel-3/programs/"
echo "ASSEMBLED $T"
