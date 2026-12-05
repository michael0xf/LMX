#!/bin/bash
# coder, 5 December 2026. The generated C of two stages compared MODULO the identifiers made from the stage path
# (L2S<16 hex> and l2_u<16 hex>): the five C files the seed keeps.   bash c_modulo_cmp.sh LABEL_A LABEL_B
# Two builds of one tree in different stage directories differ in these identifiers by construction (decision K22);
# what remains after they are replaced is the difference of the translators. A file on purpose for WSL.
set -u
A=/opt/apps/LMX/build2/opus-lw/stage-$1
B=/opt/apps/LMX/build2/opus-lw/stage-$2
LA=$1
LB=$2
for rel in feh01/l2trans.c feh01/backend.c feh01/l2_libc.c rt01/driver.c tool01/lmxtool.c; do
  fa=$A/opus-$LA-$rel
  fb=$B/opus-$LB-$rel
  if [ ! -f "$fa" ] || [ ! -f "$fb" ]; then
    echo "MISSING $rel"
    continue
  fi
  sed -E 's/(L2S|l2_u)[0-9A-Fa-f]{16}/\1X/g' "$fa" > /tmp/c-modulo-a.txt
  sed -E 's/(L2S|l2_u)[0-9A-Fa-f]{16}/\1X/g' "$fb" > /tmp/c-modulo-b.txt
  raw=$(cmp -s "$fa" "$fb" && echo EQUAL || echo DIFFERS)
  if cmp -s /tmp/c-modulo-a.txt /tmp/c-modulo-b.txt; then
    echo "$rel: raw $raw ($(wc -c < "$fa") vs $(wc -c < "$fb") bytes); modulo identifiers EQUAL ($(wc -l < /tmp/c-modulo-a.txt) lines)"
  else
    echo "$rel: raw $raw ($(wc -c < "$fa") vs $(wc -c < "$fb") bytes); modulo identifiers DIFFERS: $(diff /tmp/c-modulo-a.txt /tmp/c-modulo-b.txt | grep -c '^[<>]') lines"
    diff /tmp/c-modulo-a.txt /tmp/c-modulo-b.txt | head -n 12 | cut -c1-200
  fi
done
