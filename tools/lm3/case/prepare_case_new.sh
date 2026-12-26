#!/bin/sh
# tools/lm3/case/prepare_case_new.sh (helper, 26 December 2026): the preparation of one case through the prepare program. It is prepare_case.sh
# (tools/lmx_dev) with ONE call of the program (LMX_PREPARE) in place of case_closure.py and of packages_write: the program takes the closure of
# the case and writes the rows of its packages in one start. The arguments and the environment are those of prepare_case.sh:
#   sh prepare_case_new.sh <the kernel-3 folder> <the folder of sources, to make> <the source file> [<entry>]
#   LMX_DEV_TOOLS: the folder of packages.sh (tools/lmx_dev); LMX_PREPARE: the prepare program; LMX_CASE_PACKAGES, LMX_PACKAGES,
#   LMX_LIBRARIES, LMX_CASE_WAY as prepare_case.sh has them.
# THE REFUSALS ARE THE OLD ONES. This script words no refusal of the packages or of the closure itself: a case that the program refuses, a
# package whose folder is not there, and a kernel folder that names packages are prepared by prepare_case.sh, the old way, and the words and
# the code it gives are the answer. If the old way prepares what the program refused, that is a divergence: it is told on standard error with
# the program's first line, and the exit is 2.
# Exit: as prepare_case.sh: 0 prepared; 20 nothing to translate (no entry, no root code); 2 cannot.
set -u
KERNEL3=${1:?}
SOURCES=${2:?}
FILE=${3:?}
ENTRY=${4:-}
# `-` in the table's entry column: the file is the program itself, with its own root lines (the table is read by tabs, and an empty column would vanish)
[ "$ENTRY" = - ] && ENTRY=
here=${LMX_DEV_TOOLS:-$(dirname "$0")}
[ -f "$here/prepare_case.sh" ] && [ -f "$here/packages.sh" ] || { echo "prepare_case_new.sh: no prepare_case.sh or packages.sh in $here (LMX_DEV_TOOLS)" >&2; exit 2; }
. "$here/packages.sh" || exit 2
# the old way, with the same arguments: its words and its code are the answer to a refusal
old_way() { sh "$here/prepare_case.sh" "$KERNEL3" "$SOURCES" "$FILE" "$ENTRY"; }
[ -f "$FILE" ] && [ -d "$KERNEL3/kernel" ] || { echo "no such file or no kernel folder" >&2; exit 2; }
if [ -z "$ENTRY" ] && ! grep -q '^[A-Za-z_][A-Za-z0-9_.\\]*(' "$FILE"; then
    echo "no entry and no root code: there is nothing to translate (give entry, the method the root calls)"
    exit 20
fi
folder=$(cd "$(dirname "$FILE")" && pwd) || exit 2
kernel_folder=$(cd "$KERNEL3/kernel" && pwd) || exit 2
way=long
[ "${LMX_CASE_WAY:-long}" = short ] && [ "$folder" != "$kernel_folder" ] && way=short
mkdir -p "$SOURCES" || exit 2
packages=${LMX_CASE_PACKAGES:-}
# a kernel folder that names packages has no closure: the old way writes their rows, as it always did
if [ -n "$packages" ] && [ "$folder" = "$kernel_folder" ]; then
    old_way
    exit $?
fi
: > "$SOURCES.packages" || exit 2
# the packages: their modules are copied beside the components, as before; their rows are written by the program in the one call below,
# which takes the folder and the name of each package on its standard input
npkg=0
pkgpairs=
for package in $packages; do
    from=${LMX_PACKAGES:-$KERNEL3/../libraries}/$package
    if [ ! -d "$from" ]; then
        # a missing package folder: the old way gives the words and the code (the packages before it are its business)
        old_way
        rc=$?
        [ "$rc" = 0 ] && rc=2
        exit "$rc"
    fi
    if ls "$from"/*.lm2 > /dev/null 2>&1; then
        mkdir -p "$SOURCES/$package" && cp "$from"/*.lm2 "$SOURCES/$package/" || exit 2
    fi
    pkgpairs="$pkgpairs$from
$package
"
    npkg=$((npkg + 1))
done
name=$(basename "$FILE")
program=
if [ "$folder" != "$kernel_folder" ]; then
    library=
    case $folder in */libraries/*/tests) library=${folder%/tests} ;; esac
    # a package of the recipe brings the modules of the library itself
    case " $packages " in *" ${library##*/} "*) library= ;; esac
    # the closure: the binary of LMX_CASE_CLOSURE for a case without packages, as prepare_case.sh has it; otherwise the one call of the program
    if [ -n "${LMX_CASE_CLOSURE:-}" ] && [ "$npkg" -eq 0 ]; then
        needed=$("$LMX_CASE_CLOSURE" --case-closure "$folder" "$name" ${library:+"$library"}) || exit 2
    else
        # THE ONE CALL OF THE PROGRAM (LMX_PREPARE). Its standard input, one word a line: the folder of the case, the first file's name, the
        # library's folder (or -), the rows file (or - without packages), the machine's row, the folder of the C libraries (or -), N, then the
        # folder and the name of each package. It appends the packages' rows to the rows file and prints the closure, as case_closure.py did.
        [ -n "${LMX_PREPARE:-}" ] && [ -x "$LMX_PREPARE" ] || { echo "LMX_PREPARE is not set to the prepare program" >&2; exit 2; }
        rows=-
        if [ "$npkg" -gt 0 ]; then rows="$SOURCES.packages"; fi
        perr="$SOURCES.program.err"
        if needed=$({ printf '%s\n' "$folder" "$name" "${library:--}" "$rows" "$(packages_machine)" "${LMX_LIBRARIES:--}" "$npkg"; printf '%s' "$pkgpairs"; } | "$LMX_PREPARE" 2> "$perr"); then
            rm -f "$perr"
        else
            # the program refused: the old way gives the refusal, its words and its code; if it prepares the case all the same, that is a divergence
            first=$(head -n 1 "$perr" 2> /dev/null)
            rm -f "$perr"
            old_way
            rc=$?
            [ "$rc" = 0 ] || exit "$rc"
            echo "prepare: the program refused the case (${first:-no words}) and the old way prepared it: a divergence" >&2
            exit 2
        fi
    fi
    for need in $needed; do
        # the program file itself is not also a file of the test component
        [ -z "$ENTRY" ] && [ "$need" = "$name" ] && continue
        [ ! -e "$SOURCES/test/${need##*/}" ] || { echo "two files of the case are named ${need##*/}" >&2; exit 2; }
        mkdir -p "$SOURCES/test" && cp "$folder/$need" "$SOURCES/test/${need##*/}" || exit 2
        # the sources a case includes stand in <case>.inc beside it (`include: "<case>.inc/x.lm2"`); the folder `test` is read flat, so they are not joined with it
        [ ! -d "$folder/${need%.lm2}.inc" ] || cp -R "$folder/${need%.lm2}.inc" "$SOURCES/test/" || exit 2
        program=test
    done
