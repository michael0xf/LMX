#!/bin/sh
# dev/k3-work/mac-haiku/acceptance/rows_tool.sh (mac-haiku, 24 December 2026): the rows of an acceptance file run on the tool of one commit
# (build_commit_tool.sh, tool-<tag>/b: lmx, lmx.lmx, sources/kernel, sources/tests). For each row: prepare_case.sh with the tool's own kernel
# sources, the row's file and entry; the tool translates (refused:N where it refuses); tcc -Werror builds; the program runs. The outcome is
# compared with the row's expected exit: 0, or refused:N. A row whose file names ../programs/ is looked up in PROGRAMS (a folder of programs).
# One TSV line a row. A row's folder (the translated C and the binary) goes once its line is written; its short logs stay in the scratchpad.
#   sh dev/k3-work/mac-haiku/acceptance/rows_tool.sh <tool b folder> <rows file> <out TSV>      (PROGRAMS=<folder> for ../programs/ rows)
# Run from the root of the checkout, through window.py.
set -u
ROOT=$(pwd)
T=$(cd "${1:?tool b folder}" && pwd) || exit 2
ROWS=${2:?rows file}
OUT=${3:?out TSV}
SCR=/private/tmp/claude-501/s/431164140249/scratchpad
TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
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
        *) src="$T/sources/tests/$file" ;;
    esac
    got=;
    # the packages of the row come from its note (`packages: numbers;`, `packages: numbers, sqlite;`); each one has its include folder for TinyCC
    pk=$(printf '%s\n' "$note" | sed -n 's/^packages: *\([A-Za-z0-9_, ]*\);.*/\1/p' | tr ',' ' ')
    INC=; unmapped=
    for package in $pk; do
        case "$package" in
            numbers) INC="$INC -I $ROOT/third_party/lmx_c99_compact/vendor/decnumber" ;;
            sqlite)  INC="$INC -I $ROOT/third_party/lmx_c99_compact/vendor/sqlite3" ;;
            *) unmapped="$unmapped $package" ;;
        esac
    done
    # a SLJIT row includes <sljitLir.c>: its folder, and the Mac row of the tool's lmx.build (the switches of SLJIT, as the tool's C is built with them)
    case "$file" in
        sljit_*) INC="$INC -I $ROOT/third_party/sljit/sljit_src $(sed -n 's/^mac\.switches=//p' "$T/lmx.build" | tr -d '\r')" ;;
    esac
    if [ -n "$unmapped" ]; then
        got="unmapped:$(echo $unmapped | tr ' ' ',')"
    elif [ ! -f "$src" ]; then
        got="no-file"
    else
        if [ "$entry" = "-" ]; then
            LMX_CASE_PACKAGES="$pk" LMX_PACKAGES="$ROOT/lmx-dev/libraries" sh tools/lmx_dev/prepare_case.sh "$T/sources" "$W/src" "$src" < /dev/null > "$L/prepare.out" 2>&1
        else
            LMX_CASE_PACKAGES="$pk" LMX_PACKAGES="$ROOT/lmx-dev/libraries" sh tools/lmx_dev/prepare_case.sh "$T/sources" "$W/src" "$src" "$entry" < /dev/null > "$L/prepare.out" 2>&1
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
                "$TCC" -pthread -D_GNU_SOURCE -Werror $INC -o "$W/p/lmx" "$W/p/lmx.c" < /dev/null > "$L/compile.out" 2>&1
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
