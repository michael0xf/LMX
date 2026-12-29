#!/bin/sh
# probe_tools.sh (helper, 26 December 2026): one trial case (p0) through three tools with the same five launch values, to see which
# tool stops it: the team's base tool (main without the list road), an older tool from the earlier trials, and the list-road check tool.
# Each run writes its words and its product under /tmp/share-trial-helper/probe/<tag>. WSL only; read the trial list, write only there.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/single_start
O=/tmp/share-trial-helper/probe
line=$(awk -F'\t' '$1=="p0"' "$D/test6.list")
recipe=$(printf '%s\n' "$line" | cut -f2)
sources=$(printf '%s\n' "$line" | cut -f3)
program=$(printf '%s\n' "$line" | cut -f4)
echo "case p0: recipe=$recipe sources=$sources program=$program"
for tag in k3tool old listE; do
  case "$tag" in
    k3tool) T=/home/mtk/k3-tool/lmx ;;
    old) T=/tmp/k3-coder-fast-helper-l1c/generations/tool-gcc/lmx ;;
    listE) T=/tmp/k3-coder-fast-listE/generations/b/3/lmx ;;
  esac
  rm -rf "$O/$tag"; mkdir -p "$O/$tag/product"
  start=$(date +%s)
  ( ulimit -v 1241088 && exec "$T" "$recipe" "$sources" "$program" "$O/$tag/product" ) > "$O/$tag/words" 2>&1
  code=$?
  end=$(date +%s)
  c_bytes=$(wc -c < "$O/$tag/product/lmx.c" 2>/dev/null || echo none)
  echo "$tag: exit $code, $((end - start)) s, C bytes $c_bytes"
  echo "  last words: $(tail -n 2 "$O/$tag/words" | tr '\n' '|' | cut -c1-200)"
done
echo "(end)"
