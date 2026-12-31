#!/bin/sh
# Translate the compact loader with the host Tool.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
export TOOL=/home/mtk/k3-tool/lmx
out=/tmp/lmx-ports/compact-stage
rm -rf "$out"
sh "$root/docs/com.mtk.map/lmx_commander/native/android/translate-loader.sh" "$out"
ls -l "$out/embedded.c" "$out/product"
