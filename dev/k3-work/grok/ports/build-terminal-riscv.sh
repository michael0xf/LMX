#!/bin/sh
# Build the terminal Commander for Linux RISC-V 64 with the host Tool.
set -eu
root=/mnt/c/Nyasha_Planet/LMX
here=$root/dev/k3-work/grok/ports
out=${1:-/tmp/lmx-ports/terminal-riscv}
tool=${TOOL:-/home/mtk/k3-tool/lmx}
chmod +x "$here/riscv-cc.sh"
rm -rf "$out"
mkdir -p "$out"
cd "$root"
CC="$here/riscv-cc.sh" HOSTCC=gcc TARGET=linux LMX_DB_CLIENTS=0 LMX_NO_GRAPHICS=1 LMX_NO_AUDIO=1 \
    sh docs/com.mtk.map/lmx_commander/native/build.sh "$tool" "$out"
file "$out/lmx_commander"
echo "built terminal riscv $out/lmx_commander"
