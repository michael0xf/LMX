#!/bin/sh
# helper, 26 December 2026: builds the share program for Windows: a win32 .exe, cross compiled in WSL by x86_64-win32-tcc, with the lmxcore
# package (the C core process.c, process.h) that tools/lm3/build.sh does not take in program mode. It runs build_win.sh (a copy of
# tools/lm3/build.sh, three lines changed: see its diff), through the room (WSL). The product runs on Windows under Git Bash.
# Usage (in WSL, through room_wsl.sh):  sh win_build_share.sh PROGRAM.lm2 OUT.exe [TOOL]
#   TOOL defaults to /home/mtk/k3-tool/lmx (kernel 18faae8e5, its COMMIT beside it). OUT.exe gets OUT.lmx beside it, as build.sh leaves it.
set -u
P=${1:?usage: win_build_share.sh PROGRAM.lm2 OUT.exe [TOOL]}
OUT=${2:?usage: win_build_share.sh PROGRAM.lm2 OUT.exe [TOOL]}
TOOL=${3:-/home/mtk/k3-tool/lmx}
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$(dirname "$OUT")" || exit 2
LM3_TARGET=win LM3_PROGRAM="$P" LM3_ENTRY='Share\run' LM3_CASE_PACKAGES=lmxcore LM3_PACKAGE_DIR=/tmp/share-trial-helper/libs \
    sh "$HERE/build_win.sh" "$TOOL" "$OUT"
