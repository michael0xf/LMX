#!/bin/sh
# dev/k3-work/mac-haiku/libraries/sodium/run_threads.sh (mac-haiku, 24 December 2026): programs/sodium_threads.c built twice by build.sh, with the
# defines of this platform's row of sodium.defines, and without HAVE_PTHREAD. Each build runs N times, one process a run. The result is the count of
# runs that end abnormally (a signal, an abort) or with a non-zero exit, out of N. A count of 0 is no proof of no race: it says how many runs were made.
#   sh dev/k3-work/mac-haiku/libraries/sodium/run_threads.sh <work folder, outside the repository, not there yet> [<runs, 500 by default>]
# Run from the root of the checkout. Nothing under docs/ is changed.
set -u
ROOT=$(pwd)
W=${1:?the work folder, outside the repository, not there yet}
N=${2:-500}
D=dev/k3-work/mac-haiku/libraries/sodium
case "$W" in "$ROOT"|"$ROOT"/*) echo "the work folder must be outside the repository: $W" >&2; exit 2 ;; esac
[ ! -e "$W" ] || { echo "the work folder is there already: $W" >&2; exit 2; }
ROW=default
case $(uname -s) in
    Darwin) ROW=mac ;;
    Linux) ROW=linux ;;
    MINGW*|MSYS*|CYGWIN*) ROW=win ;;
esac
grep -q "^$ROW\.defines=" "$D/sodium.defines" || ROW=default
FULL=$(sed -n "s/^$ROW\.defines=//p" "$D/sodium.defines" | tr -d '\r')
PLAIN=$(echo "$FULL" | sed 's/ -DHAVE_PTHREAD=1//')
mkdir -p "$W" || exit 2
sh "$D/build.sh" "$W/with" "$D/programs/sodium_threads.c" sodium-threads > "$W/with.out" 2>&1 || { echo "build with HAVE_PTHREAD: see $W/with.out"; exit 1; }
DEFS_OVERRIDE="$PLAIN" sh "$D/build.sh" "$W/plain" "$D/programs/sodium_threads.c" sodium-threads > "$W/plain.out" 2>&1 || { echo "build without HAVE_PTHREAD: see $W/plain.out"; exit 1; }
count() {
    bad=0; i=0
    while [ "$i" -lt "$N" ]; do
        "$1" < /dev/null > /dev/null 2>&1
        s=$?
        [ "$s" -ne 0 ] && bad=$((bad + 1))
        i=$((i + 1))
    done
    echo "$2: runs $N, abnormal or non-zero $bad"
}
echo "row of this platform: $ROW"
echo "with HAVE_PTHREAD:    $FULL" | cut -c1-60
count "$W/with/sodium-threads" "with HAVE_PTHREAD"
count "$W/plain/sodium-threads" "without HAVE_PTHREAD"
