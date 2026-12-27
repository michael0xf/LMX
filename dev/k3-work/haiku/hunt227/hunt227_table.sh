#!/bin/sh
# hunt227_table.sh TOOL OUTNAME [sample] (haiku, 27 Dec 2026): a table run of the 227 trial through hunt226/hunt_table.sh, with the 227 root
# (root227, the joint tree's kernel and tools) and, with `sample`, the 201-row sample of its table (sample227.tsv). Usage in the room:
#   ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_table.sh p227 p227
#   ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_table.sh m227 m227-s201 sample
set -u
TOOL=${1:?tool name: p227, z227 or m227}
OUTNAME=${2:?output name}
HERE=$(cd "$(dirname "$0")" && pwd)
export HUNT_CK=/tmp/k3-haiku-hunt/root227
if [ "${3:-}" = sample ]; then
  export HUNT_TABLE=/tmp/k3-haiku-hunt/sample227.tsv
fi
sh "$HERE/../hunt226/hunt_table.sh" "$TOOL" "$OUTNAME"
