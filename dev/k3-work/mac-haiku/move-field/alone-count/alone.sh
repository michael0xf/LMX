#!/bin/sh
# alone.sh CASE SECONDS (mac-haiku's copy of mac-opus's alonemf.sh, for kernel 213 with the moveField patch): the interpreter's count of one
# case, one row of the second count, in a folder of its own that holds the kernel and only the tests the case names. Nothing is removed here.
H=/Users/mtk0xf/nyahska_planet/git/LMX
M=$H/dev/k3-work/mac-haiku/move-field/alone-count
SRC=${SRC:-$H/build/mac-haiku/k213/gen-equal/sources}
TAB=${TAB:-$H/dev/k3-work/mac-haiku/move-field/table-213-compiled.tsv}
T=${T:-$H/build/mac-haiku/k213/gen-equal/3/lmx}
N=${N:-$H/build/mac-haiku/k213/own}
c=$1; K=$N/on/$c.a
mkdir -p "$K/tests" && cp -R "$SRC/kernel" "$K/" && cp "$SRC"/tests/*.lm2 "$K/tests/" || exit 2
f=$(grep "^$c	" "$TAB" | cut -f2)
python3 -I - "$K/tests" "$f" <<'P'
import sys,re,os
d,f=sys.argv[1:]; r=lambda p:set(re.findall(r'^(?:    )?([A-Z]\w*):',open(p,errors='replace').read(),re.M)); m=r(os.path.join(d,f))
for x in os.listdir(d):
    if x.endswith('.lm2') and x!=os.path.basename(f) and set(re.findall(r'^([A-Z]\w*):',open(os.path.join(d,x),errors='replace').read(),re.M))&m: os.remove(os.path.join(d,x))
P
G=$(OWN_TABLE="$TAB" OWN_TESTS="$K/tests" python3 -B "$M/own_count.py" "$K/tests" "$c" 2>&1 | tail -1 | sed 's/.* //; s/.run$//')
sed "s#ARGV' 60 ./lmx#ARGV' $2 ./lmx#" "$M/run.sh" > "$N/r_$c.sh"
PTOOLS=${PTOOLS:-$H/build/mac-haiku/k213/ptools/tools/lmx_dev} TAB="$TAB" sh "$N/r_$c.sh" "$N" "$T" "$K" "$c" "$G"
