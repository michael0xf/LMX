#!/bin/bash
# build_seed_tool.sh (haiku, 24 December 2026): the translator of commit c3282ae20, built from that commit's seed in a folder of this work.
# The seed is seed/linux/lmx.c and seed/linux/lmx.lmx of the commit (haiku's archive timing/src-c3282ae20, verified blob by blob against
# the commit); the switches are the default ones of seed/linux/lmx.build; libatomic is named by its file, as the programs name it.
# The shared tool /home/mtk/k3-tool/lmx was replaced at 10:00:38 by a build of COMMIT 4bc257d23, so the runs of this work use this copy.
# Usage, through the WSL room queue:
#   ROOM_WHO=haiku-iterate bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/iterate/build_seed_tool.sh
set -u
SEEDDIR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/timing/src-c3282ae20/seed/linux
OUT=/tmp/k3-haiku-iterate/seedtool-c3282ae20
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT" || exit 2
cp "$SEEDDIR/lmx.lmx" "$OUT/lmx.lmx" || exit 2
printf 'c3282ae20\n' > "$OUT/COMMIT" || exit 2
"$TCC" -B"$LIB" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o "$OUT/lmx" "$SEEDDIR/lmx.c" "$AT" -lm > "$OUT/build.out" 2>&1
rc=$?
echo "build exit $rc"
head -n 5 "$OUT/build.out" | cut -c1-300
echo "sha256 prefix of the built tool: $(sha256sum "$OUT/lmx" | cut -c1-16)"
