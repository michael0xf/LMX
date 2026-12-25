#!/bin/sh
# dev/k3-work/mac-haiku/acceptance/rows_tool.sh (mac-haiku, 24 December 2026): the rows of an acceptance file run on the tool of one commit
# (build_commit_tool.sh, tool-<tag>/b: lmx, lmx.lmx, sources/kernel, sources/tests). For each row: prepare_case.sh with the tool's own kernel
# sources, the row's file and entry; the tool translates (refused:N where it refuses); tcc -Werror builds; the program runs. The outcome is
# compared with the row's expected exit: 0, or refused:N. A row whose file names ../programs/ is looked up in PROGRAMS (a folder of programs).
# The packages of a row (`packages: NAME;` in its note) are read as the acceptance reads them: prepare_case.sh copies their modules and writes
# their rows (defines, include, libraries, source) beside the case's sources, by packages.sh (the checkout's own copy); packages_apply then adds
# those flags and C files to this row's TinyCC line. Packages are looked up in LMX_PACKAGES (default lmx-dev/libraries); the C libraries are in
# LMX_LIBRARIES (the vendor folder). A SLJIT row also takes the Mac switches of the Tool's lmx.build: SLJIT's own configuration, which its package
# does not declare.
# One TSV line a row. A row's folder (the translated C and the binary) goes once its line is written; its short logs stay in the scratchpad.
#   sh dev/k3-work/mac-haiku/acceptance/rows_tool.sh <tool b folder> <rows file> <out TSV>
#   (PROGRAMS=<folder> for ../programs/ rows; LMX_PACKAGES=<folder of packages> when they are not in lmx-dev/libraries)
# Run from the root of the checkout, through window.py.
set -u
ROOT=$(pwd)
T=$(cd "${1:?tool b folder}" && pwd) || exit 2
ROWS=${2:?rows file}
OUT=${3:?out TSV}
SCR=/private/tmp/claude-501/s/431164140249/scratchpad
TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
LMX_PACKAGES=${LMX_PACKAGES:-$ROOT/lmx-dev/libraries}
LMX_LIBRARIES=$ROOT/third_party/lmx_c99_compact/vendor
export LMX_PACKAGES LMX_LIBRARIES
. "$ROOT/tools/lmx_dev/packages.sh" || exit 2
LOGS=$SCR/rows-tool-logs-$(basename "$(dirname "$T")")
IN=$SCR/rows-tool-input-$(basename "$(dirname "$T")").txt
mkdir -p "$LOGS" "$(dirname "$OUT")" || exit 2
grep -v '^#' "$ROWS" | awk -F'\t' 'NF>=4' > "$IN"
printf 'case\texpected\tgot\tnote\n' > "$OUT"
while IFS="$(printf '\t')" read -r name file entry expected note; do
    base=${file##*/}
    W="$ROOT/build/mac-haiku/rows-$name"
    L="$LOGS/$name"
    rm -rf "$W" "$L"; mkdir -p "$W/p" "$L" || exit 2
    case "$file" in
        ../programs/*) src="${PROGRAMS:-$ROOT/dev/k3-work/mac/dense/programs}/$base"; mkdir -p "$T/sources/programs" && cp "$src" "$T/sources/programs/$base" && src="$T/sources/programs/$base" ;;
        ../tests/*) src="${TESTS:-$ROOT/dev/k3-work/mac-haiku/libraries/sodium/tests}/$base"; mkdir -p "$T/sources/tests" && cp "$src" "$T/sources/tests/$base" && src="$T/sources/tests/$base" ;;
        *) src="$T/sources/tests/$file" ;;
    esac
    got=;
    # the packages of the row, as its note names them (`packages: numbers;`, `packages: numbers, sqlite;`)
    pk=$(printf '%s\n' "$note" | sed -n 's/^packages: *\([A-Za-z0-9_, ]*\);.*/\1/p' | tr ',' ' ')
    # the flags of this row's TinyCC line: the base, then (SLJIT only) the Mac switches of the Tool's lmx.build; packages_apply adds the rest
    CFLAGS="-pthread -D_GNU_SOURCE -Werror"
    case "$file" in
        sljit_*) CFLAGS="$CFLAGS $(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')" ;;
    esac
    LIBS=; LMX_CSOURCES=
    if [ ! -f "$src" ]; then
        got="no-file"
    else
        if [ "$entry" = "-" ]; then
            LMX_CASE_PACKAGES="$pk" sh tools/lmx_dev/prepare_case.sh "$T/sources" "$W/src" "$src" < /dev/null > "$L/prepare.out" 2>&1
        else
            LMX_CASE_PACKAGES="$pk" sh tools/lmx_dev/prepare_case.sh "$T/sources" "$W/src" "$src" "$entry" < /dev/null > "$L/prepare.out" 2>&1
        fi
        p=$?
        if [ "$p" != 0 ] || [ ! -f "$W/src/recipe.lm2" ] || [ ! -f "$W/src/program.lm2" ]; then
            got="prepare:$p"
        else
            ( cd "$W/p" && "$T/lmx" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" "$W/p" ) < /dev/null > "$L/translate.out" 2> "$L/translate.err"
            t=$?
            if [ "$t" != 0 ]; then
                got="refused:$t"
            elif [ ! -f "$W/p/lmx.c" ]; then
                got="no-C"
            else
                packages_apply "$W/src.packages"
                "$TCC" $CFLAGS -o "$W/p/lmx" "$W/p/lmx.c" $LMX_CSOURCES $LIBS < /dev/null > "$L/compile.out" 2>&1
                c=$?
                if [ "$c" != 0 ]; then
                    got="tcc:$c"
                else
                    LMX_KERNEL_TEST_ROOT="$ROOT" "$W/p/lmx" < /dev/null > "$L/run.out" 2> "$L/run.err"
                    got="$?"
                fi
            fi
        fi
    fi
    if [ "$got" = "$expected" ]; then verdict=; else verdict=" RED"; fi
    printf '%s\t%s\t%s%s\t%s\n' "$name" "$expected" "$got" "$verdict" "$note" >> "$OUT"
    rm -rf "$W"
done < "$IN"
echo "rows done: $(grep -c . "$OUT") lines in $OUT (header included)"
