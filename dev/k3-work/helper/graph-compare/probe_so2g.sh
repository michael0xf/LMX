#!/bin/sh
# probe_so2g.sh (helper, 29 December 2026; probes for fifth's so2 request, read only: nothing is compared here).
#  1. splice_hits.gdb: the translation from the sources of /tmp/k3-fifth-so2 with the so2g tool (rebuilt here with -g -O0), with a print at each hit of
#     l_Splice...: the root length after each splice; only the changes are printed (where the program part becomes whole).
#  2. name_probe.gdb: the product start of the same build on its lmx.lmx: the fields of the first name records, and where their spelling is.
# Nothing outside /tmp/k3-helper-probe is written.
set -u
SRCTREE=/tmp/k3-fifth-so2/lmx-dev/kernel-3
BUILD=/tmp/k3-fifth-so2g/b/3
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
W=/tmp/k3-helper-probe
rm -rf "$W"
mkdir -p "$W/tool" "$W/hits" "$W/product" || exit 2
ln -f "$BUILD/lmx.c" "$W/tool/lmx.c" && ln -f "$BUILD/lmx.lmx" "$W/tool/lmx.lmx" || exit 2
cd "$W/tool" || exit 2
gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
cd "$W/hits" || exit 2
gdb -batch -x "$GC/splice_hits.gdb" --args "$W/tool/lmx" "$SRCTREE/recipe.lm2" "$SRCTREE" "$SRCTREE/tool-program.lm2" . > "$W/hits.out" 2>&1
echo "translation with the splice print exit $?"
echo "splice hits: $(grep -ac 'SPLICE hit' "$W/hits.out")"
grep -a "SPLICE hit" "$W/hits.out" | awk '{ if ($NF != last) { print; last = $NF } }' | head -n 60
echo "== root length changes listed above (first 60)"
cd "$W/product" || exit 2
ln -f "$W/tool/lmx" lmx && ln -f "$BUILD/lmx.lmx" lmx.lmx || exit 2
gdb -batch -x "$GC/name_probe.gdb" --args ./lmx > "$W/names.out" 2>&1
echo "name probe exit $?"
grep -a "NAME" "$W/names.out" | head -n 12 | cut -c1-400
echo "== probe_so2g done $(date +%H:%M:%S)"
