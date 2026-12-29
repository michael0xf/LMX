#!/bin/sh
# bytes_tcc.sh (helper, 29 December 2026; sonnet's question, rerun on TinyCC -g): the owner arena's bytes for one continued append of "x :int 1" in the 233 tool,
# built by TinyCC -g (tcc_build.sh) instead of gcc, as bytes_run.sh did. Three starts, each stopped at the program's remainder append (lmx.c:15099, bytes_probe.gdb).
# Scratch only in /tmp/k3-helper-bytes-tcc. Done line: == bytes tcc done.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost
B=/tmp/k3-fifth-v233g/b/3
TREE=/tmp/k3-tree-sonnet-232
W=/tmp/k3-helper-bytes-tcc
ulimit -s 524288
rm -rf "$W"; mkdir -p "$W/tool" || exit 2
cp "$B/lmx.c" "$W/tool/lmx.c" && cp "$B/lmx.lmx" "$W/tool/lmx.lmx" && cp "$B/lmx.build" "$W/tool/lmx.build" || exit 2
sh "$GC/tcc_build.sh" "$TREE" "$W/tool/lmx.build" "$W/tool/lmx" "$W/tool/lmx.c" > "$W/tool/build.out" 2>&1 || { echo "build failed"; head -n 5 "$W/tool/build.out"; exit 1; }
sed -n '15099p' "$W/tool/lmx.c" | grep -qF 'bytes_count_refusal_c_64b144d32f173a20(arena, root, text + split' || { echo "line 15099 is not the program append"; exit 3; }
for i in 1 2 3; do
  R="$W/run$i"; rm -rf "$R"; mkdir -p "$R" || exit 2
  cp "$W/tool/lmx" "$R/" && cp "$B/lmx.lmx" "$R/" || exit 2
  cd "$R" && gdb -batch -x "$GC/bytes_probe.gdb" --args ./lmx > "$R/gdb.out" 2>&1
  echo "run $i gdb exit $?: $(grep -a '^BYTES' "$R/gdb.out" || echo 'no BYTES line')"
done
echo "== bytes tcc done"
