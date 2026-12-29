#!/bin/sh
# build-release.sh: the kernel tool of commit d17032612 (release 233), built from its own seed (seed/linux) the way build-tools.sh
# compiles a seed: the row of lmx.build for this Mac (tools/lmx_dev/target_row.sh of the same commit), gcc, the sljit of the commit.
# Output: build/mac-haiku/release-233/lmx and COMMIT beside it (the commit, for tools/lm3/build.sh). (mac-haiku, 30 December 2026)
set -eu
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
C=$(git -C "$ROOT" rev-parse d17032612)
OUT=$ROOT/build/mac-haiku/release-233
cd "$ROOT"
rm -rf "$OUT"
mkdir -p "$OUT/seed/linux"
git archive "$C" seed/linux | tar -xf - -C "$OUT/seed"
git archive "$C" third_party/sljit/sljit_src tools/lmx_dev/target_row.sh | tar -xf - -C "$OUT"
. "$OUT/tools/lmx_dev/target_row.sh"
lmx_target "$OUT/seed/linux/lmx.build" ""
echo "CFLAGS=$CFLAGS"
echo "LIBS=$LIBS"
gcc $CFLAGS -o "$OUT/lmx" "$OUT/seed/linux/lmx.c" -I"$OUT/third_party/sljit/sljit_src" $LIBS
# the seed's own files stand beside the tool, as the tool's adjacent files do in build-tools.sh
cp "$OUT/seed/linux/lmx.c" "$OUT/seed/linux/lmx.lmx" "$OUT/seed/linux/lmx.build" "$OUT/"
printf '%s\n' "$C" > "$OUT/COMMIT"
echo "release tool built: $OUT/lmx, commit $C"
