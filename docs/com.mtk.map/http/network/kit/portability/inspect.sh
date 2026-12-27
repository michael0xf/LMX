#!/bin/sh
# Invoke the already built LMX check. The path to a kit can contain spaces.
set -eu
[ "$#" = 3 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
dir=$(cd "$3" && pwd -P)
suffix=
case $2 in
    win) suffix=.exe ;;
    linux|mac|static) ;;
    *) echo "Unknown kit type: $2" >&2; exit 2 ;;
esac
export LC_ALL=C C99_TARGET=$2 C99_RULES="$here/$2.json" C99_PE_READER="$here/pe.sh"
for app in mix terminal/lmx_commander tree/lmx client/lmx pair/mix-pair check/lmx; do
    printf '%s\t%s\n' "$app" "$dir/$app$suffix"
done | "$1"
