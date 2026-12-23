#!/bin/sh
# The folder the tool translates for one file: the kernel of <kernel-3>, the file with the files of its folder whose modules it
# names, the recipe and the program file. The one preparation of the acceptance table and of the service's static and translate.
#   sh prepare_case.sh <the kernel-3 folder> <the folder of sources, to make> <the source file> [<entry> [imprint]]
# With `imprint` the recipe names the stand-in, and the binary carries the part of its graph that its C reads; with `root`, the whole graph.
# With an entry the program file is one root line, `<entry>()`. Without one the file is the program itself, and it needs root code
# of its own (a line at column 0 that is a call). Exit: 0 prepared; 20 nothing to translate (no entry, no root code); 2 cannot.
set -u
KERNEL3=${1:?}
SOURCES=${2:?}
FILE=${3:?}
ENTRY=${4:-}
IMPRINT=${5:-}
here=$(dirname "$0")
[ -f "$FILE" ] && [ -d "$KERNEL3/kernel" ] || { echo "no such file or no kernel folder" >&2; exit 2; }
if [ -z "$ENTRY" ] && ! grep -q '^[A-Za-z_][A-Za-z0-9_\\]*(' "$FILE"; then
    echo "no entry and no root code: there is nothing to translate (give entry, the method the root calls)"
    exit 20
fi
mkdir -p "$SOURCES/kernel" || exit 2
cp "$KERNEL3"/kernel/*.lm2 "$SOURCES/kernel/" || exit 2
folder=$(cd "$(dirname "$FILE")" && pwd) || exit 2
name=$(basename "$FILE")
components=kernel
if [ "$folder" != "$(cd "$KERNEL3/kernel" && pwd)" ]; then
    needed=$(python3 -B "$here/case_closure.py" "$folder" "$name") || exit 2
    for need in $needed; do
        # the program file itself is not also a file of the test component
        [ -z "$ENTRY" ] && [ "$need" = "$name" ] && continue
        mkdir -p "$SOURCES/test" && cp "$folder/$need" "$SOURCES/test/$need" || exit 2
        components="kernel test"
    done
fi
{
    printf 'recipe:\n    components: %s\n    product: "lmx.c"\n' "$components" &&
    { [ -z "$IMPRINT" ] || { [ "$IMPRINT" = root ] && printf '    imprint: "root"\n'; } || printf '    imprint: "imprint.lm2"\n'; } &&
    printf '    checks:\n'
} > "$SOURCES/recipe.lm2" || exit 2
if [ -n "$ENTRY" ]; then
    printf '%s()\n' "$ENTRY" > "$SOURCES/program.lm2" || exit 2
else
    cp "$FILE" "$SOURCES/program.lm2" || exit 2
fi
