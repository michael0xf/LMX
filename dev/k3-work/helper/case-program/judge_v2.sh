#!/bin/sh
# judge_v2.sh (helper, 26 December 2026): runs tools/lm3/case/judge_prepare.sh (the one-start preparation judge, unchanged) over the whole
# acceptance table of the kernel 221 export, with the case program of this folder (product v2) as LMX_PREPARE. The judge's own outputs go to
# /tmp/helper-case-program/judge (never build/ or build2/). In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/judge_v2.sh helper-v2"
set -u
TAG=${1:?usage: judge_v2.sh TAG}
CHECKOUT=/tmp/k3-tree-opus-j221
OUT=/tmp/helper-case-program/judge
LMX_PREPARE=/tmp/helper-case-program/bin/v2
REPO=/mnt/c/Nyasha_Planet/LMX
export CHECKOUT OUT LMX_PREPARE REPO
mkdir -p "$OUT" || exit 2
bash "$REPO/tools/lm3/case/judge_prepare.sh" "$TAG" all
echo "judge exit $?"
