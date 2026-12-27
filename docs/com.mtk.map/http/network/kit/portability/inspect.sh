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
    # Both input lists store one "symbol": ["program", ...] per line.
    # Add only the measured program/symbol pairs, preserving the ABI guard.
    sed -E -e 's/@GLIBC_2\.([0-9]|1[0-6])(\.[0-9]+)?"/@GLIBC_2.17"/g' \
        -e 's/"ld-linux-x86-64\.so\.2"/"ld-linux-aarch64.so.1"/' \
        "$here/linux.json" >"$C99_RULES"
    base=$(cat "$C99_RULES")
    printf '%s\n' "$base" | awk -F'"' '
        NR == FNR {
            if (NF > 2) {
                for (i = 4; i < NF; i += 2) {
                    if (extra[$2] != "") extra[$2] = extra[$2] ", "
                    extra[$2] = extra[$2] "\"" $i "\""
                }
            }
            next
        }
        /^}/ {
            for (symbol in extra)
                printf ",\n  \"%s\": [%s]", symbol, extra[symbol]
            print "\n}"
            next
        }
        NF > 2 && ($2 in extra) {
            sub(/\]/, ", " extra[$2] "]")
            delete extra[$2]
        }
        { printf "%s%s", (FNR > 1) ? "\n" : "", $0 }
    ' "$here/arm64-gnu-extra.json" - >"$C99_RULES"
fi
for app in mix terminal/lmx_commander tree/lmx client/lmx pair/mix-pair check/lmx; do
    printf '%s\t%s\n' "$app" "$dir/$app$suffix"
done | "$1"
