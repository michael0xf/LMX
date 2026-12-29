#!/bin/sh
# probe_isdir.sh (helper, 26 December 2026): the relative-path probe of the case program: the same package folder given relative and absolute.
set -u
LC_ALL=C
export LC_ALL
PROD=/tmp/helper-case-program/bin/v1
W=/tmp/helper-case-program/run/PROBE-isdir
rm -rf "$W"; mkdir -p "$W/case" "$W/libs/pkgA" || exit 2
printf 'linux.include=./inc\n' > "$W/libs/pkgA/pkgA.defines"; mkdir -p "$W/libs/pkgA/inc"
printf 'x\n' > "$W/case/prog.lm2"
A="$W/libs/pkgA"
for mode in rel abs; do
    if [ "$mode" = rel ]; then P=libs/pkgA; else P=$A; fi
    rows="$W/rows-$mode"
    printf '%s\n' "$W/case" prog.lm2 - "$rows" linux - 1 "$P" pkgA > "$W/in-$mode"
    ( cd "$W" && env -i PATH=/usr/bin:/bin LC_ALL=C "$PROD" < "$W/in-$mode" > "$W/out-$mode" 2> "$W/err-$mode" )
    echo "$mode: exit=$? stderr=[$(head -n 1 "$W/err-$mode")] stdout=[$(head -n 1 "$W/out-$mode")] rows=[$(cat "$rows" 2>/dev/null | tr '\n' '|')]"
done
