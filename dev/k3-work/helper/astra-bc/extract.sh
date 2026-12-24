#!/bin/sh
# helper astra-bc (24 December 2026): a private extraction of the archived main tree dc29fac81
# (the archive that Astra's review used), for claims B and C of lmx-dev/review/astra/24-Dec-2026/catalogue.md.
set -eu
T=/tmp/k3-helper-astra-bc
ARCH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/astra/main-src.tar
if [ -e "$T/tree" ]; then echo "exists: $T/tree"; exit 3; fi
mkdir -p "$T/tree"
tar -x -f "$ARCH" -C "$T/tree"
echo dc29fac816175f00ca031c12dc2e91a237c1efc8 > "$T/tree/.k3-work"
echo "extracted into $T/tree"
ls "$T/tree"
