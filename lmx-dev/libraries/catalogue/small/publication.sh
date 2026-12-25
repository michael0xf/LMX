#!/bin/sh
# Run the importer of an existing Commander build against copies of its
# own rows and inputs. No compiler, SQLite CLI, or server is required.
# Usage: sh publication.sh BUILD OUT TOOL_DIRECTORY
set -eu
[ "$#" = 3 ] && [ ! -e "$2" ] || exit 2
input=$(cd "$1" && pwd)
tool=$(cd "$3" && pwd)
sum=$(cksum < lmx-dev/libraries/catalogue/catalogue_store.lm2 | cut -d' ' -f1)
store=$tool/catalogue-$sum/product/lmx
if [ ! -x "$store" ] && [ -x "$store.exe" ]; then store=$store.exe; fi
[ -x "$store" ] || exit 2
mkdir -p "$2/product"
cp -R "$input/src" "$2/src"
cd "$2"
# Only the source paths refer to the original build. Use the local copies.
awk -F'\t' 'BEGIN {OFS="\t"} $1=="S" {
    gsub(/\\/, "/", $5)
    sub(/^.*\/src\//, "src/", $5)
} {print}' "$input/product/lmx.rows" > rows
cp rows product/lmx.rows
"$store"
cp build.sqlite kept.sqlite

refused() {
    code=0
    "$store" > "$1.log" 2>&1 || code=$?
    [ "$code" = "$2" ] || { echo "$1: exit $code, expected $2"; cat "$1.log"; exit 1; }
    cmp -s kept.sqlite build.sqlite || { echo "$1: published base changed"; exit 1; }
}

# Neither an omitted file status nor malformed numbers can become zero.
sed 's/^F 1 0$/F 1/' rows > product/lmx.rows
refused missing-status 4
awk -F'\t' 'BEGIN {OFS="\t"} $1=="R" {$2="0error"} {print}' rows > product/lmx.rows
refused invalid-outcome 4
# A signature and a call made outside a method must refer to this walk.
awk -F'\t' 'BEGIN {OFS="\t"} $1=="R" {print "P",0,0,"","int"} {print}' rows > product/lmx.rows
refused missing-signature-method 4
awk -F'\t' 'BEGIN {OFS="\t"} $1=="R" {print "K",1,"other"} {print}' rows > product/lmx.rows
refused invalid-call-origin 4
# Preserve the counts. The file, cell and call references still have to agree.
sed 's/^F 1 0$/F 99999 0/' rows > product/lmx.rows
refused wrong-file 6
awk -F'\t' '$1!="N" || $2!=1 || $3!=2' rows > product/lmx.rows
refused missing-cell 6
awk -F'\t' 'BEGIN {OFS="\t"} $1=="C" && !once++ {$3=0} {print}' rows > product/lmx.rows
refused missing-method 6
# A failure after publication has started must also preserve the last good base.
awk -F'\t' 'BEGIN {OFS="\t"} $1=="Q" {$3="x y"} {print}' rows > product/lmx.rows
refused no-public-method 7
cp rows product/lmx.rows
touch src/modules/extra.lm2
refused extra-source 6
rm src/modules/extra.lm2
printf '\n# changed\n' >> src/program.lm2
refused changed-source 5
echo "catalogue publication: all checks passed"
