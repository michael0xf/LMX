#!/bin/sh
# tools/lmx_dev/prepare_case.sh (helper, 26 December 2026; the one file of the preparation: the former prepare_case_new.sh and the old way of this
# file are merged here, and case_closure.py is retired): the folder the tool translates for one file: the kernel of <kernel-3>, the file with the
# files of its folder whose modules it names, the recipe and the program file. The one preparation of the acceptance table and of the service's
# static and translate.
#   sh prepare_case.sh <the kernel-3 folder> <the folder of sources, to make> <the source file> [<entry>]
# THE PREPARATION PROGRAM (tools/lm3/case/prepare.lm2 with its module case.lm2): the closure of a case and the rows of its packages come from ONE
# call of it. LMX_PREPARE names it; without that word the program is had from prepare_program.sh (the kept one, built first by the tool named in
# LMX_PREPARE_TOOL when that is set). A case the program refuses gets the program's own words on standard error and exit 2: there is no other way
# of preparing a case. LMX_CASE_CLOSURE (the Astra provider's binary) still gives the closure of a case without packages.
# A library's test (its folder is libraries/<name>/tests) takes the modules of the library's own folder too, the one above.
# A case that needs C files of libraries names them in one place, `<the source file without .lm2>.sources` beside it: one name a
# line, from the folder of the libraries (`decnumber/decQuad.c`; a line starting with # is a comment). The recipe then holds the
# target rows of the kernel's recipe, each with `sources:`; without that file the recipe names no target.
# THE SHORT WAY, LMX_CASE_WAY=short: the recipe names no `components`, only `program:` with the case's own folder where it has one, and the tool takes the program
# into its own graph; no kernel file is copied. It asks for a tool made of these very kernel sources (the generations' product), and a file of the kernel folder
# itself is always translated the long way. Without the word the preparation is the long way: the tool built from the seed has no short one until the seed is new.
# PACKAGES: a case of the table whose note begins `packages: NAME;` names them in LMX_CASE_PACKAGES; each is a folder of LMX_PACKAGES (else
# <kernel-3>/../libraries). Its modules (*.lm2, not its tests/) are copied beside the components, and the recipe says `packages:` for those that have
# modules. Its C is declared in the same folder, by NAME.sources and NAME.defines (packages.sh): the rows of every package go to <the folder of sources>.packages,
# and the acceptance compiles them. A second name is a second folder. A kernel folder's case with packages has no closure: its rows only.
# LIBRARY (27 December, the examples' request through opus): LMX_CASE_LIBRARY names a folder, absolute or from the directory the tool runs in; its
# whole tree, its subfolders too (regex/), is copied to <the folder of sources>/lmx_library. It is not a package: the recipe does not name it.
# The table's note `library: FOLDER;` (acceptance_by_tool_wsl.sh) sets it, FOLDER from the checkout root.
# With an entry the program file is one root line, `<entry>()`. Without one the file is the program itself, and it needs root code
# of its own (a line at column 0 that is a call). Exit: 0 prepared; 20 nothing to translate (no entry, no root code); 2 cannot.
set -u
KERNEL3=${1:?}
SOURCES=${2:?}
FILE=${3:?}
ENTRY=${4:-}
# `-` in the table's entry column: the file is the program itself, with its own root lines (the table is read by tabs, and an empty column would vanish)
[ "$ENTRY" = - ] && ENTRY=
here=${LMX_DEV_TOOLS:-$(dirname "$0")}
[ -f "$here/packages.sh" ] || { echo "prepare_case.sh: no packages.sh in $here (LMX_DEV_TOOLS)" >&2; exit 2; }
. "$here/packages.sh" || exit 2
# the preparation program: LMX_PREPARE, else the kept one (prepare_program.sh: LMX_PREPARE_TOOL first, then the shared tool, then the seed's)
program_path() {
    if [ -n "${LMX_PREPARE:-}" ]; then
        [ -x "$LMX_PREPARE" ] || { echo "LMX_PREPARE is not an executable program: $LMX_PREPARE" >&2; return 2; }
        printf '%s\n' "$LMX_PREPARE"
        return 0
    fi
    [ -f "$here/prepare_program.sh" ] || { echo "prepare_case.sh: LMX_PREPARE is not set and there is no prepare_program.sh beside it ($here)" >&2; return 2; }
    sh "$here/prepare_program.sh" "${LMX_PREPARE_TOOL:-}"
}
[ -f "$FILE" ] && [ -d "$KERNEL3/kernel" ] || { echo "no such file or no kernel folder" >&2; exit 2; }
# root code of the file (helper, 28 December): a call in the first column, a fence `---` that opens a block, or a statement with something after its colon or
# a declaration (`if: 1`, `return: 3`, `x :int 0`); `include:`, `import:`, `packages:` and the closing `end:` are no statements of the root
ROOT_RE='^(---|[A-Za-z_][A-Za-z0-9_.\\]*\(|[A-Za-z_][A-Za-z0-9_]*:[[:blank:]]+[^[:blank:]]|[A-Za-z_][A-Za-z0-9_]*[[:blank:]]+:)'
if [ -z "$ENTRY" ] && ! grep -Ev '^(include|import|packages|end):' "$FILE" | grep -Eq "$ROOT_RE"; then
    echo "no entry and no root code: there is nothing to translate (give entry, the method the root calls)" >&2
    exit 20
