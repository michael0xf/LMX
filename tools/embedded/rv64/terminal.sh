#!/usr/bin/env bash
# Experimental standalone Commander for RV64GC Linux. See Grok's build-terminal-riscv.sh.
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(realpath -m "${1:?usage: terminal.sh OUTPUT_DIRECTORY}")
[[ ! -e "$out/LMX" ]] || { echo "Output already exists" >&2; exit 2; }
source "$here/prepare.sh"

native=$PWD/docs/com.mtk.map/lmx_commander/native
CC="$RV_CC" TARGET=linux LMX_START=full LMX_DB_CLIENTS=0 LMX_NO_GRAPHICS=1 LMX_NO_AUDIO=1 \
    sh "$native/build.sh" "$TOOL" "$work/terminal"
dest=$work/LMX
mkdir "$dest"
cp "$work/terminal"/{lmx_commander.lmx,lmx.sqlite} "$dest/"
riscv64-linux-gnu-strip --strip-unneeded "$work/terminal/lmx_commander" -o "$dest/lmx_commander"
file "$dest/lmx_commander" | grep 'RISC-V.*statically linked'
[[ $(dd if="$dest/lmx.sqlite" bs=1 skip=68 count=4 status=none) == LMXD ]]
LMX_KIT_TARGET=static sh docs/com.mtk.map/http/network/kit/licenses.sh "$dest" linux
cp "$here/TERMINAL.md" "$dest/README.md"
# Commander creates its runtime profile on startup. Never include the test profile.
mkdir "$work/test"
cp "$dest"/{lmx_commander,lmx_commander.lmx,lmx.sqlite} "$work/test/"
PYTHONPATH="$native/tests" python3 -Bu "$here/terminal_test.py" "$work/test"
source "$here/abi.sh" nested
mkdir -p "$out"
mv -T "$dest" "$out/LMX"
