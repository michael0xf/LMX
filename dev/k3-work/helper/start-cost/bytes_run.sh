#!/bin/sh
# bytes_run.sh (helper, 29 December 2026; opus's step 0, sonnet's question): the owner arena's bytes for one continued append of "x :int 1" in the 233 tool.
# Builds the 233 tool (fifth's b/3 lmx.c) with -g -O0 in /tmp/k3-helper-bytes, then three starts, each stopped at lmx.c:15099 (bytes_probe.gdb).
# Scratch only in /tmp/k3-helper-bytes. Reads b/3 and writes nothing there.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost
B=/tmp/k3-fifth-v233g/b/3
W=/tmp/k3-helper-bytes
ulimit -s 524288
if [ ! -x "$W/tool/lmx" ]; then
  rm -rf "$W"; mkdir -p "$W/tool" || exit 2
  ln -f "$B/lmx.c" "$W/tool/lmx.c" && ln -f "$B/lmx.lmx" "$W/tool/lmx.lmx" || exit 2
  cd "$W/tool" && gcc -g -O0 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm || { echo "build failed"; exit 1; }
fi
sed -n '15099p' "$W/tool/lmx.c" | grep -qF 'bytes_count_refusal_c_64b144d32f173a20(arena, root, text + split' || { echo "line 15099 is not the program append"; exit 3; }
for i in 1 2 3; do
  R="$W/run$i"; rm -rf "$R"; mkdir -p "$R" || exit 2
  cp "$W/tool/lmx" "$R/" && cp "$B/lmx.lmx" "$R/" || exit 2
  cd "$R" && gdb -batch -x "$GC/bytes_probe.gdb" --args ./lmx > "$R/gdb.out" 2>&1
  echo "run $i gdb exit $?: $(grep -a '^BYTES' "$R/gdb.out" || echo 'no BYTES line')"
done
echo "== bytes done $(date +%H:%M:%S)"
