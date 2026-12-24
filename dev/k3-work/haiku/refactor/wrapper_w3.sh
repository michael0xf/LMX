#!/bin/bash
# wrapper_w3.sh (haiku, 24 December 2026): the count's wrapper with two changes (count/wrapper/acceptance_run.lm2): the entry `-` runs the program's own
# root (no method is looked up), and `run` takes the address of the parser's serve, so the translator writes its machine code (mac-opus). Built over
# f9373e0f9 into W3; then run on the four root rows and on the rows of the parser that mac-opus named.
set -u
GEN=/tmp/k3-haiku-count-j192/gen
TREE=/tmp/k3-haiku-tree-f9373e0f9
W3=/tmp/k3-haiku-count-j192-w3
C=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/run
mkdir -p "$W3" || exit 2
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/wrapper/build_wrapper_wsl.sh "$GEN" "$W3/wrapper" "$TREE" > "$W3/wrapper-build.out" 2>&1
echo "build exit $?: $(tail -n 1 "$W3/wrapper-build.out" | cut -c1-160)"
P=/tmp/k3-haiku-pk-probe4
mkdir -p "$P/full" || exit 2
ln -sfn "$W3/wrapper" "$P/wrapper"
ln -sfn "$GEN" "$P/gen"
cp /tmp/k3-haiku-count-j192/population.tsv "$P/population.tsv"
cp /tmp/k3-haiku-count-j192/kernel-id "$P/kernel-id"
IDX=""
for c in root_return interpreter_decimal interpreter_decimal_refused interpreter_decimal_no_package parser_random l1_graph l1_text l1_state recipe turn_lent_root definition_collision_check numbers_pairs; do
  i=$(awk -F"\t" -v c="$c" '$1 !~ /^#/ { if ($1==c) { print n; exit } n++ }' "$P/population.tsv")
  if [ -n "$i" ]; then IDX="$IDX $i"; else echo "not in population: $c"; fi
done
echo "indexes:$IDX"
printf '%s\n' $IDX | xargs -P 2 -I{} bash "$C/case_one.sh" "$P" "$TREE" {}
echo "W3-END $(date +%H:%M:%S)"
