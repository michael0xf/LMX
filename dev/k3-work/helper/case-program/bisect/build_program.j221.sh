#!/bin/sh
# build_program.sh NAME (helper, 26 December 2026): builds the case program of this folder (prepare.lm2, with case.lm2 beside it) into
# /tmp/helper-case-program/bin/NAME with the trial kernel tool 221, through tools/lm3/build.sh. The sources are the export of kernel 221
# (LM3_SOURCES: the tool has no COMMIT beside it). Run in WSL through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/build_program.sh NAME"
# Writes nothing into build/ or build2/. The product and its text (NAME.lmx) stay in /tmp/helper-case-program/bin.
set -u
NAME=${1:?usage: build_program.sh NAME}
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program
R=/mnt/c/Nyasha_Planet/LMX
OUTD=/tmp/helper-case-program/bin
mkdir -p "$OUTD" || exit 2
LM3_SOURCES=/tmp/k3-tree-opus-j221
export LM3_SOURCES
LM3_PROGRAM="$H/prepare.lm2"
LM3_ENTRY='Prepare\run'
export LM3_PROGRAM LM3_ENTRY
sh "$R/tools/lm3/build.sh" /tmp/k3-coder-fast-j221/generations/b/3/lmx "$OUTD/$NAME"
echo "build exit $?"
