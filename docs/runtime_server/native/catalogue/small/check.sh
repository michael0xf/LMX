#!/bin/sh
# The check of the application's catalogue on a small program (two modules, three methods, two calls): check.sh TOOL OUT, from the repository root; TOOL an LMX tool
# of this machine, OUT a new folder, CC the C compiler. Exit 0: all holds.
set -u
[ $# = 2 ] && [ ! -e "$2" ] || { echo "check.sh TOOL OUT" >&2; exit 2; }
M=docs/runtime_server/native/catalogue
S=$M/small
B=docs/com.mtk.map/http/app/check/build.sh
mkdir -p "$2" || exit 2
O=$(cd "$2" && pwd)
failed() { echo "catalogue check: $1"; exit 1; }
sh $M/build.sh "$1" "$O/store" > "$O/store.log" 2>&1 || failed "the catalogue program is not built ($O/store.log)"

# a recipe with no line `catalogue:`: no rows, and the product carries no SQLite
MODULES="$S/demo.lm2 $S/shapes.lm2" PROGRAM=$S/program.lm2 sh $B "$1" "$O/plain" > "$O/plain.log" 2>&1 || failed "the program is not built ($O/plain.log)"
[ ! -e "$O/plain/product/lmx.rows" ] || failed "rows are written without the line"
! grep -q 'sqlite3_' "$O/plain/product/lmx.c" || failed "the product carries SQLite without the line"

BUILD_CATALOGUE=1 MODULES="$S/demo.lm2 $S/shapes.lm2" PROGRAM=$S/program.lm2 sh $B "$1" "$O/app" > "$O/app.log" 2>&1 || failed "the program is not built with the line ($O/app.log)"
said=$(cd "$O/app" && "$O/store/product/lmx") || failed "the import: $said"
[ "$said" = "catalogue: files 4, methods 3, calls 2, names 6" ] || failed "the counts: $said"
cp "$O/app/build.sqlite" "$O/kept.sqlite" || failed "no build.sqlite"

# an import that ends half way, the new file already begun: the published base stays as it was
cp "$O/app/product/lmx.rows" "$O/rows.kept" || exit 2
awk -F'\t' 'BEGIN{OFS="\t"} $1=="Q"{$3="x y"} {print}' "$O/rows.kept" > "$O/app/product/lmx.rows"
(cd "$O/app" && "$O/store/product/lmx") > "$O/half.log" 2>&1
[ $? = 7 ] || failed "a base with no public method is not refused ($O/half.log)"
cmp -s "$O/app/build.sqlite" "$O/kept.sqlite" || failed "the published base changed in an import that failed"
cp "$O/rows.kept" "$O/app/product/lmx.rows" || exit 2

# a source changed after the translation is refused
printf '\n# changed\n' >> "$O/app/src/modules/demo.lm2"
(cd "$O/app" && "$O/store/product/lmx") > "$O/changed.log" 2>&1
[ $? = 5 ] || failed "a changed source is not refused ($O/changed.log)"
cmp -s "$O/app/build.sqlite" "$O/kept.sqlite" || failed "the published base changed for a changed source"
echo "catalogue check: all holds"
