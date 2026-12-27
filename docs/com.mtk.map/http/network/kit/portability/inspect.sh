#!/bin/sh
# Invoke the already built LMX check. The path to a kit can contain spaces.
set -eu
[ "$#" = 3 ] || exit 2
here=$(cd "$(dirname "$0")" && pwd -P)
dir=$(cd "$3" && pwd -P)
suffix=
case $2 in
    win) suffix=.exe ;;
    linux|arm64-gnu|mac|static) ;;
    *) echo "Unknown kit type: $2" >&2; exit 2 ;;
esac
export LC_ALL=C C99_TARGET=$2 C99_RULES="$here/$2.json" C99_PE_READER="$here/pe.sh"
if [ "$2" = arm64-gnu ]; then
    # The first glibc ABI for AArch64 is 2.17. Keep each program's allowed
    # names and all later version requirements from the common GNU/Linux list.
    C99_RULES=$(mktemp)
    trap 'rm -f "$C99_RULES"' EXIT
    trap 'exit 1' HUP INT TERM
    sed -E -e 's/@GLIBC_2\.([0-9]|1[0-6])(\.[0-9]+)?"/@GLIBC_2.17"/g' \
        -e 's/"ld-linux-x86-64\.so\.2"/"ld-linux-aarch64.so.1"/' \
        "$here/linux.json" >"$C99_RULES"
fi
for app in mix terminal/lmx_commander tree/lmx client/lmx pair/mix-pair check/lmx; do
    printf '%s\t%s\n' "$app" "$dir/$app$suffix"
done | "$1"
