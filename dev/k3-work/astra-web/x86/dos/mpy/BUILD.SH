#!/bin/sh
# In ABI/MPY. Use a disposable MicroPython v1.24.1 source tree.
set -eu
src=${1:?pass path to micropython-1.24.1}
port="$src/examples/embedding"
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
# Provide the DOS 8.3 header spelling on a case-sensitive build host.
inc=$(mktemp -d)
trap 'rm -f "$inc/alloca.h"; rmdir "$inc"' EXIT
cp ALLOCA.H "$inc/alloca.h"
make -C "$port" -f micropython_embed.mk
embed="$port/micropython_embed"
"$cc" -march=i386 -Os -s -std=gnu99 -DNDEBUG -DMICROPY_NLR_SETJMP=1 -fno-strict-aliasing \
    -I"$inc" -I.. -I"$port" -I"$embed" -I"$embed/port" \
    -x c HOST.C LMXMP.C "$embed"/*/*.c "$embed"/*/*/*.c \
    -x none ../LIBLMX.A -lm -lemu -o LMXMP.EXE
