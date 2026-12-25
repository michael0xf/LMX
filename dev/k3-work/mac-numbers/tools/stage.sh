#!/bin/sh
# A tree to run the acceptance from, with mac-numbers' libraries, C wrapper and tools laid over main; main itself is not touched:
#   sh dev/k3-work/mac-numbers/tools/stage.sh <folder, not there yet>      then, inside it: sh dev/k3-work/mac/mac_acceptance.sh ...
set -eu
S=$1
R=$(pwd)
M=$R/dev/k3-work/mac-numbers
[ ! -e "$S" ] || { echo "there already: $S"; exit 2; }
mkdir -p "$S/lmx-dev" "$S/third_party/lmx_c99_compact/vendor"
for d in tests html docs dev build seed; do ln -s "$R/$d" "$S/$d"; done
cp -R "$R/tools" "$S/tools"
# the next join while opus has one unpublished lies over main, and mine over it
N=$R/dev/k3-work/opus/next
NEXT_BASE=$(cat "$N/BASE" 2>/dev/null || true); MAIN_KERNEL=$(git log -1 --format=%h -- lmx-dev/kernel-3)
[ -n "$NEXT_BASE" ] && [ "${MAIN_KERNEL#$NEXT_BASE}" != "$MAIN_KERNEL" ] || N=$R/build/mac-numbers/no-next
[ ! -d "$N/tools" ] || cp -R "$N/tools/." "$S/tools/"
[ ! -d "$M/tools/lmx_dev" ] || cp -R "$M/tools/lmx_dev/." "$S/tools/lmx_dev/"
cp -R "$R/lmx-dev/libraries" "$S/lmx-dev/libraries"
[ ! -d "$N/lmx-dev/libraries" ] || cp -R "$N/lmx-dev/libraries/." "$S/lmx-dev/libraries/"
[ ! -d "$M/libraries" ] || cp -R "$M/libraries/." "$S/lmx-dev/libraries/"
ln -s "$R/third_party/sljit" "$S/third_party/sljit"
for d in "$R"/third_party/lmx_c99_compact/vendor/*; do
    [ "${d##*/}" = libbf ] || ln -s "$d" "$S/third_party/lmx_c99_compact/vendor/${d##*/}"
done
cp -R "$R/third_party/lmx_c99_compact/vendor/libbf" "$S/third_party/lmx_c99_compact/vendor/libbf"
[ ! -d "$N/third_party" ] || cp -R "$N/third_party/." "$S/third_party/"
[ ! -d "$M/third_party" ] || cp -R "$M/third_party/." "$S/third_party/"
