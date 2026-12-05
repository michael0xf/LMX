#!/bin/bash
# coder, 5 December 2026. The fixed point of a self-build: the products of two stages compared byte for byte.
#   bash fixed_point_cmp.sh STAGE_A LABEL_A STAGE_B LABEL_B
# Twelve products: the objects and executables of the frontend, the object and the executable of the tool, the objects
# of both runtime phases, the Graph. The generated texts (.c, .lm1) are not compared: they carry identifiers made from
# the stage's path. Exit 1 when one product differs or is absent.
set -u
A=$1
LA=$2
B=$3
LB=$4
[ -d "$A" ] && [ -d "$B" ] || { echo "usage: bash fixed_point_cmp.sh STAGE_A LABEL_A STAGE_B LABEL_B"; exit 2; }
rc=0
n=0
same=0
for rel in feh01/l2trans.o feh01/l2_libc.o feh01/l1trans.exe feh01/l2trans.exe feh01/launch.txt \
          tool01/lmxtool.o tool01/lmxtool-tool.exe \
          rt01/driver.o rt01/driver-observe.o rt02/driver.o rt02/driver-observe.o \
          graph02/graph_trans-prod.exe; do
  pa="$A/opus-$LA-$rel"
  pb="$B/opus-$LB-$rel"
  n=$((n + 1))
  if [ ! -f "$pa" ] || [ ! -f "$pb" ]; then
    echo "MISSING   $rel"
    rc=1
    continue
  fi
  if cmp -s "$pa" "$pb"; then
    same=$((same + 1))
    echo "EQUAL     $rel  $(sha256sum < "$pa" | cut -c1-16)"
  else
    echo "DIFFERS   $rel  $(sha256sum < "$pa" | cut -c1-16) vs $(sha256sum < "$pb" | cut -c1-16)"
    rc=1
  fi
done
echo "products $n, equal $same ($LA -> $LB)"
exit $rc
