#!/bin/sh
# The check of the application's catalogue on a small program (two modules, five methods, three calls): check.sh TOOL OUT, from the repository root; TOOL an LMX tool
# of this machine, OUT a new folder, CC the C compiler. The catalogue program is built beside TOOL by the build step, where it is not there yet. Exit 0: all holds.
set -u
[ $# = 2 ] && [ ! -e "$2" ] || { echo "check.sh TOOL OUT" >&2; exit 2; }
unset LMX_CATALOGUE_SOURCE
M=lmx-dev/libraries/catalogue
S=$M/small
B=docs/com.mtk.map/http/app/check/build.sh
mkdir -p "$2" || exit 2
O=$(cd "$2" && pwd)
failed() { echo "catalogue check: $1"; exit 1; }

# a recipe with no line `catalogue:`: no rows, and the product carries no SQLite
MODULES="$S/demo.lm2 $S/shapes.lm2" PROGRAM=$S/program.lm2 sh $B "$1" "$O/plain" > "$O/plain.log" 2>&1 || failed "the program is not built ($O/plain.log)"
[ ! -e "$O/plain/product/lmx.rows" ] || failed "rows are written without the line"
[ ! -e "$O/plain/build.sqlite" ] || failed "a base is written without the line"
! grep -q 'sqlite3_' "$O/plain/product/lmx.c" || failed "the product carries SQLite without the line"

BUILD_CATALOGUE=1 MODULES="$S/demo.lm2 $S/shapes.lm2" PROGRAM=$S/program.lm2 sh $B "$1" "$O/app" > "$O/app.log" 2>&1 || failed "the program is not built with the line ($O/app.log)"
grep -q '^catalogue: files 4, methods 5, calls 3, names 6$' "$O/app.log" || failed "the counts: $(grep '^catalogue:' "$O/app.log")"
# Every B row belongs to the method it names. A previous root must not
# lend a name to a later method, even when the counts happen to agree.
awk -F'|' '$1=="B" && ($2=="Demo" || $2=="Shapes") {
    prefix=$2 " " $3 " " $4
    sub(/^B\|[^|]*\|[^|]*\|[^|]*\|/, "")
    n=split($0,items,";")
    for (i=1;i<=n;i++) if (items[i]!="") print prefix " " items[i]
}' "$O/app/product/lmx.rows" | LC_ALL=C sort -u > "$O/bindings"
cat > "$O/expected" <<'BINDINGS'
Demo start run got|1|4|0
Demo start run through|1|4|3
Demo start total inside|1|4|1
Demo start total v|1|4|0
Shapes flat area height|1|4|1
Shapes flat area width|1|4|0
BINDINGS
cmp -s "$O/expected" "$O/bindings" || failed "names do not belong to their root ($O/bindings)"
# Select this module's importer even when several revisions share one Tool.
sum=$(cksum < "$M/catalogue.lm2" | cut -d' ' -f1)
store=$(cd "$(dirname "$1")" && pwd)/catalogue-$sum/product/lmx
if [ ! -x "$store" ] && [ -x "$store.exe" ]; then store=$store.exe; fi
[ -x "$store" ] || failed "no catalogue program beside the tool"
# the two tables that no other producer writes, every row of them, written out by hand
python3 -I - "$O/app/build.sqlite" <<'PY' || failed "the signatures or the calls from outside are not as expected"
import sqlite3, sys
db = sqlite3.connect(sys.argv[1])
assert db.execute("pragma user_version").fetchone() == (6,)
assert not db.execute("select name from sqlite_schema where name in ('source_line', 'method_source')").fetchall()
got = db.execute("select m.path, s.idx, s.name, s.type from signature s join method m on m.number = s.method order by m.path, s.idx").fetchall()
want = [("Demo\\host\\answer", 0, "", "int"), ("Demo\\host\\answer", 1, "lexical", "@KernelLmx"), ("Demo\\start\\run", 0, "", "int"), ("Demo\\start\\total", 0, "", "int"), ("Demo\\sums\\first", 0, "", "int"),
        ("Demo\\sums\\first", 1, "v", "[4]int"), ("Shapes\\flat\\area", 0, "", "int")]
outside = db.execute("select m.path, o.origin from outside_call o join method m on m.number = o.method order by 1, 2").fetchall()
if got != want or outside != [("Demo\\host\\answer", "entry"), ("Demo\\start\\run", "root")]:
    print(got); print(outside); sys.exit(1)
PY
cp "$O/app/build.sqlite" "$O/kept.sqlite" || failed "no build.sqlite"

# an import over a base that stands already: it is replaced, and no half file is left
(cd "$O/app" && "$store") > "$O/again.log" 2>&1 || failed "an import over a standing base fails ($O/again.log)"
[ ! -e "$O/app/build.sqlite.new" ] || failed "build.sqlite.new is left"
grep -q '^catalogue: files 4, methods 5, calls 3, names 6$' "$O/again.log" || failed "the counts of the second import: $(cat "$O/again.log")"
cp "$O/app/build.sqlite" "$O/kept.sqlite" || failed "no build.sqlite after the second import"

# an import that ends half way, the new file already begun: the published base stays as it was
cp "$O/app/product/lmx.rows" "$O/rows.kept" || exit 2
awk -F'\t' 'BEGIN{OFS="\t"} $1=="Q"{$3="x y"} {print}' "$O/rows.kept" > "$O/app/product/lmx.rows"
(cd "$O/app" && "$store") > "$O/half.log" 2>&1
[ $? = 7 ] || failed "a base with no public method is not refused ($O/half.log)"
cmp -s "$O/app/build.sqlite" "$O/kept.sqlite" || failed "the published base changed in an import that failed"
cp "$O/rows.kept" "$O/app/product/lmx.rows" || exit 2

# a source changed after the translation is refused
printf '\n# changed\n' >> "$O/app/src/modules/demo.lm2"
(cd "$O/app" && "$store") > "$O/changed.log" 2>&1
[ $? = 5 ] || failed "a changed source is not refused ($O/changed.log)"
cmp -s "$O/app/build.sqlite" "$O/kept.sqlite" || failed "the published base changed for a changed source"
echo "catalogue check: all holds"
