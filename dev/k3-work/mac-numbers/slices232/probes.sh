# The probes of a slice as an operand (probes/*.lm2), one tool, without the table.
#   sh dev/k3-work/mac-numbers/slices232/probes.sh GEN PREPARE WORK
# GEN holds sources/ and 3/lmx; PREPARE is a prepare-program of an acceptance run of the same tree; WORK must not exist (under build/<agent>/).
# Prints one line a probe: the exit, or the first words of the refusal.
set -e
ROOT=$PWD
G=$(cd "$1" && pwd)
PREPARE=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")
mkdir "$3"
W=$(cd "$3" && pwd)
cp -R "$G/sources" "$W/sources"
for f in dev/k3-work/mac-numbers/slices232/probes/*.lm2; do
  name=$(basename "$f" .lm2)
  case $name in *_letter) entry=- ;; *) entry='Probe\run' ;; esac
  P=$W/p/$name
  mkdir -p "$P/product"
  cp "$f" "$W/sources/tests/$name.lm2"
  if ! LMX_PREPARE=$PREPARE LMX_DEV_TOOLS=$ROOT/tools/lmx_dev sh tools/lmx_dev/prepare_case.sh "$W/sources" "$P/sources" "$W/sources/tests/$name.lm2" "$entry" > /dev/null 2> "$P/prep.err"; then
    echo "$name	PREPARE $(head -2 "$P/prep.err" | tr '\n' ' ')"; continue
  fi
  if ! (cd "$P" && "$G/3/lmx" sources/recipe.lm2 sources sources/program.lm2 product > tool.out 2> tool.err); then
    echo "$name	tool: $(grep -v 'bytes taken\|is walked\|another kernel\|kernel of the graph\|L1Unit\|at the name\|is not declared here' "$P/tool.out" | head -2 | tr '\n' ' ' | cut -c1-200)"; continue
  fi
  if ! clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$P/product/lmx" "$P/product/lmx.c" -lpthread -lm 2> "$P/cc.err"; then
    echo "$name	C: $(grep -m1 error "$P/cc.err" | cut -c1-200)"; continue
  fi
  r=0; (cd "$P/product" && ./lmx > run.out 2> run.err) || r=$?
  echo "$name	exit $r $(head -c 160 "$P/product/run.err" | tr '\n' ' ')"
done
