#!/bin/sh
# The folder the tool translates for one file: the kernel of <kernel-3>, the file with the files of its folder whose modules it
# names, the recipe and the program file. The one preparation of the acceptance table and of the service's static and translate.
#   sh prepare_case.sh <the kernel-3 folder> <the folder of sources, to make> <the source file> [<entry>]
# A library's test (its folder is libraries/<name>/tests) takes the modules of the library's own folder too, the one above.
# A case that needs C files of libraries names them in one place, `<the source file without .lm2>.sources` beside it: one name a
# line, from the folder of the libraries (`decnumber/decQuad.c`; a line starting with # is a comment). The recipe then holds the
# target rows of the kernel's recipe, each with `sources:`; without that file the recipe names no target.
# THE SHORT WAY, LMX_CASE_WAY=short: the recipe names no `components`, only `program:` with the case's own folder where it has one, and the tool takes the program
# into its own graph; no kernel file is copied. It asks for a tool made of these very kernel sources (the generations' product), and a file of the kernel folder
# itself is always translated the long way. Without the word the preparation is the long way: the tool built from the seed has no short one until the seed is new.
# With an entry the program file is one root line, `<entry>()`. Without one the file is the program itself, and it needs root code
# of its own (a line at column 0 that is a call). Exit: 0 prepared; 20 nothing to translate (no entry, no root code); 2 cannot.
set -u
KERNEL3=${1:?}
SOURCES=${2:?}
FILE=${3:?}
ENTRY=${4:-}
here=$(dirname "$0")
[ -f "$FILE" ] && [ -d "$KERNEL3/kernel" ] || { echo "no such file or no kernel folder" >&2; exit 2; }
if [ -z "$ENTRY" ] && ! grep -q '^[A-Za-z_][A-Za-z0-9_\\]*(' "$FILE"; then
    echo "no entry and no root code: there is nothing to translate (give entry, the method the root calls)"
    exit 20
fi
folder=$(cd "$(dirname "$FILE")" && pwd) || exit 2
way=long
[ "${LMX_CASE_WAY:-long}" = short ] && [ "$folder" != "$(cd "$KERNEL3/kernel" && pwd)" ] && way=short
mkdir -p "$SOURCES" || exit 2
name=$(basename "$FILE")
components=kernel
if [ "$folder" != "$(cd "$KERNEL3/kernel" && pwd)" ]; then
    library=
    case $folder in */libraries/*/tests) library=${folder%/tests} ;; esac
    needed=$(python3 -B "$here/case_closure.py" "$folder" "$name" ${library:+"$library"}) || exit 2
    for need in $needed; do
        # the program file itself is not also a file of the test component
        [ -z "$ENTRY" ] && [ "$need" = "$name" ] && continue
        [ ! -e "$SOURCES/test/${need##*/}" ] || { echo "two files of the case are named ${need##*/}" >&2; exit 2; }
        mkdir -p "$SOURCES/test" && cp "$folder/$need" "$SOURCES/test/${need##*/}" || exit 2
        components="kernel test"
    done
fi
# a program with checks of the build (`test:`) goes the long way: the short one cannot run them (kernel/tool.lm2 says so)
# It is said, never done silently: the short way is still owed for these cases (dev/k3-actors/fable/PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md, its last section)
# LMX_CASE_CHECKS=short keeps the short way for them too: for the work that makes it run them
if [ "$way" = short ] && [ "${LMX_CASE_CHECKS:-long}" != short ] && grep -q '^[[:space:]]*test:' "$FILE" "$SOURCES"/test/* 2>/dev/null; then
    way=long
    echo "prepare_case: $name declares a check of the build: prepared the LONG way; the short way does not run checks yet"
fi
if [ "$way" = long ]; then
    mkdir -p "$SOURCES/kernel" || exit 2
    cp "$KERNEL3"/kernel/*.lm2 "$SOURCES/kernel/" || exit 2
fi
csources=
if [ -f "${FILE%.lm2}.sources" ]; then
    [ -f "$KERNEL3/recipe.lm2" ] || { echo "the case names sources and there is no $KERNEL3/recipe.lm2 to take the target rows from" >&2; exit 2; }
    for csource in $(grep -v '^[[:space:]]*#' "${FILE%.lm2}.sources" | tr -d '\r'); do
        csources="$csources \"$csource\""
    done
fi
{
    if [ "$way" = long ]; then
        printf 'recipe:\n    components: %s\n    product: "lmx.c"\n' "$components"
    elif [ "$components" = kernel ]; then
        printf 'recipe:\n    product: "lmx.c"\n'
    else
        printf 'recipe:\n    program: test\n    product: "lmx.c"\n'
    fi &&
    if [ -n "$csources" ]; then
        # the kernel's own target rows, each with the case's `sources:`
        awk -v line="            sources:$csources" '
            /^    checks:/ { inside = 0 }
            inside { print; if ($0 ~ /^        [a-z]+:$/) print line }
            /^    targets:/ { inside = 1; print }
        ' "$KERNEL3/recipe.lm2"
    fi &&
    printf '    checks:\n'
} > "$SOURCES/recipe.lm2" || exit 2
if [ -n "$ENTRY" ]; then
    printf '%s()\n' "$ENTRY" > "$SOURCES/program.lm2" || exit 2
else
    cp "$FILE" "$SOURCES/program.lm2" || exit 2
fi
