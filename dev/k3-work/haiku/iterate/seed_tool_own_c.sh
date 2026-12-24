#!/bin/bash
# seed_tool_own_c.sh (haiku, 24 December 2026): puts the tool's own C beside the seed-built translator of build_seed_tool.sh, as the
# shared tool folder has it: the translator then finds its C and its text beside it (its diagnostic "the C and the text of the tool are
# not both beside it" went away when the C was there, and not before). The C is the seed's own, seed/linux/lmx.c of c3282ae20.
set -u
SEEDDIR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/timing/src-c3282ae20/seed/linux
OUT=/tmp/k3-haiku-iterate/seedtool-c3282ae20
[ -f "$OUT/lmx" ] && [ -f "$OUT/lmx.lmx" ] || { echo "the seed tool is not built: $OUT"; exit 2; }
cp "$SEEDDIR/lmx.c" "$OUT/lmx.c" || exit 2
ls -la "$OUT"
