#!/bin/sh
# translate_occ.sh ROOT NAME (mac-haiku, 26 December 2026): the first generation step alone. The tool of 223 translates the kernel at ROOT
# (an absolute path) with the four arguments of generations_mac.py, into build/mac-haiku/translate-check/NAME; prints the exit and the first words.
set -u
ROOT=$1
NAME=$2
REPO=/Users/mtk0xf/nyahska_planet/git/LMX
T=$REPO/build/mac-haiku/base223/seedout/1/lmx
O=$REPO/build/mac-haiku/translate-check/$NAME
rm -rf "$O"; mkdir -p "$O"
"$T" "$ROOT/recipe.lm2" "$ROOT" "$ROOT/tool-program.lm2" "$O" > "$O/translate.out" 2>&1
echo "translate exit $?"
head -n 3 "$O/translate.out" | cut -c1-200
