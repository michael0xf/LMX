#!/bin/sh
# reduce926.sh 225|224 (haiku, 27 Dec 2026): the reduction of the fuzz program 926 (step 2, the default size, as run-2-900-30 made it)
# on the roads c (TinyCC of the translator's C) and gc (gcc -O1 of the same C, the program's methods at O1), with the translator of kernel 225
# (Opus's build /tmp/k3-opus-t225d/lmx) or of 224. The fuzz tools are Opus's build in WSL (cloud-fable-1/fuzz/*.sh, one copy of the repository's).
# Folders are in /tmp/k3-haiku-reduce (WSL): nothing is written under the repository's build/ folder.
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script> 225
set -u
case "${1:-}" in
    225) TOOL=/tmp/k3-opus-t225d/lmx ;;
    224) TOOL=/tmp/k3-haiku-224-tool/lmx ;;
    *) echo "usage: reduce926.sh 225|224" >&2; exit 2 ;;
esac
mkdir -p /tmp/k3-haiku-reduce || exit 2
exec > "/tmp/k3-haiku-reduce/926-$1.log" 2>&1
export TOOL
FUZZ_BUILD=/tmp/k3-opus-fuzz225d/build/fuzz
export FUZZ_BUILD
FUZZ_ROADS="c gc"
export FUZZ_ROADS
W="/tmp/k3-haiku-reduce/926-$1"
echo "reduce926 start $(date '+%F %H:%M:%S') tool $TOOL roads $FUZZ_ROADS folder $W"
cd /mnt/c/Nyasha_Planet/LMX/dev/k3-work/cloud-fable-1/fuzz || exit 2
sh reduce.sh 926 2 "$W"
echo "reduce926 $1 exit $? at $(date '+%H:%M:%S')"
