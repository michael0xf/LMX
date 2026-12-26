#!/bin/sh
# Inspect direct dynamic dependencies without launching any of the products.
set -eu
[ "$#" -gt 0 ] || { echo "usage: sh check_linkage.sh PROGRAM..." >&2; exit 2; }
export LC_ALL=C
for file do
    case $file in
        *.exe)
            info=$(objdump -p "$file")
            libs=$(printf '%s\n' "$info" | grep -i 'DLL Name:') ;;
        *)
            if [ "$(uname -s)" = Darwin ]; then
                info=$(otool -L "$file")
                libs=$(printf '%s\n' "$info" | grep 'compatibility version')
            else
                info=$(readelf -d "$file")
                libs=$(printf '%s\n' "$info" | grep '(NEEDED)')
            fi ;;
    esac
    if printf '%s\n' "$libs" | grep -i 'sodium'; then
        echo "FAIL external sodium in $file" >&2
        exit 1
    fi
    echo "PASS no external sodium in $file"
done