fi
folder=$(cd "$(dirname "$FILE")" && pwd) || exit 2
kernel_folder=$(cd "$KERNEL3/kernel" && pwd) || exit 2
way=long
[ "${LMX_CASE_WAY:-long}" = short ] && [ "$folder" != "$kernel_folder" ] && way=short
mkdir -p "$SOURCES" || exit 2
packages=${LMX_CASE_PACKAGES:-}
: > "$SOURCES.packages" || exit 2
# the packages: their modules are copied beside the components; their rows are written by the program in the one call below, which takes the
# folder and the name of each package on its standard input
npkg=0
pkgpairs=
for package in $packages; do
    from=${LMX_PACKAGES:-$KERNEL3/../libraries}/$package
    [ -d "$from" ] || { echo "the case names the package $package and there is no folder $from" >&2; exit 2; }
    # the package's modules (*.lm2) and its operation libraries (*.lmx: the examples' request, 26 December, through opus): each extension is copied
    # when the folder holds one; a folder with only one of them is copied all the same (no `ls` of both at once: one missing glob would refuse both)
    for pkg_ext in lm2 lmx; do
        if ls "$from"/*."$pkg_ext" > /dev/null 2>&1; then
            mkdir -p "$SOURCES/$package" && cp "$from"/*."$pkg_ext" "$SOURCES/$package/" || exit 2
        fi
    done
    pkgpairs="$pkgpairs$from
$package
"
    npkg=$((npkg + 1))
done
# the library of the case (LMX_CASE_LIBRARY): its whole tree, copied beside the components; it is no package and the recipe does not name it
library_dir=${LMX_CASE_LIBRARY:-}
if [ -n "$library_dir" ]; then
    [ -d "$library_dir" ] || { echo "the case names the library $library_dir and there is no such folder" >&2; exit 2; }
    mkdir -p "$SOURCES/lmx_library" && cp -R "$library_dir"/. "$SOURCES/lmx_library/" || exit 2
fi
name=$(basename "$FILE")
program=
needed=
library=
if [ "$folder" != "$kernel_folder" ]; then
    case $folder in */libraries/*/tests) library=${folder%/tests} ;; esac
    # a package of the recipe brings the modules of the library itself
    case " $packages " in *" ${library##*/} "*) library= ;; esac
fi
if [ "$folder" != "$kernel_folder" ] && [ -n "${LMX_CASE_CLOSURE:-}" ] && [ "$npkg" -eq 0 ]; then
    # the closure of a case without packages: the Astra provider's binary, as it has always been
    needed=$("$LMX_CASE_CLOSURE" --case-closure "$folder" "$name" ${library:+"$library"}) || exit 2
elif [ "$folder" != "$kernel_folder" ] || [ "$npkg" -gt 0 ]; then
    # THE ONE CALL OF THE PROGRAM. Its standard input, one word a line: the folder of the case, the first file's name (- for a kernel folder's case,
    # which has no closure), the library's folder (or -), the rows file (or - without packages), the machine's row, the folder of the C libraries
    # (or -), N, then the folder and the name of each package. It appends the packages' rows to the rows file, prints the closure sorted, one a
    # line, and returns 0; a refusal is its own words on standard error and returns 2.
    prog=$(program_path) || exit 2
    first=$name
    [ "$folder" = "$kernel_folder" ] && first=-
    rows=-
    if [ "$npkg" -gt 0 ]; then rows="$SOURCES.packages"; fi
    perr="$SOURCES.program.err"
    # the kernel's folder (26 December): the program's names of the kernel are never taken from the case's folder (the kernel has them)
    if needed=$({ printf '%s\n' "$folder" "$first" "${library:--}" "$rows" "$(packages_machine)" "${LMX_LIBRARIES:--}" "${kernel_folder:--}" "$npkg"; printf '%s' "$pkgpairs"; } | "$prog" 2> "$perr"); then
        rm -f "$perr"
    else
        words=$(head -n 1 "$perr" 2> /dev/null)
        # a program that does not start prints its words on standard output (exit 70): the first line there, when standard error has none
        [ -n "$words" ] || words=$(printf '%s\n' "$needed" | head -n 1)
        rm -f "$perr"
        echo "${words:-the preparation program refused the case and printed no words (program: $prog)}" >&2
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
