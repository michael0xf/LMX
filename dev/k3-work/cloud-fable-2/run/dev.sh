#!/bin/sh
# dev.sh NAME [SCRIPT…]: a fresh copy of the run checkout w0, the apply scripts over it, product 1 by the standing tool, built by gcc -O1 (or CCDEV).
# The tool of the changed kernel: /tmp/k3-cf2/NAME/out/lmx
N=$1; shift
W=/tmp/k3-cf2/$N; rm -rf "$W"; mkdir -p "$W" && cp -a /tmp/k3-cf2/w0 "$W/tree" || exit 2
for s in "$@"; do python3 -I "$s" "$W/tree" || { echo "APPLY FAILED: $s"; exit 3; }; done
S=$W/tree/lmx-dev/kernel-3; O=$W/out; mkdir -p "$O"
( cd "$O" && /usr/bin/time -f "translate: %e s, %M KiB" /home/mtk/k3-tool/lmx "$S/recipe.lm2" "$S" "$S/tool-program.lm2" "$O" > run.out 2> run.err ); c=$?
tail -1 "$O/run.err"; grep -v -e '^tool: text' -e '^every method' "$O/run.out" | head -30 | cut -c1-400
[ $c = 0 ] && [ -f "$O/lmx.c" ] || { echo "TRANSLATION FAILED: exit $c"; exit 4; }
. /home/user/lmx/tools/lmx_dev/target_row.sh
lmx_target "$O/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
G=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
/usr/bin/time -f "compile: %e s" ${CCDEV:-gcc -O1} $G -o "$O/lmx" "$O/lmx.c" $LIBS 2>&1 | tail -5
[ -x "$O/lmx" ] && echo "TOOL: $O/lmx"