fi
# A CASE OF THE KERNEL'S OWN TESTS WITH AN ENTRY is kernel code (KERNEL-NAMES-AND-PROGRAM-NAMES, slice 4): its folder `test` is read into the SYSTEM's root by
# `packages:`, beside the case's other packages, and the program is one root line that reaches the entry by the dot, `Entry.run()`. A file of programs/, a
# library's test, a file with its own root lines and the second build of a `two:` case stay a program (`program:`).
dotted=
# A library's own test is library code, built by `packages:` with the library. LMX_CASE_KERNEL: the second build of a `two:` case of tests/, whose source the kernel printed itself: kernel code too
if [ -n "$ENTRY" ] && [ -n "$program" ] && { [ -n "${LMX_CASE_KERNEL:-}" ] || { case $folder in */libraries/*/tests) true ;; *) false ;; esac; } || { [ -d "$KERNEL3/tests" ] && [ "$folder" = "$(cd "$KERNEL3/tests" && pwd)" ]; }; }; then
    packages=$(echo $packages $program)
    program=
    dotted=1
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
# the recipe's packages: those whose modules are in the case (a package of C alone is only rows, packages.sh)
recipe_packages=
for package in $packages; do
    [ -d "$SOURCES/$package" ] && recipe_packages="$recipe_packages $package"
done
recipe_packages=${recipe_packages# }
{
    printf 'recipe:\n' &&
    if [ "$way" = long ]; then printf '    components: kernel\n'; fi &&
    if [ -n "$recipe_packages" ]; then printf '    packages: %s\n' "$recipe_packages"; fi &&
    if [ -n "$program" ]; then printf '    program: %s\n' "$program"; fi &&
    printf '    product: "lmx.c"\n' &&
    if [ -n "$csources" ]; then
        # the kernel's own target rows, each with the case's `sources:`
        awk -v line="            sources:$csources" '
            { sub(/\r$/, "") }
            /^    checks:/ { inside = 0 }
            # a target is a name of letters, digits and underscores, then a colon, at the depth of the names; a line at that depth
            # of another shape is not a target this can write a sources line for: it stops the preparation with its words, never skipped
            inside && /^        [^ #]/ && $0 !~ /^        [A-Za-z_][A-Za-z0-9_]*:$/ {
                printf "the kernel recipe has a target line of another shape: %s (a target is a name of letters, digits and underscores, then a colon)\n", $0 > "/dev/stderr"
                exit 3
            }
            inside { print; if ($0 ~ /^        [A-Za-z_][A-Za-z0-9_]*:$/) print line }
            /^    targets:/ { inside = 1; print }
        ' "$KERNEL3/recipe.lm2"
    fi &&
    printf '    checks:\n'
} > "$SOURCES/recipe.lm2" || exit 2
if [ -n "$ENTRY" ]; then
    called=$ENTRY
    # the first backslash is the dot (from the module to its group) and the rest of the entry keeps its backslashes: the tool takes
    # `Name.group\method()`; a dot for every backslash (`Name.group.method()`) is refused by the tool, a form not written yet (exit 15)
    [ -n "$dotted" ] && called=$(printf '%s' "$ENTRY" | sed 's/\\/./')
    printf '%s()\n' "$called" > "$SOURCES/program.lm2" || exit 2
else
    cp "$FILE" "$SOURCES/program.lm2" || exit 2
fi
