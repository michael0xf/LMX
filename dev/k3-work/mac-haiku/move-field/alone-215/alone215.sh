#!/bin/sh
# alone215.sh CASE SECONDS: mac-haiku's count of one moveField case on kernel 215 (fd4d6a9c3).
# main's own_count.py runs in the 215 root (its tests and its table are the root's), the case's kernel and tests are copied
# into a folder of its own, then run.sh runs the interpreter on it with generation 3's binary. Nothing is removed from the generation.
# Env: ROOT (the 215 root), GEN (the generations folder), N (the output folder).
ROOT=${ROOT:-/Users/mtk0xf/nyahska_planet/git/LMX/build/mac-haiku/k215/root}
GEN=${GEN:-/Users/mtk0xf/nyahska_planet/git/LMX/build/mac-haiku/k215/gen}
N=${N:-/Users/mtk0xf/nyahska_planet/git/LMX/build/mac-haiku/k215/own}
M=/Users/mtk0xf/nyahska_planet/git/LMX/dev/k3-work/mac-haiku/move-field/alone-215
SRC=$GEN/sources
T=$GEN/3/lmx
TAB=$ROOT/tools/lmx_dev/acceptance_cases.tsv
c=$1; K=$N/on/$c.a
[ -x "$T" ] || { echo "$c: no generation-3 binary at $T"; exit 2; }
mkdir -p "$K/tests" && cp -R "$SRC/kernel" "$K/" && cp "$SRC"/tests/*.lm2 "$K/tests/" || exit 2
G=$(cd "$ROOT" && python3 -B "$ROOT/dev/k3-work/texts/own-count/own_count.py" "$K/tests" "$c" 2>&1 | tail -1 | sed 's/.* //; s/.run$//')
sed -e "s#R=/Users/mtk0xf/nyahska_planet/git/LMX;#R=\$ROOT;#" \
    -e "s#LMX_LIBRARIES=/Users/mtk0xf/nyahska_planet/git/LMX/third_party#LMX_LIBRARIES=\$ROOT/third_party#" \
    -e "s#ARGV' 60 ./lmx#ARGV' $2 ./lmx#" "$M/../alone-count/run.sh" > "$N/r_$c.sh"
ROOT=$ROOT PTOOLS=$ROOT/tools/lmx_dev TAB="$TAB" sh "$N/r_$c.sh" "$N" "$T" "$K" "$c" "$G"
