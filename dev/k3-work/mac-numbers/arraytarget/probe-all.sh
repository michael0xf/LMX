# One generation with both parts, then the probes of the translator that the parts can turn and the interpreter texts.
#   sh dev/k3-work/mac-numbers/arraytarget/probe-all.sh OUTDIR      (under build/<agent>/, must not exist; from the root, through window.py --jobs 2)
set -e
ROOT=$PWD
sh dev/k3-work/mac-numbers/arraytarget/probe-build.sh "$1"
D=$(cd "$1" && pwd)
M=$ROOT/dev/k3-work/mac-numbers/arraytarget
mkdir -p "$D/gen/3" && cp "$D/1/lmx" "$D/1/lmx.c" "$D/1/lmx.lmx" "$D/1/lmx.build" "$D/gen/3/" && cp -R "$D/sources" "$D/gen/sources" && chmod -R u+w "$D/gen/sources"
cp "$M"/probes/*.lm2 "$D/gen/sources/tests/"
printf 'at_where\ti_where.lm2\tPtrProbe\\run\t0\twhich places\nat_interp\ti_at.lm2\tPtrProbe\\run\t0\tu@ by the interpreter\nat_short_interp\ti_short.lm2\tPtrProbe\\run\t63\tthe words of a wrong length\n' > "$D/interp.tsv"
# the interpreter texts of the wrong length (their words are still `?` in the sources): the words are read from run.err
cut -f1-3 "$M/ACCEPTANCE-ROWS.tsv" "$ROOT/dev/k3-work/mac-numbers/arrayreturn/ACCEPTANCE-ROWS.tsv" | grep '_short_interp' | awk -F'\t' '{print $1"\t"$2"\t"$3"\t0\twords"}' >> "$D/interp.tsv"
mkdir "$D/c"
for n in at_return at_short_return at_short_plain_return at_assign at_member; do
  P=$D/c/$n; mkdir -p "$P/product"; ln -s ../../gen/sources "$P/sources"
  if ! (cd "$P" && "$D/1/lmx" sources/recipe.lm2 sources "sources/tests/$n.lm2" product > tool.out 2> tool.err < /dev/null); then echo "$n	tool: $(grep -v 'bytes taken\|is walked\|another kernel\|kernel of the graph\|^warning' "$P/tool.out" | head -2 | tr '\n' ' ' | cut -c1-200)"; continue; fi
  clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$P/product/lmx" "$P/product/lmx.c" -lpthread -lm 2> "$P/cc.err" || { echo "$n	C: $(grep -m1 error "$P/cc.err" | cut -c1-200)"; continue; }
  r=0; (cd "$P/product" && ./lmx > run.out 2> run.err) || r=$?
  echo "$n	exit $r $(head -c 200 "$P/product/run.err" | tr '\n' ' ')"
done
LMX_PACKAGES=$D/tree/lmx-dev/libraries sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/interp" --table "$D/interp.tsv" --jobs 2 > "$D/interp.log" 2>&1 || true
cat "$D/interp/results.tsv"
for n in $(cut -f1 "$D/interp.tsv"); do echo "== $n"; grep -v '^$' "$D/interp/$n/run.err" 2>/dev/null | grep -v '^P:\|^ \|^Take:\|^Give:' | head -8 | cut -c1-170; done
