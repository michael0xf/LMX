#!/bin/sh
# Embed the complete graph emitted by the recipe in the generated translation unit.
# Keep every file operation of the translated application unchanged.
set -eu
[ "$#" = 2 ] && [ -s "$1.c" ] && [ -s "$1.lmx" ] || exit 2
export LC_ALL=C
n=$(wc -c <"$1.lmx" | tr -d ' ')
# Bound each string literal, including in a full build on TinyCC. Use
# octal escapes so the compiler's source encoding cannot affect the graph.
od -An -v -to1 "$1.lmx" >"$2.oct"
awk -v n="$n" '
    BEGIN { print "static const char li_graph_bytes[][512] = {" }
    { for (i=1; i<=NF; ++i) {
        if (used % 512 == 0) printf "\""
        printf "\\%s", $i
        if (++used % 512 == 0) print "\","
    } }
    END {
        if (used % 512) print "\""
        print "};"
        if (used != n) exit 2
    }
' "$2.oct" >"$2.inc"
rm "$2.oct"
# The stub owns and frees a writable copy. Match the generated read in
# that method alone and fail on a changed translation, never silently
# emit an executable that still depends on a sidecar.
awk -v n="$n" -v data="$(basename "$2.inc")" '
    /^\/[*]@ definition / { stub = ($3 ~ /^l_Stub_program_to_ref_lmx_read_/) }
    stub && /^    char [*] text = l_Platform_path_out_count_read_[a-z0-9]+[(]name, &count[)];$/ {
        ++found
        print "#include \"" data "\""
        print "    count = " n "U;"
        print "    char *text = (char *)malloc(count);"
        print "    if (text) memcpy(text, li_graph_bytes, count);"
        next
    }
    { print }
    END { if (found != 1) exit 2 }
' "$1.c" >"$2" || { echo 'Cannot locate the unique start graph read in this Tool.' >&2; exit 2; }
