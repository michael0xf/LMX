#!/bin/sh
# one_open.sh (speed, 23 December 2026), in WSL, after short.sh:  sh one_open.sh RUN TOOL_FOLDER case...
# Astra's finding 1: the program file is opened once, and the head of the C is of the text beside it, by both ways.
set -u
RUN=${1:?}
TOOL=${2:?}
shift 2
W=/tmp/k3-speed-$RUN
for one in "$@"; do
    C=$W/short/$one
    for way in long short; do
        recipe=$C/src/recipe.lm2
        [ $way = short ] && recipe=$C/short.recipe.lm2
        mkdir -p "$C/traced-$way"
        strace -f -e trace=openat -o "$C/$way.trace" "$TOOL/lmx" "$recipe" "$C/src" "$C/src/program.lm2" "$C/traced-$way" > /dev/null 2>&1
        said=$(sed -n 2p "$C/traced-$way/lmx.c" | awk '{print $3}')
        echo "$one $way: exit $?, program.lm2 opened $(grep -c 'src/program.lm2"' "$C/$way.trace") times; the head says $said bytes, lmx.lmx is $(wc -c < "$C/traced-$way/lmx.lmx")"
    done
done
