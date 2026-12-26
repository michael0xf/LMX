#!/bin/sh
# tools/lm3/clean_clone_check.sh (helper, 26 December 2026): the prepare program from a clean clone of this checkout (tracked files only). Step 1:
# tools/build_from_seed.sh builds the tool from seed/linux, and it must reproduce itself. Step 2: tools/lm3/build.sh with that tool builds
# tools/lm3/case/prepare.lm2 with the default compiler (gcc -O1); CC is left unset, because build.sh takes one compiler name, not a line of flags.
#
#   sh tools/lm3/clean_clone_check.sh [WORK]     WORK: a folder for the clone and the products (default /tmp/clean-clone-check, cleared first)
#
# Exit: 0 both steps pass; 2 the clone failed; 3 the seed does not reproduce itself; 4 no tool; 5 the program does not build.
# Run it in WSL through tools/lmx_dev/room_wsl.sh (the build takes minutes; it waits for free memory).
set -u
REPO=$(cd "$(dirname "$0")/../.." && pwd)
# the seed's compiler: TinyCC of the jammy package, as tools/lmx_dev/daily_wsl.sh names it (the step 1 of the nightly cycle)
TCCR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
SEED_CC="$TCCR/bin/tcc -B$TCCR/lib/x86_64-linux-gnu/tcc"
[ -x "$TCCR/bin/tcc" ] || { echo "no TinyCC at $TCCR/bin/tcc (the seed's compiler)"; exit 3; }
W=${1:-/tmp/clean-clone-check}
rm -rf "$W"
mkdir -p "$W" || exit 2
git clone -q "$REPO" "$W/clone" || { echo "clone failed"; exit 2; }
cd "$W/clone" || exit 2
echo "clone at $(git log -1 --format='%h %s' | cut -c1-60)"
CC="$SEED_CC" sh tools/build_from_seed.sh seed/linux src "$W/seed" > "$W/seed.log" 2>&1
s=$?
echo "seed exit $s"
tail -n 1 "$W/seed.log" | cut -c1-120
[ "$s" = 0 ] || exit 3
TOOL="$W/seed/2/lmx"
[ -x "$TOOL" ] || { echo "no tool at $TOOL"; exit 4; }
echo "tool sha256 $(sha256sum "$TOOL" | cut -c1-16)"
env -u CC LM3_SOURCES="$W/clone" LM3_PROGRAM=tools/lm3/case/prepare.lm2 LM3_ENTRY='Prepare\run' sh tools/lm3/build.sh "$TOOL" "$W/prepare-program" > "$W/prepare-build.log" 2>&1
p=$?
echo "program build exit $p"
tail -n 1 "$W/prepare-build.log" | cut -c1-160
[ "$p" = 0 ] || exit 5
echo "program sha256 $(sha256sum "$W/prepare-program" | cut -c1-16)"
exit 0
