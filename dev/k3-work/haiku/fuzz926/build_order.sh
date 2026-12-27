#!/bin/sh
# build_order.sh (haiku, 27 Dec 2026): the generator of the cloud fuzz sources with the order rule (always on; FUZZ_ORDER=1 turns it off, see the README
# of cloud-fable-1), built by the 225 tool (/tmp/k3-opus-t225d/lmx) into /tmp/k3-haiku-fuzz/build/fuzz (WSL). Run in the room.
mkdir -p /tmp/k3-haiku-fuzz || exit 2
exec > /tmp/k3-haiku-fuzz/build_order.log 2>&1
TOOL=/tmp/k3-opus-t225d/lmx
export TOOL
echo "build start $(date '+%H:%M:%S') tool $TOOL"
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/cloud-fable-1/fuzz/build.sh /tmp/k3-haiku-fuzz/build/fuzz
echo "build exit $? at $(date '+%H:%M:%S')"
