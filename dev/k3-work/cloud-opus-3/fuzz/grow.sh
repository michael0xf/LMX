#!/bin/sh
# grow.sh <door> <first number> <how many> [<times>]: the numbers of grow.lm2 through the plain door in $(nproc) processes; build/cloud-opus-3/<door>/grow.txt takes the GROW lines, the slowest first
set -u
REPO=$(cd "$(dirname "$0")/../../../.." && pwd); D=${OUT:-$REPO/build/cloud-opus-3}/$1; J=$(nproc); P=$((($3 + J - 1) / J)); k=0
export CO3_TIMES=${4:-2000} CO3_SECONDS=${CO3_SECONDS:-3} CO3_FILES=$REPO/build/cloud-opus-3/files.txt
while [ $k -lt "$J" ]; do CO3_FROM=$(($2 + k * P)) CO3_COUNT=$P "$D/plain.d/lmx" > "$D/grow.$k" & k=$((k + 1)); done; wait
cat "$D"/grow.[0-9]* | grep -a '^GROW' | sort -t'|' -k3,3r -k1,1 > "$D/grow.txt"; echo "$1: $((P * J)) texts of a unit, $(grep -c . "$D/grow.txt") grow faster than their length"
