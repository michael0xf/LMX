#!/bin/bash
# One built acceptance program started from folders of different name length: the answer must not depend on the length of its own path.
#   bash argv0_lengths.sh <product folder: lmx and lmx.lmx> <checkout> <case> <from length> <to length> [<out folder>]
# Four starts at once, 60 s and 1212 MiB each; one line per length of the program's path: the length, the exit, the first difference said.
set -u
P=$1; T=$2; CASE=$3; FROM=$4; TO=$5; O=${6:-/tmp/k3-argv0-$$}
mkdir -p "$O" && cd "$T" || exit 2
M=$(ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
one() {
    pad=$(( $1 - ${#O} - 5 )); [ "$pad" -ge 1 ] || { echo "$1 is shorter than the out folder allows"; return; }
    d="$O/$(printf 'y%.0s' $(seq 1 "$pad"))"; mkdir -p "$d"; ln -sf "$P/lmx" "$d/lmx"; ln -sf "$P/lmx.lmx" "$d/lmx.lmx"
    ( ulimit -v $((1212 * 1024)); LMX_KERNEL_TEST_ROOT=$T LMX_KERNEL_TEST_MODULES="$M" LMX_KERNEL_TEST_CASE=$CASE timeout 60 "$d/lmx" > "$O/$1.out" 2>&1
      echo "path $1 exit $? $(grep -A1 'the graphs differ' "$O/$1.out" | tr '\n' ' ' | cut -c1-90)" > "$O/$1.res" )
}
for n in $(seq "$FROM" "$TO"); do one "$n" & while [ "$(jobs -rp | wc -l)" -ge 4 ]; do sleep 0.1; done; done; wait
cat "$O"/*.res | sort -V
