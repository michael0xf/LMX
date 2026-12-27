#!/bin/sh
# One source for the About page and the command. Use octal byte escapes
# so neither the compiler's execution charset nor line endings rewrite it.
set -eu
[ "$#" = 1 ] || { echo 'Usage: sh tools/lmx_dev/about.sh OUTPUT_HEADER' >&2; exit 2; }
export LC_ALL=C
root=$(cd "$(dirname "$0")/../.." && pwd -P)
test -s "$root/LICENSE"
n=$(wc -c <"$root/LICENSE" | tr -d ' ')
od -An -v -to1 "$root/LICENSE" | awk -v n="$n" '
    BEGIN {
        print "#ifndef LMX_ABOUT_H"
        print "#define LMX_ABOUT_H"
        print "static const char lmx_about[] ="
    }
    {
        printf "\""
        for (i=1; i<=NF; i++) {
            if ($i == "000") exit 2
            printf "\\%s", $i
            ++used
        }
        print "\""
    }
    END {
        if (used != n) exit 2
        print ";"
        print "#endif"
    }
' > "$1"
