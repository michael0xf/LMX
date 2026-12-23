#!/bin/sh
# tree.sh (speed, 23 December 2026), in WSL:  sh tree.sh RUN [OVERLAY, a folder of mine laid over that, as probe]
# A small copy to check my change in: the sources and tools of BASE, my changed files over them. /tmp/k3-speed-RUN/tree.
set -u
RUN=${1:?}
HERE=$(cd "$(dirname "$0")" && pwd)
CHECKOUT=$(cd "$HERE/../../.." && pwd)
W=/tmp/k3-speed-$RUN
BASE=$(head -n 1 "$HERE/BASE")
rm -rf "$W" && mkdir -p "$W/tree" || exit 2
git -C "$CHECKOUT" archive "$BASE" lmx-dev/kernel-3 tools seed | tar -x -C "$W/tree" || exit 2
cp -R "$HERE/kernel-3/." "$W/tree/lmx-dev/kernel-3/" || exit 2
[ ! -d "$HERE/tools" ] || cp -R "$HERE/tools/." "$W/tree/tools/" || exit 2
[ -z "${2:-}" ] || cp -R "$HERE/$2/kernel-3/." "$W/tree/lmx-dev/kernel-3/" || exit 2
printf '%s\n' "$BASE" > "$W/tree/.k3-work"
echo "$W/tree"
