#!/bin/sh
# Materialise the same compiler arguments as the package build, one tab-separated
# invocation per source. No evaluation of command strings or of package sources.
set -eu
. tools/lmx_dev/target_row.sh
. tools/lmx_dev/packages.sh
LMX_LIBRARIES=$PWD/third_party/lmx_c99_compact/vendor
work=$2
for dir in lmx-dev/libraries/*; do
    [ -d "$dir" ] || continue
    pkg=${dir##*/}
    : >"$work/rows"
    lmx_target "$1" "${ATOMIC:-}"
    packages_write "$dir" "$pkg" "$work/rows" || exit 2
    packages_apply "$work/rows" || exit 2
    # Some modules include C in the generated translation unit instead of
    # declaring separate objects. Resolve them through the same -I switches.
    : >"$work/includes"
    for module in "$dir"/*.lm2; do
        [ -f "$module" ] || continue
        sed -n 's/^[[:space:]]*include:[[:space:]]*"<\([^>]*\.c\)>".*/\1/p' "$module" >>"$work/includes"
    done
    if [ "$pkg" = sljit ]; then echo sljitLir.c >>"$work/includes"; fi
    sort -u "$work/includes" >"$work/unique"
    set -f
    while IFS= read -r file; do
        source=
        for flag in $CFLAGS; do
            case $flag in -I*) if [ -f "${flag#-I}/$file" ]; then source=${flag#-I}/$file; break; fi ;; esac
        done
        [ -n "$source" ] || { echo "$pkg cannot find $file" >&2; exit 2; }
        LMX_CSOURCES="$LMX_CSOURCES $source"
    done <"$work/unique"
    if [ -z "$LMX_CSOURCES" ]; then printf '%s\t-\n' "$pkg"; fi
    for source in $LMX_CSOURCES; do
        printf '%s\t%s' "$pkg" "$source"
        for flag in $CFLAGS; do
            # The vendor build does not promote third-party warnings to errors.
            [ "$flag" = -Werror ] || printf '\t%s' "$flag"
        done
        printf '\n'
    done
    set +f
done
