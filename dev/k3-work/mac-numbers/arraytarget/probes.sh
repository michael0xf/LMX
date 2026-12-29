# The probes of `u@` (probes/at_*.lm2), one tool, without the table.
#   sh dev/k3-work/mac-numbers/arraytarget/probes.sh TOOL SOURCES WORK        (WORK must not exist, under build/<agent>/ or a scratch folder)
# Prints one line a probe: the exit of the built program, or the first words of the refusal.
set -u
ROOT=$PWD
TOOL=$1; SRC=$2
mkdir "$3" || exit 2
W=$(cd "$3" && pwd)
cp -R "$SRC" "$W/sources"
chmod -R u+w "$W/sources"
cp dev/k3-work/mac-numbers/arraytarget/probes/*.lm2 "$W/sources/tests/"
for f in dev/k3-work/mac-numbers/arraytarget/probes/at_*.lm2; do
  n=$(basename "$f" .lm2)
  P=$W/$n
  mkdir -p "$P/product"
  ln -s ../sources "$P/sources"
  if ! (cd "$P" && "$TOOL" sources/recipe.lm2 sources "sources/tests/$n.lm2" product > tool.out 2> tool.err < /dev/null); then
    echo "$n	tool: $(grep -v 'bytes taken\|is walked\|another kernel\|kernel of the graph\|^warning' "$P/tool.out" | head -2 | tr '\n' ' ' | cut -c1-200)"; continue
  fi
  if ! clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$P/product/lmx" "$P/product/lmx.c" -lpthread -lm 2> "$P/cc.err"; then
    echo "$n	C: $(grep -m1 error "$P/cc.err" | cut -c1-200)"; continue
  fi
  r=0; (cd "$P/product" && ./lmx > run.out 2> run.err) || r=$?
  echo "$n	exit $r $(head -c 160 "$P/product/run.err" | tr '\n' ' ')"
done
